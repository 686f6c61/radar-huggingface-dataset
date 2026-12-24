# qualcomm/Llama-v3-8B-Instruct

## Resumen

Llama-v3-8B-Instruct (Qualcomm) es una version optimizada para dispositivos Qualcomm del modelo Meta-Llama-3-8B-Instruct, un LLM decoder-only de 8.000 millones de parametros con 8.192 tokens de contexto nativo y ajuste por instrucciones. El repositorio de Qualcomm no distribuye pesos pre-exportados por restricciones de licencia: contiene la configuracion y el flujo de compilacion/exportacion mediante la libreria Qualcomm AI Hub Models (v0.70.0) y la plataforma AI Hub Workbench para generar artefactos dirigidos a chipsets Snapdragon y Dragonwing.

La peculiaridad es la cuantizacion para inferencia en dispositivo: el modelo se exporta en w4a16 (pesos de 4 bits, activaciones de 16 bits) para la mayor parte de las capas y en w8a16 (pesos de 8 bits, activaciones de 16 bits) para una parte del modelo, con el objetivo de reducir la huella de memoria y encajar en memoria LPDDR de terminales. Se ejecuta sobre los runtimes GENIE (Genie, en deprecacion) y GENIEX_QAIRT.

Es relevante ahora porque ejemplifica el patron actual de despliegue de LLMs en el borde: cuantizacion agresiva de pesos con activaciones en FP16, compilacion especifica por chipset y medicion de rendimiento en hardware real de movil y PC. El modelo base es Llama 3 8B Instruct de Meta, con licencia Llama 3, y el soporte de idiomas declarado en la ficha es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B Instruct de Meta), exportado y optimizado para Qualcomm |
| Parametros totales | 8.000 millones (modelo base Meta-Llama-3-8B-Instruct) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens en el modelo base; en el repositorio de Qualcomm las tablas de rendimiento se miden con contexto de 4096 tokens |
| Tipos de cuantizacion | w4a16 (4 bits pesos, 16 bits activaciones) y parcialmente w8a16 (8 bits pesos, 16 bits activaciones) |
| Idiomas soportados | Ingles (segun la ficha de Qualcomm) |
| Licencia | Llama 3 Community License (etiqueta `llama3`) |
| Formato de pesos | Artefactos pre-exportados para runtimes Qualcomm (GENIE / GENIEX_QAIRT) generados con AI Hub Models; pesos del modelo base en safetensors en el repositorio de Meta |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3 8B Instruct, un transformer decoder-only con atencion multi-cabeza agrupada (GQA), contexto nativo de 8.192 tokens y 8.000 millones de parametros. El ajuste por instrucciones del modelo base procede de Meta; Qualcomm no documenta datos propios de entrenamiento ni de alineacion, ya que su trabajo se limita a la conversion, cuantizacion y compilacion para dispositivos.

La innovacion tecnica del repositorio es el pipeline de despliegue: se separa la inferencia en dos modulos, `Llama-PromptProcessor-Quantized` (procesamiento del prompt, que determina el time to first token) y `Llama-TokenGenerator-Quantized` (generacion autoregresiva token a token, que determina el tiempo medio por token y la tasa de respuesta). El exportado se hace con la libreria `qualcomm/ai-hub-models`, permite pesos personalizados (incluidos checkpoints afinados), formas de entrada personalizadas y configuracion por dispositivo y runtime objetivo.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones (modelo Instruct).
- Procesamiento de prompts largos gracias al contexto del modelo base (8.192 tokens nativos; las mediciones publicadas usan 4.096), con separacion entre procesado de prompt y generacion para planificar memoria.
- Generacion autoregresiva con cuantizacion w4a16/w8a16 apta para memoria de terminal.
- Razonamiento y respuesta conversacional multi-turno en el rango tipico de un 8B ajustado.
- Ejecucion local en dispositivo en chipsets Snapdragon 8 Elite, Snapdragon X Elite/X2 Elite y Dragonwing IQ-8275, IQ-9075, IQ-X7181 y Q-8750.
- Despliegue reproducible mediante AI Hub Models, AI Hub Workbench y los runtimes GENIE y GENIEX_QAIRT.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito o modo de razonamiento tipo think.

