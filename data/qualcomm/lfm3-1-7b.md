# qualcomm/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de 1.700 millones de parametros de la familia LFM3 de Liquid AI, orientado a inferencia en dispositivo (on-device) con baja latencia. Qualcomm publica en este repositorio la exportacion del modelo optimizada para ejecutarse en chipsets Snapdragon y Dragonwing mediante su runtime GenieX basado en llama.cpp, con pesos cuantizados en Q4_0 y soporte de contextos de 512 y 4096 tokens.

El modelo esta afinado para seguimiento de instrucciones, chat y uso de herramientas, lo que lo convierte en candidato para asistentes locales en movil, PC con Snapdragon o dispositivos embebidos donde no es viable depender de la nube. Qualcomm reporta tasas de generacion de entre 35 y 86 tokens por segundo segun el chipset, un rango util para interacciones conversacionales en tiempo real.

Su relevancia actual radica en la combinacion de tamano contenido (1,7B), arquitectura hibrida reportada por el autor y un pipeline de compilacion reproducible (Qualcomm AI Hub Models) que permite reexportar checkpoints ajustados. La informacion publicada no detalla la arquitectura interna, los datos de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida segun el autor (Liquid AI); detalles internos no disponibles |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en las pruebas publicadas (tambien evaluado con 512) |
| Tipos de cuantizacion | Q4_0 (formato llama.cpp); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | other (terminos no detallados en la informacion disponible) |
| Formato de pesos | PyTorch (repositorio base) y GGUF QAD Q4_0 preexportado |

## Arquitectura y entrenamiento

Liquid AI describe LFM3 como una familia de modelos de lenguaje hibridos disenada para despliegue en dispositivo con alta calidad y velocidad. En esta ficha se dispone unicamente de la designacion "hibrida" y del tamano de 1,7B; no se publican detalles sobre la mezcla de capas (attention completa, attention lineal u otras), el numero de capas, la dimension del modelo ni la ventana maxima nativa.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento. El autor indica que la variante de 1,7B esta ajustada para seguimiento de instrucciones, chat y uso de herramientas. La innovacion destacable de este repositorio no es arquitectonica sino de despliegue: pesos preexportados y compilados con Qualcomm AI Hub Workbench para runtimes GenieX (llama.cpp) sobre chipsets Snapdragon y Dragonwing, con la posibilidad de reexportar checkpoints propios mediante la libreria `ai-hub-models`.

## Capacidades

- Generacion de texto en modo chat y seguimiento de instrucciones, segun la model card.
- Uso de herramientas (tool use) declarado por el autor; el detalle del formato no se especifica.
- Conversaciones multiturno con ventanas de 512 y 4096 tokens en las pruebas publicadas.
- Ejecucion local en dispositivo sin conexion a la nube mediante GenieX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento extendido, vision, audio o modo "thinking": no disponibles; la model card no las menciona.
- Ajuste fino y reexportacion con pesos personalizados mediante la libreria de Qualcomm AI Hub Models.

## Casos de uso

- Asistente conversacional en movil: el modelo puede gestionar chat multiturno con hasta 4096 tokens de contexto a 35-58 tokens/s en Snapdragon 8 Elite, lo que permite respuestas fluidas sin salir del dispositivo.
- Autocompletado y redaccion en PC con Snapdragon: en Snapdragon X2 Elite alcanza 60-86 tokens/s con contexto de 4096, adecuado para correccion y generacion de texto dentro de aplicaciones de escritorio.
- Agentes locales con uso de herramientas: el ajuste declarado para tool use permite encadenar llamadas a funciones del sistema (calendario, archivos, APIs locales) en flujos de varios pasos.
- Asistentes en dispositivos industriales o IoT: en Dragonwing IQ-8275 e IQ-X7181 se obtienen entre 6 y 64 tokens/s, suficiente para comandos de voz, resumenes de registros y consultas de estado en entornos sin conectividad.
- Clasificacion y extraccion de informacion en local: para etiquetado de tickets, resumenes de correos o extraccion de campos estructurados donde la privacidad exige no enviar datos a la nube.
- Prototipado de aplicaciones edge con arquitectura hibrida: util para equipos que quieren evaluar el rendimiento real de LFM3 en hardware Qualcomm antes de integrarlo en producto, usando la exportacion con formas de entrada personalizadas.
- Base para ajuste fino de dominio: al depender de la implementacion de LiquidAI, se puede partir de un checkpoint propio y recompilar con `ai-hub-models` para el chipset objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de velocidad de respuesta ("Response Rate", tokens por segundo) medidas con el runtime GENIEX_LLAMACPP y precision Q4_0. Se muestran los rangos agregados por chipset:

