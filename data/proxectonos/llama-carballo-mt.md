# proxectonos/Llama-Carballo-MT

## Resumen

Llama-Carballo-MT es un modelo de traduccion automatica neuronal desarrollado por Proxecto Nos (proxectonos) y derivado de Llama-3.1-Carballo mediante ajuste fino supervisado (SFT) de los 8.030 millones de parametros completos. Su proposito es traducir entre gallego, ingles y espanol en las cuatro direcciones (EN-GL, ES-GL, GL-EN y GL-ES), cubriendo un hueco que los modelos generalistas de traduccion suelen resolver con menor calidad en una lengua de bajos recursos como el gallego.

El modelo emplea la arquitectura transformer decoder-only de Llama 3.1, con 8.030.261.248 parametros y pesos en formato safetensors. Se distribuye bajo la licencia Llama 3.1 Community License y esta integrado con transformers, vLLM y text-generation-inference, lo que facilita su despliegue en pipelines de traduccion en produccion.

Su relevancia actual radica en que supera a los modelos secuencia-a-secuencia de Nos en 22 de 32 pruebas de frases y en las 8 pruebas de documentos, manteniendo una ventana de contexto amplia (hasta 16.384 tokens para prompt y traduccion combinados) que permite traducir articulos completos sin fragmentar el texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 16.384 tokens para prompt y traduccion combinados; maximo de 8.192 tokens generados |
| Tipos de cuantizacion | no disponible (el autor indica usar GPU compatible con bfloat16) |
| Idiomas soportados | Gallego (gl), ingles (en), espanol (es) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-Carballo, un Llama 3.1 de 8.030 millones de parametros, y se ajusta mediante SFT sobre los 8.000 millones de parametros completos. El entrenamiento consistio en una unica pasada sobre 594.776 ejemplos, aproximadamente 670 millones de tokens. Los documentos representaron el 91,7% de los tokens, y cada ejemplo cuenta en una sola direccion de traduccion.

El corpus combina textos paralelos traducidos por humanos con traducciones al ingles y al espanol generadas a partir de originales en gallego. Las fuentes incluyen Wikipedia en gallego, noticias, publicaciones oficiales, colecciones cientificas y de patrimonio cultural de Proxecto Nos, el corpus paralelo CLUVI, OpenSubtitles, charlas TED, localizacion de software, matematicas y codigo. La distribucion por direccion fue: EN-GL 206.781 ejemplos, ES-GL 90.663, GL-EN 206.326 y GL-ES 91.006. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Traduccion en cuatro direcciones: ingles a gallego, espanol a gallego, gallego a ingles y gallego a espanol.
- Traduccion de documentos completos: el script oficial admite hasta 16.384 tokens de prompt y traduccion combinados, con un maximo de 8.192 tokens generados.
- Traduccion de texto estructurado: el modelo obtiene puntuaciones altas en pruebas de documentos que contienen codigo, formulas y URL, segun los resultados publicados.
- Uso mediante plantilla de chat: el script aplica la plantilla de chat del modelo y selecciona la instruccion segun el idioma destino.
- Integracion con vLLM (version 0.32.0 en el ejemplo oficial) y con text-generation-inference.
- Capacidades en otros idiomas: no medidas segun la model card.
- Tool calling, agentes, vision, audio y modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de articulos y documentacion tecnica al gallego: el modelo puede procesar documentos completos de hasta 16.384 tokens combinados, lo que permite traducir guias y manuales sin dividirlos en fragmentos y preservar la coherencia terminologica.
- Localizacion de software: el corpus de entrenamiento incluye localizacion de software y el modelo mantiene buen rendimiento en texto estructurado (BLEU 81,0 en EN-GL estructurado y 94,4 en ES-GL estructurado), por lo que es adecuado para traducir cadenas de interfaz y archivos de recursos.
- Traduccion de noticias y contenidos editoriales: los datos de entrenamiento incluyen noticias y publicaciones oficiales, y el modelo obtiene BLEU 50,9 en EN-GL y 78,8 en ES-GL sobre el conjunto de pruebas de Nos, lo que lo hace util para redaccion periodistica.
- Traduccion de patrimonio cultural y textos cientificos: el corpus de Proxecto Nos incluye colecciones cientificas y de patrimonio cultural, lo que respalda su uso en museos, archivos y publicaciones academicas.
- Subtitulado y transcripcion de charlas: el modelo se entreno con OpenSubtitles y charlas TED, por lo que puede traducir subtitulos y transcripciones entre gallego, ingles y espanol.
- Traduccion de contenidos matematicos y con formulas: al haberse entrenado con matematicas y codigo, y al obtener BLEU 81,0 en documentos estructurados EN-GL, es adecuado para materiales educativos con expresiones matematicas.
- Servicio de traduccion en linea con vLLM: el modelo se puede desplegar con vLLM 0.32.0 en una GPU compatible con bfloat16 y exponer un endpoint compatible con la API de OpenAI, segun las etiquetas del repositorio.

