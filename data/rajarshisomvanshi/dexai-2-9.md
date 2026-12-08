# rajarshisomvanshi/DexAI-2.9

## Resumen

DexAI 2.9 es un ajuste fino de instrucciones publicado por Dextora (bajo el identificador de Hugging Face `rajarshisomvanshi`) sobre el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507. Se trata de un transformer decoder-only con arquitectura de mezcla dispersa de expertos (MoE): 30.532 millones de parametros totales, de los cuales solo unos 3.300 millones se activan por token. Esto le permite ofrecer una calidad cercana a la de un modelo denso de 30B con un coste de computo por token propio de un modelo de 3B.

El modelo esta disenado como asistente conversacional de instrucciones general, con soporte declarado para ocho idiomas (ingles, chino, hindi, espanol, frances, arabe, bengali y tamil) y una ventana de contexto de 262.144 tokens. Su licencia Apache 2.0 facilita el uso comercial y la modificacion, lo que lo hace atractivo para despliegues en produccion que requieran contexto largo sin ataduras de licencia restrictivas.

La relevancia actual de DexAI 2.9 radica en la combinacion de tres factores: contexto extremadamente largo, eficiencia de inferencia gracias a la dispersion MoE y una licencia permisiva. No obstante, el modelo no cuenta con descargas ni valoraciones en el momento de redactar esta ficha, y no se han publicado resultados de benchmarks propios, por lo que su rendimiento real debe validarse empiricamente antes de adoptarlo en entornos criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla dispersa de expertos (MoE) |
| Parametros totales | 30.532.122.624 (~30,5B) |
| Parametros activos | ~3,3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bfloat16 (nativo), 8-bit, 4-bit (NF4/AWQ/GPTQ) |
| Idiomas soportados | en, zh, hi, es, fr, ar, bn, ta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (17 shards, 61,1 GB) |

## Arquitectura y entrenamiento

DexAI 2.9 emplea una arquitectura de mezcla dispersa de expertos sobre un transformer decoder-only. Consta de 48 capas, 128 expertos en total de los cuales 8 se enrutan por token, atencion con 32 cabezas de consulta y 4 cabezas KV (GQA, grouped-query attention), vocabulario de 151.936 tokens y precision nativa en bfloat16. El modelo base es Qwen3-30B-A3B-Instruct-2507, sobre el que Dextora ha realizado un ajuste fino de instrucciones.

No se dispone de informacion detallada sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. La model card unicamente indica que se trata de un modelo ajustado para instrucciones y que hereda las capacidades y sesgos del modelo base. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card menciona que el modelo incorpora un system prompt por defecto integrado en la plantilla de chat, de modo que se identifica correctamente aunque no se envie un mensaje de sistema.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas generales.
- Redaccion, edicion y resumen de documentos.
- Generacion, explicacion y depuracion de codigo.
- Razonamiento y matematicas.
- Procesamiento multilingue en ingles, hindi, chino, espanol, frances, arabe, bengali y tamil.
- Procesamiento de documentos largos de hasta 262.144 tokens.
- Soporte de conversaciones multi-turno mediante plantilla de chat.
- Compatibilidad con endpoints OpenAI a traves de vLLM y SGLang.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 262.144 tokens, manteniendo el contexto de interacciones previas sin truncar.
- Analisis de documentos legales o contractuales: permite procesar contratos completos de decenas de miles de tokens en una sola pasada y responder preguntas sobre clausulas concretas sin fragmentar el texto.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD mediante la API compatible con OpenAI que exponen vLLM o SGLang, generando y revisando codigo en distintos lenguajes.
- Resumen de documentacion tecnica extensa: adecuado para condensar manuales, informes o articulos de investigacion que superan la ventana de modelos convencionales de 8K-32K tokens.
- Asistente multilingue para mercados emergentes: su soporte de hindi, bengali y tamil lo hace util para aplicaciones de atencion al cliente o traduccion asistida en el sur de Asia, ademas de los idiomas europeos y el arabe.
- Despliegue en infraestructura modesta: con cuantizacion 4-bit cabe en una unica GPU de 24 GB (RTX 4090, L4, A10G), lo que permite ejecutar un modelo de 30B en estaciones de trabajo o entornos de desarrollo sin clúster dedicado.
- Prototipado rapido de asistentes personalizados: la posibilidad de sobrescribir el system prompt por defecto facilita crear asistentes con personalidad o restricciones especificas sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~75 GB o mas (pesos de 61 GB mas cache KV para contexto completo de 262K).
- VRAM estimada en 8-bit: ~40 GB.
- VRAM estimada en 4-bit (NF4/AWQ/GPTQ): ~24 GB.
- GPU recomendadas en bfloat16: 1x H100 80GB, 1x A100 80GB, 2x A100 40GB o 4x L4 24GB.
- GPU recomendadas en 8-bit: 1x A100 40GB, 2x L4 24GB o 2x RTX 4090.
- GPU recomendadas en 4-bit: 1x RTX 4090, 1x L4, 1x A10G o 1x RTX 3090.
- Cabe en GPU de consumo: si, en 4-bit en una RTX 4090 o RTX 3090 de 24 GB.
- Solo CPU: funciona con 64 GB o mas de RAM del sistema, pero a unos pocos tokens por segundo.
- Opciones de despliegue: transformers (>=4.51) con accelerate y bitsandbytes, vLLM (con tensor-parallel), SGLang, y API compatible con OpenAI en el puerto 8000.
- Multi-GPU: soportado con `device_map="auto"`.
- Latencia y throughput: no se publican cifras concretas; la model card indica que el throughput es mucho mayor que el de un modelo denso de 30B gracias a los ~3,3B parametros activos por token, pero todos los 30,5B deben residir en memoria.
- Driver recomendado: CUDA 12.1 o superior.
- Espacio en disco: ~65 GB libres para la descarga.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DexAI 2.9 | 30,5B / ~3,3B (MoE) | 262.144 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507 (base) | 30,5B / ~3,3B (MoE) | 262.144 (segun modelo base) | Apache 2.0 | Hugging Face |
| Modelos densos de ~30B (p. ej. familia Qwen3) | ~30B / 30B | variable | variable | Hugging Face |

La comparativa se limita al modelo base y a la categoria de modelos densos de tamano similar, ya que no se dispone de datos de rendimiento de DexAI 2.9 que permitan una comparacion cuantitativa con alternativas concretas. No se han publicado benchmarks propios del ajuste fino.

## Limitaciones y advertencias

- Puede producir informacion inexacta o fabricada; es necesario verificar cualquier dato importante.
- No es adecuado para decisiones medicas, legales o financieras sin revision humana.
- El conocimiento esta fijado en el momento del entrenamiento; no tiene acceso a internet en vivo.
- Hereda las capacidades, sesgos y limitaciones del modelo base Qwen3-30B-A3B-Instruct-2507.
- Todos los 30,5B parametros deben caber en memoria aunque solo se activen ~3,3B por token, lo que limita el despliegue en hardware modesto.
- El contexto completo de 262K consume una cantidad elevada de VRAM para la cache KV; se recomienda reducir `--max-model-len` en produccion.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que puede limitar su uso en flujos automatizados complejos.
- El modelo no cuenta con descargas ni valoraciones en Hugging Face en el momento de redactar esta ficha, lo que reduce la evidencia empirica disponible sobre su calidad.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base y de los datos de ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/rajarshisomvanshi/DexAI-2.9
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
