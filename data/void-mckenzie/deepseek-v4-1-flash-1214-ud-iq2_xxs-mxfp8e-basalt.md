# void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt es un paquete de pesos cuantizado y convertido para el motor de inferencia local Basalt, derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214 mediante la cuantizacion UD-IQ2_XXS publicada por Unsloth. Lo mantiene el usuario void-mckenzie y su proposito es permitir la ejecucion de un modelo MoE de gran escala en hardware NVIDIA Blackwell (sm_120) mediante una unica tabla de engrama MXFP8 sin perdida frente a BF16, ademas de un proyector de vision y un drafter DSpark.

El paquete ocupa 377,6 GB en disco (351,7 GiB) y combina expertos enrutados IQ2_XXS (384 expertos por capa en 40 capas), proyecciones densas en Q6_K/Q8_0, tensores de router y normas en F32 y tensores de compresor e indexador en BF16. La tabla de engrama MXFP8 es de tipo 43 (F8_E4M3_RAW con escala E8M0 por cada 32 valores) y se transmite desde disco por defecto.

Su relevancia radica en que demuestra una via practica de servir un MoE muy grande con contexto nativo de hasta 1.048.576 tokens en GPUs de consumo Blackwell, usando decodificacion especulativa integrada (DSpark) y cuantizacion FP8 de la cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos por capa, 40 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 a 1.048.576 tokens nativos; configurado a 614.400 con 2 slots |
| Tipos de cuantizacion | UD-IQ2_XXS (expertos), Q6_K/Q8_0 (proyecciones densas), Q8_0 (embedding), F32 (normas, router, sinks), BF16 (compresor/indexador), MXFP8 tipo 43 (engrama), FP8/FP4 (cache KV) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | Basalt (.basalt, 14 secciones, 923 tensores de layout); incluye mmproj-BF16.gguf y dspark Q8_0.gguf |
| Tamano del repo | 377,6 GB (351,7 GiB); engrama 188,8 GiB; expertos 156.881.387.520 B |
| Tokenizer | BPE a nivel de byte (joyai-llm) |
| Libreria | basalt |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 384 expertos enrutados por capa y 40 capas. El paquete conserva los expertos enrutados en formato UD-IQ2_XXS (layout v5) y las proyecciones densas en Q6_K/Q8_0, con normas, pesos de hiperconexion, sinks y sesgos de router en F32. Los tensores de compresor e indexador se almacenan en BF16.

La innovacion principal del paquete es la tabla de engrama MXFP8 (per_layer_token_embd.weight), almacenada como filas F8_E4M3_RAW de 256 valores con una escala E8M0 por cada 32 valores (264 B por fila, 768.022.850 filas). Segun el autor, esta tabla es la del propio checkpoint y es sin perdida frente a BF16, y se transmite desde disco por defecto. El paquete incluye ademas un proyector de vision BF16 y un drafter DSpark Q8_0 que habilita decodificacion especulativa por defecto. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general sobre el modelo base DeepSeek-V4.1-Flash-1214.
- Capacidades multimodales: el paquete integra mmproj-BF16.gguf como proyector de vision, habilitable con --vision dynamic en las superficies API de OpenAI y Anthropic.
- Decodificacion especulativa mediante el drafter DSpark embebido (activo por defecto).
- Contexto muy largo: hasta 1.048.576 tokens nativos; configuracion probada de 614.400 con 2 slots.
- Cache KV configurable en FP8 (ventana FP8, filas comprimidas FP4 e index keys, 920 B/posicion) o FP16 (3.200 B/posicion).
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 614.400 tokens configurados, lo que permite mantener historiales extensos y documentacion de referencia en una sola ventana.
- Analisis de documentos largos: con contexto nativo de hasta 1.048.576 tokens, es adecuado para resumir o consultar libros, expedientes o bases de codigo completas sin troceado agresivo.
- Asistente de codigo con vision: al habilitar --vision dynamic, puede procesar capturas de interfaz o diagramas junto con el codigo en las superficies API de OpenAI y Anthropic.
- Generacion acelerada en produccion local: el drafter DSpark reduce la latencia de decodificacion por defecto, util en entornos donde no hay acceso a API en la nube.
- Investigacion sobre cuantizacion extrema: el paquete sirve como referencia reproducible de UD-IQ2_XXS con engrama MXFP8 sin perdida, util para estudiar el impacto de la cuantizacion en MoE grandes.
- Prototipado de agentes con contexto largo: la combinacion de contexto de 614.400 tokens y 2 slots permite servir dos sesiones concurrentes con estado extenso en un solo equipo.
- Despliegue en estaciones de trabajo Blackwell: pensado para ejecutarse en RTX 5090 y RTX 5060 Ti con descarga parcial a RAM, adecuado para laboratorios con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 351,7 GiB; en las pruebas del autor se cargaron 155,7 GiB combinando VRAM y RAM.
- Prueba con RTX 5090 + RTX 5060 Ti (modo peer, --kv fp8): carga de 155,7 GiB en aproximadamente 78 s, con 9,6 GiB en cuda0, 13,3 GiB en cuda1 y 132,8 GiB en RAM.
- Prueba solo con RTX 5090: carga de 155,7 GiB en aproximadamente 53 s, con 9,6 GiB de expertos en cuda0, 146,1 GiB en RAM y 0,6 GiB de KV.
- GPU recomendadas: NVIDIA Blackwell sm_120 (RTX 5090, RTX 5060 Ti). No se indica soporte para A100, H100 ni otras arquitecturas.
- No cabe integramente en GPU de consumo; requiere descarga a RAM del sistema (al menos 132,8 GiB en las pruebas).
- Opciones de despliegue: Basalt 0.8.0 (basalt serve). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo confirma que una completion de prueba devolvio resultados correctos.
- La cache KV en FP8 consume 920 B por posicion; en FP16, 3.200 B por posicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt | no disponible | 1.048.576 nativos | MIT | .basalt | Paquete Basalt con engrama MXFP8, vision y drafter DSpark |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | no disponible | Modelo base original |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | MIT | GGUF | Cuantizacion UD-IQ2_XXS de origen, con tabla Q5_K incluida |
| void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt | no disponible | no disponible | MIT | .basalt | Paquete Basalt de la version 1017 |
| void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt | no disponible | no disponible | MIT | .basalt | Paquete Basalt de la version 1017 con tabla Q6_K |

## Limitaciones y advertencias

- El paquete esta restringido a NVIDIA Blackwell (sm_120); no hay soporte documentado para otras arquitecturas de GPU.
- Requiere al menos 132,8 GiB de RAM del sistema en las configuraciones probadas, lo que excluye equipos con menos memoria.
- El paquete tiene 0 descargas y 0 likes; no hay validacion comunitaria ni resultados de benchmarks publicados.
- La cuantizacion UD-IQ2_XXS es de muy baja precision en los expertos enrutados; no se documenta el impacto en calidad frente al modelo base.
- La tabla de engrama se transmite desde disco por defecto, lo que puede afectar la latencia en almacenamiento lento.
- DeepSeek no admite --resident-experts ni --kv int8 en Basalt (son exclusivos de qwen4exp).
- Los idiomas soportados no estan documentados.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico del modelo base.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del checkpoint original antes de uso comercial.
- El paquete depende de Basalt 0.8.0 (build 8b2a53c00) para la conversion; versiones distintas pueden no ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de origen: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Paquete anterior (1017, MXFP8E): https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt
- Paquete anterior (1017, Q6KE): https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt
