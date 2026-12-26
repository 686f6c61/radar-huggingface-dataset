# tak633b/forkmind-qwen4-ple-engram-glimmer15

## Resumen
El adaptador ForkMind Zero-Copy Engram (`tak633b/forkmind-qwen4-ple-engram-glimmer15`) es un injerto de conocimiento en formato safetensors FP16 de 52,0 MB que conecta la tabla PLE de la capa 1 de Qwen4-35B-A3B (20,5B parametros en 4 bits) con la capa 0 de Muse-Glimmer-1.5-30B. Lo desarrolla tak633b como pieza del ecosistema ForkMind, un motor de inferencia local para Apple Silicon basado en MLX. El adaptador no entrena un modelo nuevo: proyecta anclas lexicas y de lectura mediante una alineacion ridge en forma cerrada entre el espacio de 2048 dimensiones de Qwen4 y el de 6656 dimensiones de Glimmer 1.5.

La relevancia tecnica esta en el mecanismo de injerto sin copia: la tabla N-gram del donante se lee con `mmap` en zero-copy, de modo que no consume VRAM adicional en GPU, y la compuerta M4-Sparse Sentinel Gate limita la inyeccion al 7,9% de los N-gramas reales frente al 0,5% de los controles con hash barajado. El resultado es una mejora marginal pero medible en NLL factual EN+JA (2,3863 a 2,3841 global; 1,3992 a 1,3935 en japones) con un sobrecoste en caliente de aproximadamente 0 ms.

El modelo esta pensado exclusivamente para inferencia local en Apple Silicon (M4 y superiores) y depende de ForkMind y de los pesos locales de Qwen4-35B-A3B. La licencia es MIT, sin restricciones de uso comercial declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de injerto de conocimiento (Engram) sobre transformer; proyecciones lineales `wk` y `wv` mas compuerta dispersa M4-Sparse; no es un modelo completo |
| Parametros totales | No disponible como cifra global; el adaptador almacena 52,0 MB en FP16 y referencia una tabla PLE de 20,5B parametros en 4 bits |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en FP16; modelo base en MLX 4-bit QAT; tabla PLE donante en 4-bit |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (`qwen4_ple_glimmer15.safetensors`, 52,0 MB, FP16) |

## Arquitectura y entrenamiento
El adaptador consta de tres tensores: `wk` con forma `[6656, 2048]` (proyeccion de clave plegada), `wv` con forma `[6656, 2048]` (proyeccion de valor calibrada por RMS) y `wg` con forma `[6656]` (pesos de la compuerta M4-Sparse Sentinel). La proyeccion de clave alinea 147.295 anclas compartidas de lexico y readout entre el espacio de Qwen4 (2048d) y el de Glimmer 1.5 (6656d) mediante regresion ridge en forma cerrada, con un 98,83% de Top-1 y un 99,85% de Top-5 de recuperacion frente al `lm_head`.

La inyeccion se realiza en la capa 0 de Muse-Glimmer-1.5-30B, antes de los hooks de DFlash-2 situados en las capas 1, 13, 25, 37 y 49. La compuerta M4-Sparse actua con una selectividad de 15,8x: se dispara en el 7,9% de los N-gramas reales frente al 0,5% en controles con hash barajado, lo que conserva sintaxis y fluidez creativa. La inyeccion es dinamica y controlada por entropia: enriquece las representaciones del prompt durante el prefill y refuerza la inyeccion durante el decode solo cuando la entropia de Shannon en GPU H(p_t) aumenta. No se dispone de datos sobre volumen o composicion del conjunto de entrenamiento, ni sobre el uso de RLHF o DPO, porque el adaptador se obtiene mediante ajuste en forma cerrada y no mediante entrenamiento por refuerzo.

## Capacidades
- Injerto de conocimiento factual: refuerza la recuperacion de hechos lexicos mediante anclas de la tabla PLE de Qwen4-35B-A3B.
- Generacion de texto sobre el modelo base Muse-Glimmer-1.5-30B (el adaptador no aporta capacidades generativas propias).
- Decodificacion especulativa compatible con DFlash-2 (hooks en capas 1, 13, 25, 37 y 49) y con el modo batcheado 4-way.
- Exploracion paralela en ForkMind: 3 ramas de DFlash-2 en paralelo sin VRAM adicional.
- Verificacion cruzada mediante Neutrino-2 (4,84 GB) dentro del ForkMind Council.
- Cache de prefijo KV en RAM/SSD proporcionada por el motor ForkMind.
- Bilingue EN+JA en la evaluacion de NLL factual del adaptador.
- Ejecucion local en Apple Silicon con MLX y lectura zero-copy de la tabla PLE mediante `mmap`.

