# Swight5/Moonburst-CTX-Sovereign-1.1

## Resumen

Moonburst-CTX-Sovereign-1.1 es un modelo multimodal de extracción de características y razonamiento espacial publicado por Swight5 (Chuck Lee) bajo licencia Apache 2.0. Se construye sobre tres modelos base de la familia Qwen (Qwen4-35B-A3B, su variante Strata y Qwen3-Omni-30B-A3B-Instruct) y añade capas propietarias de visión, reconstrucción 3D y predicción de trayectorias. El repositorio ocupa 41,1 GB y los pesos en safetensors declaran 20.480.395.008 parámetros totales, aunque la model card describe el backbone principal como un MoE de 35B con 3B activos.

El modelo resuelve un nicho muy concreto: memoria espacial 3D, siluetas predictivas de trayectoria y una compuerta binaria de emergencia con latencia estricta inferior a 500 ms. Incorpora además un motor de verificación PRM, entrenamiento con GRPO/GSPO y cabezas de detección y segmentación (RF-DETR, Molmo3, TRELLIS.2). No es un modelo de propósito general, sino un artefacto orientado a robótica, videovigilancia y agentes con percepción del entorno.

Es relevante ahora porque combina un backbone lingüístico de última generación con módulos de percepción temporal y espacial en un único paquete `transformers`, algo poco habitual en el ecosistema abierto. La licencia Apache 2.0 permite uso comercial, aunque la madurez del proyecto es baja (119 descargas, 5 likes) y depende de `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone MoE (Qwen4-35B-A3B) + encoder vision MoonViT-MB + cabezas espaciales y 3D |
| Parametros totales | 20.480.395.008 (safetensors); backbone declarado 35B-A3B |
| Parametros activos | 3B (backbone MoE declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tag), BF16 (pesos principales), MLX para Apple Silicon; Q4 referenciado como baseline de comparacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo combina un backbone lingüístico MoE Qwen4-35B-A3B (con 3B parámetros activos) adaptado mediante PEFT DoRA con r=64, sobre el que se apilan varios módulos especializados: un encoder visual MoonViT-MB de resolución nativa con hasta 24 crops y pixel-shuffle 2x2, una cabeza de pointing y geometría 3D de tres etapas (Molmo3), una cabeza de regresión de cajas RF-DETR de fotograma completo y un reconstructor de entorno 3D con vóxeles dispersos TRELLIS.2 y una compuerta de novedad de keyframes del 25%. También integra una recuperación de rango 384 en BF16 sobre Qwen3-Omni-30B-A3B.

El entrenamiento se realizó con `trl.SFTTrainer` combinado con GRPO/GSPO verificable (group_size=4, KL=0.05) a lo largo de 2304 pasos sobre corpus abiertos de imagen, vídeo y audio: FineVision, PixMo-Points, MathVista, LLaVA-Video-178K y ESC-50/FSD50K/AudioSet. La model card declara una fidelidad del 97,62% de coincidencia exacta de tokens respecto al backbone (KL 0,0134) y una reducción del 96,58% del MSE frente a Q4 en la recuperación BF16 de rango 384 (coseno 0,9999).

## Capacidades

- Generación de texto y razonamiento multimodal (imagen, vídeo, audio) sobre el backbone Qwen4.
- Predicción de siluetas y zonas de aterrizaje a t+0,5 s, t+1,0 s y t+2,0 s mediante `predict_trajectory_outline`, con seguimiento de velocidad, aceleración, rumbo y patrón conductual (caminar, girar, acelerar, alcanzar, detenerse, caer).
- Compuerta binaria de emergencia YES/NO con latencia objetivo inferior a 500 ms y multiplicador de ráfaga 3x-6x mediante `emergency_binary_gate`.
- Reconstrucción 3D de entorno con vóxeles dispersos (TRELLIS.2) y detección de cajas (RF-DETR).
- Pointing y geometría 3D con profundidad (Molmo3, tres etapas).
- Verificación PRM y selección best-of-4 de cuartetos de razonamiento.
- Soporte de audio (mels, ESC-50/FSD50K/AudioSet en entrenamiento).
- Ejecución en Apple Silicon vía MLX (tag `mlx`, `apple-silicon`).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Robótica móvil y manipulación: el modelo puede predecir la trayectoria de personas u objetos en el entorno y proyectar zonas de aterrizaje, útil para planificación de movimiento seguro en almacenes o laboratorios.
- Videovigilancia inteligente: la compuerta binaria de emergencia con F1 declarado de 1,0 y latencia p95 de 1,573 ms permite filtrar eventos críticos en tiempo real antes de invocar modelos más pesados.
- Reconstrucción 3D de escenas para gemelos digitales: TRELLIS.2 con vóxeles dispersos y la compuerta de novedad de keyframes del 25% reducen el coste de reconstrucción en flujos de captura continua.
- Análisis deportivo o de rehabilitación: el seguimiento de patrones (caminar, girar, caer) y las siluetas de 16 puntos permiten evaluar posturas y anticipar caídas.
- Asistentes de accesibilidad: detección de caídas y generación de alertas con latencia sub-500 ms en dispositivos con Apple Silicon vía MLX.
- Verificación de razonamiento en pipelines de agentes: el PRM best-of-4 (73,60% frente a 25% uniforme) sirve para seleccionar la mejor respuesta entre candidatos en tareas de razonamiento visual.
- Procesamiento de audio ambiental: clasificación de eventos sonoros (ESC-50/FSD50K/AudioSet) combinada con vídeo para contexto de emergencia.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card. No se han verificado de forma independiente.

| Benchmark / capacidad | Resultado |
|---|---|
| Fidelidad del backbone Qwen4-35B-A3B | 97,62% coincidencia exacta de tokens (KL 0,0134) |
| Recuperación BF16 rango 384 (Qwen3-Omni-30B-A3B) | -96,58% MSE frente a Q4 (coseno 0,9999) |
| GRPO + DARE-TIES verificación multimodal | 78,81% balanced accuracy, 79,27% verify acc, F1 0,6886 |
| Best-of-4 PRM | 73,60% (baseline uniforme 25,0%) |
| GRPO/GSPO multi-rúbrica | 83,3% win rate (KL 0,09093) |
| Silueta predictiva (t+0,5/1,0/2,0 s) | 88,8% pattern accuracy, ADE 0,1138, 0,195 ms p95 |
| Compuerta binaria de emergencia (<=500 ms) | F1 1,0000, 99,2% situation accuracy, 1,573 ms p95 |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 41,1 GB en BF16; en Q4 la huella se reduciría aproximadamente a 12-14 GB, aunque no se publican cifras oficiales.
- GPU recomendadas: A100 80 GB o H100 para BF16 completo; RTX 4090 (24 GB) viable solo con cuantización Q4/Q5.
- Consumer GPU: sí con cuantización GGUF en RTX 3090/4090 o superiores; también en Apple Silicon vía MLX (tag `apple-silicon`).
- Despliegue: `transformers` con `trust_remote_code=True` (requerido por `MoonburstConfig` y `MoonburstForConditionalGeneration`); GGUF para llama.cpp/Ollama; MLX para Mac. No se documenta soporte de vLLM ni TGI.
- Latencia declarada: 0,195 ms p95 en la silueta predictiva y 1,573 ms p95 en la compuerta de emergencia (medidos sobre el módulo, no sobre el modelo completo).
- Throughput global: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Moonburst-CTX-Sovereign-1.1 | 20,48B (safetensors) / 35B-A3B declarado | no disponible | Apache 2.0 | Multimodal + 3D + trayectorias |
| Qwen3-Omni-30B-A3B-Instruct | 30B (3B activos) | no disponible | Apache 2.0 | Omni multimodal generalista |
| Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 | Lenguaje/razonamiento MoE |
| LLaVA-Video-178K (dataset base) | no aplica | no aplica | no aplica | Corpus de entrenamiento |

No se dispone de benchmarks públicos comparables entre estos modelos en la información proporcionada; los resultados del autor no son directamente contrastables con evaluaciones estándar de MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- Proyecto de un único autor con muy baja adopción (119 descargas, 5 likes) y creado y actualizado el mismo día: madurez y mantenimiento inciertos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor en el entorno de inferencia.
- Los benchmarks son autodeclarados y no verificados de forma independiente; los números de latencia (0,195 ms, 1,573 ms) corresponden a módulos concretos, no al modelo completo.
- Inconsistencia entre los parámetros declarados en safetensors (20,48B) y el backbone descrito (35B-A3B): conviene validar la carga real antes de dimensionar hardware.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Longitud de contexto no disponible, lo que impide planificar casos de conversación larga.
- Riesgo de alucinación inherente a los backbones Qwen y a la combinación de múltiples cabezas sin evaluación externa.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Aunque la licencia es Apache 2.0, el modelo base Qwen y los corpus de entrenamiento pueden imponer condiciones adicionales; revisar `THIRD_PARTY_NOTICES_APACHE_PUBLIC.txt`.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Sovereign-1.1
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Repositorio de licencia y avisos de terceros: incluidos en el propio repo (`LICENSE`, `THIRD_PARTY_NOTICES_APACHE_PUBLIC.txt`)
- Paper, blog o demo oficiales: no disponibles en la información proporcionada.