## Casos de uso

- Asistente de texto en el propio terminal movil: ejecucion local con contexto de 4.096-8.192 tokens para redaccion, resumen y reescritura sin enviar datos a la nube, aprovechando la cuantizacion w4a16 para caber en memoria del telefono.
- PC con Snapdragon X Elite/X2 Elite: asistencia de escritura, correccion y generacion de texto offline integrada en aplicaciones nativas, con tasas observadas de 8,1 a 22,2 tokens/s en SBCL X para modelos de 8B cuantizados.
- Sistemas de borde industriales y de movilidad (Dragonwing IQ-8275/IQ-9075/IQ-X7181): generacion de informes y extraccion de informacion en dispositivos de campo sin conectividad, a 8-9,5 tokens/s.
- Etiquetado y clasificacion de texto asistida en dispositivos de inspeccion: uso de prompts estructurados para generar categorias y resumenes sobre registros locales.
- Prototipado de LLM en cliente con quantizacion propia: el flujo de AI Hub Models permite partir de checkpoints afinados del usuario y compilar con formas de entrada y configuracion de runtime propias.
- Evaluacion comparativa de rendimiento de hardware: la tabla de Performance Summary sirve para dimensionar el despliegue (rate de respuesta por chipset) antes de elegir dispositivo objetivo.
- Terminales de voz o texto en entornos regulados que exigen procesamiento completamente local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La ficha de Qualcomm publica unicamente la tasa de respuesta (tokens por segundo tras el primer token) con contexto de 4.096 y precision w4a16:

| Runtime | Chipset | Tokens/s |
|---|---|---|
| GENIE | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 15,08 |
| GENIE | Snapdragon 8 Elite For Galaxy Mobile | 13,72 |
| GENIE | Snapdragon X2 Elite | 22,20 |
| GENIE | Snapdragon X Elite | 8,10 |
| GENIE | Qualcomm Dragonwing IQ-8275 | 9,48 |
| GENIE | Qualcomm Dragonwing IQ-9075 | 8,13 |
| GENIE | Qualcomm Dragonwing IQ-X7181 | 8,10 |
| GENIE | Qualcomm Dragonwing Q-8750 | 13,72 |
| GENIEX_QAIRT | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 12,84 |
| GENIEX_QAIRT | Snapdragon 8 Elite For Galaxy Mobile | 11,45 |
| GENIEX_QAIRT | Snapdragon X2 Elite | 21,06 |
| GENIEX_QAIRT | Snapdragon X Elite | 10,73 |
| GENIEX_QAIRT | Qualcomm Dragonwing IQ-8275 | 9,00 |
| GENIEX_QAIRT | Qualcomm Dragonwing IQ-9075 | 8,50 |
| GENIEX_QAIRT | Qualcomm Dragonwing IQ-X7181 | 10,73 |
| GENIEX_QAIRT | Qualcomm Dragonwing Q-8750 | 11,45 |

## Requisitos de hardware

- La huella de memoria estimada no se detalla en la informacion disponible; la cuantizacion w4a16 reduce los pesos a una fraccion de los ~16 GB en FP16 del modelo base, y parte de las capas quedan en w8a16.
- Hardware objetivo oficial: Snapdragon 8 Elite y 8 Elite Gen 5 (movil), Snapdragon X Elite y X2 Elite (PC), Qualcomm Dragonwing IQ-8275, IQ-9075, IQ-X7181 y Q-8750 (borde/industrial).
- No es un despliegue tipico de GPU desarrollo: no se documentan requisitos de A100, H100 ni RTX 4090 para el artefacto de Qualcomm.
- Despliegue: runtimes GENIE (con salida de soporte proxima) y GENIEX_QAIRT; exportacion con la libreria `qualcomm/ai-hub-models` y compilacion/perfilado/evaluacion en AI Hub Workbench.
- Latencia: el time to first token se asigna a `Llama-PromptProcessor-Quantized` y el tiempo medio por token a `Llama-TokenGenerator-Quantized`; los valores concretos de TTFT no se publican en la informacion disponible.
- Tokens por segundo medidos: entre 8,10 y 22,20 en GENIE y entre 8,50 y 21,06 en GENIEX_QAIRT, con contexto de 4.096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Disponibilidad | Licencia | Rendimiento |
|---|---|---|---|---|---|
| qualcomm/Llama-v3-8B-Instruct | 8.000 M | 8.192 nativos; mediciones a 4.096 | Exportacion propia con AI Hub Models (sin pesos pre-exportados) | Llama 3 | 8,1-22,2 tokens/s en silicio Qualcomm (w4a16) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.000 M | 8.192 | Pesos safetensors publicos | Llama 3 | no disponible en la info |
| La familia Llama 3 de Meta incluye variantes de 8B con licencia identica | — | — | — | Llama 3 | — |
| Cualquier otra exportacion cuantizada a 4 bits de Llama 3 8B (p. ej. GGUF Q4_K_M) | 8.000 M | 8.192 | Dependiente del autor | Llama 3 | no disponible en la info |

No hay en la informacion disponible otros modelos de borde directamente comparables con las mismas cifras de tokens/s por chipset; cualquier comparativa seria con modelos de la misma categoria (LLM de ~8B cuantizados a 4 bits) para los cuales no se aportan datos medidos.

## Limitaciones y advertencias

- Idiomas: la ficha de Qualcomm declara soporte solo en ingles, pese a que el modelo base de Meta es multilingue; el comportamiento en castellano no esta verificado por el autor del artefacto.
- Sin pesos pre-exportados: por restricciones de licencia no se distribuyen los artefactos compilados, lo que obliga a ejecutar el flujo de exportacion y mantener el entorno de AI Hub Models.
- GENIE tiene soporte marcado para deprecacion; las nuevas integraciones deberian migrar a GENIEX_QAIRT.
- Licencia Llama 3: requiere aceptar la licencia comunitaria de Meta, ser titular de la licencia si se distribuye, y respetar la politica de uso aceptable de Meta, que prohibe expresamente, entre otras: servicios publicos y privados esenciales; administracion de justicia y procesos democraticos; reconocimiento del estado emocional; sistemas biometricos y categorizacion por caracteristicas sensibles; educacion y formacion; gestion de empleo; explotacion de vulnerabilidades; puntuacion social; fuerzas de seguridad; infraestructura critica; gestion de migracion, asilo y fronteras; policia predictiva; identificacion biometrica remota en tiempo real en espacios publicos.
- Cuantizacion: w4a16 y w8a16 introducen degradacion de calidad frente al FP16 del modelo base; podria verse mas en tareas de razonamiento o codigo. No hay datos de evalucion publicados en la informacion disponible.
- Riesgo de alucinacion y sesgo: propio de un LLM de 8B ajustado por instrucciones; no se documentan evaluaciones de sesgo ni de seguridad en la ficha.
- Contexto: las metricas se publican con 4.096 tokens; longitudes superiores hasta 8.192 no estan medidas en este repositorio.
- Uso comercial permitido bajo la licencia Llama 3 (con la excepcion de empresas con mas de 700 millones de usuarios mensuales, que requieren licencia separada de Meta segun la licencia del modelo base).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Llama-v3-8B-Instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Llama 3: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct/blob/main/LICENSE
- Codigo AI Hub Models (v0.70.0) para Llama-v3-8B-Instruct: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/llama_v3_8b_instruct
- AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Ejecutar un modelo local con GenieX: https://geniex.aihub.qualcomm.com/en/run/cli/quickstart/#run-a-local-model
- Tutorial LLM-on-Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Comunidad AI Hub (Slack): https://aihub.qualcomm.com/community/slack
- Soporte: mailto:ai-hub-support@qti.qualcomm.com
- Referencia Meta Llama 3: https://ai.meta.com/blog/meta-llama-3/
- Demo del modelo: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/llama_v3_8b_instruct/web-assets/model_demo.png
