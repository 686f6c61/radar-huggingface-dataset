# TideBreaker34/Qwen4-Native-LoRA-SM87

## Resumen

TideBreaker34/Qwen4-Native-LoRA-SM87 es un repositorio de codigo fuente de un runtime de inferencia optimizado, no un modelo entrenado ni unos pesos fusionados. Lo publica el autor TideBreaker34 (bajo la marca KYRA ONE edge inference engineering) y su objetivo es ejecutar deltas LoRA en CUDA de forma nativa y fusionada sobre la arquitectura SM87 de la NVIDIA Jetson AGX Orin, manteniendo intacto el modelo base cuantizado y el adaptador en FP16. El repositorio no redistribuye pesos de terceros ni archivos de adaptadores.

La utilidad practica del proyecto es reducir la sobrecarga que introduce un adaptador LoRA en inferencia de borde. Segun la model card, con el adaptador V4 la sobrecarga media medida baja al 2,93 %, frente al 8,78 % de la version V3, lo que supone una reduccion relativa de aproximadamente el 66,6 %. El modelo base evaluado es Qwen4-35B-A3B en GGUF UD-Q6_K_XL con adaptador FP16, y la longitud de contexto configurada es de 262.144 tokens.

Es relevante ahora porque documenta una integracion real de LoRA fusionado en CUDA para hardware Jetson, un nicho con poca informacion publica y metodologia reproducible. El repositorio incluye los archivos de codigo fuente, notas de version, metodologia de benchmark y datos en bruto, lo que permite auditar las cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia CUDA con ejecucion de deltas LoRA fusionados; modelo base Qwen4-35B-A3B (arquitectura del base no detallada) |
| Parametros totales | No disponible (el repositorio no contiene pesos; el base evaluado es de 35B-A3B) |
| Parametros activos | No disponible (el base evaluado declara 3B activos en su nombre A3B) |
| Longitud de contexto | 262.144 tokens configurados; recuperacion validada a 24.065 tokens de prompt |
| Tipos de cuantizacion | Base GGUF UD-Q6_K_XL; adaptador LoRA en FP16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: el repositorio solo contiene codigo fuente (archivo torch-v4-source.tar.gz); no incluye pesos ni adaptadores |

## Arquitectura y entrenamiento

El objeto publicado es un runtime de inferencia escrito en CUDA, derivado del repositorio skipauthenticate/torch en el commit 8aad1bdb8182f167c8c4a7ef4d6129039ca7cce1, con licencia MIT. La innovacion tecnica descrita es la ejecucion nativa, fusionada y paralela de los deltas LoRA directamente en la GPU, dirigida a la arquitectura SM87 de la Jetson AGX Orin, en lugar de aplicar el adaptador como una operacion separada sobre la salida del base.

No se ha entrenado ni fusionado ningun modelo nuevo: los pesos del modelo base Qwen4-35B-A3B y el adaptador LoRA se obtienen por separado de sus autores originales y bajo sus propias licencias. Tampoco se describen datos de entrenamiento, composicion de dataset, fases de RLHF o DPO, ni detalles de la arquitectura del transformer base. Si se describe una suite de validacion de servidor con 53 pruebas superadas y dos fallos no resueltos dependientes de plantillas de chat del entorno.

## Capacidades

- Ejecucion de inferencia del modelo base Qwen4-35B-A3B en formato GGUF UD-Q6_K_XL con un adaptador LoRA FP16.
- Aplicacion acelerada del delta LoRA en GPU NVIDIA Jetson AGX Orin (SM87) mediante kernels CUDA fusionados y paralelos.
- Reduccion de la sobrecarga del adaptador: de 8,78 % (V3) a 2,93 % (V4).
- Mantenimiento de la correccion en las tareas evaluadas: 10/10 tanto con adaptador desactivado como con V3 y con V4.
- Contexto largo: 262.144 tokens configurados, con recuperacion verificada a 24.065 tokens de prompt.
- No disponible: capacidades especificas del modelo base (generacion, tool calling, agentes, razonamiento, codigo, vision, audio) no se detallan en la informacion proporcionada.

## Casos de uso

