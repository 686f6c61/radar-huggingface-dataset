# yvhkghdydnt/AD-Qwen4-A35B-3B-UNCENSORED-NVFP4

## Resumen
AD-Qwen4-A35B-3B-UNCENSORED-NVFP4 es un fine-tune cuantizado en NVFP4 del modelo Swift-Qwen4-35B-A3B-LiberShift, que a su vez deriva de la familia Qwen4-35B-A3B. Lo publica el usuario yvhkghdydnt en Hugging Face, con fecha de creacion del 24 de diciembre de 2026, y la ficha no proporciona informacion sobre el autor mas alla del identificador.

El problema que aborda es el de mejorar el rendimiento en tareas de ingenieria y programacion de un modelo de la linea Qwen4, mediante un entrenamiento iterativo de SFT y DPO sobre un curriculo de tareas de "profesores" de programacion e ingenieria, al que se anade un proceso denominado "vaccination" para mitigar la degradacion de comportamiento. El resultado se distribuye en el formato nativo del motor basalt (`.basalt`), no en safetensors ni GGUF, lo que condiciona por completo su despliegue.

Aunque la ficha oficial es escasa en detalles de arquitectura (no indica numero de parametros activos, contexto de entrenamiento original ni idiomas), el nombre del modelo sugiere un MoE de 35B parametros totales y 3B activos, y el comando de ejemplo del autor fija una ventana de contexto de 262 144 tokens. La antiguedad de la publicacion y la ausencia de benchmarks publicos independientes lo convierten en una pieza que conviene evaluar con cautela antes de llevarla a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B; detalles internos no disponibles) |
| Parametros totales | 35B (indicado en el nombre; no confirmado en la ficha) |
| Parametros activos | 3B (indicado en el nombre; no confirmado en la ficha) |
| Longitud de contexto | 262 144 tokens (configurado en el comando de ejemplo `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 en expertos, int8 en densas y cabeza, fp8 en hc; cuantizacion unica distribuida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (~44,6 GB); no compatible con safetensors, GGUF ni transformers/llama.cpp |

## Arquitectura y entrenamiento
La ficha describe un modelo de la linea Qwen4-35B-A3B, es decir, una arquitectura de mezcla de expertos (MoE) con 35 000 millones de parametros totales y unos 3000 millones activos por token, segun el propio nombre del repositorio. El checkpoint distribuido esta cuantizado a NVFP4 en los expertos, int8 en las capas densas y la cabeza de salida, y fp8 en el modulo denominado "hc", ademas de incluir un drafter (borrador) para decodificacion especulativa. El fichero de pesos ocupa aproximadamente 44,6 GB.

El entrenamiento se realizo mediante un curriculo de multiples rondas: series SFT r1-r5, DPO r1-r3 y una fase de "behavior vaccination" (B1), con fusion de adaptadores LoRA en el checkpoint base en BF16 antes de cuantizar a NVFP4. El conjunto de datos de entrenamiento no se incluye en el repositorio. El autor declara un "provenance": el modelo base es Swift-Qwen4-35B-A3B-LiberShift, derivado a su vez de Qwen4-35B-A3B, y hereda la licencia Apache-2.0 de la cadena de licencias de Qwen. El sufijo "UNCENSORED" indica que el modelo base o el fine-tune eliminan o relajan las salvaguardas de contenido del modelo original, aunque la ficha no detalla el metodo.

## Capacidades
- Generacion de texto y razonamiento en modo "thinking" ajustable: el motor expone los niveles de esfuerzo `none`, `low`, `medium`, `high`, `xhigh` y `max`.
- Programacion e ingenieria: el curriculo de entrenamiento se centra en tareas de codigo; el autor reporta una mejora de 41,0 % a 62,8 % de acierto en un conjunto de 39 tareas de verificacion automatica.
- Soporte de llamada a herramientas y agentes: el servidor de basalt expone una API compatible con OpenAI (`/v1/chat/completions`), lo que permite integrar function calling siempre que el cliente lo implemente.
- Capacidades multilingues: no disponibles en la ficha.
- Modo de razonamiento con presupuesto de tokens compartido con la generacion (los tokens de razonamiento consumen del limite de 2048 tokens usado en las pruebas del autor).
- Decodificacion especulativa mediante un "drafter" incluido en el fichero `.basalt`.
- Caché de prompt (`--prompt-cache 30`) y prefill automatico (`--prefill auto:8192`).

## Casos de uso
- Asistente de programacion en IDE o CLI: el modelo puede integrarse via la API compatible con OpenAI del motor basalt para autocompletar, explicar y refactorizar codigo. La mejora medida en tareas de compilacion y ejecucion (+21,8 puntos porcentuales sobre el base) lo hace adecuado para generacion de parches pequenos y funciones completas.
- Generacion de codigo en pipelines de CI/CD: con el modo "thinking" y el presupuesto de razonamiento ajustable, se puede lanzar como paso de revision automatica que proponga correcciones a fallos de build o tests, verificando el resultado con el propio sistema de CI.
- Atencion al cliente tecnica especializada: la ventana de 262 144 tokens permite mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta, gestionando consultas de soporte con contexto de codigo o configuracion.
- Analisis de repositorios y documentacion tecnica: el contexto largo permite cargar varios ficheros y resumir arquitectura, dependencias o riesgos, util en auditorias internas.
- Prototipado de agentes multi-paso: el soporte de tool calling y los niveles de esfuerzo de razonamiento permiten orquestar cadenas de acciones (consulta de APIs, ejecucion de comandos, lectura de ficheros) en entornos de desarrollo.
- Generacion de tests y casos de prueba: a partir de una especificacion o de un modulo existente, el modelo puede producir baterias de pruebas unitarias que se ejecutan en el verificador del propio pipeline.
- Traduccion tecnica de documentacion: siempre que el uso multilingue sea aceptable (la ficha no certifica idiomas), puede emplearse para traducir documentacion de API o guias tecnicas, con revision humana obligatoria.

## Benchmarks y rendimiento

| Suite | Base (zero-shot) | AD-Qwen4-A35B-3B-UNCENSORED | Delta |
|---|---|---|---|
| 39 tareas (156 generaciones) | 41,0 % pass | 62,8 % pass | +21,8 pp |
| 9 tareas mas dificiles (36 generaciones) | 0,0 % pass | 11,1 % pass | +11,1 pp |

Notas metodologicas del autor: las pruebas se realizaron con 4 generaciones por tarea, temperatura 0,8, top_p 0,95 y maximo de 2048 tokens, evaluadas por un verificador automatico de compilacion y ejecucion. El modelo fine-tune se probo a traves del despliegue de produccion en basalt (NVFP4, esfuerzo de razonamiento medio), mientras que la linea base se midio en BF16 con los mismos prompts y presupuesto; el autor indica que esto podria perjudicar ligeramente las cifras del fine-tune. El desglose por tarea reporta 21 mejoradas, 17 sin cambios y 1 empeorada.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el fichero de pesos ocupa ~44,6 GB; con overhead de KV-cache en int8 y contexto de 262 144 tokens, se requiere al menos una GPU con 80 GB de memoria (A100 80GB, H100 80GB o similar). Con contextos mas cortos, un par de GPUs de 48 GB o una unica GPU de 80 GB son el minimo practico.
- GPU recomendadas: H100 80GB o A100 80GB para contexto completo; para contextos reducidos (8K-32K) podria caber en GPUs de 48 GB como RTX 6000 Ada o L40S.
- Cabe en GPU de consumo: no con el contexto completo ni con el checkpoint completo. Una RTX 4090 (24 GB) no puede cargar 44,6 GB de pesos, y no existe una version GGUF compatible.
- Opciones de despliegue: exclusivamente el motor basalt (`basalt --serve --model ...`), que expone una API compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers en el estado actual, porque el formato `.basalt` no es safetensors ni GGUF.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni latencias. El uso de decodificacion especulativa (drafter) y prefill automatico (`--prefill auto:8192`) sugiere que el motor esta optimizado para reducir latencia, pero no hay mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| AD-Qwen4-A35B-3B-UNCENSORED-NVFP4 | 35B / 3B (segun nombre) | 262 144 | 62,8 % en 39 tareas de codigo (verificador propio) | Apache-2.0 | `.basalt` (44,6 GB) |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible en la informacion | Apache-2.0 (cadena Qwen) | safetensors/GGUF (no confirmado) |
| Swift-Qwen4-35B-A3B-LiberShift | 35B / 3B | no disponible | no disponible en la informacion | Apache-2.0 | no disponible |

No se dispone de datos publicos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Formato propietario: el checkpoint `.basalt` solo se puede cargar con el motor basalt; no hay conversion a GGUF ni safetensors documentada, lo que limita el ecosistema de despliegue y la portabilidad.
- El modelo se presenta como "UNCENSORED": la ausencia o relajacion de salvaguardas de contenido implica riesgo de generar contenido inapropiado, sesgado o ilegal segun el contexto, y exige filtros aguas arriba en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar APIs, funciones o resultados de compilacion; el verificador del autor mitiga este riesgo en evaluacion, pero no en uso real.
- Degradacion por cuantizacion: el checkpoint esta cuantizado a NVFP4 en expertos, int8 en capas densas y fp8 en "hc"; el autor advierte de que la calidad de inferencia puede variar segun la version del motor.
- Sesgos: no se documentan analisis de sesgo; el conjunto de datos de entrenamiento no se publica, lo que impide auditar su composicion.
- Idiomas: no se especifican idiomas soportados; no se debe asumir un rendimiento multilingue solido.
- Reputacion y trazabilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el autor es un usuario individual sin historial verificable, y la antiguedad es de un dia; conviene tratarlo como un artefacto en fase experimental.
- Licencia: Apache-2.0 permite uso comercial, pero al heredar de la cadena Qwen conviene revisar los terminos de la licencia original de Qwen4-35B-A3B y de Swift-Qwen4-35B-A3B-LiberShift antes de redistribuir.
- No se proporciona garantia ni soporte; el autor declara "as-is, no warranty".

## Enlaces
- Hugging Face: https://huggingface.co/yvhkghdydnt/AD-Qwen4-A35B-3B-UNCENSORED-NVFP4
- Repositorio del motor basalt citado en la ficha: https://github.com/jesdga95/basalt
- Fichero de pesos: `AD-Qwen4-A35B-3B-UNCENSORED-NVFP4.basalt` (~44,6 GB) dentro del repositorio anterior
- Imagen comparativa: `comparison.png` dentro del repositorio
