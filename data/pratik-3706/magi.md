# Pratik-3706/Magi

## Resumen

Magi (v2.5) es una red neuronal de 66 millones de parámetros desarrollada por Pratik-3706 que resuelve un cubo de Rubik 3x3 sin búsqueda en árbol: no emplea A*, MCTS, beam search, CFOP, Kociemba ni tablas de consulta. El modelo aprende directamente una política de movimientos de cuarto de vuelta (QTM-12) a partir del estado del cubo, lo que permite resolver scrambles en un número fijo de pasos de inferencia en lugar de explorar un espacio de búsqueda exponencial.

La relevancia de Magi radica en su doble naturaleza: por un lado es un solver de cubo de Rubik con una tasa de éxito declarada del 100% (800/800) sobre cubos no vistos en configuración 8x3, y por otro incorpora una cabeza de world model que predice con exactitud del 100% los 20 cubies siguientes tras cualquier giro de cuarto de vuelta. Está implementado en PyTorch, se distribuye en safetensors FP32 y su licencia es MIT.

El proyecto incluye código de inferencia por línea de comandos y un panel web 3D interactivo, y está orientado a investigación en reinforcement learning, world models y planificación sin búsqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MagiNet: encoder EmbeddingBag (dim 1280) + 6 bloques Pre-RMSNorm SwiGLU con bucle 2x (12 capas efectivas) y skip de anclaje de entrada; cabezas de política, valor, Q y world model |
| Parametros totales | 66M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre el estado codificado del cubo) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en FP32; la model card menciona inferencia en FP16 con CUDA Graphs |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, con `model_config` y metadatos de paso embebidos en la cabecera) |

## Arquitectura y entrenamiento

MagiNet toma el estado actual del cubo (A) y el estado objetivo (B), calcula la relación de repintado `rel = inv(B)[A]` y codifica 20 cubies, 48 colores y la paridad QTM mediante un encoder EmbeddingBag de dimensión 1280. El tronco son 6 bloques Pre-RMSNorm SwiGLU ejecutados en bucle dos veces (12 capas efectivas) con un skip de anclaje de entrada. Sobre ese tronco se montan cuatro cabezas: política con 12 logits de movimiento QTM, valor con distribución de distancia (0 a 26) usando HL-Gauss y máscara de paridad, Q-head de 12 x 27 que evalúa los 12 movimientos en una sola pasada, y una cabeza de world model que predice los 20 cubies siguientes más una transición latente JEPA.

El entrenamiento se realizó en dos fases sobre Colab: una pre-trenamiento v2 hasta profundidad `d <= 26` y un post-entrenamiento v2.5 de 12.000 pasos con "counterfactual highway" y "trap-margin". La model card no detalla el número de tokens ni la composición del dataset de entrenamiento, ni si se usaron técnicas de RLHF o DPO; sí indica que el paradigma es reinforcement learning y que el harness de evaluación es zero-search con simetría `O_h` de 8 ángulos. La innovación técnica destacada es resolver sin búsqueda en árbol y con un world model exacto, además de usar CUDA Graphs en FP16 para reducir la latencia a 158 ms por cubo en una RTX 2050.

## Capacidades

- Resolución de scrambles a estado resuelto (`A -> Solved`) con política QTM-12 y cero búsqueda en árbol.
- Generación de patrones desde el estado resuelto (`Solved -> B`).
- Repintado cubo a cubo (`A -> B`), es decir, transformar un estado arbitrario en otro estado objetivo.
- World model con exactitud declarada del 100% al predecir los 20 cubies siguientes y la transición latente tras cualquier giro de cuarto de vuelta.
- Cabeza Q que evalúa los 12 movimientos posibles en una sola pasada, útil para planificación de un paso.
- Cabeza de valor que estima la distancia al objetivo como distribución sobre 0 a 26 movimientos.
- Inferencia determinista y verificable bit a bit en la evaluación.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, ni capacidades multilingües o de visión/audio.

## Casos de uso

- Investigación en planificación sin búsqueda: Magi sirve como banco de pruebas para estudiar si una política neuronal pura puede igualar a solvers clásicos (Kociemba, CFOP) sin explorar árboles de búsqueda, comparando tasas de éxito y coste computacional.
- Estudio de world models en entornos discretos: la cabeza de world model con 100% de exactitud permite entrenar y evaluar agentes que aprenden la dinámica del entorno, útil como caso controlado en investigación de JEPA y modelos predictivos.
- Benchmark de razonamiento simbólico: el cubo de Rubik es un dominio con estado discreto y verificable; Magi permite medir hasta qué punto una red de 66M parámetros puede aprender una política óptima o casi óptima sin tablas.
- Demostración interactiva en docencia: el panel web 3D incluido permite visualizar paso a paso cómo el modelo resuelve un cubo, lo que resulta adecuado para explicar conceptos de RL, política y función de valor en clase.
- Evaluación de eficiencia de inferencia en GPU de consumo: al ejecutarse a 158 ms por cubo en una RTX 2050 con FP16 y CUDA Graphs, sirve para comparar técnicas de aceleración (CUDA Graphs, FP16) en modelos pequeños.
- Integración en pipelines de verificación de solvers: dado que cada solución se verifica bit-exact, el modelo puede usarse como generador de soluciones candidatas en un sistema que compruebe la corrección antes de aceptar el resultado, por ejemplo en competiciones o tests de robustez.
- Prototipado de agentes con world model: el par política + world model permite construir agentes que simulan un paso y evalúan el resultado antes de actuar, útil como ejemplo mínimo de planificación de un paso.

