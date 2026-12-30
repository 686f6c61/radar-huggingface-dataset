# Shockem/Qwen4-35B-A3B-Terse-Coder-GGUF

## Resumen

Qwen4-35B-A3B-Terse-Coder-GGUF es una distribucion cuantizada en formato GGUF del ajuste fino Qwen4-35B-A3B-Terse-Coder, desarrollado por Shockem sobre el modelo base Qwen/Qwen4-35B-A3B. El ajuste se orienta a la generacion de codigo y a la eficiencia de razonamiento: busca mejorar la precision en tareas reales de programacion (Python, desarrollo web y tareas multilenguaje), obtener un tool calling mas limpio y reducir aproximadamente a la mitad los tokens de pensamiento dedicados por el modelo base.

El modelo mantiene la arquitectura del base (transformer con capas DeltaNet y expertos MoE) con 35 000 millones de parametros totales y 3000 millones activos. Esto lo sitúa en una categoria practica para despliegue local o en GPU unica mediante llama.cpp, ya que la cuantizacion permite pasar de decenas de gigabytes a un rango gestionable con offload de expertos a CPU.

Su relevancia actual radica en que combina mejoras de rendimiento en benchmarks de codigo con una reduccion sustancial de tokens de razonamiento, lo que se traduce en menor latencia y menor coste por consulta en pipelines de generacion de codigo y agentes. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, y el repositorio incluye los proyectores de vision (`mmproj`) necesarios para conservar capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos MoE, capas DeltaNet (GDN) y hyper-connections |
| Parametros totales | 35 000 millones |
| Parametros activos | 3000 millones |
| Longitud de contexto | 65 536 tokens (configuracion recomendada en el ejemplo de llama.cpp) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (2 shards), Q8_0 (2 shards), imatrix; proyectores mmproj F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de archivos GGUF:

| Archivo | Tamano | Calibracion | Notas |
|---|---:|---|---|
| `Qwen4-35B-A3B-Terse-Coder.Q4_K_M.gguf` | 38,43 GB | imatrix | Mejor relacion tamano/calidad, archivo unico, atencion/GDN en F16 y HC/shexp en Q8_0 |
| `Qwen4-35B-A3B-Terse-Coder.Q5_K_M.gguf` | 43,14 GB | imatrix | Mayor precision, archivo unico |
| `Qwen4-35B-A3B-Terse-Coder.Q6_K-00001-of-00002.gguf` + `00002` | 53,19 GB | imatrix | Casi sin perdida (39,96 + 13,23 GB) |
| `Qwen4-35B-A3B-Terse-Coder.Q8_0-00001-of-00002.gguf` + `00002` | 61,20 GB | no aplica | Referencia 8 bits completa + atencion/GDN F16 (39,77 + 21,43 GB) |
| `Qwen4-35B-A3B-Terse-Coder.mmproj-f16.gguf` | 0,90 GB | no aplica | Proyector de vision F16 |
| `Qwen4-35B-A3B-Terse-Coder.mmproj-Q8_0.gguf` | 0,61 GB | no aplica | Proyector de vision Q8_0 |
| `imatrix.gguf` | 0,39 GB | no aplica | Matriz de importancia usada en la cuantizacion |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer con expertos mezclados (MoE) de 35 000 millones de parametros totales y 3000 millones activos por token, con capas DeltaNet (GDN) en las proyecciones de atencion y componentes hyper-connections y shared experts. La cuantizacion se realizo con llama.cpp usando una matriz de importancia (`imatrix.gguf`) calculada sobre 100 fragmentos intercalados de calibracion general y de codigo. Para preservar la fidelidad del ajuste fino, las proyecciones de atencion/DeltaNet se mantuvieron en F16 y los hyper-connections, shared experts, embeddings de tokens y cabeza de salida en Q8_0.