- Inferencia de borde en sistemas embebidos: desplegar Qwen4-35B-A3B con un adaptador LoRA sobre la Jetson AGX Orin usando el runtime V4, reduciendo la penalizacion de latencia del adaptador a menos de un 3 % en media.
- Personalizacion por cliente en dispositivos controlados: mantener un modelo base GGUF unico y cargar adaptadores LoRA por dominio (legal, sanitario, soporte) sin modificar ni redistribuir los pesos base, aprovechando que el runtime conserva el base cuantizado.
- Procesamiento de documentos largos en borde: usar el contexto configurado de 262.144 tokens para tareas de recuperacion y analisis de documentos extensos, teniendo en cuenta que la validacion publicada llega a 24.065 tokens.
- Auditoria de rendimiento de adaptadores: emplear la metodologia BENCHMARK.md y los datos benchmark.json para reproducir y verificar la sobrecarga del adaptador en tareas emparejadas.
- Integracion en pipelines CUDA propios: partir del codigo fuente MIT para adaptar la ejecucion fusionada de LoRA a otros modelos base compatibles con el formato GGUF y adaptador FP16.
- Prototipado rapido de informes en IA de borde: comparar configuraciones (adaptador desactivado, V3 y V4) con la misma tarea para decidir que version lanzar en 30 ejecuciones de control sobre cinco tareas.
- Referencia tecnica para equipos de edge computing: usar el repositorio como base para construir extensions de factory custom de kernel para inferencia LoRA en Jetson.

## Benchmarks y rendimiento

La model card publica una tabla de resultados en tareas emparejadas: cinco tareas, dos ejecuciones por configuracion (30 ejecuciones en total).

| Configuracion | Correccion | Tiempo medio de tarea | Sobre carga del adaptador |
|---|---:|---:|---:|
| Adaptador desactivado | 10/10 | 1,332 s | — |
| V3 | 10/10 | 1,449 s | 8,78 % |
| V4 | 10/10 | 1,371 s | 2,93 % |

No se capturo una linea base emparejada de rendimiento bruto de decodificacion, por lo que la model card no reclama mejoras en tokens por segundo. La validacion de recuperacion se realizo a 24.065 tokens de prompt, no a la longitud maxima configurada de 262.144 tokens. La suite de servidor reporta 53 pruebas superadas y dos fallos no resueltos dependientes del entorno en plantillas de chat. No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- GPU objetivo: NVIDIA Jetson AGX Orin, arquitectura SM87, que es la plataforma para la que estan escritos los kernels.
- VRAM estimada: no disponible en la informacion proporcionada; depende del peso del modelo base Qwen4-35B-A3B en GGUF UD-Q6_K_XL y del adaptador FP16, que no se redistribuyen.
- Incompatibilidad: el repositorio no esta pensado para GPU de consumo generica (RTX 4090, A100, H100) porque los kernels estan dirigidos a SM87.
- Opciones de despliegue: el runtime CUDA del repositorio, a partir del archivo torch-v4-source.tar.gz y las instrucciones de RELEASE-V4.md y del README original; no se detallan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: tiempo medio de tarea de 1,371 s con V4 y 1,332 s sin adaptador en el conjunto de benchmark publicado; no hay cifras de tokens por segundo.

## Comparativa con modelos similares

No se identifican alternativas equivalentes en la informacion proporcionada: se trata de un runtime especifico para un modelo base (Qwen4-35B-A3B) y una GPU (Jetson AGX Orin SM87), sin comparativa publicada con otros runtimes de LoRA fusionado.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni adaptadores: no se puede cargar como modelo independiente; hay que obtener Qwen4-35B-A3B y el LoRA por separado de sus autores y bajo sus licencias.
- El codigo esta orientado a SM87 (Jetson AGX Orin); no hay evidencia de portabilidad a otras GPU.
- La cifra de contexto de 262.144 tokens es la configurada; la validacion de recuperacion solo llega a 24.065 tokens de prompt.
- No se capturo linea base de decodificacion bruta, por lo que no se puede afirmar mejora en throughput.
- La model card aclara que el codigo publicado es una version solo de fuente revisada y no garantiza paridad binaria con el runtime privado de pruebas.
- Hay dos fallos no resueltos en la suite de servidor dependientes del entorno en plantillas de chat, lo que puede afectar a despliegues de chat.
- Sin datos de sesgos ni riesgo de alucinacion del modelo base: la informacion proporcionada no los documenta.
- Licencia MIT del codigo; las licencias del modelo base y del adaptador son independientes y deben verificarse antes de uso comercial.
- No hay informacion sobre idiomas soportados.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB, coherente con que contiene solo codigo fuente.

## Enlaces

- Hugging Face: https://huggingface.co/TideBreaker34/Qwen4-Native-LoRA-SM87
- GitHub (release canonico): https://github.com/TideBreaker34/Qwen4-Native-LoRA-SM87
- Commit de codigo fuente firmado: https://github.com/TideBreaker34/torch/commit/99a0031aa09e0d89fa7720636d25fefa9bf7b3d2
- Commit de benchmark firmado: https://github.com/TideBreaker34/torch-orin-bench/commit/4e092f83ce8fc8443cc382db250e3a20db2c4430
- Repositorio original derivado: https://github.com/skipauthenticate/torch
- Archivos citados en el repositorio: torch-v4-source.tar.gz, RELEASE-V4.md, BENCHMARK.md, benchmark.json
