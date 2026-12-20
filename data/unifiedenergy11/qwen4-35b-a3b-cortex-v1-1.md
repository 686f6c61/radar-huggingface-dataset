# unifiedenergy11/Qwen4-35B-A3B-CORTEX-v1.1

## Resumen

CORTEX v1.1 es un modelo derivado de Qwen4-35B-A3B (variante MoE de Qwen4) publicado por el usuario unifiedenergy11 (James Jackson). El autor lo presenta como una arquitectura de "Neural CPU + Algebraic Coprocessor" que añade organos modulares entrenados por encima de los pesos congelados del modelo base en formato GGUF Q4_K_M. La propuesta tecnica consiste en mantener intacto el modelo base y superponer modulos ligeros (denominados "organs") que implementan pilas booleanas, aritmetica en anillo, contadores y ejecucion de Python en sandbox, entre otros.

El modelo se distribuye como un repositorio de 33,0 GB con pesos GGUF y checkpoints `.pt` adicionales, y declara 55.518.065.792 parametros totales en los metadatos del Hub. La licencia es MIT y el unico idioma declarado es ingles. El autor publica una serie de monografias (Papers VII, VIII y IX) y un verificador offline de 100 comprobaciones en GitHub, aunque no se han encontrado evaluaciones independientes que validen las cifras reportadas.

