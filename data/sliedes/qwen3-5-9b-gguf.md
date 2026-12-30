# sliedes/Qwen3.5-9B-GGUF

## Resumen

`sliedes/Qwen3.5-9B-GGUF` es una colección de cuantizaciones GGUF en formato dinámico (cada tensor con su propio tipo) del modelo `Qwen/Qwen3.5-9B`, con 9.197.093.888 parámetros en pesos completos (BF16). El autor, sliedes, publica dos ficheros: `Qwen3.5-9B-D-Q4_K_XL.gguf` (6,135 GB, 5,27 bits por peso en las capas) y `Qwen3.5-9B-D-Q3_K_XL.gguf` (5,241 GB, 4,42 bits por peso). La relevancia de esta ficha no está en el modelo base, sino en el método de cuantización: el autor afirma una divergencia KL entre un 9 % y un 40 % menor que la mejor alternativa generada con la herramienta actual de llama.cpp a igual tamaño, y entre un 49 % y un 74 % menor que los ficheros de Unsloth (de marzo y mayo de 2026).

La cuantización se calibra con `imatrix` usando una mezcla de texto web multilingüe, código, matemáticas, respuestas de chat del propio modelo (con y sin modo thinking) y respuestas a prompts de código. Los ficheros son GGUF estándar para llama.cpp stock, conservan la capa extra de predicción de tokens (MTP) del modelo base y se han validado en las builds b9180 y 1.1.0.

Resultan útiles para desarrolladores que quieran ejecutar Qwen3.5-9B en local con la mínima pérdida de calidad posible frente al modelo original en BF16, ya sea en una GPU de consumo o en entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `Qwen/Qwen3.5-9B`); incluye capa extra de prediccion de tokens (MTP) |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | No aplica (no documento como MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | GGUF dinamico: Q4_K_XL (5,27 bits por peso en las capas) y Q3_K_XL (4,42 bits por peso en las capas) |
| Idiomas soportados | No disponibles en metadatos del Hub; la evaluacion de KL emplea texto web en cinco idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero por nivel), compatible con llama.cpp stock; cuantizacion calibrada con `imatrix` |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.5-9B` es un transformer de 9,2 mil millones de parametros, con soporte de modo thinking (razonamiento explicito) y una capa adicional de prediccion de tokens (MTP, multi-token prediction) que se conserva en los ficheros GGUF publicados, lo que habilita decodificacion especulativa en llama.cpp. Los ficheros son cuantizaciones dinamicas: cada tensor recibe su propio tipo en lugar de un formato uniforme para toda la red, lo que explica que el Q4 almacene 5,27 bits por peso en las capas mientras que el fichero equivalente de llama.cpp almacena 5,43 (este dedica menos bits al embedding del token).

La calibracion se realiza con `imatrix` sobre una mezcla propia: texto web en cinco idiomas, codigo y matematicas, respuestas de chat generadas por el propio modelo (mode thinking activado y desactivado) y respuestas propias a prompts de codigo. El metodo de fabricacion y evaluacion se documenta en `METHOD.md` del repositorio del autor; segun la model card, hay un informe tecnico y una implementacion limpia en preparacion. No se dispone de datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional de un solo turno y multiturno.
- Razonamiento explicito mediante modo thinking, activado por defecto; depende del rango de contexto del modelo base.
- Generacion de codigo, con evaluacion especifica del autor sobre 600 prompts repo-level de 17 repositorios.
- Matematicas: incluido como dominio en la mezcla de calibracion y en el conjunto de evaluacion KL.
- Tool calling y function calling: el autor confirma que los ficheros "cargan, conversan y llaman a herramientas" en llama.cpp b9180 y 1.1.0.
- Sesiones de agente en texto plano: se ha evaluado el comportamiento de corte de turnos en 480 turnos por fichero (960 para el original).
- Capacidades multilingues: la evaluacion de KL cubre texto web en cinco idiomas.
- Decodificacion especulativa mediante la capa MTP incluida en los ficheros.
- No se documentan capacidades de vision ni de audio en la informacion proporcionada.

## Casos de uso

- Codigo asistido en local: integrar `llama-server` con el Q4 con 16k de contexto en un IDE o pipeline de revision. El modelo base es de tamaño medio, el fichero Q4 cabe en GPU de consumo y el autor reporta 139 tokens/s de escritura en una RTX 4090.
- Agente de terminal o shell: el autor ha estudiado explicitamente el corte de turnos en sesiones de agente en texto plano con thinking desactivado; las pruebas de 480 turnos por fichero muestran que ninguno de los dos ficheros publicados introduce este fallo. Es un escenario relevante porque la cuantizacion puede alterar esa tasa.
- Servidor de chat conversacional en producción: con thinking desactivado (`--reasoning off`) y tool calling, los ficheros pasan carga, conversacion y llamada a herramientas en llama.cpp stock, lo que reduce la latencia y el coste frente a BF16.
- Despliegue en portátil o equipo sin GPU dedicada: el Q3 (5,241 GB) ahorra 0,89 GB respecto al Q4 y permite cargar el modelo en un iMac o una GPU con 8 GB de VRAM en cuantizacion parcial, manteniendo una divergencia KL de 0,0162 nats/token frente al original.
- Evaluacion de calidad de cuantizaciones: la ficha y `METHOD.md` del autor sirven como referencia reproducida para comparar cuantizaciones con KL divergence frente a BF16 en cursos o validaciones internas de despliegue.
- Fine-tuning o adaptación del modelo cuantizado mediante LoRA sobre GGUF en llama.cpp: el metodo `imatrix` y el hecho de conservar la capa MTP facilitan workflows de ajuste local sin perder la compatibilidad con llama-server.
- Demos y pruebas con contexto largo intermedio (16k): el ejemplo de la model card usa `-c 16384`, y las pruebas de chat realizadas por el autor son 44 conversaciones casi separadas de los prompts de calibracion, lo que indica estabilidad en contextos medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor mide unicamente proximidad al modelo original en terminos de KL divergence en nats por token, y lo hace mediante razones "nuestro fichero ÷ el fichero de otro", donde valores por debajo de 1 indican que el fichero propio esta mas cerca del original.

Q4 (`Qwen3.5-9B-D-Q4_K_XL.gguf`, 6,135 GB):

| Conjunto de evaluacion | Ratio frente a llama.cpp tool (mejor de dos) | Ratio frente a Unsloth May | Ratio frente a Unsloth March |
|---|---|---|---|
| Texto web en cinco idiomas, codigo y matematicas | 0,59 | 0,489 | 0,515 |
| Respuestas de chat propias, thinking on | 0,84 | 0,434 | 0,445 |
| Respuestas de chat propias, thinking off | 0,91 | 0,475 | 0,480 |
| Respuestas a prompts de codigo, thinking off | 0,70 | 0,457 | 0,459 |

Q3 (`Qwen3.5-9B-D-Q3_K_XL.gguf`, 5,241 GB):

| Conjunto de evaluacion | Ratio frente a llama.cpp tool (mejor de dos) | Ratio frente a Unsloth May | Ratio frente a Unsloth March |
|---|---|---|---|
| Texto web en cinco idiomas, codigo y matematicas | 0,71 | 0,367 | 0,377 |
| Respuestas de chat propias, thinking on | 0,77 | 0,261 | 0,274 |
| Respuestas de chat propias, thinking off | 0,88 | 0,305 | 0,309 |
| Respuestas a prompts de codigo, thinking off | 0,70 | 0,264 | 0,273 |

Valores absolutos de KL en texto web (nats por token):

| Nivel | Fichero propio | Herramienta llama.cpp | Unsloth May |
|---|---|---|---|
| Q4 | 0,0068 | 0,0116 | 0,0138 |
| Q3 | 0,0162 | 0,0229 | 0,0441 |

El autor advierte que los ficheros de Unsloth comparados corresponden a marzo y mayo de 2026, por lo que parte de la ventaja refleja diferencias de metodo por antiguedad. Los tamaños comparados son iguales con una tolerancia de 11 kB. No se reportan scores de tarea, solo divergencia respecto al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,3 GB para el Q4 y 5,4 GB para el Q3 si se cargan todos los capas, mas la memoria de la KV cache proporcional al contexto. El autor usa `-c 16384` en su ejemplo, lo que anade varios cientos o miles de MB segun el tipo de KV cache elegido; no se publica el valor geometrico exacto.
- GPU recomendadas por el autor: RTX 4090, donde reporta unos 139 tokens/s de escritura para el Q4 y 159 tokens/s para el Q3.
- Cabe en GPU de consumo: si, con el Q4 en tarjetas de 8 GB solo con KV cache reducida o parcialmente en RAM; con el Q3, en 8 GB con mas margen. La RTX 4090 es una referencia confirmada por el autor.
- Opciones de despliegue: `llama.cpp` stock (`llama-server`, `llama-cli`) en las builds b9180 y 1.1.0, validadas por el autor. No se indica compatibilidad con vLLM, TGI u Ollama, aunque el formato GGUF estandar suele ser convertible a Ollama. No probado en versiones anteriores a b9180.
- Latencia y throughput reportados por el autor (RTX 4090):
  - Q4: ~139 tokens/s de generacion (1 % mas lento que el fichero de Unsloth de mayo) y lectura de prompts ~3 % mas lenta que este.
  - Q3: ~159 tokens/s de generacion (1 % mas lento que el de Unsloth) y lectura de prompts 8-9 % mas rapida.
- No se publican datos medidos para GPU de datacenter (A100, H100) ni para CPU.
- El modo thinking viene activado por defecto; con `llama-server` se desactiva con `--reasoning off`. En una configuracion de API chat use `"chat"`; el texto de la model card esta truncado en ese punto, por lo que no se puede confirmar el parametro exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano del fichero | Contexto | Licencia | Proximidad al original (Q4, web text) | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `sliedes/Qwen3.5-9B-GGUF` | 9,2 B | GGUF Q4_K_XL dinamico | 6,135 GB | no disponible | Apache 2.0 | 0,0068 nats/token | Hugging Face, 178 descargas |
| Herramienta propia de llama.cpp (`--target-size`) | 9,2 B | GGUF Q4 | 6,135 GB | no disponible | Apache 2.0 (base) | 0,0116 nats/token | llama.cpp, build b9180 |
| Unsloth `Qwen3.5-9B-MTP-GGUF` (mayo 2026) | 9,2 B | GGUF UD-Q4_K_XL con MTP | 6,135 GB | no disponible | Apache 2.0 | 0,0138 nats/token | Hugging Face, revision 9716a636 |
| Unsloth `Qwen3.5-9B-GGUF` (marzo 2026) | 9,2 B | GGUF UD-Q4_K_XL | 5,966 GB | no disponible | Apache 2.0 | 0,515 (ratio frente a sliedes) | Hugging Face, revision 3885219b |

En la categoria Q3 los tamaños equivalentes son 5,241 GB para sliedes y 5,241 GB para la herramienta de llama.cpp, con 5,054 GB para el fichero de Unsloth de marzo; los valores de KL absolutos en texto web son 0,0162, 0,0229 y 0,0441 nats/token respectivamente. La comparativa entrega unicamente metricas de proximidad al BF16; no hay benchmarks de tarea que comparan a los modelos base.

## Limitaciones y advertencias

- La evaluacion de calidad es exclusivamente KL divergence frente al modelo BF16 original. No hay scores de tarea (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto en uso real; los ratios publicados son sobre proximidad a la distribucion original, no sobre utilidad.
- Los datos comparados con Unsloth corresponden a ficheros de marzo y mayo de 2026, por lo que parte de la ventaja proviene de la diferencia de fechas y no exclusivamente del metodo; ficheros mas recientes de Unsloth podrian acortar la brecha.
- La calibracion se ha realizado con una mezcla propia y evaluada con conjuntos casi separados del mismo autor (44 conversaciones y 600 prompts de codigo). Existe riesgo de sobreajuste al perfil de los datos de calibracion; no hay evaluacion independiente.
- La model card esta truncada en la seccion de ejecucion (el literal de configuracion chat no aparece completo), por lo que la forma exacta de desactivar thinking en el servidor y su valor por defecto en otros clientes no quedan del todo documentados.
- El autor no ha probado versiones de llama.cpp anteriores a b9180; en versiones antiguas podria haber incompatibilidades de carga o de tool calling.
- La longitud de contexto del modelo base no se detalla en la informacion proporcionada; el ejemplo oficial usa 16k, pero la ventana real del modelo y el comportamiento a contextos muy largos no estan verificados aqui.
- No se documentan sesgos, tasas de alucinacion ni cobertura de idiomas mas alla de los cinco idiomas usados en la evaluacion de KL.
- El Q3 sacrifica calidad (0,0162 frente a 0,0068 nats/token en texto web) por 0,89 GB menos; el propio autor recomienda "elegir Q4 si cabe".
- No hay informacion sobre licencia o restricciones adicionales del modelo base adicionales a Apache 2.0; se recomienda revisar la model card de `Qwen/Qwen3.5-9B` antes de uso comercial.
- Los ficheros no se han evaluado con benchmarks de tarea (semantic, MATH, coding pass@k), por lo que las afirmaciones sobre calidad en esos dominios no estan respaldadas por scores publicados en esta ficha.

## Enlaces

- Ficha Hugging Face: https://huggingface.co/sliedes/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Comparativa de Unsloth (mayo 2026): https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- Comparativa de Unsloth (marzo 2026): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Metodo de fabricacion y evaluacion (`METHOD.md`, dentro del repositorio del autor): https://huggingface.co/sliedes/Qwen3.5-9B-GGUF/blob/main/METHOD.md
- Informe tecnico y documentacion de llama.cpp: no disponibles en la informacion proporcionada (en preparacion segun el autor)
