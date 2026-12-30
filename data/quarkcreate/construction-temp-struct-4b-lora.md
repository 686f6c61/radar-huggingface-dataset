# quarkcreate/construction-temp-struct-4b-lora

## Resumen

Construction Temporary Structure Verification 4B LoRA (v1.0) es un adaptador LoRA desarrollado por quarkcreate sobre el modelo base Qwen/Qwen3.5-4B, orientado a la verificacion de estructuras temporales de construccion (andamios, encofrados, apeos y similares). Su proposito no es calcular directamente en texto, sino orquestar un kernel determinista de calculo en Python que cubre 21 escenarios de estructuras temporales de obra y 6 herramientas generales de mecanica.

El adaptador se entrena con r=16 y lr=1e-4 durante 2 epocas, y se distribuye como safetensors LoRA (0,1 GB) bajo licencia Apache 2.0, con soporte para chino e ingles. Es relevante porque propone un patron de diseno para IA en dominios de seguridad critica: separar el razonamiento del modelo de la aritmetica verificable mediante tool calling hacia codigo determinista.

El propio autor advierte que el adaptador no supero todos los umbrales pre-registrados y presenta compromisos claros: mejora notable en tareas de verificacion estructurada, pero regresiona en razonamiento fisico libre y en deteccion no solicitada de errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA de 0,1 GB; modelo base de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | apache-2.0 (sujeta a la licencia del modelo base Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado con tasa de aprendizaje 1e-4 durante 2 epocas sobre Qwen/Qwen3.5-4B. El entrenamiento es de tipo SFT orientado a tool use: el modelo aprende a emitir llamadas a un kernel Python determinista con 21 escenarios de estructuras temporales de construccion y 6 herramientas generales de mecanica, en lugar de resolver la aritmetica en lenguaje natural.

No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados. Los ficheros publicados incluyen `adapter_model.safetensors` y `adapter_config.json` con checksums documentados en la model card. El codigo determinista que acompaña al adaptador se libera por separado bajo licencia MIT.

## Capacidades

- Orquestacion de tool calling hacia un kernel Python determinista de calculo estructural.
- Verificacion de 21 escenarios de estructuras temporales de construccion (categorias A, B, C y otras descritas en la evaluacion).
- Deteccion de anomalias en el diagnostico 118A (identificacion de anomalias con precision limitada).
- Modelado en primer turno en el diagnostico 118C (21/40 aciertos frente a 1/40 del modelo base).
- Reduccion drastica de fabricaciones en el conjunto Dev-9 (13 items / 15 spans frente a 359 / 913 del base).
- Capacidades multilingues limitadas a chino e ingles.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificacion de andamios y apeos en obra: el modelo emite llamadas al kernel Python con los parametros del escenario y devuelve el veredicto de seguridad calculado de forma determinista, lo que reduce el riesgo de alucinacion aritmetica.
- Revision asistida de encofrados y estructuras provisionales: integrado en una herramienta interna que recibe los datos del escenario y consulta al adaptador para seleccionar el calculo adecuado entre los 21 escenarios disponibles.
- Investigacion en IA para dominios de seguridad critica: sirve como caso de estudio reproducible de un patron "modelo + kernel determinista" con evaluacion pre-registrada y documentacion honesta de compromisos.
- Generacion de informes de verificacion estructurados en chino o ingles: el adaptador puede redactar el resumen de resultados a partir de la salida del kernel, manteniendo la trazabilidad del calculo.
- Soporte a ingenieros en formacion: como capa de asistencia que propone el escenario de calculo correcto y delega la aritmetica, con revision humana obligatoria antes de cualquier firma.
- Pipeline de control de calidad documental: para comprobar que los parametros de un escenario de estructura temporal cumplen los criterios de verificacion antes de pasar a revision por un ingeniero colegiado.

## Benchmarks y rendimiento

| Benchmark | N | Base Qwen3.5-4B | Run 8 | Run 9 (este adaptador) |
|---|---:|---:|---:|---:|
| Dev-9 Reward | 680 | 0,034 | 0,477 | 0,941 |
| Dev-9 Fabrications (items / spans) | 680 | 359 / 913 | 176 / 732 | 13 / 15 |
| Old-3 Mean (A5/A6/C4) | 428 | no disponible | 0,7256 | 0,9751 |
| Irregular Holdout Reward | 80 | 0,030 | 0,021 | 0,608 |
| Irregular Holdout Unsafe Verdict | 38 | 3/38 | 1/38 | 0/38 |
| Forgetting Check | 226 | 0,5265 | 0,5398 | 0,5088 |
| Diagnostic 118A Modeling | 88 | 47/88 | 22/88 | 45/88 |
| Diagnostic 118A Anomaly ID | 16 | 0,5000 | 0,0625 | 0,2500 |
| Diagnostic 118C First-Turn Modeling | 40 | 1/40 | 7/40 | 21/40 |
| Diagnostic 118C Error Detection (unprompted) | 20 | 12/20 | 0/20 | 0/20 |

Por clase de escenario, 14 de 18 clases nuevas alcanzaron entre 0,90 y 1,00 (9 con 1,0000), mientras que 4 clases de transferencia multietapa quedaron rezagadas: A1 (0,6079), A2 (0,5121), A4 (0,1429) y B1 (0,8136).

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; la VRAM real depende del modelo base Qwen/Qwen3.5-4B.
- Para el modelo base de 4B en precision fp16 se estiman del orden de 8-10 GB de VRAM; en cuantizacion de 4 bits, aproximadamente 3-4 GB (estimacion general, no publicada por el autor).
- Cabe en GPU de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti en cuantizacion; en fp16 requiere al menos 12 GB.
- GPU de datacenter recomendadas: A100, H100 o L40S si se despliega el modelo base sin cuantizar junto con el kernel Python en el mismo nodo.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama cargando el modelo base y aplicando el adaptador LoRA; el kernel Python debe ejecutarse como servicio o sandbox separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Construction Temp Struct 4B LoRA | LoRA r=16 sobre 4B | no disponible | Verificacion estructural + tool use | Apache 2.0 (base Qwen3.5-4B) | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en construccion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada adaptadores comparables de la misma categoria (verificacion de estructuras temporales con kernel determinista).

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador no supero todos los umbrales pre-registrados.
- Clases de transferencia multietapa con rendimiento bajo: A1 (0,6079), A2 (0,5121), A4 (0,1429) y B1 (0,8136).
- Olvido de conocimiento: la puntuacion global de Forgetting Check cae 0,0310 respecto a Run 8, concentrada en AECBench de economia de ingenieria (-6 items).
- Regresion en razonamiento fisico libre: en los diagnosticos 118A y 118C el SFT empeora el razonamiento de equilibrio numerico y la deteccion no solicitada de errores (0/20 en 118C, con 18/20 falsas alarmas).
- En 118C, las 40/40 solicitudes de primer tool call fallaron, lo que provoca falsos positivos.
- No se ha validado la extraccion de extremo a extremo desde documentos Word/PDF sin limpiar ni planos CAD.
- Riesgo de alucinacion mitigado solo en la parte aritmetica (delegada al kernel); el texto generado sigue sujeto a errores.
- Uso en produccion: cualquier diseno de ingenieria formal debe ser verificado y firmado por ingenieros colegiados; el adaptador es una herramienta auxiliar de investigacion.
- Licencia del adaptador sujeta a la del modelo base Qwen/Qwen3.5-4B; el codigo determinista acompañante se publica bajo MIT.
- Soporte linguistico limitado a chino e ingles.

## Enlaces

- Hugging Face: https://huggingface.co/quarkcreate/construction-temp-struct-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
