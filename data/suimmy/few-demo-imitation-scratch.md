# suimmy/few-demo-imitation-scratch

## Resumen

`suimmy/few-demo-imitation-scratch` no es un modelo de lenguaje, sino un par de codificadores de imagen (encoders ViT-S/16) entrenados desde pesos aleatorios para un estudio sobre imitación robótica con pocas demostraciones. Forman parte del trabajo *Does In-Domain Self-Supervised Pretraining Help Imitation Learning with Few Demonstrations? A Frozen-Encoder Study with ACT*, que investiga si preentrenar un encoder visual con imágenes del propio dominio del robot (la escena donde operará) mejora el aprendizaje de una política ACT a partir de muy pocas demostraciones.

El modelo se distribuye como dos ficheros PyTorch (`lejepa_indomain/backbone.pt` y `lejepa_general/backbone.pt`), cada uno con un state dict de un ViT-S/16 de 21,6 millones de parámetros con la arquitectura de DINOv3. Ambos parten de los mismos pesos aleatorios (semilla 0) y se entrenan con la pérdida LeJEPA sobre 200.000 imágenes, diferenciándose únicamente en el corpus: escenas del simulador Meta-World (in-domain) frente a ImageNet-1k (general).

Su relevancia es metodológica: aíslan el efecto del dominio de preentrenamiento manteniendo arquitectura, receta y presupuesto de cómputo idénticos, y publican los resultados de éxito de la política ACT resultante con 10, 25 y 50 demostraciones. El repositorio es pequeño (0,2 GB) y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 (clase `DINOv3ViTModel` de transformers): 12 bloques, ancho 384, 6 cabezas de atención, patch 16, 4 tokens de registro, RoPE |
| Parametros totales | 21.596.544 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 224 x 224 px; salida de 201 tokens de ancho 384) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en fp32 vía `torch.load`) |
| Idiomas soportados | no disponible (modelo visual, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (diccionario con claves `spec`, `config` y `backbone`) |

## Arquitectura y entrenamiento

Cada encoder replica la arquitectura ViT-S/16 de DINOv3: 12 bloques transformer con anchura 384, 6 cabezas de atención, parches de 16 x 16, 4 tokens de registro y embeddings posicionales rotatorios (RoPE). La salida son 201 tokens de anchura 384 (token CLS, 4 de registro y 196 de parche); la política ACT del estudio consume los 196 tokens de parche tras el LayerNorm final.

El preentrenamiento es auto-supervisado con la pérdida LeJEPA: cada vista se atrae hacia la media de 2 vistas objetivo, más el regularizador SIGReg (peso 0,05), sin predictor, sin stop-gradient y sin teacher. Se generan 8 vistas de la imagen completa con cambios de color, desenfoque y parches enmascarados, sin recorte, desplazamiento ni volteo, de modo que se preservan las posiciones espaciales. Ambos modelos parten de los mismos pesos aleatorios (semilla 0) y realizan 26.554 actualizaciones (17 pasadas sobre 200.000 imágenes a 128 imágenes por actualización) con AdamW (lr pico 5e-4, weight decay 0,05) en una única NVIDIA A100. El encoder in-domain usa 200.000 imágenes de 224 x 224 px extraídas de 10.000 episodios del experto scriptado en el simulador (20 por episodio); el general usa 200.000 imágenes del split de entrenamiento de ImageNet-1k (200 por clase). No se seleccionó checkpoint por calidad: se conservan los pesos de la última actualización. La cabeza de pérdida no se incluye en los ficheros publicados.

## Capacidades

- Extracción de características visuales: produce embeddings de 201 tokens (CLS + 4 de registro + 196 de parche) de dimensión 384 a partir de imágenes RGB de 224 x 224 px.
- Representación espacial preservada: al no aplicar recortes ni volteos durante el preentrenamiento, los tokens de parche mantienen una correspondencia estable con posiciones de la imagen, útil para políticas robóticas que leen la escena.
- Encoder congelado para imitación: diseñado para integrarse como extractor fijo en políticas ACT (no se ajusta durante el entrenamiento de la política).
- Extracción de características de imagen como tarea de pipeline (`image-feature-extraction`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un backbone visual.
- No incluye modo thinking, visión generativa, audio ni ninguna capacidad multimodal de salida.

## Casos de uso

- Investigación en imitación con pocas demostraciones: usar el encoder como extractor congelado en una política ACT para reproducir el estudio con 10, 25 o 50 demostraciones sobre `peg-insert-side-v3` de Meta-World y comparar el efecto del dominio de preentrenamiento.
- Preentrenamiento visual en dominio para robótica: servir de punto de partida o referencia para entrenar encoders con imágenes de la propia celda de trabajo (cámaras del robot) cuando no se dispone de un modelo fundacional preentrenado a gran escala.
- Baseline de comparación metodológica: emplear `lejepa_general` como control (ImageNet) frente a `lejepa_indomain` para aislar la contribución del dominio en cualquier pipeline de aprendizaje por imitación.
- Extracción de características para clasificación o retrieval de escenas simuladas: los 196 tokens de parche o el token CLS pueden alimentar cabezas ligeras para tareas auxiliares sobre imágenes de Meta-World.
- Estudio de objetivos auto-supervisados: reutilizar la receta LeJEPA + SIGReg documentada en `configs/pretrain_protocol.json` para experimentos de preentrenamiento con presupuesto fijo (unas 7 horas en una A100).
- Docencia y reproducción: el tamaño reducido (0,2 GB) y la carga directa con `transformers` sin descargar DINOv3 facilitan reproducir el experimento en cursos o entornos con recursos limitados.

## Benchmarks y rendimiento

Tasa de éxito en test (%) de la política ACT con cada encoder congelado, media de 3 semillas (semillas entre paréntesis), sobre 100 escenas de test de `peg-insert-side-v3`:

| Encoder | 10 demos | 25 demos | 50 demos |
|---|---|---|---|
| Scratch → In-domain (este repo) | 23,3 (23, 16, 31) | 71,7 (67, 69, 79) | 90,7 (93, 84, 95) |
| Scratch → General (este repo) | 22,3 (24, 23, 20) | 59,0 (47, 68, 62) | 85,3 (87, 79, 90) |
| Scratch → In-domain (LeWM) | 20,7 (17, 20, 25) | 45,3 (42, 47, 47) | 75,3 (82, 63, 81) |
| DINOv3 tal cual | 38,0 (32, 32, 50) | 58,3 (60, 55, 60) | 78,3 (74, 81, 80) |
| DINOv3 → In-domain | 61,7 (58, 69, 58) | 83,3 (84, 85, 81) | 95,0 (93, 97, 95) |
| DINOv3 → General | 27,3 (35, 20, 27) | 77,7 (75, 79, 79) | 92,3 (95, 94, 88) |
| Random (sin entrenar) | 14,3 (14, 13, 16) | no ejecutado | 42,3 (37, 35, 55) |

No se han publicado resultados de benchmarks estándar de visión (ImageNet top-1, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: mínima; el modelo tiene 21,6 M de parámetros (unos 86 MB en fp32) y procesa un lote de imágenes de 224 x 224 px, por lo que cabe holgadamente en cualquier GPU consumer (incluso 4-6 GB).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; para extracción por lotes a gran escala, A100, H100 o RTX 4090. El preentrenamiento documentado se realizó en una única A100 (6,58-6,79 h por ejecución).
- Cabe en GPU consumer: sí, en cualquier modelo moderno (RTX 3060 en adelante) y probablemente en CPU para inferencia puntual.
- Opciones de despliegue: carga directa con PyTorch + `transformers` (`DINOv3ViTModel`); no se documentan exportaciones a GGUF, ONNX, vLLM, TGI ni Ollama. El código del estudio ofrece `load_encoder(...)` desde `few_demo_imitation.encoders`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Preentrenamiento | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scratch → In-domain (este repo) | 21,6 M | LeJEPA + SIGReg, 200k imágenes, 17 pasadas, 1 A100 | Escenas Meta-World | MIT | Hugging Face |
| Scratch → General (este repo) | 21,6 M | LeJEPA + SIGReg, 200k imágenes, 17 pasadas, 1 A100 | ImageNet-1k | MIT | Hugging Face |
| DINOv3 ViT-S/16 (original) | 21,6 M | Auto-supervisado a gran escala (Meta) | General | no disponible en la información | Hugging Face / Meta |
| DINOv3 → In-domain (repo hermano) | 21,6 M | DINOv3 + ajuste in-domain | Escenas Meta-World | MIT (repo `suimmy/few-demo-imitation-dinov3`) | Hugging Face |

La comparación relevante es interna al estudio: los encoders desde cero quedan por debajo de DINOv3 ajustado in-domain (23,3 % vs 61,7 % con 10 demostraciones; 90,7 % vs 95,0 % con 50), pero superan a DINOv3 sin ajustar con 50 demostraciones (90,7 % vs 78,3 %).

## Limitaciones y advertencias

- Modelo de investigación acotado: entrenado solo sobre escenas del simulador Meta-World (`peg-insert-side-v3`) o ImageNet; no se ha validado en robots reales ni en otras tareas.
- Presupuesto de cómputo muy limitado (17 pasadas, 7 horas en una A100); no se seleccionó checkpoint por calidad, lo que limita el rendimiento absoluto.
- No es un modelo de lenguaje: no genera texto ni admite instrucciones; cualquier uso fuera de extracción de características visuales requiere cabezas o políticas adicionales.
- Riesgo de sobreajuste al dominio: el encoder in-domain puede degradarse en escenas distintas a las del simulador de entrenamiento.
- Sin datos de sesgos, alucinación o robustez fuera de distribución más allá de las tasas de éxito reportadas; la varianza entre semillas es apreciable (p. ej., 23, 16 y 31 % con 10 demostraciones).
- Licencia MIT permite uso comercial, pero el código del estudio está en un repositorio privado (`github.com/Suimmy/few-demo-imitation`), lo que dificulta la reproducción completa del pipeline.
- Requiere versiones concretas de dependencias (torch 2.11.0, transformers 5.20.2) para cargar los ficheros; conviene verificar el SHA-256 tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suimmy/few-demo-imitation-scratch
- Modelo hermano (encoders DINOv3 y políticas ACT): https://huggingface.co/suimmy/few-demo-imitation-dinov3
- Repositorio de código del estudio (privado): https://github.com/Suimmy/few-demo-imitation
- Paper referenciado (arXiv:2511.08544): https://arxiv.org/abs/2511.08544
- Paper referenciado (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
- Paper referenciado (arXiv:2304.13705): https://arxiv.org/abs/2304.13705
- Paper referenciado (arXiv:1910.10897): https://arxiv.org/abs/1910.10897
- Paper referenciado (arXiv:2602.22818): https://arxiv.org/abs/2602.22818