Su relevancia actual reside en la idea de "cirugia" modular sobre modelos MoE congelados: en lugar de reentrenar el modelo completo, se añaden capacidades especificas mediante modulos de pocos megabytes. Es un enfoque interesante para investigacion en interpretabilidad mecanica y en extension de capacidades sin reentrenamiento, pero la informacion disponible procede unicamente del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B, con modulos "organos" superpuestos (neural CPU, coprocesador algebraico, state-space/Mamba en algunos componentes) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (modelo base); no se detallan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (base de 30,64 GiB) y checkpoints `.pt` (organos, ~32 MB en v6.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-Q4_K_M, un modelo MoE de Qwen4 cuantizado en Q4_K_M, y le superpone una capa de modulos denominados "organs" que el autor describe como una "Neural CPU" con coprocesador algebraico. Segun la model card, los pesos GGUF base permanecen congelados y cada actualizacion se distribuye como un modulo ligero (entre menos de 1 MB y ~32 MB segun la version). Los organos documentados incluyen: Organ 11 (pila booleana `Z_2` con shunting-yard), Organ 12 (pila aritmetica en anillo `(Z, +, -, *)` con BPE compuesto), Organ 13 (complemento de intervalos booleanos `B^24`), Organ 14 (contador de categorias de dos hemisferios), Organ 15 (CSP de posets vectorizado `S_K`) y Organ 16 (ejecutor de Python en sandbox con MPU de Ley 18 OOD). Tambien se menciona un "MultiChartNoetherFactory" con simetria de Noether y componentes Mamba/state-space en versiones anteriores.

El entrenamiento de estos organos no se detalla en la informacion proporcionada: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card menciona "7 NEW trained 55.5B `.pt` checkpoints" y "31 total verified `.pt` checkpoints", pero no describe el procedimiento de entrenamiento ni los datos utilizados. Las innovaciones tecnicas declaradas (Ley 18 OOD Hypersphere Gate, Ley 19 BIOS mask, Ley 20 Semantic Depth-Convergence) provienen exclusivamente de las monografias del autor y no cuentan con validacion externa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento de tipo BIG-Bench Hard segun el autor (27/27 tareas reportadas en v5.0/v6.0).
- Evaluacion de codigo Python: CRUXEval-O y CRUXEval-I segun la model card (Organ 16).
- Ejecucion de Python en sandbox mediante el `SandboxedPythonExecCoprocessor` (Organ 16).
- Pilas booleanas y aritmeticas para tareas de logica y calculo simbolico (Organs 11 y 12).
- Restriccion de intervalos booleanos y conteo de categorias (Organs 13 y 14).
- Resolucion de problemas de satisfaccion de restricciones sobre posets (Organ 15).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el autor menciona "closed-loop" en CRUXEval-I pero sin detalle de integracion con frameworks de agentes.
- Capacidades multilingues: solo ingles declarado.
- Modo "thinking": la model card menciona comparaciones con "Think-256" y "0 thinking tokens", pero no se describe un modo de razonamiento explicito del propio modelo.
- Vision y audio: no disponible.

## Casos de uso

- Evaluacion de razonamiento simbolico y logico: el modelo incorpora pilas booleanas y aritmeticas (Organs 11 y 12) pensadas para tareas de BIG-Bench Hard; puede usarse como banco de pruebas para estudiar si la superposicion de modulos mejora el razonamiento sin reentrenar el base.
- Analisis estatico y ejecucion de fragmentos de Python: el Organ 16 ejecuta codigo en sandbox y el autor reporta resultados en CRUXEval; util para prototipos de evaluacion de modelos de codigo en entornos controlados.
- Investigacion en interpretabilidad mecanica: los pesos base congelados y los organos versionados con tags Git (`v1.1` a `v6.0`) permiten reproducir experimentos de forma exacta, lo que encaja en estudios de reproducibilidad.
- Experimentos de extension modular de modelos MoE: sirve como referencia para quien quiera probar la idea de añadir capacidades a un modelo cuantizado sin tocar sus pesos, descargando solo los modulos `.pt`.
- Prototipos conversacionales en ingles: el modelo declara pipeline `text-generation` y tag `conversational`, por lo que puede usarse en demos de chat en ingles con llama.cpp u otro runtime GGUF.
- Evaluacion comparativa de tecnicas de "cirugia" de pesos: el autor documenta una "Permanent Rank-1 GGUF Surgery" en v1.1; puede reproducirse para estudiar el efecto de intervenciones de bajo rango sobre modelos cuantizados.
- Banco de pruebas para verificadores offline: el repositorio de GitHub incluye un verificador de 100 comprobaciones que puede reutilizarse como plantilla de auditoria de modelos derivados.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no se han contrastado con evaluaciones independientes:

| Benchmark | Resultado reportado | Contexto |
|---|---|---|
| Google BBH (27/27) | 70,44 % | 55.5B Qwen4 + NCPU-1.0, 0 thinking tokens (v6.0) |
| Google BBH (27/27) | 57,26 % | Direct, sin NCPU-1.0 |
| Google BBH (27/27) | 63,70 % | Think-256 |
| Google BBH (27/27) | 68,00 % | v5.0, 55.5B |
| Google BBH (27/27) | 58,00 % | Qwen2.5-1.5B + NCPU-1.0 |
| CRUXEval-O | 100,0 % (100/100) | 55.5B, Organ 16, 0/800 leakage |
| CRUXEval-O | 98 % | 7B con Organ 16 |
| CRUXEval-O | 94 % | 1.5B con Organ 16 |
| CRUXEval-I | 46,0 % -> 73,0 % | Mejora con closed-loop |
| GSM8K | 95,0 % | v1.1, Rank-1 GGUF Surgery |
| Quiet-14 FP | 23,57 % -> 0,71 % | Reduccion 33,2x con NCPU-1.0 |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 33,0 GB y el base GGUF Q4_K_M ocupa 30,64 GiB; se necesita al menos ~32 GB de VRAM o RAM para cargar los pesos en Q4_K_M.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en A100 40/80 GB, H100 y configuraciones multi-GPU consumer.
- Cabe en consumer GPU: no en una unica RTX 4090 (24 GB) en Q4_K_M; requeriria offload a RAM o cuantizacion adicional no documentada.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y Ollama; no se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: los organos `.pt` añaden ~32 MB en v6.0 y requieren codigo Python adicional (el autor menciona `ncpu_coprocessor.py`), por lo que el despliegue completo no es solo GGUF puro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CORTEX v1.1 (este) | 55,5B totales (metadatos) | no disponible | MIT | Hugging Face, 1133 descargas | Derivado de Qwen4-35B-A3B con organos modulares |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | no disponible en la informacion | Modelo base sobre el que se construye CORTEX |
| Qwen2.5-1.5B | 1,5B | no disponible | no disponible | no disponible en la informacion | Usado por el autor como comparacion con NCPU-1.0 |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los unicos puntos de referencia son el propio modelo base y Qwen2.5-1.5B, ambos citados por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no se reportan evaluaciones de alucinacion; el modelo base es un LLM y la superposicion de organos no garantiza reduccion de alucinaciones fuera de las tareas evaluadas.
- Limitaciones de contexto o idioma: solo ingles declarado; longitud de contexto no disponible.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que no se detalla en la informacion disponible y podria imponer condiciones adicionales.
- Los resultados de benchmarks (BBH, CRUXEval, GSM8K) provienen exclusivamente del autor y no cuentan con replicacion independiente en la informacion disponible.
- El despliegue completo requiere codigo Python adicional para los organos `.pt`; no es un GGUF autonomo.
- La model card contiene afirmaciones no estandar ("Ley 18", "Ley 19", "Ley 20", "Noether symmetry") sin definicion formal en la informacion proporcionada.
- El repositorio se actualiza "in place" con tags Git; conviene fijar una revision concreta para reproducibilidad.
- El numero de descargas (1133) y likes (16) es bajo, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/Qwen4-35B-A3B-CORTEX-v1.1
- Monografia Paper IX (NCPU-1.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/neural-cpu-algebraic-coprocessor.html
- Monografia Paper VIII (BBH 27/27): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/full-bbh27-blind-modular-brain.html
- Monografia Paper VII (Beyond Chain-of-Thought): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/beyond-chain-of-thought-external-bbh.html
- Repositorio GitHub y verificador offline: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Perfil del autor en X: https://x.com/unifiedenergy11