El ajuste fino (disponible tambien como PEFT LoRA en `Shockem/Qwen4-35b-A3B-Terse-Coder-LoRA`) se orienta a tres objetivos declarados: mayor precision en codigo del mundo real, tool calling mas limpio y una reduccion de aproximadamente la mitad de los tokens de pensamiento respecto al base. La evaluacion se realizo en el mismo hardware, con prompts identicos y sandboxes Docker, sobre 52 tareas ciegas mantenidas fuera del entrenamiento. No se detallan la composicion exacta del dataset de entrenamiento, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion y finalizacion de codigo en Python, desarrollo web y tareas multilenguaje.
- Razonamiento con modo de pensamiento: el modelo emite tokens de razonamiento y reduce su volumen respecto al modelo base (del orden de 316 tokens frente a 612 en la tarea Hard 25 segun los datos del autor).
- Tool calling y function calling con flujos de agente de varios pasos (el benchmark Agentic evalua 12 tareas de este tipo).
- Capacidades multimodales de vision mediante los proyectores `mmproj` incluidos, si se cargan junto al modelo.
- Despliegue en llama.cpp con offload selectivo de expertos MoE a CPU.
- Compatibilidad con contextos de 65 536 tokens.

## Casos de uso

- Asistente de programacion en IDE: integrado mediante llama-server en local o en una GPU de estacion de trabajo, el modelo genera parches y funciones en Python y web con menor consumo de tokens de razonamiento, lo que reduce la latencia percibida por desarrollador.
- Revision automatica de pull requests en CI/CD: con tool calling y contexto de 65 536 tokens, puede analizar diffs extensos y lanzar llamadas a tools para consultar el repositorio o ejecutar comprobaciones.
- Agente de automatizacion multi-paso: el benchmark Agentic (11/12 con 242 tokens de pensamiento) sugiere idoneidad para flujos que encadenan busqueda, edicion de ficheros y ejecucion de comandos.
- Generacion de codigo para diseno web: con el subconjunto de WebDev (16/20), puede generar componentes HTML/CSS/JS y plantillas en pipelines de prototipado.
- Copiloto para analisis de capturas y diagramas de arquitectura: cargando el proyector `mmproj` de vision, el modelo combina entrada visual con generacion de codigo.
- Evaluacion local de calidad de codigo en entornos sin conexion: al ser GGUF y admitir modos con offload a CPU, se despliega en estaciones de trabajo sin GPU de gran memoria.
- Generacion de tests y documentacion tecnica: el subconjunto Practical obtiene 20/20 en los datos del autor, lo que resulta util para tareas repetitivas de documentacion y pruebas.

## Benchmarks y rendimiento

Datos declarados por el autor (mismo hardware, prompts identicos y sandboxes Docker; las 52 tareas ciegas estan excluidas de entrenamiento):

| Modelo | Unseen Blind (/52) | Real-World (/12) | Multi-Domain (/8) | WebDev (/20) | Agentic (/12) | Frozen (/100) | Hard 25 (mejor de 3) | Practical (/20) | CC 200 (caps) | HE+ (/164) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (base) | 37/52 (71,2 %) | 7/12 | 6/8 | 13/20 | 11/12 (399t) | 96 | 24/25 (612t) | 20/20 (861t) | 121 (56c) | 151 |
| Qwen4-35B-Unbound (NVFP4) | 38/52 (73,1 %) | 9/12 | 4/8 | 15/20 | 10/12 (298t) | 96 | 25/25 (340t) | 19/20 (852t) | 106 (51c) | 148 |
| Swift-Qwen4-35B-A3B (NVFP4) | 39/52 (75,0 %) | 8/12 | 6/8 | 14/20 | 11/12 (309t) | 96 | 25/25 (452t) | 19/20 (729t) | 123 (52c) | 145 |
| Terse-Coder (este modelo) | 44/52 (84,6 %) | 10/12 | 8/8 | 16/20 | 11/12 (242t) | 97 | 25/25 (316t) | 20/20 (610t) | 119 (43c) | 150 |

