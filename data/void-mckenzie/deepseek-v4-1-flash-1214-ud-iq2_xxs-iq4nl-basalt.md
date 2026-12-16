# void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt es un paquete de pesos cuantizados en formato `.basalt` del modelo DeepSeek-V4.1-Flash-1214, una arquitectura MoE (mezcla de expertos) desarrollada por DeepSeek AI. El paquete ha sido convertido por el usuario void-mckenzie para el motor de inferencia local Basalt, orientado a GPUs NVIDIA Blackwell (sm_120), y combina la cuantizacion UD-IQ2_XXS de Unsloth para los expertos enrutados con una tabla Engram en IQ4_NL de 103,0 GiB, el proyector de vision `mmproj-BF16.gguf` y el borrador DSpark Q8_0 para decodificacion especulativa.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware de consumo o estaciones de trabajo con VRAM limitada: los expertos se almacenan en IQ2_XXS y la tabla Engram (768.022.850 filas) se transmite desde disco por defecto, lo que reduce el peso total del paquete a 265,9 GiB (285.468.907.046 bytes) frente a los 285,5 GB del repositorio completo. La relevancia actual reside en que permite inferencia local con contexto nativo de hasta 1.048.576 tokens y soporte de vision sobre GPUs Blackwell, algo inedito para un modelo de esta escala en formato abierto con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 40 capas, 384 expertos por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 a 1.048.576 tokens (nativo); 614.400 con 2 slots en la configuracion de ejemplo |
| Tipos de cuantizacion | UD-IQ2_XXS (expertos enrutados), IQ4_NL (tabla Engram, tipo GGML 20), Q6_K/Q8_0 (proyecciones densas), Q8_0 (token embedding), F32 (norms, hyper-connection, sinks, router biases), BF16 (compresor e indexador) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | `.basalt` (14 secciones, 923 tensores de layout); incluye `mmproj-BF16.gguf` y `dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 384 expertos por capa, segun la disposicion `experts` v5 del paquete. Los expertos enrutados ocupan 156.881.387.520 bytes y se almacenan en cuantizacion UD-IQ2_XXS procedente de los shards GGUF de Unsloth. La tabla Engram (`per_layer_token_embd.weight`) contiene 768.022.850 filas en IQ4_NL (8 bloques de 32 valores x 18 B = 144 B/fila), con un RMSE relativo de 0,0762 frente a BF16 segun el README de Unsloth. Las proyecciones densas usan Q6_K/Q8_0, el token embedding Q8_0, y los tensores de compresor e indexador se mantienen en BF16.

El paquete incorpora dos componentes adicionales: un proyector de vision BF16 (`vision/mmproj`) y un borrador DSpark Q8_0 (`dspark/gguf`) que habilita decodificacion especulativa por defecto. El tokenizador es BPE a nivel de byte (`joyai-llm`) con plantilla de chat heredada del GGUF de Unsloth. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El paquete fue probado en Basalt 0.8.0 sobre una RTX 5090 con `--kv fp8`, `--max-context 8192` y `--max-running 1`, cargando correctamente y devolviendo una completion de prueba.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 40 capas con 384 expertos por capa.
- Soporte de vision mediante el proyector `mmproj-BF16.gguf`, habilitado con `--vision dynamic` en las superficies API de OpenAI y Anthropic.
- Decodificacion especulativa integrada mediante el borrador DSpark Q8_0, activa por defecto.
- Contexto nativo de hasta 1.048.576 tokens, con configuracion de 614.400 tokens y 2 slots en el ejemplo de despliegue.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPUs Blackwell: el paquete esta disenado para Basalt sobre sm_120 (RTX 5090), con streaming de la tabla Engram desde disco, lo que permite ejecutar un MoE de gran escala sin cargar los 103,0 GiB de la tabla en VRAM.
- Analisis de documentos largos: con contexto nativo de hasta 1.048.576 tokens, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion.
- Asistentes multimodales: el proyector de vision BF16 permite procesar imagenes a traves de las superficies API de OpenAI y Anthropic, adecuado para tareas de descripcion, extraccion de informacion o analisis de capturas.
- Generacion de codigo asistida con decodificacion especulativa: el borrador DSpark Q8_0 acelera la generacion autoregresiva, util en entornos de autocompletado o agentes de programacion.
- Despliegue en servidor con multiples slots: la configuracion `--max-context 614400 --max-running 2` permite atender dos conversaciones concurrentes de contexto muy largo en una sola instancia.
- Investigacion sobre cuantizacion extrema: el paquete sirve como referencia reproducible (sha256 documentado) para estudiar el impacto de IQ2_XXS en expertos y IQ4_NL en la tabla Engram frente a BF16.
- Experimentacion con formatos de pesos alternativos: al ser un `.basalt` con 14 secciones y 923 tensores de layout, es util para validar el motor Basalt y comparar con los packs MXFP8E y Q6KE del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete pesa 265,9 GiB en disco y la tabla Engram (103,0 GiB) se transmite desde disco por defecto, por lo que la VRAM necesaria depende de los expertos activos y del contexto configurado.
- GPU recomendadas: NVIDIA Blackwell (sm_120), probado en RTX 5090 con `--kv fp8`, `--max-context 8192` y `--max-running 1`.
- Configuracion multi-GPU: el ejemplo de despliegue usa `--gpu 0,1 --gpu-mode peer`, es decir, dos GPUs en modo peer.
- Cabe en consumer GPU: si, en RTX 5090 (Blackwell), segun la prueba de arranque documentada.
- Opciones de despliegue: Basalt 0.8.0 (`basalt serve`), con `--kv fp8` o `--kv fp16`, `--vision dynamic` y decodificacion especulativa DSpark por defecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.
- Notas de configuracion: DeepSeek no admite `--resident-experts` ni `--kv int8` (reservados a qwen4exp). `--kv fp8` usa 920 B/posicion (filas de ventana FP8, filas comprimidas FP4 e index keys redondeadas); `--kv fp16` usa 3.200 B/posicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt (este) | MoE, 40 capas, 384 expertos/capa (parametros totales no disponibles) | 1.024-1.048.576 | `.basalt` (265,9 GiB) | MIT | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt | MoE, misma arquitectura base | no disponible | `.basalt` | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt | MoE, misma familia | no disponible | `.basalt` | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt | MoE, misma familia | no disponible | `.basalt` | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | MoE | no disponible | no disponible | MIT | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | MoE | no disponible | GGUF | MIT | Hugging Face |

La diferencia principal entre este paquete y el MXFP8E 1214 es la tabla Engram: este usa IQ4_NL (103,0 GiB) frente a la tabla MXFP8 del original, con el resto de secciones byte-identicas. Los packs 1017 corresponden a otra version del modelo base.

## Limitaciones y advertencias

- La cuantizacion UD-IQ2_XXS de los expertos enrutados es extremadamente agresiva y puede degradar la calidad respecto al modelo base en BF16; no se han publicado evaluaciones de calidad en la informacion disponible.
- La tabla Engram en IQ4_NL presenta un RMSE relativo de 0,0762 frente a BF16, lo que introduce error numerico en las representaciones de tokens.
- El paquete solo ha sido probado en Basalt 0.8.0 sobre RTX 5090 (sm_120); no hay evidencia de funcionamiento en otras GPUs o motores.
- El streaming desde disco de la tabla Engram (103,0 GiB) condiciona el rendimiento segun la velocidad del almacenamiento; no se dispone de cifras de latencia.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base.
- La licencia MIT se hereda del modelo base; no se detallan restricciones adicionales para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 16 de diciembre de 2026, por lo que no existe validacion comunitaria.
- `--resident-experts` y `--kv int8` no estan soportados para DeepSeek en Basalt.

## Enlaces

- Repositorio del paquete: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack MXFP8E 1214: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt
- Pack MXFP8E 1017: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt
- Pack Q6KE 1017: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt
