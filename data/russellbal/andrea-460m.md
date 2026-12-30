# russellbal/ANDREA-460M

## Resumen

ANDREA-460M es un modelo de lenguaje decoder-only de 456,8 millones de parametros desarrollado por russellbal dentro del proyecto permacomputer (codigo abierto, datos abiertos y pesos abiertos). Se entreno con aproximadamente 55.000 millones de tokens sobre datos abiertos, utilizando unicamente GPUs de consumo, lo que lo convierte en un caso de estudio interesante para entrenamiento a escala media sin infraestructura de datacenter.

Su rasgo diferencial es que se ha entrenado como modelo con profundidad recurrente (looped transformer). Los mismos 456,8 millones de pesos pueden ejecutarse como un transformer estandar de 20 capas (k=1) o repetirse en tiempo de inferencia hasta k=16, lo que produce entre 20 y 80 capas efectivas sin anadir un solo parametro ni recargar pesos. Esto permite ajustar el computo en tiempo de prueba segun la tarea: el autor situa el punto dulce en k=2 (24 capas efectivas) y k=3 (28 capas).

El modelo es relevante ahora porque combina tres tendencias: eficiencia extrema en parametros, adaptabilidad del computo en inferencia y un enfoque de publicacion totalmente abierto (pesos identicos bit a bit al checkpoint CUDA de entrenamiento, verificados tensor a tensor en 142 de 142 tensores). Su tokenizador, denominado harris-tokenizer, y su arquitectura propia exigen `trust_remote_code=True` y el uso estricto de su plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con profundidad recurrente (looped/recurrent-depth); 20 capas fisicas, hasta 80 capas virtuales con k=16 |
| Parametros totales | 456,8 millones (dato declarado por el autor en la model card; el recuento de parametros de Hugging Face no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

ANDREA-460M es un transformer decoder-only de 20 capas fisicas y 456,8 millones de parametros entrenados sobre aproximadamente 55.000 millones de tokens de datos abiertos (frente a los 38.000 millones de la version anterior). El entrenamiento se realizo en GPUs de consumo. La innovacion principal es la profundidad recurrente: durante la ejecucion con k pasos, se ejecutan las capas 0 a 7, despues se repiten las capas 8 a 11 un total de k veces y finalmente se ejecutan las capas 12 a 19, lo que da 16 + 4k capas virtuales. En cada reentrada a la capa 8 se aplica una inyeccion del residual inicial (`loop_inject=0.25`): se captura el estado residual `h0` en la primera entrada y se mezcla `x = 0.75 * x + 0.25 * h0` en las siguientes, lo que mitiga la deriva en profundidad. La cache KV debe asignarse por paso de capa virtual, no compartirse entre pasadas de la misma capa fisica.

El post-entrenamiento sobre el tronco recurrente incluye SFT solo de asistente, DFT-SFT, DFT-SimPO, GRPO con frontera activa ("active-frontier GRPO") y "ramp soup". El corpus escribe el dialogo en una sola linea con el formato `> pregunta / < respuesta`, con turnos separados por ` / `, y separa documentos con BOS. La plantilla de chat del repositorio reproduce exactamente ese formato; un prompt en prosa sin la plantilla queda fuera de distribucion y produce salida incoherente. Ademas, codificar con `add_special_tokens=False` elimina el BOS inicial y degrada mediblemente la generacion. Se recomienda muestreo con temperatura entre 0,2 y 0,7; la decodificacion voraz pura tiende a repetirse en prompts abiertos a esta escala.

## Capacidades

- Generacion de texto en ingles con soporte conversacional mediante plantilla de chat especifica (`> pregunta / < respuesta`).
- Razonamiento de sentido comun y preguntas de ciencia de opcion multiple (evaluado en HellaSwag, PIQA, ARC-Easy, ARC-Challenge y WinoGrande).
- Aritmetica basica y problemas de matematicas de primaria (suite GSM8K interna del autor con 50% de acierto en k=1).
- Razonamiento logico en tareas de la suite interna Ladder-100 (65% en k=1, 70% en k=2).
- Ajuste de computo en tiempo de inferencia mediante `model.set_loop(k)`, de k=1 a k=16 sin recargar pesos.
- Capacidad de seguimiento de instrucciones con mejoras medibles al pasar de k=1 a k=2 (45% a 50% en la suite del autor).
- Control de verdad y grounding en la auditoria interna del autor (TruthfulQA 80% en k=1, 75% en k=2; auditoria PASS con 0/10 fugas literales de escape y 6,2% de falsas negaciones).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Prototipado de chatbots en ingles con presupuesto minimo de VRAM: el modelo cabe en GPUs de consumo y permite desplegar un asistente conversacional con su plantilla de chat, escalando a k=2 o k=3 cuando se necesita mejor seguimiento de instrucciones sin cambiar el checkpoint.
- Investigacion sobre profundidad recurrente y computo adaptativo: sirve como banco de pruebas reproducible para estudiar como varian calidad, deriva y coste al incrementar k de 1 a 16, con pesos identicos bit a bit al checkpoint de entrenamiento.
- Educacion y divulgacion practica de entrenamiento de LLM: el modelo demuestra un pipeline completo (tokens, SFT, DFT-SimPO, GRPO) ejecutado en GPUs de consumo, util como referencia para cursos y talleres de IA.
- Evaluacion de sistemas de sueno de cuantizacion y despliegue de bajo coste: un tronco de 456,8 M de parametros con formato safetensors es candidato a pruebas de cuantizacion en entornos donde no se dispone de aceleradores de datacenter.
- Referencia comparativa para evaluaciones academicas en ingles: las cifras de HellaSwag, PIQA, ARC y WinoGrande en varios valores de k permiten calibrar la relacion entre computo efectivo y precision.
- Generacion de texto offline para aplicaciones "permacomputer": el concepto del proyecto favorece aplicaciones locales sin servicios en la nube, donde un modelo pequeno y de pesos abiertos se ejecuta en equipos personales.
- Experimentacion con inyeccion de residual y caches KV virtuales: los detalles de implementacion (`loop_inject=0.25`, caches por capa virtual) permiten a desarrolladores extender el modelo a runtimes propios.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (0-shot, float16, BOS antepuesto con `add_special_tokens=True`, decodificacion voraz):

| Benchmark (0-shot) | k=1 (20L) | k=2 (24L) | k=3 (28L) |
|---|---:|---:|---:|
| HellaSwag (acc / acc_norm) | 36,80% / 46,40% | 36,91% / 46,61% | 36,82% / **46,63%** |
| PIQA (acc / acc_norm) | 67,90% / 68,17% | 68,01% / 68,55% | **68,44% / 69,21%** |
| ARC-Easy (acc / acc_norm) | 60,14% / 57,41% | 61,24% / 58,67% | **61,95% / 58,67%** |
| ARC-Challenge (acc / acc_norm) | 28,16% / 31,31% | 29,27% / **32,76%** | no disponible |
| WinoGrande (acc) | no disponible | no disponible | 60,14% |

Los valores del model-index de la model card coinciden con la columna k=3 donde esta disponible: HellaSwag acc_norm 46,63; PIQA acc_norm 69,21; ARC-Easy acc 61,95; ARC-Challenge acc_norm 32,76; WinoGrande acc 60,14 (los valores de ARC-Challenge k=3 y WinoGrande por columna no aparecen completos en la model card; se atribuyen a k=3 segun la tabla parcialmente publiada).

Resultados de la suite interna Ladder-100 del autor (zeroshot, voraz):

| Subconjunto de Ladder-100 | k=1 (20L) | k=2 (24L) |
|---|---:|---:|
| Total Ladder-100 | **59%** | 58% |
| Seguimiento de instrucciones | 45% | **50%** |
| GSM8K Matematicas | **50%** | 45% |
| Logica y razonamiento | 65% | **70%** |
| Ciencia (QA) | **55%** | 50% |
| TruthfulQA | **80%** | 75% |

El autor declara ademas una auditoria "Chat & Grounding Audit" con resultado PASS, 0/10 fugas literales de escape y 6,2% de falsas negaciones. Todas las cifras son no verificadas y provienen del model-index y de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el recuento de parametros de Hugging Face no esta verificado y el autor no publica cifras de memoria.
- GPU recomendadas: no disponible de forma explicita. El autor indica que el entrenamiento se realizo integramente en GPUs de consumo, lo que sugiere viabilidad en hardware domestico, pero no especifica modelos.
- Cabe en GPU de consumo: no se confirma con cifras; no disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico soporte documentado en la model card). No se documentan vLLM, llama.cpp, Ollama, TGI ni otros runtimes, y la arquitectura propia con capas recurrentes + caches KV virtuales impedira su uso directo en las herramientas habituales sin reimplementacion.
- Latencia y throughput estimados: no disponible. El autor indica que k=2 (24 capas efectivas) supone aproximadamente un 17% mas de computo que k=1.

