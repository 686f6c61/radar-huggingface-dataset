# UGREENDEV/VLM-Qwen2.5-VL-7B-Instruct-T20

## Resumen

VLM-Qwen2.5-VL-7B-Instruct-T20 es una conversion a formato RKNN del modelo Qwen2.5-VL-7B-Instruct de Alibaba, publicada por UGREENDEV para su ejecucion sobre el chip NPU RK1828. No se trata de un modelo entrenado desde cero, sino de una cuantizacion y empaquetado especifico para hardware de borde (edge), orientado a inferencia de vision-lenguaje en dispositivos con acelerador NPU en lugar de GPU convencional.

El repositorio ofrece dos configuraciones de despliegue con cuantizacion w4a16 (pesos de 4 bits, activaciones de 16 bits) tanto para el codificador de vision como para el LLM, con resolucion de vision fija de 392x392 y dos variantes de longitud de contexto: 1536 tokens con KVCache en fp16 y 4096 tokens con KVCache en int4. El runtime RKNN requerido es v1.1.0 y el modelo solo es compatible con el chip RK1828.

Su relevancia radica en que permite ejecutar un VLM de 7B parametros en hardware de bajo consumo con NPU dedicada, algo que no es posible con los formatos GGUF o safetensors habituales. Es un artefacto de despliegue, no un modelo de proposito general para servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen2.5-VL-7B-Instruct (transformer con codificador de vision y LLM), convertida a RKNN |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1536 tokens (variante con KVCache fp16) o 4096 tokens (variante con KVCache int4) |
| Tipos de cuantizacion | w4a16 para vision y LLM; KVCache fp16 o int4 segun configuracion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base); se aplican tambien los terminos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (no safetensors ni GGUF), empaquetado por directorios de configuracion |
| Resolucion de vision | 392x392 |
| Nucleos NPU | 8 para vision, 8 para LLM |
| Runtime requerido | RKNN Runtime v1.1.0 |
| Chips soportados | RK1828 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-7B-Instruct, un VLM de la familia Qwen2.5 que combina un codificador de vision con un LLM transformer de 7B parametros. Sobre esa base, UGREENDEV ha realizado una conversion a RKNN con cuantizacion w4a16, fijando la entrada visual a 392x392 pixeles y ofreciendo dos configuraciones de KVCache (fp16 con 1536 tokens de contexto, o int4 con 4096 tokens). No se proporcionan datos sobre el proceso de entrenamiento del modelo base en la informacion disponible: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales introducidas por la conversion.

La innovacion principal del artefacto es el propio pipeline de conversion a RKNN: permite ejecutar el VLM completo (vision + LLM) sobre el NPU RK1828 con 8 nucleos por componente, algo orientado a dispositivos de borde con restricciones termicas y de consumo. El repositorio incluye checksums SHA-256 por configuracion para verificar la integridad de los ficheros antes del despliegue.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text) segun el pipeline declarado.
- Comprension de imagenes a resolucion fija de 392x392.
- Conversacion multi-turno (tag `conversational`).
- Razonamiento y generacion de texto heredados del modelo base Qwen2.5-VL-7B-Instruct.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, modo thinking, audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inspeccion visual en dispositivos de borde: el modelo puede analizar imagenes capturadas por camaras integradas en equipos con chip RK1828 (por ejemplo, terminales industriales o dispositivos IoT con pantalla) y generar descripciones o respuestas en lenguaje natural sin depender de la nube.
- Asistencia en movilidad o robotica ligera: con 392x392 de resolucion de vision y contexto de hasta 4096 tokens, es adecuado para tareas de navegacion asistida o reconocimiento de escenas en robots de bajo consumo que integren el NPU RK1828.
- Clasificacion y etiquetado de imagenes en linea de produccion: la cuantizacion w4a16 reduce el consumo de memoria y permite ejecutar el VLM en hardware embebido para inspeccion de calidad visual en fabrica.
- Interfaces conversacionales con entrada visual: el tag `conversational` y el pipeline image-text-to-text permiten construir asistentes que respondan a preguntas sobre imagenes mostradas en pantallas de dispositivos dedicados.
- Procesamiento de documentos escaneados en dispositivos sin GPU: con la variante de 4096 tokens de contexto y KVCache int4 se pueden procesar imagenes de documentos y extraer informacion en formato texto.
- Prototipado de aplicaciones VLM en hardware de bajo consumo: util para equipos que quieran validar flujos de vision-lenguaje antes de migrar a GPUs o servidores, aprovechando la compatibilidad con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Chip obligatorio: RK1828 (unico chip soportado). No es ejecutable en GPU convencional ni en CPU generica mediante los formatos incluidos.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar version en dispositivo con `rknn-smi -v`.
- Memoria: el repositorio completo ocupa 5.9 GB; cada configuracion se descarga por separado. La cuantizacion w4a16 reduce el peso del modelo respecto al original en fp16.
- Nucleos NPU: 8 para el codificador de vision y 8 para el LLM.
- KVCache: fp16 en la variante de 1536 tokens; int4 en la variante de 4096 tokens (menor huella de memoria a cambio de mayor contexto).
- No cabe en GPU consumer (RTX 4090, etc.) porque el formato RKNN no es compatible con CUDA; el despliegue esta restringido al NPU RK1828.
- Opciones de despliegue: exclusivamente el stack RKNN (RKNN Toolkit y RKNN Runtime). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| VLM-Qwen2.5-VL-7B-Instruct-T20 | 7B | 1536 o 4096 tokens | RKNN (w4a16) | RK1828 (NPU) | Apache 2.0 |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible en esta ficha | safetensors | GPU/CPU | Apache 2.0 |
| Otros VLM de 7B en GGUF | ~7B | variable | GGUF | CPU/GPU consumer | segun modelo |

La diferencia clave frente al modelo base es el formato y el hardware objetivo: el original se ejecuta en GPU con safetensors, mientras que esta version esta empaquetada exclusivamente para el NPU RK1828 con cuantizacion w4a16 y resolucion de vision fija. Frente a alternativas en GGUF para GPU consumer, la ventaja es el consumo reducido en hardware de borde; la desventaja es la ausencia de portabilidad y la limitacion de contexto (1536 o 4096 tokens frente a contextos mayores en el modelo base).

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en el chip RK1828 con RKNN Runtime v1.1.0; no es portable a GPU, CPU ni otros NPU.
- Resolucion de vision fija en 392x392, lo que limita el detalle en imagenes de alta resolucion.
- Contexto maximo de 4096 tokens (o 1536 en la variante fp16), insuficiente para documentos largos o conversaciones extensas.
- La cuantizacion w4a16 y la KVCache int4 pueden degradar la precision respecto al modelo base en fp16; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-VL-7B-Instruct; no hay datos especificos de la version cuantizada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingue antes de produccion.
- Licencia Apache 2.0 para el modelo base, pero se aplican adicionalmente los terminos de licencia de RKNN Toolkit y RKNN Runtime, que deben revisarse para uso comercial.
- El repositorio incluye checksums SHA-256; el despliegue debe hacerse solo tras verificar que todas las entradas muestran `OK`.
- Uso de los ficheros de una configuracion de forma conjunta: mezclar ficheros de distintas configuraciones puede provocar fallos.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/VLM-Qwen2.5-VL-7B-Instruct-T20
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Documentacion de configuracion (ingles): subdirectorio `README.md` de cada configuracion dentro del repositorio
- Documentacion de configuracion (chino): subdirectorio `README_CN.md` de cada configuracion dentro del repositorio
