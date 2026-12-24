# y0urOy/Video-Mirai

## Resumen

Video-Mirai es un modelo de generacion de video texto-a-video desarrollado por y0urOy (Yonghao Yu, Lang Huang, Runyi Li, Zerun Wang y Toshihiko Yamasaki) y presentado en NeurIPS 2026 bajo el titulo "Autoregressive Video Diffusion Models Need Foresight". El modelo entrena un generador de video causal para anticipar segmentos futuros, combinando difusion con generacion autoregresiva sobre el backbone Wan2.1-T2V-1.3B.

El repositorio publica dos checkpoints que comparten el mismo generador Causal-Forcing de 1.3B parametros y difieren en cuantos frames latentes generan por paso autoregresivo: una variante chunk-wise (3 frames latentes por paso) y otra frame-wise (1 frame latente por paso). Ambos producen videos de 832 x 480 a 16 fps, con clips de 5 segundos (81 frames) y de 30 segundos (489 frames).

Es relevante porque aborda el problema de la consistencia a largo plazo en generacion de video autoregresiva: la variante chunk-wise obtiene 84.62 en VBench 5s y mantiene una consistencia de sujeto de 88.47 a 30 segundos, frente a los 76.90 de la variante frame-wise. El proyecto esta liberado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video causal autoregresiva sobre backbone Wan2.1-T2V-1.3B (Causal-Forcing generator) |
| Parametros totales | 1.3B (generador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana autoregresiva; genera clips de hasta 30 s / 489 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`) |
| Variantes | chunk-wise (3 frames latentes por paso) y frame-wise (1 frame latente por paso) |
| Resolucion y fps | 832 x 480 a 16 fps |
| Duraciones soportadas | 5 s (81 frames) y 30 s (489 frames) |
| Tamano del repo | 11.4 GB |

## Arquitectura y entrenamiento

Video-Mirai es un generador de video texto-a-video de tipo difusion causal autoregresiva. Se construye sobre el backbone Wan2.1-T2V-1.3B de Wan-AI y utiliza un generador Causal-Forcing que predice el siguiente segmento latente condicionado en los anteriores. La innovacion central, segun el titulo del paper, es dotar al modelo de "foresight": el generador se entrena para anticipar segmentos futuros, lo que reduce la deriva acumulada en rollouts autoregresivos largos.

Las dos variantes difieren en la granularidad del paso autoregresivo. La variante chunk-wise genera 3 frames latentes por paso (mejor consistencia a 30 s), mientras que la frame-wise genera 1 frame latente por paso. El checkpoint frame-wise contiene, bajo la clave `generator`, los pesos EMA empleados en la evaluacion de 5 s. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video a partir de prompts de texto en resolucion 832 x 480 a 16 fps.
- Generacion autoregresiva de clips largos: 5 segundos (81 frames) y 30 segundos (489 frames).
- Consistencia temporal a largo plazo, con metricas especificas de sujeto y fondo a 30 s.
- Dos modos de generacion: chunk-wise (3 frames latentes por paso) y frame-wise (1 frame latente por paso).
- Interfaz de linea de comandos para inferencia y evaluacion (`inference.sh`, `benchmark.py`).
- Soporte de tool calling, agentes, vision o audio: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de clips publicitarios cortos: el modelo produce videos de 5 s a 832 x 480 desde un prompt de texto, adecuado para prototipado rapido de conceptos creativos.
- Creacion de secuencias largas de 30 s: la variante chunk-wise mantiene una consistencia de sujeto de 88.47 en VBench, lo que la hace apta para escenas con personaje recurrente a lo largo de casi medio minuto.
- Investigacion en generacion de video autoregresiva: las dos variantes permiten estudiar el compromiso entre granularidad del paso (1 frente a 3 frames latentes) y consistencia temporal.
- Prototipado de storyboards: la generacion frame-wise ofrece control fino de la evolucion temporal, util para previsualizar transiciones de plano.
- Benchmarks academicos de video: el repositorio incluye scripts para reproducir VBench a 5 s (16 dimensiones) y a 30 s (tres metricas de consistencia sobre 200 prompts MovieGen).
- Demos de investigacion en Hugging Face Spaces o entornos CUDA: los demos del proyecto permiten mostrar generacion texto-a-video en tiempo de investigacion.

## Benchmarks y rendimiento

Resultados de VBench publicados en las Tablas 5 y 7 del paper. El Total Score de 5 s combina calidad (80%) y semantica (20%). A 30 s, Subject y Background miden la consistencia del sujeto y la escena entre frames, y Overall la fidelidad al prompt. La evaluacion de 5 s usa 16 dimensiones con cinco semillas; la de 30 s usa 200 prompts MovieGen con una semilla.

| Modelo | Frames latentes por paso | VBench 5s Total | VBench 30s Subject | VBench 30s Background | VBench 30s Overall |
|---|---|---|---|---|---|
| Chunk-wise | 3 | 84.62 | 88.47 | 91.94 | 25.03 |
| Frame-wise | 1 | 83.60 | 76.90 | 85.07 | 23.66 |
| Frame-wise (released checkpoint, 200 MovieGen prompts) | 1 | - | 79.37 | 86.28 | 23.96 |

No se incluyen en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo pesa 11.4 GB y el generador es de 1.3B parametros en difusion, por lo que cabe esperar requisitos de GPU de gama alta, pero no se detalla.
- GPU recomendadas: no disponible; el setup de inferencia requiere CUDA segun el repositorio.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: inferencia via scripts CUDA del repositorio (`scripts/inference.sh`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Los scripts de benchmark permiten generar y puntuar en entornos separados (`mirai-vbench`).

## Comparativa con modelos similares

| Modelo | Parametros | Duracion | Consistencia 30s | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Video-Mirai (chunk-wise) | 1.3B | 5 s y 30 s | 88.47 / 91.94 / 25.03 (Subject / Background / Overall) | Apache 2.0 | Hugging Face + GitHub |
| Video-Mirai (frame-wise) | 1.3B | 5 s y 30 s | 76.90 / 85.07 / 23.66 | Apache 2.0 | Hugging Face + GitHub |
| Wan2.1-T2V-1.3B | 1.3B | no disponible | no disponible | Apache 2.0 | Hugging Face (Wan-AI) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion y deriva temporal: el propio paper aborda este problema; la variante frame-wise obtiene una consistencia de sujeto de 76.90 a 30 s, notablemente inferior a la chunk-wise.
- Idioma: no se especifican idiomas soportados; las capacidades multilingues no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el backbone Wan2.1-T2V-1.3B se distribuye bajo licencia propia de Wan-AI.
- Caveat de produccion: requiere entorno CUDA especifico; no se documentan cuantizaciones ni optimizaciones de despliegue.
- El checkpoint frame-wise usa pesos EMA para la evaluacion de 5 s; para scripts que usaban el antiguo `model.pt` en la raiz debe usarse `chunkwise/model.pt`.
- El modelo es de investigacion (NeurIPS 2026); no hay datos de latencia ni de throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/y0urOy/Video-Mirai
- Paper: https://arxiv.org/abs/2606.03971
- Codigo: https://github.com/y0urOy/Video-Mirai
- Pagina del proyecto y demos: https://y0uroy.github.io/Video-Mirai/
- Backbone: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Checkpoint chunk-wise: https://huggingface.co/y0urOy/Video-Mirai/blob/main/chunkwise/model.pt
- Checkpoint frame-wise: https://huggingface.co/y0urOy/Video-Mirai/blob/main/framewise/model.pt
