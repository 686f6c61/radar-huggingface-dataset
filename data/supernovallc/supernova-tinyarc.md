# Supernovallc/Supernova-tinyArc

## Resumen
Supernova-tinyArc Base v1 es un modelo de lenguaje autoregresivo de 9,5 millones de parametros desarrollado desde cero por Supernova AI and Software Foundations. Se trata de un transformer decoder-only de estilo LLaMA, entrenado con una implementacion propia en PyTorch y un tokenizador BPE tambien propio, orientado principalmente a la generacion de historias cortas en ingles. Con 6 capas, dimension oculta de 256 y una ventana de contexto de 512 tokens, es un modelo deliberadamente pequeno y experimental.

El modelo se entrena sobre el dataset TinyStories (generado sinteticamente con GPT-3.5 y GPT-4), con aproximadamente 463,1 millones de tokens de entrenamiento y 4,66 millones de validacion. La perdida de validacion final registrada es 1,6054, con una perplejidad aproximada de 4,98, tras 15.000 pasos de optimizador en una unica NVIDIA Tesla T4 durante unos 69 minutos.

Su relevancia es fundamentalmente educativa y de investigacion: sirve como caso de estudio reproducible de como entrenar un transformer decoder-only completo (RoPE, RMSNorm, SwiGLU, embeddings atados) desde pesos aleatorios con recursos muy modestos. No es un asistente instruido ni un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA |
| Parametros totales | 9.506.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch .pt; compatibles con cuantizacion posterior, no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | supernova-horizon (licencia propia del modelo; codigo con licencia separada) |
| Formato de pesos | checkpoints PyTorch (.pt); repo con safetensors como tag, pero los checkpoints documentados son .pt |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only de estilo LLaMA con 6 capas, dimension oculta de 256, 8 cabezas de atencion, tamano intermedio de 832 en la red feed-forward, codificacion posicional rotatoria (RoPE), normalizacion RMSNorm, activacion SwiGLU y embeddings atados (tied). El vocabulario es de 16.000 tokens mediante un tokenizador ByteLevel BPE propio con tokens especiales `[PAD]`, `[UNK]`, `[BOS]` y `[EOS]`.

El entrenamiento parte de pesos inicializados aleatoriamente sobre el dataset TinyStories, con unos 463,1 millones de tokens de entrenamiento y 4,66 millones de validacion. Se realizaron 15.000 pasos de optimizador con un tamano de lote efectivo de 32.768 tokens por paso, en una NVIDIA Tesla T4 durante aproximadamente 69 minutos. La perdida de validacion final registrada es 1,6054 (perplejidad aproximada de 4,98). No se documenta uso de RLHF, DPO ni ajuste por instrucciones; es un modelo base. Se proporcionan dos checkpoints (`best.pt` y `latest.pt`) que corresponden al paso 15.000 y contienen pesos y estado de entrenamiento completo.

## Capacidades
- Generacion de texto autoregresiva en ingles, orientada a historias cortas y narrativa simple.
- Generacion condicionada por prompt con parametros de muestreo (temperatura, top-k, top-p).
- Capacidad limitada de continuacion coherente de historias dentro de la ventana de 512 tokens.
- No es un modelo instruido: no sigue instrucciones ni mantiene formato de asistente.
- Sin soporte documentado de tool calling, function calling ni agentes.
- Sin modo de razonamiento (thinking) ni etiquetas think.
- Sin capacidades de vision, audio ni multimodalidad.
- Multilingue: no; solo ingles.

## Casos de uso
- Generacion de microrelatos en ingles: el modelo puede producir historias cortas a partir de un prompt inicial, aprovechando su entrenamiento especifico en TinyStories y su contexto de 512 tokens.
- Educacion en arquitecturas transformer: sirve para estudiar de forma reproducible la implementacion completa de un decoder-only (RoPE, RMSNorm, SwiGLU) con codigo fuente incluido en el repositorio.
- Experimentacion con tokenizadores propios: al incluir un tokenizador ByteLevel BPE de 16.000 tokens, permite analizar el impacto del vocabulario en modelos pequenos.
- Pruebas de pipelines de inferencia ligeros: su tamano (repo de 0,2 GB) permite ejecutar inferencia en CPU o en GPU consumer para validar scripts de generacion.
- Investigacion sobre scaling laws en regimen minimo: con 9,5 M de parametros y ~463 M de tokens, es util para estudiar relaciones parametros-datos en modelos muy pequenos.
- Prototipado de generacion de datos sinteticos de narrativa simple: puede usarse como generador de historias cortas para experimentos de aumento de datos, con supervision humana por sus limitaciones.
- Docencia sobre limites de los modelos base: ilustra de forma practica por que un modelo base sin ajuste por instrucciones no es adecuado como asistente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento reportados son la perdida de validacion final (1,6054) y la perplejidad aproximada (4,98) sobre el conjunto de validacion de TinyStories.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precision completa (9,5 M de parametros, ~38 MB en fp32); el repo completo ocupa 0,2 GB por incluir checkpoints con estado de entrenamiento.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el propio entrenamiento se realizo en una NVIDIA Tesla T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (incluso integradas) y tambien en CPU.
- Opciones de despliegue: scripts propios (`src/generate.py`) con PyTorch y seleccion automatica de CUDA o CPU; el repo incluye tags de transformers y text-generation-inference, aunque el flujo documentado es la generacion con el script propio.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una generacion muy rapida en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supernova-tinyArc Base v1 | 9,5 M | 512 | TinyStories (~463 M tokens) | supernova-horizon | Hugging Face |
| Modelos TinyStories de referencia | orden de 1-33 M | no disponible | TinyStories | variable segun autoria | Hugging Face / papers |
| GPT-2 small | 124 M | 1.024 | WebText | MIT (codigo) / uso abierto | Hugging Face |
| SmolLM-135M | 135 M | 2.048 | datasets web y codigo | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma categoria (modelos muy pequenos de generacion de texto). Frente a GPT-2 small o SmolLM-135M, Supernova-tinyArc es un orden de magnitud menor en parametros y con un dominio de entrenamiento mucho mas estrecho (solo TinyStories), por lo que no es directamente comparable en capacidad general. No hay datos de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias
- Dominio de entrenamiento muy estrecho (TinyStories): el modelo puede repetir frases o ideas, perder el hilo de la historia y producir detalles incoherentes.
- Riesgo de alucinacion alto en preguntas factuales y razonamiento general; no debe usarse como fuente fiable de informacion.
- Rendimiento pobre documentado en programacion, matematicas y tareas fuera de su foco de entrenamiento.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no soporta otros idiomas.
- Es un modelo base sin ajuste por instrucciones: no sigue ordenes ni formatos de asistente.
- Licencia propia "supernova-horizon" con terminos separados para codigo y pesos; es necesario revisar `LICENSE` y `MODEL_LICENSE.md` antes de cualquier uso comercial, cuyas condiciones no estan detalladas en la informacion disponible.
- El dataset TinyStories se declara bajo CDLA-Sharing-1.0; el repositorio no redistribuye el dataset original, pero conviene consultar sus terminos.
- Los checkpoints incluyen estado de entrenamiento completo, no solo pesos, lo que aumenta el tamano del repo.
- Modelo experimental sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Supernovallc/Supernova-tinyArc
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
