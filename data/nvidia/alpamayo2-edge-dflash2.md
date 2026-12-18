# nvidia/Alpamayo2-Edge-DFlash2

## Resumen
Alpamayo2-Edge-DFlash2 es un modelo borrador (*draft model*) de decodificación especulativa publicado por NVIDIA para acelerar la inferencia de su modelo de conducción autónoma Alpamayo 2 Edge. No es un modelo autónomo: genera bloques de tokens candidatos que el modelo objetivo verifica, de modo que la decodificación resultante es sin pérdida (con verificación voraz, el razonamiento coincide con la salida voraz del objetivo). Se emplea para acelerar el texto de razonamiento (*chain of causation*) que Alpamayo 2 Edge escribe antes de que su experto de acciones prediga la trayectoria.

Técnicamente es un transformer de cinco capas de estilo Qwen3 con 447 millones de parámetros en BF16 y un tamaño de bloque de 16 tokens (15 borradores más 1 token del objetivo por ronda de verificación). Incorpora características ocultas de las capas 1, 7, 13, 19 y 25 del modelo objetivo (de 28) y utiliza un selector ligero de candidatos con top-k 16 y rango 256. Su relevancia radica en que está orientado a despliegue en hardware de borde para vehículos (DRIVE AGX Thor y Jetson Thor), donde los límites de cómputo y latencia son estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DFlash2 de 5 capas (estilo Qwen3), block-diffusion drafter con bloque de 16 tokens |
| Parametros totales | 447 millones (447.325.440) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (`max_position_embeddings`); el contexto útil depende del modelo objetivo y del runtime |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (según metadatos del Hub: `en`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (librería `transformers`; repositorio de 0,9 GB) |

## Arquitectura y entrenamiento
El modelo es un *drafter* de difusión por bloques (DFlash 2): predice un bloque completo de tokens en una sola pasada, conserva los mejores candidatos en cada posición y un selector ligero traza una única ruta a través de ellos. La red consta de 5 capas Qwen3 con dimensión oculta 2048, 16 cabezas de atención y 8 cabezas KV, dimensión de cabeza 128 y MLP de 9216. Los embeddings de tokens y la cabeza LM se comparten con el modelo objetivo y no se incluyen en el recuento de parámetros. El token de máscara es el ID 999 (`<SPECIAL_999>`) y el token de parada del razonamiento es `<|traj_future_start|>` (ID 135084); los tokens de trayectoria se enmascaran durante el borrador.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El dataset asociado en los metadatos es `nvidia/PhysicalAI-Autonomous-Vehicles`. El modelo objetivo es Alpamayo 2 Edge (revisión `aaaa32c`), y el código de referencia es `SpecForge` (`bc5d845`, clase `DFlash2DraftModel`). La innovación clave es la decodificación especulativa con verificación sin pérdida orientada a razonamiento de conducción autónoma.

## Capacidades
- Borrador de bloques de tokens para decodificación especulativa sobre Alpamayo 2 Edge (hasta 15 tokens propuestos por ronda tras el ancla seleccionada por el objetivo).
- Aceleración del razonamiento textual (*chain of causation*) previo a la predicción de trayectoria.
- Decodificación sin pérdida con verificación voraz: el razonamiento coincide con la salida voraz del modelo objetivo.
- Integración con el experto de acciones de Alpamayo 2 Edge, que produce 64 waypoints a intervalos de 0,1 s hasta 6,4 s.
- Soporte de streaming de tokens confirmados tras cada ronda de verificación en un runtime de servicio.
- No es un modelo independiente: no genera texto por sí solo ni tiene capacidades de visión, audio o tool calling propias.

## Casos de uso
- Despliegue en vehículo con DRIVE AGX Thor: el borrador reduce la latencia de decodificación del razonamiento de Alpamayo 2 Edge dentro de los límites de cómputo a bordo, que es el escenario para el que NVIDIA lo publica.
- Sistemas embebidos en Jetson Thor: permite ejecutar el pipeline de razonamiento y predicción de trayectoria en hardware de borde con presupuesto de latencia ajustado.
- Aceleración de inferencia en servidores con GPU Hopper o Blackwell: se integra en runtimes de servicio para reducir el tiempo por token del razonamiento en flotas de vehículos o en evaluación offline.
- Evaluación y validación de modelos de conducción: al ser sin pérdida con verificación voraz, permite acelerar experimentos de razonamiento y trayectoria sin alterar los resultados del modelo objetivo (salvo diferencias numéricas pequeñas).
- Streaming de razonamiento en aplicaciones de supervisión: un runtime puede emitir tokens confirmados tras cada ronda, útil para monitorización en tiempo real de decisiones del vehículo.
- Integración en pipelines C++ o TensorRT-Edge-LLM: las recetas `alpamayo2_edge_cpp` y `alpamayo2edge_edgellm` permiten incorporar el borrador a despliegues de producción en Linux con hardware NVIDIA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de evaluación y afirma que las trayectorias no cambian salvo por diferencias numéricas pequeñas, pero no incluye cifras concretas de velocidad, latencia ni precisión.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB en BF16 (447 M de parámetros), por lo que el borrador cabe holgadamente en memoria junto al modelo objetivo.
- GPU recomendadas: NVIDIA Blackwell, NVIDIA Hopper, NVIDIA Jetson Thor y NVIDIA DRIVE AGX Thor (microarquitecturas soportadas según la model card).
- Cabe en GPU de consumo: no disponible (el modelo está orientado a hardware NVIDIA de borde y centro de datos; no se documenta soporte en RTX).
- Opciones de despliegue: `transformers`, TensorRT-Edge-LLM y `alpamayo2_edge_cpp` (recetas de NVlabs). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card enlaza un blog de NVIDIA sobre ejecución de modelos de razonamiento para vehículos dentro de límites de cómputo y latencia a bordo, pero no se incluyen cifras en la información proporcionada.
- Sistema operativo soportado: Linux.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (borradores de decodificación especulativa para modelos de visión-lenguaje-acción en conducción autónoma) con datos de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias
- No es un modelo autónomo: requiere Alpamayo 2 Edge (revisión `aaaa32c`) y su tokenizador y plantilla de chat; no puede usarse de forma independiente.
- El contexto útil está limitado por el modelo objetivo y el runtime, no solo por los 131.072 tokens configurados en el borrador.
- Los tokens de trayectoria se enmascaran durante el borrador; el borrador solo acelera el razonamiento textual, no la predicción de trayectoria.
- Solo soporta inglés según los metadatos del Hub.
- Licencia OpenMDW-1.1: deben revisarse sus términos para uso comercial y redistribución; la model card indica que los pesos del borrador usan la misma licencia que Alpamayo 2 Edge.
- Riesgo de alucinación: no aplica de forma directa porque la verificación del objetivo garantiza decodificación sin pérdida con verificación voraz; con verificación no voraz pueden aparecer diferencias.
- La model card advierte de que la integración de modelos fundacionales y ajustados en sistemas de IA requiere pruebas adicionales con datos específicos del caso de uso siguiendo la metodología en V.
- Hardware restringido: solo se documenta compatibilidad con microarquitecturas NVIDIA Blackwell, Hopper, Jetson Thor y DRIVE AGX Thor, y sistema operativo Linux.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nvidia/Alpamayo2-Edge-DFlash2
- Modelo objetivo Alpamayo 2 Edge: https://huggingface.co/nvidia/Alpamayo2-Edge
- Revisión del checkpoint objetivo: https://huggingface.co/nvidia/Alpamayo2-Edge/tree/aaaa32c66af38a40aaeabb55effb44858c15e79d
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio DFlash en GitHub: https://github.com/z-lab/dflash
- Código SpecForge: https://github.com/sgl-project/SpecForge
- Blog de NVIDIA sobre razonamiento en vehículos: https://developer.nvidia.com/blog/running-av-reasoning-models-within-onboard-compute-and-latency-limits/
- Repositorio alpamayo2-edge en NVlabs: https://github.com/NVlabs/alpamayo2-edge
- Receta TensorRT-Edge-LLM: https://github.com/NVlabs/alpamayo-recipes/tree/main/recipes/alpamayo2edge_edgellm/README.md
- Receta alpamayo2_edge_cpp: https://github.com/NVlabs/alpamayo-recipes/blob/main/recipes/alpamayo2edge_cpp/README.md
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset PhysicalAI-Autonomous-Vehicles: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
