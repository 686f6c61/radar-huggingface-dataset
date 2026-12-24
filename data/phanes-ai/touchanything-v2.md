# PHANES-AI/TouchAnything-v2

## Resumen
TouchAnything v2 es un modelo de vision por computador orientado a robótica que predice contacto táctil e intensidad relativa sobre la superficie palmar de la malla MANO (404 vértices) a partir de vídeo. Lo desarrolla PHANES-AI y se publica como checkpoint de pesos en formato safetensors (334 MB, FP32, 278 tensores, solo pesos) bajo una licencia derivada de DINOv3.

El modelo combina un backbone visual DINOv3 ViT-B/16 con un decodificador de superficie de dos capas sobre 778 vértices MANO y una ventana temporal de 8 fotogramas con atención completa. Su relevancia radica en que permite estimar, sin sensores táctiles físicos, dónde y con qué intensidad relativa una mano toca un objeto en vídeo, algo útil para teleoperación, animación de manos y entrenamiento de políticas robóticas.

La publicación corresponde a la época 17 de entrenamiento y se acompaña de un repositorio de código y de un modelo complementario denominado TouchWAM. El checkpoint no incluye buffers de la malla MANO, que deben obtenerse y cargarse por separado.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-B/16 (backbone visual, bloques 10 y 11 entrenados) + decodificador MANO de 2 capas, d_model=128, 4 cabezas, atención geodésica de 5 cubetas, ventana temporal T=8 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de T=8 fotogramas con stride=2 y pesos de solapamiento triangulares [1,2,3,4,4,3,2,1] |
| Tipos de cuantización | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | no aplica (modelo visual-táctil, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (checkpoint); código, máscaras booleanas y documentación bajo CC BY-NC 4.0 |
| Formato de pesos | safetensors (weights-only, 334 MB, FP32, 278 tensores; SHA-256 3a4bd8e1e0ebb9ea478f20045d16b20a6c9514533ed79041bf4e099227b1317c) |

## Arquitectura y entrenamiento
El backbone visual es DINOv3 ViT-B/16, que procesa entradas de 224×224 y produce 196 tokens de parche de dimensión 768; en el ajuste solo se entrenan los bloques 10 y 11. Sobre estas características se aplica un decodificador de superficie MANO de dos capas (d_model=128, 4 cabezas) que emplea atención propia de 5 cubetas geodésicas sobre la topología de la malla de 778 vértices.

El módulo temporal usa atención sobre la ventana completa de T=8 fotogramas; en inferencia se aplica stride=2 con pesos de solapamiento triangulares. La salida se restringe a los 404 vértices de la superficie palmar (278 dedos y 126 palma), excluyendo dorso y borde de muñeca, y ofrece dos cabezas: probabilidad binaria de contacto (umbral 0,5) e intensidad relativa sin unidades en rango [0, 1] (no kPa).

No se dispone de información sobre el número de tokens, la composición del dataset ni sobre el uso de RLHF o DPO. El checkpoint publicado corresponde a la época 17 y excluye intencionadamente los buffers de la malla MANO (`canonical_vertices`, `canonical_scale`, `faces`), que se cargan en tiempo de ejecución desde el archivo `MANO_RIGHT_lbs.npz` del usuario.

## Capacidades
- Predicción de contacto táctil binario por vértice sobre la superficie palmar (404 vértices) a partir de vídeo.
- Estimación de intensidad relativa de contacto en rango [0, 1] (magnitud sin unidades físicas).
- Procesamiento de secuencias de vídeo cortas con ventana temporal de 8 fotogramas.
- Localización de contacto sobre la topología de la malla MANO mediante atención geodésica.
- Integración en pipelines de visión por computador y robótica con salida de malla por vértice.
- Sin capacidades de generación de texto, razonamiento lingüístico, tool calling, agentes, visión general ni audio.

## Casos de uso
- Datasets de interacción mano-objeto: generar anotaciones densas de contacto vértice a vértice sobre vídeos existentes para entrenar modelos posteriores sin sensores táctiles.
- Teleoperación robótica: estimar en tiempo real qué zonas de la mano contactan con el objeto durante una demostración para derivar señales de control o de fuerza aproximada.
- Entrenamiento de políticas de agarre: usar las máscaras de contacto como señal auxiliar o recompensa en tareas de manipulación diestra.
- Retargeting de manos en animación: transferir patrones de contacto de vídeo real a avatares con topología MANO para mejorar el realismo de las asas.
- Reconstrucción de manos en VR/AR: validar la plausibilidad física de poses de mano generadas por trackers mediante la coherencia entre contacto predicho y geometría del objeto.
- Evaluación de modelos de estimación de mano: usar la predicción de contacto como métrica adicional de calidad en pipelines de captura de movimiento.

## Benchmarks y rendimiento
Resultados publicados en FP32 con umbral 0,5:

| Split | Contact F1 (%) | Binned AP (%) |
|---|---:|---:|
| 7-Source in-domain VAL (macro) | 59,45 | 60,62 |
| 7-Source in-domain TEST (macro) | 58,93 | 60,68 |
| Unseen OOD · H2O TEST | 29,70 | 23,87 |
| Unseen OOD · OakInk2 TEST | 46,18 | 38,41 |
| All 9-Source TEST (macro) | 54,26 | 54,11 |

## Requisitos de hardware
- El checkpoint pesa 334 MB en FP32 (278 tensores). Como incluye el backbone DINOv3 ViT-B/16, la VRAM necesaria en inferencia es moderada: aproximadamente 1-2 GB para pesos más activaciones por ventana de 8 fotogramas a 224×224, estimación orientativa no publicada por el autor.
- Cabe en cualquier GPU consumer con 6 GB o más (RTX 3060, 4060, 4090), así como en GPUs de datacenter (A100, H100) sin necesidad de paralelismo.
- También es viable en CPU para procesamiento por lotes offline, dado el tamaño reducido del modelo.
- No se han publicado cifras de latencia ni throughput.
- Opciones de despliegue: inferencia PyTorch con el código del repositorio; el formato safetensors permite cargar con `safetensors` o `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada; los benchmarks OOD (H2O, OakInk2) se reportan sin comparación explícita con otras líneas de trabajo.

| Modelo | Tipo | Parámetros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TouchAnything v2 | Vídeo a contacto táctil en MANO | no disponible | T=8 fotogramas | DINOv3 License + CC BY-NC 4.0 | Hugging Face y GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Rendimiento fuera de dominio bajo: F1 de contacto de 29,70 % en H2O y 46,18 % en OakInk2, frente a ~59 % en dominio.
- La intensidad predicha es relativa y sin unidades ([0, 1]); no debe interpretarse como presión en kPa.
- La cobertura se limita a los 404 vértices palmares: dorso y borde de muñeca quedan excluidos.
- El checkpoint se publica solo con pesos: el usuario debe descargar y cumplir la licencia de MANO (`MANO_RIGHT.pkl` desde mano.is.tue.mpg.de) y proporcionar `MANO_RIGHT_lbs.npz` en tiempo de ejecución.
- El código, las máscaras booleanas y la documentación están bajo CC BY-NC 4.0: no se permite uso comercial sin permiso expreso de los titulares.
- El checkpoint deriva de DINOv3 ViT-B/16 y está sujeto a la DINOv3 License de Meta, con posibles restricciones adicionales de uso.
- No hay información sobre sesgos, composición del dataset ni evaluación en dominios distintos de los splits publicados.
- Al ser un modelo entrenado en época 17, no se documenta si ha convergido ni la variabilidad entre épocas.

## Enlaces
- Model card en Hugging Face: https://huggingface.co/PHANES-AI/TouchAnything-v2
- Colección TouchAnything v2: https://huggingface.co/collections/PHANES-AI/touchanything-v2-6b17ed130cc3ba9e202b8e1a
- Código en GitHub: https://github.com/PhanesAI/TouchAnything_v2
- Modelo complementario TouchWAM: https://github.com/PhanesAI/TouchWAM
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Licencia CC BY-NC 4.0 del repositorio: https://huggingface.co/PHANES-AI/TouchAnything-v2/blob/main/LICENSE-CC-BY-NC-4.0.txt
- Avisos de pesos y activos: https://huggingface.co/PHANES-AI/TouchAnything-v2/blob/main/LICENSE
- Descarga y licencia de MANO: https://mano.is.tue.mpg.de/