## Comparativa con modelos similares

Datos de alternativas no presentes en la informacion proporcionada. La model card solo realiza una comparacion interna con la version anterior del propio modelo de 38.000 millones de tokens, de la que ANDREA-460M mejora en 5,4 puntos en Ladder-100 (59% frente a 53,6% implicito) y 5 puntos en seguimiento de instrucciones. No se dispone de modelos comparables documentados en la informacion suministrada.

| Modelo | Parametros | Contexto | Ladder-100 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| ANDREA-460M (k=1) | 456,8 M | no disponible | 59% | AGPL-3.0 | Hugging Face |
| ANDREA-460M (k=2) | 456,8 M | no disponible | 58% | AGPL-3.0 | Hugging Face |
| Version previa 38B tokens | no disponible | no disponible | ~53,6% | no disponible | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft. El uso comercial es posible, pero cualquier distribucion o servicio en red que use el modelo puede obligar a liberar el codigo fuente derivado. Es una licencia mucho mas restrictiva que Apache-2.0 o MIT y debe revisarse antes de produccion.
- Solo ingles: el soporte multilingue no esta documentado ni evaluado.
- Formato de prompt muy sensible: el modelo fue entrenado con un formato conversacional concreto (`> pregunta / < respuesta`, turnos separados por ` / `). Un prompt sin la plantilla de chat produce salida incoherente ("word salad" segun el autor). Tambien el BOS es critico: usar `add_special_tokens=False` degrada la generacion.
- Code ejecutable: requiere `trust_remote_code=True` para cargar la implementacion de referencia (`*_andrea.py`). Conviene auditar esos ficheros antes de ejecutarlos en entornos de produccion.
- Alucinacion: no hay evaluaciones publicadas de seguridad frente a alucinacion fuera de TruthfulQA (80% en k=1) y la auditoria interna del autor. En tareas abiertas de conocimiento general no hay datos.
- Deriva por profundidad: el autor advierte de retornos decrecientes y deriva a partir de 32-48 capas equivalentes en k alto; k=16 (80 capas) se ofrece para experimentacion, no para produccion.
- Decodificacion voraz: puede volverse repetitiva en prompts abiertos; se recomienda temperatura entre 0,2 y 0,7.
- Modelo de escala pequena: 456,8 millones de parametros implican capacidades limitadas en matematicas (GSM8K 50% en k=1) y ciencia (55% en la suite interna). Los resultados de benchmarks no estan verificados por terceros y proceden del propio autor.
- No se documenta tool calling ni soporte de agentes; no esta pensado para pipelines de orquestacion de herramientas.
- Longitud de contexto no publicada: no es posible dimensionar conversaciones largas ni tareas de recuperacion sin pruebas propias.

## Enlaces

- Pagina de Hugging Face: https://huggingface.co/russellbal/ANDREA-460M
- Proyecto permacomputer: https://permacomputer.com
