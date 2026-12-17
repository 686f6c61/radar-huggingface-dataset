# UGREENDEV/RK182X-VLM-Qwen2.5-VL-3B-Instruct

## Resumen

RK182X-VLM-Qwen2.5-VL-3B-Instruct es una conversion a formato RKNN del modelo multimodal Qwen/Qwen2.5-VL-3B-Instruct, publicada por UGREENDEV. El objetivo no es ofrecer una nueva arquitectura, sino un paquete listo para ejecutar inferencia de vision-lenguaje sobre el NPU Rockchip RK1828, con cuantizacion w4a16 en la torre de vision y en el LLM, y con dos perfiles de contexto y KVCache.

El repositorio incluye dos configuraciones: una con contexto de 15.360 tokens y KVCache en fp16, y otra con contexto de 36.864 tokens y KVCache en int4. Ambas emplean 8 nucleos NPU para la parte de vision y 8 para el LLM, y fijan la resolucion de entrada de imagen en 392x392. El runtime RKNN requerido es v1.1.0.

Su relevancia es practica: permite desplegar un VLM de 3B parametros sobre hardware Rockchip de borde (RK1828), un escenario donde las alternativas en formato GGUF o safetensors no son directamente ejecutables en el NPU. El repo ocupa 3,1 GB y se distribuye bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) de Qwen2.5-VL, compilado a RKNN |
| Parametros totales | 3B (modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 15.360 tokens (perfil fp16 KVCache) o 36.864 tokens (perfil int4 KVCache) |
| Tipos de cuantizacion | w4a16 (vision y LLM); KVCache fp16 o int4 segun perfil |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); tags del repo incluyen gguf |
| Resolucion de vision | 392x392 |
| Nucleos NPU | 8 (vision) + 8 (LLM) |
| Chips soportados | RK1828 |
| Runtime requerido | RKNN Runtime v1.1.0 |
| Tamano del repo | 3,1 GB |

## Arquitectura y entrenamiento

Se trata de una conversion cuantizada del modelo Qwen2.5-VL-3B-Instruct: un transformer multimodal con torre de vision y LLM acoplados, en el que la imagen se procesa a 392x392 y se proyecta al espacio del modelo de lenguaje. La conversion aplica cuantizacion w4a16 (pesos en 4 bits, activaciones en 16 bits) tanto a la torre de vision como al LLM, y compila el grafo para el NPU RK1828 con 8 nucleos asignados a cada componente.

No se dispone de informacion sobre el proceso de entrenamiento en esta ficha: el autor no documenta datos de preentrenamiento, tokens, RLHF/DPO ni innovaciones de decodificacion. Toda la informacion de entrenamiento corresponde al modelo base Qwen2.5-VL-3B-Instruct, no detallada aqui. La innovacion tecnica del repo es la propia conversion RKNN y la doble configuracion de contexto/KVCache para equilibrar memoria y ventana de atencion.

## Capacidades

- Generacion de texto e image-text-to-text: el pipeline declarado es image-text-to-text, con soporte conversacional.
- Comprension de imagenes a resolucion fija 392x392.
- Razonamiento multimodal y respuesta a preguntas sobre imagenes (heredado del modelo base).
- Soporte conversacional multi-turno, limitado por la ventana de contexto configurada (15k o 36k tokens).
- Capacidades de codigo, matematicas y tool calling: no documentadas en la informacion disponible para esta conversion; se heredarian del modelo base, pero no se verifican en el repo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio o video: no disponibles.

## Casos de uso

- Inspeccion visual en dispositivos de borde: el modelo se ejecuta en NPU RK1828 con cuantizacion w4a16, adecuado para camaras o dispositivos industriales que describen escenas o detectan objetos sin depender de la nube.
- Asistencia a personas con discapacidad visual: un dispositivo con RK1828 puede describir imagenes capturadas en tiempo real gracias a la ventana de contexto de 15k-36k tokens para mantener el hilo de la conversacion.
- Control de calidad en linea de produccion: analisis de imagenes de 392x392 de piezas o etiquetas, con inferencia local de baja latencia y sin envio de datos a servidores externos.
- Digitalizacion de documentos y formularios: extraccion de texto y estructura de imagenes de documentos escaneados, con conversaciones multi-turno para refinar la extraccion.
- Asistentes de venta o atencion en tienda: terminales con RK1828 que responden preguntas sobre productos a partir de fotos, manteniendo contexto de la conversacion.
- Prototipado de aplicaciones VLM en hardware Rockchip: validacion de pipelines de vision-lenguaje antes de portar a produccion, usando los perfiles de 15k o 36k tokens segun la memoria disponible.
- Robotica educativa o domotica: interpretacion de imagenes de sensores y camaras con respuestas en lenguaje natural en un dispositivo autonomo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Chip objetivo: Rockchip RK1828 con NPU; no se ejecuta en GPU convencional sin reconversion.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar con `rknn-smi -v` antes de ejecutar.
- Nucleos NPU: 8 para vision y 8 para LLM.
- Memoria: el repo ocupa 3,1 GB; el perfil de 15k tokens usa KVCache fp16 y el de 36k usa KVCache int4, lo que reduce el consumo de memoria a cambio de precision.
- Resolucion de vision fija: 392x392.
- Despliegue: mediante RKNN Runtime en el dispositivo RK1828; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; el formato RKNN esta orientado al NPU Rockchip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK182X-VLM-Qwen2.5-VL-3B-Instruct (este) | 3B | 15k / 36k tokens | RKNN | Apache-2.0 | NPU RK1828 |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | safetensors | Apache-2.0 | GPU / CPU |
| Otros VLM de 3B en GGUF | no disponible | no disponible | GGUF | variable | CPU / GPU |

La comparativa se limita al modelo base y a formatos genericos, ya que no se dispone de datos de benchmarks ni de otros repositorios RKNN comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo es ejecutable en chips RK1828 con RKNN Runtime v1.1.0; no es un checkpoint generico utilizable en PyTorch, vLLM o llama.cpp.
- La resolucion de vision esta fijada en 392x392, lo que limita el detalle en imagenes de alta resolucion.
- La cuantizacion w4a16 y, en el perfil de 36k, la KVCache int4 pueden degradar la precision frente al modelo base en fp16/bf16.
- Los archivos de una configuracion deben usarse conjuntamente; mezclar configuraciones no esta soportado.
- Verificar la integridad con SHA256SUMS antes de desplegar.
- Riesgo de alucinacion inherente a los VLM de 3B, no cuantificado en la informacion disponible.
- Sesgos conocidos e idiomas soportados: no disponibles.
- Licencia Apache-2.0 para el modelo base, pero los terminos de RKNN Toolkit y RKNN Runtime tambien aplican y deben revisarse para uso comercial.
- No hay datos de latencia, throughput ni benchmarks publicados para esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-Qwen2.5-VL-3B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Documentacion de configuracion (ingles): Qwen2.5-VL-3B-Instruct-392x392-w4a16-8-15360/README.md y Qwen2.5-VL-3B-Instruct-392x392-w4a16-8-36864-kv-int4/README.md dentro del repositorio
- Documentacion de configuracion (chino): README_CN.md en cada subdirectorio de configuracion