| Chipset | Contexto | Tokens/s (rango observado, 3 medidas) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 512 | 44,1 - 58,0 |
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 4096 | 39,9 - 52,4 |
| Snapdragon 8 Elite for Galaxy Mobile | 512 | 44,4 - 53,9 |
| Snapdragon 8 Elite for Galaxy Mobile | 4096 | 37,1 - 46,3 |
| Snapdragon X2 Elite | 512 | 65,1 - 86,1 |
| Snapdragon X2 Elite | 4096 | 60,7 - 72,6 |
| Snapdragon X Elite | 512 | 38,3 - 64,0 |
| Snapdragon X Elite | 4096 | 35,5 - 62,7 |
| Dragonwing IQ-8275 | 512 | 7,4 - 34,8 |
| Dragonwing IQ-8275 | 4096 | 6,8 - 30,8 |
| Dragonwing IQ-X7181 | 512 | 38,3 - 64,0 |
| Dragonwing Q-8750 | 512 | 44,4 - 53,9 |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,0-1,2 GB para los pesos en Q4_0 (1,7B a 4 bits mas cabeceras y overhead), no disponible de forma oficial en la model card.
- Chipsets objetivo recomendados: Snapdragon 8 Elite y 8 Elite Gen 5 (movil), Snapdragon X Elite y X2 Elite (PC), Dragonwing IQ-8275, IQ-X7181 y Q-8750 (embebido/industrial). Todos usan el runtime GENIEX_LLAMACPP con Q4_0.
- Ejecucion en GPU consumidora: no hay datos publicados para RTX 4090, A100 u H100; al estar empaquetado para llama.cpp, puede ser ejecutable con builds GGUF estandar, pero se desconoce el rendimiento.
- Opciones de despliegue: GenieX (quickstart oficial de Qualcomm), llama.cpp mediante el GGUF Q4_0 publicado por LiquidAI, y compilacion con Qualcomm AI Hub Models (`ai-hub-models` v0.70.0) y Qualcomm AI Hub Workbench.
- Latencia/throughput: 35-86 tokens/s en Snapdragon X2 Elite y 8 Elite segun contexto; 6-35 tokens/s en Dragonwing IQ-8275. No se publica latencia al primer token ni uso de memoria real.
- Se necesita una cuenta de Qualcomm (myaccount.qualcomm.com) para ejecutar los modelos en dispositivos hospedados de AI Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Despliegue | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B (Qualcomm) | 1,7B | 4096 | other | GGUF Q4_0, GenieX, AI Hub | Optimizado para Snapdragon/Dragonwing; velocidad medida en movil y PC ARM |
| LFM3-1.7B (LiquidAI) | 1,7B | no disponible | no disponible | Checkpoint original, GGUF | Repositorio base del que deriva esta exportacion |
| Otros LLM de ~1,7B (p. ej. familia Qwen 1.5B/1.8B, Llama 3.2 1B) | 1-2B | no disponible | no disponible | GGUF/llama.cpp | Comparacion cualitativa: misma clase de tamano para on-device, pero sin datos de benchmark en la informacion disponible |

No se han proporcionado datos de benchmarks comparativos en la informacion disponible, por lo que no es posible comparar calidad de forma cuantitativa con modelos de la misma categoria. La unica ventaja verificable documentada es la optimizacion especifica para chipsets Qualcomm con metricas de throughput publicadas.

## Limitaciones y advertencias

- No se detalla la licencia "other": es imprescindible revisar los terminos del autor (LiquidAI) antes de usar el modelo en produccion o de forma comercial; la informacion disponible no aclara las restricciones.
- No hay benchmarks de calidad publicados, por lo que el rendimiento en razonamiento, codigo o matematicas es desconocido y debe validarse con evaluaciones propias.
- No se especifican los idiomas soportados; el contenido generado en castellano puede degradarse sin validacion previa.
- Riesgo de alucinacion habitual en modelos de 1,7B; para tareas facticas se recomienda verificacion externa o RAG.
- El contexto documentado se limita a 4096 tokens en las pruebas; no hay evidencia de ventanas mayores.
- Las metricas de velocidad corresponden a tres ejecuciones por configuracion y no se informa de latencia de primer token, uso de memoria real ni variabilidad.
- El requisito de cuenta Qualcomm para AI Hub y de herramientas propietarias (GenieX, AI Hub Workbench) puede condicionar la portabilidad del flujo de despliegue.
- La descarga desde Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta; el repositorio es reciente (creado en noviembre de 2026) y puede cambiar.
- No se indica si el modelo incorpora filtros de seguridad, ni el comportamiento ante prompts maliciosos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/LFM3-1.7B
- Repositorio base de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF Q4_0 preexportado: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/resolve/main/LFM3-1.7B-QAD-Q4_0.gguf
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/lfm3_1_7b
- Qualcomm AI Hub Models en GitHub: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/lfm3_1_7b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
- Web de Qualcomm: https://www.qualcomm.com/