Las cifras entre parentesis con sufijo `t` corresponden a tokens de pensamiento y las marcadas con `c` a una metrica de capitalizacion o formato de codigo (`caps`). El modelo no incluye resultados estandar de MMLU, HumanEval o GSM8K aparte de la columna HE+ anterior.

## Requisitos de hardware

- VRAM estimada: aproximadamente 38 a 44 GB para Q4_K_M/Q5_K_M si se carga completo en GPU; 53 a 61 GB para Q6_K y Q8_0 respectivamente. Con offload de expertos MoE a CPU (`--cpu-moe`), la parte en GPU se reduce a las capas de atencion y DeltaNet, permitiendo ejecucion en GPUs con 16 a 24 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB o varias RTX 4090 (24 GB cada una) para carga completa; una unica RTX 4090 es insuficiente para Q4_K_M sin offload, pero viable en modo `--cpu-moe`.
- Cabe en GPU de consumo: parcialmente, en RTX 4090 o RTX 3090 mediante offload a CPU; en GPUs de consumo de gama media solo con offload agresivo.
- Opciones de despliegue: llama.cpp (recomendado y unico soportado explicitamente), con `llama-server` para servir la API; compatible con el ecosistema de llama.cpp como base para Ollama o LM Studio, aunque no se menciona soporte explicitos en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato indirecto es la reduccion de tokens de pensamiento (242 frente a 399 del base en Agentic), que implica menor tiempo de generacion para tareas equivalentes.
- Requisito adicional: compilacion reciente de llama.cpp con soporte `qwen4exp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento declarado |
|---|---|---|---:|---|---|
| Terse-Coder (este) | 35B totales / 3B activos | 65 536 | Apache 2.0 | GGUF (Q4-Q8, imatrix) | 44/52 Unseen Blind, 84,6 % |
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | Apache 2.0 | Safetensors (base) | 37/52 Unseen Blind, 71,2 % |
| Qwen4-35B-Unbound (NVFP4) | 35B / 3B activos | No disponible | No disponible | NVFP4 | 38/52 Unseen Blind, 73,1 % |
| Swift-Qwen4-35B-A3B (NVFP4) | 35B / 3B activos | No disponible | No disponible | NVFP4 | 39/52 Unseen Blind, 75,0 % |

Los dos modelos NVFP4 comparados corresponden a ajustes del autor evaluados en el mismo entorno y no se dispone de datos de licencia o contexto propios. No se han identificado otros modelos comparables fuera de este ecosistema en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no hay resultados independientes de terceros; conviene verificarlos con evaluaciones propias antes de adoptar el modelo en produccion.
- Riesgo de alucinacion en codigo generado sobre APIs o librerias recientes: como cualquier modelo no tiene conocimiento garantizado de versiones posteriores a su corte de entrenamiento; se recomienda validacion automatica y ejecucion de tests.
- El modelo no ha publicado informacion sobre idiomas soportados; el rendimiento multilingue fuera del ingles y el chino no esta garantizado.
- La cuantizacion Q4_K_M introduce perdida de precision frente al base; el autor mantiene atencion/GDN en F16 y HC/shexp en Q8_0 para mitigarla, pero la fidelidad del ajuste no es identica a Q8_0.
- El modelo base y este ajuste heredan sesgos de los datos de entrenamiento de Qwen; no se documentan mitigaciones especificas.
- Con `--cpu-moe`, el throughput puede degradarse notablemente por la transferencia de activaciones por PCIe; planificar el despliegue segun la carga prevista.
- El soporte para el tag `qwen4exp` de llama.cpp es reciente: versiones antiguas pueden no cargar correctamente los archivos GGUF.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si impone obligaciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Terse-Coder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA complementario: https://huggingface.co/Shockem/Qwen4-35b-A3B-Terse-Coder-LoRA
- Paquete NVFP4 Basalt complementario: https://huggingface.co/Shockem/Qwen4-35b-A3B-Terse-Coder-NVFP4-Basalt
- Apoyo al autor (Ko-fi): https://ko-fi.com/V7W82CRCIY
