# qualcomm/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado originalmente por Alibaba Cloud (serie Qwen3.5) y redistribuido por Qualcomm en una version optimizada para dispositivos con chipset Snapdragon y Dragonwing. El repositorio de Qualcomm no contiene los pesos originales sin procesar, sino artefactos pre-exportados y compilados mediante Qualcomm AI Hub Workbench para su despliegue en el runtime GenieX (basado en llama.cpp), orientado a inferencia en el dispositivo (on-device) en moviles, portatiles ARM y plataformas IoT.

El modelo emplea una arquitectura hibrida que combina atencion lineal Gated DeltaNet con atencion completa con compuertas cada cuarta capa, junto con MLPs SwiGLU. Esta combinacion reduce el coste computacional y de memoria frente a un transformer de atencion completa equivalente, lo que resulta especialmente relevante para despliegue en hardware con recursos limitados. Segun la model card, soporta mas de 100 idiomas y dialectos y esta etiquetado tanto como LLM como VLM, aunque la informacion disponible no detalla las capacidades de vision.

Su relevancia actual radica en que ofrece una via practica para ejecutar un modelo de 4B en telefonos y portatiles ARM con cuantizacion q4_0, alcanzando entre 7 y 34 tokens por segundo segun el chipset y la longitud de contexto. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + atencion completa con compuertas cada 4a capa, MLPs SwiGLU |
| Parametros totales | 4B (segun denominacion del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluada hasta 4096 tokens en las metricas publicadas; longitud maxima no disponible |
| Tipos de cuantizacion | q4_0 (pre-exportado); otras configuraciones no disponibles |
| Idiomas soportados | 100+ idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos pre-exportados para GenieX/llama.cpp (GGUF q4_0); pesos PyTorch originales en el repo de Qwen |

## Arquitectura y entrenamiento

La arquitectura es un hibrido entre atencion lineal Gated DeltaNet y atencion completa con compuertas aplicada cada cuarta capa, con MLPs de tipo SwiGLU. Este diseno reduce el coste cuadratico de la atencion completa en la mayoria de las capas, manteniendo periodicamente capas de atencion completa para preservar la calidad en tareas que requieren recuperacion precisa de contexto. La model card indica que Qwen3.5 mejora el razonamiento y el seguimiento de instrucciones respecto a Qwen3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o modos de razonamiento extendido. El repositorio de Qualcomm se limita a describir el proceso de exportacion y compilacion mediante Qualcomm AI Hub Models (v0.69.0), que permite personalizar pesos, formas de entrada y configuraciones de dispositivo y runtime.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, con mejoras declaradas frente a Qwen3 en razonamiento y adherencia a instrucciones.
- Capacidades multilingues: mas de 100 idiomas y dialectos segun la model card.
- Etiquetado como VLM en los tags del repositorio, aunque la informacion disponible no describe tareas de vision concretas.
- Ejecucion on-device en chipsets Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon X2 Elite, Snapdragon X Elite, Dragonwing IQ-9075, IQ-X7181 y Q-8750.
- Compatibilidad con el runtime GenieX (GENIEX_LLAMACPP) para despliegue en dispositivo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en movil: el modelo puede ejecutarse completamente en el dispositivo con cuantizacion q4_0, evitando el envio de datos a la nube y reduciendo la latencia de red. En Snapdragon X2 Elite alcanza hasta 33 tokens/s con contexto de 512 tokens.
- Resumen y redaccion offline en portatiles ARM: con 22-30 tokens/s en Snapdragon X Elite y X2 Elite a 4096 tokens de contexto, es viable procesar documentos locales sin conexion.
- Traduccion y atencion multilingue en el dispositivo: el soporte declarado de mas de 100 idiomas permite integrar traduccion y respuestas multilingues en aplicaciones moviles sin depender de APIs externas.
- Procesamiento de lenguaje natural en plataformas IoT y edge industrial: los chipsets Dragonwing (IQ-9075, IQ-X7181, Q-8750) estan orientados a entornos industriales; el modelo ofrece entre 7 y 26 tokens/s segun configuracion, suficiente para interfaces de voz o texto en campo.
- Prototipado de aplicaciones de IA generativa con Qualcomm AI Hub: el flujo de exportacion permite recompilar el modelo con pesos ajustados (fine-tuned) y formas de entrada personalizadas para evaluar en dispositivos reales antes de pasar a produccion.
- Clasificacion y extraccion de informacion en aplicaciones de accesibilidad: un modelo de 4B ejecutandose localmente puede generar descripciones, resumenes o respuestas a consultas sobre contenido del usuario sin salir del dispositivo, lo que resulta adecuado por privacidad.
- Integracion en pipelines de CI para validacion de rendimiento: Qualcomm AI Hub Workbench permite compilar, perfilar y evaluar el modelo de forma automatizada en dispositivos alojados, util para medir regresiones de latencia entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye metricas de rendimiento de inferencia (Response Rate en tokens por segundo) con runtime GENIEX_LLAMACPP y precision q4_0:

| Chipset | Contexto | Tokens/s (rango observado) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy | 512 | 18,3 - 23,2 |
| Snapdragon 8 Elite Gen 5 for Galaxy | 4096 | 13,7 - 21,9 |
| Snapdragon 8 Elite for Galaxy | 512 | 17,8 - 20,5 |
| Snapdragon 8 Elite for Galaxy | 4096 | 12,0 - 18,9 |
| Snapdragon X2 Elite | 512 | 26,7 - 33,8 |
| Snapdragon X2 Elite | 4096 | 25,0 - 30,6 |
| Snapdragon X Elite | 512 | 16,6 - 25,7 |
| Snapdragon X Elite | 4096 | 13,6 - 22,9 |
| Dragonwing IQ-9075 | 512 | 7,0 - 15,2 |
| Dragonwing IQ-9075 | 4096 | 11,0 |
| Dragonwing IQ-X7181 | 512 | 16,6 - 25,7 |
| Dragonwing Q-8750 | 512 | 17,8 - 20,5 |

## Requisitos de hardware

- VRAM/memoria estimada: con cuantizacion q4_0, un modelo de 4B ocupa aproximadamente 2,5-3 GB de pesos, mas overhead de contexto KV; la memoria total estimada ronda los 3-4 GB para contexto de 4096 tokens.
- GPU de escritorio: no se publican metricas para A100, H100 ni RTX 4090 en la informacion disponible. Un modelo de 4B en q4_0 cabe en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3060 en adelante), aunque no hay datos oficiales de rendimiento en esas plataformas.
- Dispositivos objetivo oficiales: Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Dragonwing IQ-9075, IQ-X7181 y Q-8750.
- Opciones de despliegue: GenieX con runtime GENIEX_LLAMACPP (recomendado por Qualcomm); el artefacto GGUF q4_0 enlazado desde el repositorio de unsloth es compatible con llama.cpp y, por extension, con herramientas que lo consuman. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: 7-34 tokens/s segun chipset y contexto, con q4_0 y GENIEX_LLAMACPP (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B (Qualcomm) | 4B | Evaluado hasta 4096 | Apache 2.0 | Hugging Face (qualcomm/Qwen3.5-4B) | Optimizado para Snapdragon/Dragonwing via GenieX |
| Qwen3.5-4B (Alibaba) | 4B | No disponible | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-4B) | Version de referencia sin optimizar para dispositivo |
| Qwen3.5-4B-GGUF (unsloth) | 4B | No disponible | Apache 2.0 | Hugging Face (unsloth/Qwen3.5-4B-GGUF) | Pesos GGUF genericos; el q4_0 es el enlazado por Qualcomm |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad con alternativas de la misma categoria (por ejemplo, otros modelos de 3-4B). La comparativa se limita a disponibilidad, licencia y empaquetado.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad en la informacion disponible, por lo que no es posible verificar el rendimiento en razonamiento, codigo o matematicas frente a modelos comparables.
- La model card no detalla sesgos conocidos ni tasas de alucinacion; cualquier evaluacion en produccion deberia incluir pruebas propias.
- Las metricas de rendimiento publicadas solo cubren contexto de 512 y 4096 tokens con q4_0; no hay datos sobre contextos mayores ni sobre otras precisiones.
- La cuantizacion q4_0 puede degradar la calidad respecto a los pesos originales en precision completa; no se documenta la perdida de calidad asociada.
- El repositorio de Qualcomm no contiene los pesos originales en safetensors ni documenta el proceso de entrenamiento; para fine-tuning o investigacion conviene partir del repositorio de Alibaba (Qwen/Qwen3.5-4B).
- El despliegue esta orientado a chipsets Qualcomm y al runtime GenieX; el soporte en otras plataformas depende del GGUF generico y no esta validado oficialmente por Qualcomm.
- Aunque el repositorio esta etiquetado como VLM, no se documentan capacidades de vision ni entradas multimodales; debe tratarse como no confirmado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes de Qualcomm AI Hub Models y del runtime GenieX, que pueden tener terminos propios.
- El modelo se creo y actualizo el 16 de diciembre de 2026 segun los metadatos, con 0 descargas y 0 likes en el momento de la consulta; la adopcion comunitaria es todavia inexistente.

## Enlaces

- Repositorio Hugging Face (Qualcomm): https://huggingface.co/qualcomm/Qwen3.5-4B
- Repositorio Hugging Face (Alibaba, referencia): https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos GGUF q4_0 (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/resolve/main/Qwen3.5-4B-Q4_0.gguf
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/qwen3_5_4b
- Ficha en Qualcomm AI Hub: https://aihub.qualcomm.com/models/qwen3_5_4b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Web de Qualcomm: https://www.qualcomm.com/
