# polynec/polynect-nexis-flash

## Resumen

PolyNect Nexis Flash es un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B publicado por polynec, orientado a la llamada de herramientas (tool calling) en entornos de negocio y con soporte para aleman e ingles. El modelo parte de una base de 4.205.751.296 parametros (unos 4,2 mil millones) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su especializacion declarada cubre integracion de correo electronico, firma de contratos y plantillas de documentos.

El entrenamiento se realizo sobre 7.946 ejemplos con 83 herramientas distintas durante 3 epocas, con una mezcla linguistica de 60 % aleman y 40 % ingles. El autor reporta un 97,4 % de precision por token, una metrica de ajuste al dataset pero que no equivale a una evaluacion de calidad general. No se publican datos sobre longitud de contexto, cuantizacion ni resultados de benchmarks estandar.

Su relevancia actual es acotada: se trata de un modelo recien publicado (1 de enero de 2027) con cero descargas y cero likes en el Hub, destinado a la plataforma PolyNect AI. Resulta interesante como ejemplo de fine-tune vertical sobre una base Qwen3.5 pequena para flujos de negocio en aleman, pero carece de evaluacion independiente que permita compararlo con alternativas establecidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; etiqueta de arquitectura `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Aleman (60 %) e ingles (40 %) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,4 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, identificada en los metadatos del Hub con la etiqueta `qwen3_5_text`. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni contexto maximo de la base. Tampoco se indica si el ajuste incluyo tecnicas de RLHF o DPO.

El proceso de ajuste fino se realizo sobre 7.946 ejemplos que cubren 83 herramientas, durante 3 epocas. La composicion del dataset es 60 % aleman y 40 % ingles, y esta orientada a dominios de negocio: integracion con correo electronico, firma de contratos y plantillas documentales. La unica metrica reportada por el autor es un 97,4 % de precision por token. Se desconoce si el ajuste fue completo o mediante LoRA/QLoRA, y no se documentan hiperparametros, regimen de aprendizaje ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Llamada a herramientas (tool calling / function calling) sobre un catalogo de 83 herramientas definido durante el entrenamiento.
- Integracion con correo electronico dentro de flujos de negocio.
- Gestion de firma de contratos y plantillas de documentos.
- Flujos multi-paso orientados a tareas empresariales.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No se documentan capacidades de vision, audio, razonamiento extendido ni modo de pensamiento.
- No se documenta de forma explicita el soporte multilingue fuera de aleman e ingles.

## Casos de uso

- **Automatizacion de correo empresarial en aleman**: el modelo puede clasificar, resumir y redactar correos invocando herramientas de integracion de correo. Es adecuado porque el 60 % de los datos de entrenamiento son alemanes y la tarea forma parte de la especializacion declarada.
- **Firma de contratos asistida**: sirve como capa de decision para seleccionar la herramienta de firma, validar campos de plantilla y encadenar pasos en el flujo de aprobacion. El ajuste se realizo especificamente sobre este dominio.
- **Generacion de documentos a partir de plantillas**: el catalogo de 83 herramientas permite rellenar plantillas documentales y elegir el formato correcto segun la peticion del usuario.
- **Asistente interno de back office para empresas alemanas**: con un modelo de ~4,2 B, el coste de despliegue por instancia es bajo, lo que permite atender consultas repetitivas de empleados sobre correo, contratos y documentos.
- **Integracion en agentes de multiples pasos**: la llamada de herramientas con identificadores y argumentos permite construir agentes que encadenan recuperacion de datos, redaccion y envio dentro de un mismo turno conversacional.
- **Prototipado rapido en entornos con GPU de consumo**: al tratarse de un modelo de 4,2 B en safetensors bfloat16, puede ejecutarse en una GPU de 24 GB, lo que facilita desarrollar y evaluar flujos de tool calling antes de escalar a un modelo mayor.
- **Generacion de respuestas bilingues aleman/ingles**: util en equipos mixtos donde la interfaz de herramientas se define en ingles y la interaccion con el usuario es en aleman.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni evaluaciones de tool calling como BFCL) en la informacion disponible. El unico dato reportado por el autor es una precision por token del 97,4 % durante el entrenamiento, metrica que no permite comparar con modelos de referencia.

| Metrica | Valor reportado |
|---|---|
| Precision por token (entrenamiento) | 97,4 % |
| Ejemplos de entrenamiento | 7.946 |
| Numero de herramientas | 83 |
| Epocas | 3 |
| MMLU / HumanEval / GSM8K / BFCL | No disponible |

## Requisitos de hardware

- **VRAM estimada para inferencia**: en bfloat16, aproximadamente 8,4 GB solo para los pesos, mas margen para la cache KV (en torno a 10-12 GB en total para contexto moderado). En cuantizacion de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB. El modelo no publica pesos cuantizados, por lo que habria que generarlos.
- **GPU recomendadas**: para bfloat16, GPU de 16 GB o superiores (RTX 4080, RTX 4090, L4, A10). Para despliegue en produccion con concurrencia, L40S, A100 o H100.
- **GPU de consumo**: cabe en RTX 4090 (24 GB) en bfloat16 y en tarjetas de 8 GB si se cuantiza a 4 bits.
- **Opciones de despliegue**: al ser safetensors con arquitectura Qwen, es compatible con transformers, vLLM y TGI. Para llama.cpp u Ollama seria necesario convertir a GGUF, opcion no documentada por el autor.
- **Latencia y throughput**: no disponibles. Con 4,2 B y una GPU de 24 GB se espera un rendimiento alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| PolyNect Nexis Flash | 4,2 B | No disponible | Apache 2.0 | Tool calling de negocio, aleman/ingles | Hub, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4,2 B | No disponible | Apache 2.0 | Generalista, multilingue | Hub, ampliamente usado |
| Qwen3.5-4B ajustado para tool calling generico | ~4 B | No disponible | Segun variante | Tool calling general | Multiple en Hub |

La comparativa se limita a la base Qwen3.5-4B, ya que no se dispone de datos de benchmarks de otras variantes ni del propio modelo. Respecto a la base, PolyNect Nexis Flash sacrifica cobertura multilingue por una especializacion en aleman/ingles y un catalogo concreto de 83 herramientas; no hay evidencia publicada que indique mejoras verificables de calidad.

## Limitaciones y advertencias

- **Sin evaluacion independiente**: no existen resultados de benchmarks estandar publicados; la unica metrica (97,4 % de precision por token) procede del propio entrenamiento y no mide calidad en uso real.
- **Sesgo linguistico**: solo se documentan aleman e ingles. El modelo puede degradar notablemente en castellano u otros idiomas, a pesar de la licencia y del Hub.
- **Dominio restringido**: el fine-tune se ha realizado sobre 83 herramientas concretas de negocio; su comportamiento fuera de ese catalogo no esta validado.
- **Riesgo de alucinacion**: los modelos de 4 B tienden a inventar argumentos o nombres de herramientas cuando la peticion no encaja con el catalogo. Conviene validar los argumentos de cada llamada antes de ejecutarla.
- **Riesgo de sobreajuste**: 7.946 ejemplos y 3 epocas es un volumen reducido, lo que aumenta el riesgo de memorizacion y de fallos ante distribuciones distintas.
- **Uso comercial**: la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte, y el modelo se presenta vinculado a la plataforma PolyNect AI.
- **Contexto no documentado**: se desconoce la ventana maxima, un dato critico para planificar flujos con historial largo.
- **Mantenimiento**: el repositorio se creo el mismo dia de su actualizacion; no hay historial de versiones ni confirmacion de soporte a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/polynec/polynect-nexis-flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
