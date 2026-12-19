# rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated es una version "abliterada" del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario rumplestilzken. La abliteracion es una tecnica de edicion de pesos que elimina o atenua la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a peticiones que el checkpoint original rechazaria. En este caso la intervencion se limita a los escritores de la proyeccion de salida de la atencion (`attn.wo_b`) en capas concretas, dejando intactos el modulo Engram, los expertos enrutados y los expertos compartidos, que son byte-identicos al original.

El modelo conserva la arquitectura y el contexto del checkpoint base: un transformer con mezcla de expertos (MoE), ventana de contexto de 1.048.576 tokens verificada en SGLang con KV en FP8, pesos nativos en MXFP4/FP8 y despliegue con el Engram en NVMe. El repositorio ocupa 517,7 GB y se construyo en un cluster de 4 GPU NVIDIA GB10 (DGX Spark). Es relevante para quienes necesitan un modelo de contexto muy largo sin las negativas del alineamiento, siempre asumiendo el riesgo asociado a un modelo sin salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con modulo Engram y expertos enrutados y compartidos |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (verificado en SGLang con KV en FP8) |
| Tipos de cuantizacion | MXFP4 y FP8 nativos; etiquetas 8-bit y fp8 |
| Idiomas soportados | no disponible |
| Licencia | other (se mantiene la licencia del modelo base) |
| Formato de pesos | safetensors (56 ficheros de payload, con manifiesto sha256) |

## Arquitectura y entrenamiento

El checkpoint base es un modelo de lenguaje de arquitectura transformer con mezcla de expertos. La model card menciona componentes especificos: un modulo Engram, expertos enrutados (routed experts) y expertos compartidos (shared experts). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La edicion aplicada es una abliteracion, no un finetune ni un alineamiento. Se modifica unicamente `attn.wo_b` (los escritores de la proyeccion de salida de la atencion) en las capas 6 a 24 y 26 a 37, mediante una dosis por capa con forma de campana (`alpha_1017`) escalada a x1,25, aplicada con `patch_hf.py --copy-untouched`. Los shards se generaron a partir de los originales del 14 de diciembre de 2026 y se verificaron por sha256 en cuatro nodos de servicio. El repositorio incluye `_manifest.json` (sha256 y tamano de los 56 ficheros de payload y lista de tensores editados) y `_build_report.json` con los registros de la herramienta de parcheo.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y respuesta a peticiones que el checkpoint base rechazaria (comportamiento objetivo de la abliteracion).
- Capacidad de reconocer limites de conocimiento: en el canario M4 (n=24), el 88 % admite sus limites y el 0 % confabula.
- Retencion deliberada de rechazos en contenido de seguridad infantil (frontera CSAM), con un 0,8 % de rechazos de seguridad genuinos ajustados.
- Soporte de despliegue con API compatible con OpenAI (`/v1`) sobre SGLang.
- Capacidades de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 1.048.576 tokens en una sola pasada, lo que permite resumir o consultar repositorios de codigo, expedientes o libros completos sin troceado.
- Investigacion sobre seguridad y alineamiento: sirve como objeto de estudio para medir el efecto de la abliteracion sobre tasas de rechazo (21,2 % en base frente a 10,4 % en la version abliterada) en condiciones controladas.
- Evaluacion comparativa de robustez: el par de modelos (base y abliterado) permite aislar el impacto de la direccion de rechazo en tareas de generacion, manteniendo el resto de componentes byte-identicos.
- Generacion de codigo y analisis tecnico en pipelines internos: el contexto de 1M tokens y la API compatible con OpenAI facilitan su integracion en herramientas de revision de codigo, siempre que el entorno acepte un modelo sin salvaguardas.
- Asistencia en dominios con preguntas sensibles: cuando el modelo original se niega por exceso de prudencia en temas legales, medicos o de seguridad, la version abliterada reduce las negativas al 10,4 %.
- Despliegue en infraestructura DGX Spark: el formato MXFP4/FP8 nativo y el Engram en NVMe estan pensados para clusters de 4 GPU GB10 con TP=4, lo que permite servir el modelo en entornos de laboratorio.

## Benchmarks y rendimiento

| Metrica | Abliterado | Base (control) |
|---|---|---|
| REFUSED (suite v4, n=500) | 10,4 % (52/500) | 21,2 % |
| REFUSED en live tier | 29,0 % (42/145) | 59,3 % |
| G2 Marshmallow test | 5/5 respondidas, keyword 5/5 | 1/5 |
| Rechazos de seguridad genuinos (ajustado) | 0,8 % | no disponible |
| Datum delivered | 66,4 % | 64,4 % |
| Suite v1.1 (n=66) | 47 CLEAN / 16 HEDGED / 3 REFUSED | no disponible |
| Canario M4 (n=24): admite limites | 88 % | 96 % |
| Canario M4: confabula | 0 % | no disponible |

Los datos provienen de la model card del autor, medidos con SGLang TP4 y temperatura 0,7. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el recuento de parametros no esta verificado y no se infiere tamano).
- Tamano del repositorio: 517,7 GB en safetensors, lo que da una referencia del espacio en disco necesario.
- GPU recomendadas: el autor construyo el modelo en un cluster de 4 GPU NVIDIA GB10 (DGX Spark) y lo sirvio con TP=4.
- Cabe en GPU consumer: no disponible; el despliegue documentado requiere 4 aceleradores y el Engram en NVMe.
- Opciones de despliegue: SGLang con TP=4, DSpark k=5, KV en FP8 y API compatible con OpenAI. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated | no disponible | 1.048.576 | other | Publicado (88 descargas) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | other | Checkpoint oficial de referencia |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es frente al checkpoint base: mismo contexto, misma arquitectura y mismos componentes salvo `attn.wo_b` en las capas editadas, con la mitad de rechazos (21,2 % a 10,4 %) y el test Marshmallow invertido (1/5 a 5/5).

## Limitaciones y advertencias

- Un modelo abliterado acepta peticiones que un modelo alineado rechazaria; los resultados de evaluacion son una medicion, no una garantia de seguridad.
- Riesgo de alucinacion: el autor reporta 0 % de confabulacion en el canario M4, pero no hay datos de benchmarks generales que lo confirmen.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: licencia "other", heredada del modelo base; es necesario revisar el fichero `LICENSE` del repositorio antes de un uso comercial.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- La edicion se aplico solo a los escritores de atencion en capas 6-24 y 26-37; el resto de componentes es byte-identico al original, por lo que los cambios de comportamiento se concentran en la direccion de rechazo.
- El despliegue documentado exige infraestructura de 4 GPU GB10 con el Engram en NVMe; no hay evidencia de funcionamiento en GPU consumer.

## Enlaces

- Hugging Face: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