## Benchmarks y rendimiento

Los resultados publicados usan SacreBLEU 2.6.0 con una referencia, mayusculas y minusculas mezcladas, tokenizacion 13a y suavizado exponencial. Llama-Carballo-MT uso decodificacion greedy; los modelos Nos usaron OpenNMT con beam size 5. La comparacion se realizo con las mismas entradas y referencias.

### Pruebas de frases: ingles y gallego

| Conjunto de prueba | Pares | Llama-Carballo-MT EN-GL | Nos EN-GL | Llama-Carballo-MT GL-EN | Nos GL-EN |
|---|---:|---:|---:|---:|---:|
| Gold 1 | 1.777 | 43,0 | 41,7 | 48,1 | 47,1 |
| Gold 2 | 1.777 | 49,0 | 51,0 | 63,9 | 61,5 |
| NOS test suite | 364 | 50,9 | 45,8 | 55,4 | 47,8 |
| Tatoeba | 1.018 | 49,5 | 52,1 | 62,2 | 75,1 |
| FLORES-200 dev | 997 | 35,8 | 34,5 | 39,8 | 38,9 |
| FLORES-200 devtest | 1.012 | 35,7 | 34,2 | 39,3 | 38,7 |
| NTREX-128 | 1.997 | 37,6 | 35,3 | 37,4 | 37,6 |
| taCon | 1.110 | 46,2 | 37,3 | 41,9 | 41,2 |

### Pruebas de frases: espanol y gallego

| Conjunto de prueba | Pares | Llama-Carballo-MT ES-GL | Nos ES-GL | Llama-Carballo-MT GL-ES | Nos GL-ES |
|---|---:|---:|---:|---:|---:|
| Gold 1 | 1.998 | 79,4 | 80,6 | 81,8 | 82,4 |
| Gold 2 | 1.998 | 43,4 | 43,3 | 50,2 | 49,0 |
| NOS test suite | 334 | 78,8 | 79,2 | 80,7 | 78,2 |
| Tatoeba | 3.131 | 70,8 | 69,6 | 79,8 | 83,0 |
| FLORES-200 dev | 997 | 22,9 | 22,0 | 25,0 | 24,2 |
| FLORES-200 devtest | 1.012 | 22,6 | 21,9 | 24,8 | 24,0 |
| NTREX-128 | 1.997 | 34,7 | 34,1 | 37,0 | 36,4 |
| taCon | 1.110 | 81,7 | 88,9 | 87,4 | 95,1 |

### Pruebas de documentos

DeepSeek-V4-Flash y Qwen3.8-Flash-Next tradujeron de forma independiente originales en gallego al ingles y al espanol. Llama-Carballo-MT y Nos tradujeron esas entradas de vuelta al gallego, y se puntuaron frente a los originales. Cada fila cubre 200 documentos, con un segmento por documento tras normalizar espacios en blanco.

