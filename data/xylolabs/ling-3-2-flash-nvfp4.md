# Xylolabs/Ling-3.2-flash-NVFP4

## Resumen

Ling-3.2-flash-NVFP4 es una version cuantizada a NVFP4 (FP4 E2M1 con grupos de 16) del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por Xylolabs. Se trata de un modelo de tipo MoE (Mixture of Experts) con arquitectura `bailing_moe_v3_vl`, orientado a tareas de image-text-to-text, es decir, generacion de texto condicionada por imagenes. La cuantizacion se ha realizado con OBS/GPTQ sobre las proyecciones de los expertos enrutados (capas 4 a 71 y capa MTP 72), manteniendo en BF16 el codificador de vision, el proyector, las capas densas 0 a 3, atencion, expertos compartidos, routers, normas, embeddings y `lm_head`.

El paquete ocupa 346,44 GB repartidos en 71 shards de safetensors, lo que refleja un modelo base de gran escala. La relevancia de esta publicacion radica en que ofrece una alternativa cuantizada a 4 bits con precision medida frente al checkpoint FP8 original deconvolucionado a BF16, con perdidas de KL bajas (0,035 de KL media en W4A16 y 0,065 en W4A4) y una tasa de acierto top-1 superior al 93 % en los conjuntos evaluados. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3_vl` (MoE multimodal, vision + texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16), esquema `nvfp4-pack-quantized` de `compressed-tensors`; pesos en BF16 para capas no cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (71 shards, 346,44 GB) + `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE multimodal denominada `bailing_moe_v3_vl`, con un codificador de vision y un proyector que alimentan a un transformer de lenguaje con expertos enrutados. La cuantizacion de Xylolabs actua sobre las proyecciones de los expertos enrutados de las capas 4 a 71 y sobre la capa MTP (multi-token prediction) 72, aplicando GPTQ con observacion (OBS) para obtener pesos NVFP4 en configuracion W4A16 y W4A4. El resto de componentes (333 tensores del codificador de vision y proyector, capas densas 0 a 3, modulos de atencion, expertos compartidos, routers, normas, embeddings y `lm_head`) permanecen en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta publicacion se limita a describir el proceso de cuantizacion y remite a la model card original de inclusionAI/Ling-3.2-flash para los detalles de entrenamiento.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes como entrada junto con texto.
- Razonamiento y generacion de texto conversacional (tag `conversational`).
- Soporte de arquitectura MoE con expertos enrutados y capa MTP (multi-token prediction) en el modelo base.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking: no disponible.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto con una pregunta en texto y generar una respuesta descriptiva, gracias a su pipeline image-text-to-text.
- Asistentes conversacionales multimodales: integrado en un chatbot que recibe imagenes del usuario (por ejemplo, fotos de productos o incidencias) y mantiene una conversacion multi-turno.
- Extraccion de informacion estructurada a partir de imagenes: descripcion de tablas, graficos o formularios en texto plano para su posterior procesamiento en pipelines de datos.
- Despliegue en infraestructura con GPU NVIDIA de ultima generacion: al estar cuantizado en NVFP4, esta pensado para servirse en hardware que soporte FP4 (por ejemplo, H200 en evaluacion), reduciendo el ancho de banda de memoria frente a BF16.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de NVFP4 frente al checkpoint FP8/BF16 original en tareas de generacion de texto y chat.
- Investigacion en modelos MoE multimodales: permite experimentar con un MoE de gran escala cuantizado a 4 bits sin necesidad de cargar los pesos en BF16 completos.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la cuantizacion NVFP4 de Xylolabs con una cuantizacion RTN NVFP4 del mismo tamano, frente al checkpoint FP8 original deconvolucionado a BF16. Las metricas son KL y top-1 en WikiText-2, chat y texto held-out, medidas en NVIDIA H200 con `transformers` y emulacion software de W4A4 en SM90.

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 346,44 GB | 0,050570 | 94,22 % | 0,022749 | 94,79 % | 0,031596 | 93,62 % | 0,034972 | 40/40 (33/33 + 7/7) |
| Xylolabs NVFP4 (W4A4) | 346,44 GB | 0,098348 | 91,97 % | 0,038394 | 93,67 % | 0,058078 | 91,32 % | 0,064940 | 40/40 (33/33 + 7/7) |
| RTN NVFP4 (W4A16) mismo tamano | 346,44 GB | 0,058840 | 93,81 % | 0,030728 | 93,99 % | 0,037964 | 93,26 % | 0,042511 | no disponible |
| RTN NVFP4 (W4A4) mismo tamano | 346,44 GB | 0,107260 | 91,63 % | 0,045659 | 92,23 % | 0,060534 | 91,14 % | 0,071151 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 346,44 GB en safetensors; cargar el modelo completo requiere al menos esa cantidad de memoria, aunque la model card indica que se pueden hacer streaming de shards de expertos desde RAM del host.
- GPU recomendadas: NVIDIA H200 (usada en la evaluacion de la model card). No se especifican otras GPU.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del checkpoint (346 GB) no cabe en GPU de consumo convencionales.
- Opciones de despliegue: `transformers` con `compressed-tensors` (libreria declarada). Existe una version GGUF publicada por el mismo autor, lo que abre la puerta a llama.cpp, aunque no se detalla en la informacion disponible.
- Latencia y throughput: no disponibles. La model card menciona emulacion software de W4A4 en SM90, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-flash-NVFP4 | no disponible | no disponible | Mean KL 0,035 (W4A16) / 0,065 (W4A4) | MIT | Hugging Face |
| inclusionAI/Ling-3.2-flash (base) | no disponible | no disponible | Referencia FP8/BF16 | no disponible | Hugging Face |
| Xylolabs/Ling-3.2-flash-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| RTN NVFP4 mismo tamano | no disponible | no disponible | Mean KL 0,043 (W4A16) / 0,071 (W4A4) | no disponible | Referencia en la model card |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: el Mean KL de 0,035 (W4A16) y 0,065 (W4A4) frente al checkpoint FP8/BF16 debe tenerse en cuenta en tareas sensibles a la exactitud.
- W4A4 requiere emulacion software en SM90 segun la model card, lo que puede afectar al rendimiento real en ese hardware.
- No se listan idiomas soportados; no se puede garantizar cobertura multilingue.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- El modelo base es de inclusionAI; las restricciones de uso comercial dependen de la licencia MIT declarada en este repo y de las condiciones del modelo base, que no se detallan.
- El tamano del checkpoint (346,44 GB) limita el despliegue a infraestructura de alta capacidad; la model card menciona streaming de expertos desde RAM del host como mitigacion.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar de forma directa con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revision del modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Version GGUF: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark (referenciado en la model card): BENCHMARKS.md
- CSV de precision (referenciado en la model card): accuracy-by-size.csv