## Casos de uso
- Refuerzo factual en asistentes locales de escritorio: se inyecta en la capa 0 de Glimmer 1.5 factos lexicos recuperados de la tabla PLE de Qwen4 sin ocupar VRAM adicional, util en estaciones Apple Silicon M4 con memoria unificada limitada.
- Sistema de preguntas y respuestas bilingue EN/JA en produccion interna: la compuerta selectiva (7,9% de activacion) evita degradar la fluidez creativa mientras mejora el NLL en japones de 1,3992 a 1,3935.
- Investigacion sobre injerto de conocimiento sin entrenamiento: permite reproducir alineaciones lineales ridge entre espacios de dimensiones distintas (2048d a 6656d) y medir la tasa de recuperacion de `lm_head` (98,83% Top-1).
- Despliegue en motores de ensemble local: el adaptador convive con DFlash-2 manteniendo 166-263 tok/s en modo solo y 118,3 tok/s con batcheado 4-way, adecuado para pipelines de razonamiento multi-rama.
- Evaluacion de tareas logicas y de ejecucion de Python en local: combinado con el ForkMind Council (Glimmer x3 mas Neutrino-2) se obtiene 14/15 (93,3%) frente a 10/15 del Glimmer 1.5 solo, con 3,64 s de latencia media.
- Perfilado de entropia y control de inyeccion dinamica: util como banco de pruebas para estudiar cuando la entropia H(p_t) justifica el enriquecimiento de representaciones durante el decode.
- Servicio de respaldo offline en Mac developers: despliegue con `server.py` sobre pesos locales en 4 bits, sin dependencia de nube, con 1,68 s frente a 1,69 s de tiempo en caliente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Recuperacion Top-1 (`lm_head`) | 98,83% |
| Recuperacion Top-5 (`lm_head`) | 99,85% |
| Anclas compartidas lexico+readout | 147.295 |
| Selectividad de la compuerta M4-Sparse | 15,8x (7,9% reales vs 0,5% controles) |
| NLL factual EN+JA (30 items), global | 2,3863 -> 2,3841 |
| NLL factual EN+JA (30 items), japones | 1,3992 -> 1,3935 |
| Tiempo de ejecucion en caliente | 1,68 s vs 1,69 s |
| Throughput solo DFlash-2 | 166-263 tok/s |
| Throughput batcheado 4-way DFlash-2 | 118,3 tok/s |

Resultados del ensemble ForkMind (15 tareas dificiles de logica, matematicas y ejecucion de Python):

| Arquitectura | Puntuacion | Latencia media |
|---|---|---|
| Solo Glimmer 1.5-30B (local) | 10/15 (66,7%) | 0,64 s |
| Solo Neutrino-2 4,84 GB (local) | 12/15 (80,0%) | 1,69 s |
| ForkMind Council (Glimmer x3 + Neutrino-2, local) | 14/15 (93,3%) | 3,64 s (1,73x mas rapido que en nube) |
| DeepSeek-V4.1-Flash-Free (nube) | 15/15 (100,0%) | 6,30 s |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM del adaptador: 0 GB adicionales para la tabla PLE donante gracias a la lectura zero-copy mediante `mmap`; el adaptador en si ocupa 52,0 MB en FP16.
- Dependencia de disco local: son necesarios los pesos MLX 4-bit de Qwen4-35B-A3B (`model.layers.1.ple.ple_embedding.*`) accesibles en disco.
- GPU recomendadas: Apple Silicon M4 o superior (el autor reporta el entorno M4); no hay datos de ejecucion en NVIDIA A100, H100 ni RTX 4090.
- VRAM del modelo base: no disponible en la informacion suministrada; Muse-Glimmer-1.5-30B se distribuye como `glimmer15-qat-mlx-4bit`.
- Opciones de despliegue: motor ForkMind (`server.py`) sobre MLX; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 166-263 tok/s en modo solo DFlash-2, 118,3 tok/s en batcheado 4-way, y aproximadamente 0 ms de sobrecoste en caliente frente al modelo base.

## Comparativa con modelos similares

| Aspecto | ForkMind Engram Adapter (Glimmer 1.5-30B) | Solo Glimmer 1.5-30B | Neutrino-2 4,84 GB |
|---|---|---|---|
| Tipo | Adaptador de injerto sobre base | Modelo base local | Modelo local de verificacion |
| Tamano | 52,0 MB FP16 | No disponible | 4,84 GB |
| Contexto | No disponible | No disponible | No disponible |
| Puntuacion en 15 tareas | Contribuye al 14/15 del Council | 10/15 (66,7%) | 12/15 (80,0%) |
| Latencia media | Sobre coste ~0 ms | 0,64 s | 1,69 s |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Hugging Face (tak633b) | Local via ForkMind | Local via ForkMind |

El adaptador no es comparable de forma directa con modelos de parametros completos, ya que requiere un modelo base y un motor concretos (MLX y ForkMind).

## Limitaciones y advertencias
- No es un modelo autonomo: precisa Muse-Glimmer-1.5-30B en 4-bit MLX, los pesos de Qwen4-35B-A3B en disco local y el motor ForkMind.
- Plataforma exclusiva Apple Silicon (etiquetas `mlx` y `apple-silicon`); no hay ruta documentada para CUDA ni ROCm.
- La mejora en NLL factual es marginal (2,3863 -> 2,3841 en 30 items) y procede de una evaluacion de muestra pequena, por lo que la significancia estadistica no esta acreditada.
- Cobertura lingueistica limitada a ingles y japones; no se declaran otros idiomas.
- Riesgo de alucinacion heredado del modelo base: el adaptador no incorpora verificacion de hechos y solo inyecta N-gramas seleccionados por la compuerta.
- Sin datos sobre sesgos, longitud de contexto, cuantizaciones del adaptador ni composicion del dataset de anclas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y actualizado minutos despues de su creacion, lo que sugiere un estado experimental sin validacion comunitaria.
- Licencia MIT sin restricciones comerciales declaradas, pero la dependencia de pesos de terceros (Qwen4 y Muse-Glimmer) obliga a revisar sus licencias por separado, no disponibles en la informacion suministrada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tak633b/forkmind-qwen4-ple-engram-glimmer15
- Repositorio del motor ForkMind: https://github.com/tak633b/forkmind
- Modelo borrador DFlash-2 en japones: https://huggingface.co/tak633b/muse-glimmer-1.5-30b-ja-dflash2-v2