| Direccion | Texto | Entrada por | Llama-Carballo-MT | Nos plain | Nos split | Nos revised split | Nos placeholders |
|---|---|---|---:|---:|---:|---:|---:|
| EN-GL | Prosa | DeepSeek | 74,0 | 62,2 | 58,7 | 59,0 | 62,8 |
| EN-GL | Prosa | Qwen | 71,8 | 59,7 | 56,4 | 56,7 | 60,4 |
| EN-GL | Estructurado | DeepSeek | 81,0 | 69,1 | 71,7 | 72,4 | 74,4 |
| EN-GL | Estructurado | Qwen | 80,4 | 68,4 | 70,9 | 71,7 | 73,6 |
| ES-GL | Prosa | DeepSeek | 94,1 | 90,0 | 88,6 | 88,8 | 90,4 |
| ES-GL | Prosa | Qwen | 93,5 | 89,1 | 87,6 | 87,9 | 89,6 |
| ES-GL | Estructurado | DeepSeek | 94,4 | 88,7 | 90,5 | 90,9 | 91,6 |
| ES-GL | Estructurado | Qwen | 93,7 | 87,9 | 89,7 | 90,1 | 90,8 |

En conjunto, el modelo supero a los modelos Nos en 22 de 32 pruebas de frases y en las 8 pruebas de documentos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8.030 millones de parametros en bfloat16, el peso del modelo ocupa aproximadamente 16 GB, por lo que se necesita una GPU con al menos esa capacidad mas margen para cache KV y overhead del runtime.
- GPU recomendadas: el autor indica usar una GPU compatible con bfloat16. Por tamano, encajan A100, H100, L40S y RTX 4090 (24 GB); las GPU consumer de 16 GB quedan justas y no hay datos publicados de cuantizacion para reducir el peso.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16; en GPU de 16 GB no hay confirmacion en la informacion disponible.
- Opciones de despliegue: vLLM (el ejemplo oficial usa vLLM 0.32.0), transformers, text-generation-inference y endpoints compatibles con la API de OpenAI; no se menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Carballo-MT | 8.030 millones | 16.384 tokens (prompt + traduccion) | BLEU 50,9 EN-GL y 78,8 ES-GL en NOS test suite; supera a Nos en 22/32 pruebas de frases y 8/8 de documentos | Llama 3.1 Community License | Hugging Face, vLLM, TGI |
| Modelos secuencia-a-secuencia de Nos | no disponible | no disponible | Inferior a Llama-Carballo-MT en la mayoria de pruebas; mejor en Tatoeba GL-EN (75,1 frente a 62,2) y taCon ES-GL (88,9 frente a 81,7) | no disponible | no disponible |
| Llama-3.1-Carballo (modelo base) | 8.030 millones | no disponible | No es un modelo de traduccion especializado; sus capacidades de traduccion no se detallan en la informacion disponible | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias

- Las capacidades en idiomas distintos del gallego, el ingles y el espanol no fueron medidas.
- El modelo se entreno con una unica pasada sobre 670 millones de tokens; el rendimiento en dominios fuera del corpus de entrenamiento no esta documentado.
- En algunas pruebas el modelo queda por debajo de los modelos Nos: Tatoeba GL-EN (62,2 frente a 75,1), taCon ES-GL (81,7 frente a 88,9), taCon GL-ES (87,4 frente a 95,1) y Gold 1 ES-GL (79,4 frente a 80,6).
- Riesgo de alucinacion en traduccion de contenido muy tecnico o fuera de dominio: no hay datos publicados sobre tasas de error.
- Licencia Llama 3.1 Community License: incluye condiciones de uso comercial y atribucion que deben revisarse antes de produccion; el repositorio incluye los archivos LICENSE y NOTICE.
- El modelo puede generar traducciones con decodificacion greedy; no se documentan estrategias de muestreo ni ajustes de temperatura recomendados.
- El contexto maximo de 8.192 tokens generados limita la traduccion de documentos muy extensos en una sola pasada.

## Enlaces

- Hugging Face: https://huggingface.co/proxectonos/Llama-Carballo-MT
- Modelo base: https://huggingface.co/proxectonos/Llama-3.1-Carballo
- Script de traduccion: ./translate.py (incluido en el repositorio)
- Licencia: ./LICENSE (Llama 3.1 Community License)
- Atribucion: ./NOTICE
- Proxecto Nos: no disponible como enlace en la informacion proporcionada
- Paper o blog: no disponible en la informacion proporcionada