## Benchmarks y rendimiento

La model card publica resultados del "Zero-Search Benchmark" sobre 800 cubos no vistos (`seed=2026`, 100 por profundidad en QTM `d=4..26` y scrambles WCA de 25 movimientos, `max_steps=80`, RTX 2050 laptop GPU). Todos los modelos usan el mismo harness `O_h` de 8 ángulos y cada solución se verifica bit-exact.

| Configuracion | Exito | QTM medio | Notas |
|---|---|---|---|
| Raw 1-view | 94,8% (758/800) | no disponible | Vista única |
| Single-try 8x1 | 97,6% (781/800) | no disponible | Un intento con 8 simetrías |
| 8x3 | 100,0% (800/800) | 45,3 | 158 ms/cubo en RTX 2050 con FP16 y CUDA Graphs |
| 48x3 | 100,0% | 44,1 | Mayor número de simetrías |

La model card no publica comparativas numéricas con solvers clásicos ni con otros modelos neuronales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint flagship ocupa 3,2 GB en el repositorio en FP32; en FP16 el peso ronda la mitad, aunque la model card no da una cifra exacta de VRAM en inferencia.
- GPU recomendadas: la evaluación se realizó en una RTX 2050 laptop GPU, por lo que el modelo cabe holgadamente en GPUs de consumo modernas (RTX 3060, RTX 4060, RTX 4090). No se reportan pruebas en A100 o H100.
- Cabe en GPU de consumo: sí, según la propia model card (RTX 2050 con FP16 y CUDA Graphs).
- Opciones de despliegue: el proyecto se ejecuta con PyTorch y scripts propios (`python -m scripts.solve`), además del panel web 3D (`--ui --port 8080`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es coherente con que no es un modelo de lenguaje.
- Latencia y throughput: 158 ms por cubo en configuración 8x3 sobre RTX 2050 con FP16 y CUDA Graphs. No se reporta throughput agregado ni latencia en otras GPUs.

## Comparativa con modelos similares

No se dispone de comparativas numéricas publicadas en la información proporcionada frente a otros solvers neuronales o clásicos. A modo de referencia cualitativa, los solvers clásicos (Kociemba, CFOP) resuelven el cubo de forma exacta pero requieren búsqueda o tablas, mientras que Magi apuesta por una política neuronal sin búsqueda. La model card no incluye tablas comparativas con modelos como DeepCubeA u otros solvers neuronales, por lo que no es posible ofrecer cifras de comparación.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magi v2.5 | 66M | no aplica | Política neuronal sin búsqueda + world model | MIT | Hugging Face y GitHub |
| Kociemba (referencia clásica) | no aplica | no aplica | Búsqueda con tablas | no disponible | Implementaciones públicas |
| DeepCubeA (referencia neuronal) | no disponible | no aplica | Aprendizaje por refuerzo con búsqueda | no disponible | Repositorio académico |

La comparativa con Kociemba y DeepCubeA es cualitativa; no se han verificado cifras de parámetros ni de rendimiento de esos sistemas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; al operar sobre un dominio discreto y verificable, el riesgo de sesgo estadístico es limitado, pero no se ha auditado.
- Riesgo de alucinación: el modelo puede emitir movimientos incorrectos; la propia model card reporta un 94,8% en vista única y un 97,6% en 8x1, por lo que la solución debe verificarse bit-exact antes de aceptarla en producción.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto libre ni idiomas naturales. Su ámbito es exclusivamente el cubo de Rubik 3x3 y su representación de estado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el autor no ofrece garantías ni soporte.
- Caveats para producción: el proyecto es de investigación, con 0 descargas y 2 likes en el momento de la consulta; el autor indica que se usó IA para construir el panel web 3D, el brainstorming y la asistencia de código. No hay evidencia de pruebas en GPUs de datacenter ni de integración con servidores de inferencia estándar.
- El entrenamiento se realizó en Colab, lo que sugiere recursos limitados y posible falta de reproducibilidad completa de las fases de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Pratik-3706/Magi
- GitHub del proyecto: https://github.com/Pratik-3706/Magi
- Checkpoint flagship: `magi_v25_step12000.safetensors` (en el repositorio de Hugging Face)
- Checkpoints adicionales en el repositorio: `checkpoints/colab_ckpts/v25/magi_v25_best.safetensors`, `checkpoints/colab_ckpts/v25/magi_v25_step10000.safetensors`, `checkpoints/colab_ckpts/v2/magi_full_best.safetensors`
- Imágenes de benchmark referenciadas en la model card: `./benchmark.png` y `./benchmark_charts.png`
