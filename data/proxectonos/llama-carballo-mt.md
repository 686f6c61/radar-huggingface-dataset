# proxectonos/Llama-Carballo-MT

## Resumen

Llama-Carballo-MT es un modelo de traduccion automatica desarrollado por Proxecto Nos (proxectonos), un proyecto gallego de tecnologias linguisticas. Se trata de un fine-tuning supervisado (SFT) sobre los 8.030 millones de parametros completos de Llama-3.1-Carballo, especializado en traducir en las cuatro direcciones entre gallego, ingles y espanol: en-gl, es-gl, gl-en y gl-es.

El modelo resuelve la necesidad de traduccion neuronal de alta calidad hacia y desde el gallego, una lengua minoritaria con representacion limitada en modelos generalistas. Frente a los modelos secuencia a secuencia (seq2seq) previos del propio Proxecto Nos, Llama-Carballo-MT obtiene mejores BLEU en 22 de 32 pruebas de frases y en las 8 pruebas de documentos, con especial ventaja en traduccion de documentos completos y textos estructurados.

Su relevancia actual radica en que combina la base de Llama 3.1 con una ventana de contexto amplia (16.384 tokens de prompt y hasta 8.192 tokens generados segun el script oficial) y soporte nativo en el ecosistema vLLM, lo que permite desplegar traduccion de documentos largos en produccion con infraestructura estandar. Los pesos completos del repositorio ocupan 32,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 (aproximadamente 8,03 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens para prompt y traduccion combinados; maximo 8.192 tokens generados (segun el script oficial) |
| Tipos de cuantizacion | no disponible (el autor recomienda bfloat16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Gallego (gl), ingles (en), espanol (es); capacidades en otros idiomas no medidas |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Llama-Carballo-MT es un transformer decoder-only de la familia Llama 3.1 con 8.030.261.248 parametros, heredado de Llama-3.1-Carballo mediante SFT sobre todos los parametros. No es un modelo MoE ni hibrido: todos los parametros participan en cada inferencia. El modelo emplea plantilla de chat y selecciona la instruccion correspondiente a la direccion de traduccion deseada.

El entrenamiento se realizo en una pasada sobre 594.776 ejemplos, aproximadamente 670 millones de tokens, con un 91,7 % de los tokens correspondientes a documentos. El corpus combina textos paralelos traducidos por humanos con traducciones al ingles y al espanol generadas a partir de originales en gallego. Las fuentes incluyen Wikipedia en gallego, noticias, publicaciones oficiales, colecciones cientificas y de patrimonio cultural de Proxecto Nos, el corpus paralelo CLUVI, OpenSubtitles, charlas TED, localizacion de software, matematicas y codigo. El desglose por direccion es el siguiente: ingles a gallego con 206.781 ejemplos, espanol a gallego con 90.663, gallego a ingles con 206.326 y gallego a espanol con 91.006. No se documenta el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Traduccion en las cuatro direcciones entre gallego, ingles y espanol (en-gl, es-gl, gl-en, gl-es).
- Traduccion de documentos largos y de texto estructurado (codigo, formulas y URL) que el script oficial gestiona con hasta 16.384 tokens de prompt y 8.192 de salida.
- Traduccion de textos de dominio variado: literatura, prensa, publicaciones oficiales, matematicas y codigo.
- Generacion de texto en el formato de chat de Llama 3.1, con plantilla propia y seleccion automatica de instruccion de idioma destino.
- Integracion con vLLM (version 0.32.0 documentada) y compatibilidad con endpoints.
- Capacidades en otros idiomas o tareas distintas de la traduccion no medidas por el autor.
- No se documentan capacidades de vision, audio, razonamiento multimodal ni tool calling especifico.

## Casos de uso

- Traduccion de documentacion tecnica al gallego: el modelo traduce especificaciones y manuales con codigo y formulas, donde su rendimiento en documentos estructurados es notablemente superior al de los bases seq2seq (BLEU 80,4-81,0 frente a 71,7-74,4 en las pruebas documentales).
- Localizacion de sitios web y articulos de prensa: traduccion en-gl y es-gl de textos largos por fragmentos, aprovechando la ventana de contexto de 16.384 tokens para mantener coherencia entre secciones.
- Traduccion de patrimonio cultural y documentacion academica: el corpus de entrenamiento incluye colecciones cientificas y de patrimonio de Proxecto Nos, lo que lo hace adecuado para textos formales y de registro culto.
- Atencion al ciudadano en gallego: traduccion de comunicaciones oficiales es-gl y gl-es con un pipeline vLLM en produccion, por su licencia y disponibilidad en infraestructura estandar.
- Subtitulado y contenidos audiovisuales: el numero de ejemplos procedentes de OpenSubtitles y charlas TED permite abordar tres idiomas con terminologia conversacional.
- Traduccion de codigo y configuraciones: la inclusion de software localization, matemáticas y codigo en el entrenamiento y los resultados en documentos estructurados permiten traducir comentarios y documentacion sin destruir bloques de codigo.
- Generacion de corpus paralelos sinteticos para entrenamiento: el propio autor genero traducciones con modelos frontera para construir las pruebas de evaluacion documental, un flujo reutilizable para aumentar datos.

## Benchmarks y rendimiento

El autor evalua con SacreBLEU 2.6.0 (una referencia, mixed case, tokenizacion 13a, suavizado exponencial) y decodificacion greedy para este modelo, frente a OpenNMT con beam size 5 para los bases seq2seq. En negrita los mejores resultados.

Pruebas de frases, ingles y gallego:

| Test set | Pares | MT EN→GL | seq2seq EN→GL | MT GL→EN | seq2seq GL→EN |
|---|---:|---:|---:|---:|---:|
| Gold 1 | 1.777 | 43,0 | 41,7 | 48,1 | 47,1 |
| Gold 2 | 1.777 | 49,0 | 51,0 | 63,9 | 61,5 |
| NOS test suite | 364 | 50,9 | 45,8 | 55,4 | 47,8 |
| Tatoeba | 1.018 | 49,5 | 52,1 | 62,2 | 75,1 |
| FLORES-200 dev | 997 | 35,8 | 34,5 | 39,8 | 38,9 |
| FLORES-200 devtest | 1.012 | 35,7 | 34,2 | 39,3 | 38,7 |
| NTREX-128 | 1.997 | 37,6 | 35,3 | 37,4 | 37,6 |
| taCon | 1.110 | 46,2 | 37,3 | 41,9 | 41,2 |

Pruebas de frases, espanol y gallego:

| Test set | Pares | MT ES→GL | seq2seq ES→GL | MT GL→ES | seq2seq GL→ES |
|---|---:|---:|---:|---:|---:|
| Gold 1 | 1.998 | 79,4 | 80,6 | 81,8 | 82,4 |
| Gold 2 | 1.998 | 43,4 | 43,3 | 50,2 | 49,0 |
| NOS test suite | 334 | 78,8 | 79,2 | 80,7 | 78,2 |
| Tatoeba | 3.131 | 70,8 | 69,6 | 79,8 | 83,0 |
| FLORES-200 dev | 997 | 22,9 | 22,0 | 25,0 | 24,2 |
| FLORES-200 devtest | 1.012 | 22,6 | 21,9 | 24,8 | 24,0 |
| NTREX-128 | 1.997 | 34,7 | 34,1 | 37,0 | 36,4 |
| taCon | 1.110 | 81,7 | 88,9 | 87,4 | 95,1 |

Pruebas de documentos (200 documentos por fila, una referencia por documento tras normalizacion de espacios; las entradas son traducciones al ingles y espanol de originales en gallego generadas por DeepSeek y Qwen):

| Direccion | Texto | Entrada | MT | seq2seq plain | split | revised split | placeholders |
|---|---|---|---:|---:|---:|---:|---:|
| EN→GL | Prosa | DeepSeek | 74,0 | 62,2 | 58,7 | 59,0 | 62,8 |
| EN→GL | Prosa | Qwen | 71,8 | 59,7 | 56,4 | 56,7 | 60,4 |
| EN→GL | Estructurado | DeepSeek | 81,0 | 69,1 | 71,7 | 72,4 | 74,4 |
| EN→GL | Estructurado | Qwen | 80,4 | 68,4 | 70,9 | 71,7 | 73,6 |
| ES→GL | Prosa | DeepSeek | 94,1 | 90,0 | 88,6 | 88,8 | 90,4 |
| ES→GL | Prosa | Qwen | 93,5 | 89,1 | 87,6 | 87,9 | 89,6 |
| ES→GL | Estructurado | DeepSeek | 94,4 | 88,7 | 90,5 | 90,9 | 91,6 |
| ES→GL | Estructurado | Qwen | 93,7 | 87,9 | 89,7 | 90,1 | 90,8 |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,06 GB solo para pesos (8,03 mil millones de parametros), mas cache KV y activaciones; en la practica se recomienda una GPU de 24 GB o mas para contexto largo.
- GPU recomendadas: A100 (40 o 80 GB), H100, L40S o L4; el autor indica explicitamente que se use una GPU compatible con bfloat16.
- En GPU de consumo: cabe en RTX 4090 (24 GB) y modelos equivalentes en bfloat16 con contexto moderado; en tarjetas de 16 GB solo con cuantizacion, aunque no se publican pesos cuantizados oficiales.
- Despliegue: vLLM 0.32.0 es la opcion documentada por el autor, junto con el script translate.py; por la libreria (transformers) y el formato safetensors es compatible con Text Generation Inference y endpoints, aunque no se documentan configuraciones para llama.cpp u Ollama.
- Con 32,1 GB de repositorio, conviene disponer de espacio en disco para descarga y de memoria agregada para cargar safetensors en bfloat16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Carballo-MT | 8,03 mil millones | 16.384 tokens (script oficial) | BLEU superior a seq2seq en 22/32 pruebas de frases y 8/8 de documentos | Llama 3.1 Community License | Hugging Face (50 descargas, 1 like) |
| Bases seq2seq del Proxecto Nos | no disponible | no disponible | Inferior en documentos (p. ej. 69,1-74,4 en EN→GL frente a 74,0-81,0 del LLM) | no disponible | no disponible |
| Llama-3.1-Carballo (base) | 8,03 mil millones | no disponible | Traduccion no medida en la ficha; es el punto de partida del SFT | Llama 3.1 Community License | Hugging Face |
| Modelos frontera usados para generar entradas (DeepSeek-V4-Flash, Qwen3.8-Flash-Next) | no disponible | no disponible | Utilizados como traductores de referencia de documentos, no como comparacion directa de calidad | no disponible | no disponible |

## Limitaciones y advertencias

- El autor solo mide capacidades en gallego, ingles y espanol; el rendimiento en otros idiomas no se ha evaluado.
- Es un modelo de traduccion especializado: no se documentan capacidades de razonamiento general, tool calling ni agentes.
- Riesgo de alucinacion en textos especializados o dominios ausentes del corpus; como cualquier LLM, puede generar contenido no presente en el original, especialmente en pasajes muy largos.
- En las pruebas Tatoeba (EN→GL y GL→ES) y taCon (ES→GL y GL→ES), los bases seq2seq obtienen BLEU superiores; en esos registros conviene validar la calidad.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial (incluida la politica de mas de 700 millones de usuarios activos mensuales y la clausula de atribucion); es imprescindible revisar LICENSE y NOTICE antes de uso en produccion.
- El script oficial limita la entrada a 16.384 tokens y la salida a 8.192; documentos mas largos deben fragmentarse.
- Los datos de descargas (50) y likes (1) sugieren un ecosistema todavia pequeno, con poco soporte comunitario o cuantizaciones publicadas.
- Los pesos ocupan 32,1 GB en el repositorio, lo que puede ser un limite en entornos con almacenamiento o ancho de banda restringidos.

## Enlaces

- Hugging Face: https://huggingface.co/proxectonos/Llama-Carballo-MT
- Modelo base: https://huggingface.co/proxectonos/Llama-3.1-Carballo
- Script de traduccion: translate.py (incluido en el repositorio)
- Licencia: LICENSE (Llama 3.1 Community License, en el repositorio)
- Atribucion: NOTICE (en el repositorio)
