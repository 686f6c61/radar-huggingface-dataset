# void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214 UD-IQ2_XXS es un empaquetado en formato `.basalt` del modelo DeepSeek-V4.1-Flash-1214 (checkpoint de diciembre de 2026) cuantizado con el método UD-IQ2_XXS de Unsloth y adaptado para inferencia local en GPUs NVIDIA Blackwell (sm_120) mediante el motor Basalt. Lo publica el usuario void-mckenzie y combina los expertos enrutados en precisión IQ2_XXS con una tabla Engram en IQ4_NL, además de incluir el proyector de visión `mmproj-BF16.gguf` y el borrador DSpark `Q8_0` para decodificación especulativa.

El modelo base es un transformer de tipo MoE con 384 expertos por capa y 40 capas, con una ventana de contexto nativa que va de 1.024 a 1.048.576 tokens. El pack ocupa 285,5 GB (265,9 GiB) y está pensado para servir el modelo con contexto muy largo (hasta 614.400 tokens con dos slots) en configuraciones multi-GPU. Su relevancia radica en ofrecer una vía práctica de ejecutar un modelo de esta escala en hardware Blackwell de consumo o semi-profesional, sacrificando precisión en los expertos (IQ2_XXS) y en la tabla Engram (IQ4_NL) a cambio de reducir el espacio en disco y memoria.

La licencia es MIT, heredada del modelo base, y el repositorio acumula 15.635 descargas en Hugging Face con cero likes, lo que sugiere un uso técnico más que comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos por capa, 40 capas) con tabla Engram y proyector de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024–1.048.576 tokens nativos; 614.400 con 2 slots en Basalt |
| Tipos de cuantizacion | UD-IQ2_XXS (expertos), IQ4_NL (tabla Engram), Q6_K/Q8_0 (proyecciones densas), F32 (normas, biases, sinks), BF16 (compresor, indexer, mmproj), Q8_0 (drafter DSpark) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | `.basalt` (14 secciones, 923 tensores de layout); 285,5 GB / 265,9 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 384 expertos enrutados por capa en 40 capas, lo que da un total de 156.881.387.520 bytes solo en la sección de expertos. El pack conserva las proyecciones densas en Q6_K/Q8_0, las normas, pesos de hyper-connection, sinks y biases de router en F32, y los tensores de compresor e indexer en BF16. La tabla Engram (`per_layer_token_embd.weight`) se almacena en IQ4_NL con 768.022.850 filas (110.595.290.400 bytes, 103,0 GiB), con un RMSE relativo frente a BF16 de 0,0762 (mediana sobre 3.000 filas aleatorias según el README de Unsloth). El tokenizador es byte-level BPE (`joyai-llm`) y la plantilla de chat proviene del GGUF 1214 de Unsloth.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Como innovaciones técnicas destacables, el pack integra el proyector de visión `mmproj-BF16.gguf` y el borrador DSpark `dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf` para decodificación especulativa, activada por defecto en Basalt. La cuantización KV por defecto es FP8 (filas de ventana FP8, filas comprimidas e index keys FP4, 920 bytes por posición), con opción FP16 sin redondeo (3.200 bytes por posición). El pack fue probado en arranque con Basalt 0.8.0 sobre una RTX 5090 con `--kv fp8`, `--max-context 8192` y `--max-running 1`, cargando correctamente y devolviendo una completación de prueba.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala con contexto nativo de hasta 1.048.576 tokens.
- Capacidades de visión mediante el proyector `mmproj-BF16.gguf`, habilitables con `--vision dynamic` en las superficies de API de OpenAI y Anthropic.
- Decodificación especulativa con el borrador DSpark Q8_0 integrado, activa por defecto.
- Contexto largo extremo: 614.400 tokens con dos slots en la configuración recomendada de Basalt.
- Soporte de API compatible con OpenAI y Anthropic a través de `basalt serve`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con hasta 614.400 tokens de contexto en dos slots, el modelo puede procesar libros completos, expedientes o bases de código enteras en una sola pasada, evitando técnicas de recuperación fragmentada.
- Asistentes de código en local: desplegado con `basalt serve` sobre GPUs Blackwell, permite autocompletado y generación de código sin depender de APIs externas, con el borrador DSpark acelerando la decodificación.
- Procesamiento multimodal de documentos: la integración del proyector de visión `mmproj-BF16.gguf` permite extraer información de capturas, diagramas o PDFs escaneados mediante la API de visión.
- Investigación sobre cuantización extrema: el pack sirve como referencia reproducible para evaluar el impacto de IQ2_XXS en expertos y IQ4_NL en la tabla Engram frente a variantes MXFP8E o Q5K del mismo modelo.
- Servicio de chat multi-turno con contexto largo: la configuración `--max-context 614400 --max-running 2` está orientada a dos conversaciones simultáneas de gran longitud, adecuada para atención técnica especializada.
- Evaluación comparativa de motores de inferencia: al ser un formato `.basalt` con secciones y layout documentados (14 secciones, 923 tensores), permite medir rendimiento y precisión de Basalt frente a llama.cpp u otros motores sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento cualitativo es la prueba de arranque en Basalt 0.8.0 sobre RTX 5090 con `--kv fp8`, `--max-context 8192` y `--max-running 1`, que cargó el pack y devolvió una completación de prueba correctamente. El README también reporta un RMSE relativo de 0,0762 de la tabla Engram IQ4_NL frente a BF16 (mediana sobre 3.000 filas aleatorias).

## Requisitos de hardware

- VRAM estimada: el pack ocupa 265,9 GiB en disco, por lo que la inferencia completa requiere al menos esa cantidad de memoria agregada; la tabla Engram (103,0 GiB) se transmite desde disco por defecto, lo que reduce la VRAM residente necesaria.
- GPU recomendadas: NVIDIA Blackwell (sm_120), explícitamente la RTX 5090 según la prueba de arranque; el README sugiere configuración multi-GPU con `--gpu 0,1 --gpu-mode peer`.
- Cabe en GPU de consumo: sí, en RTX 5090 siempre que se use el streaming de la tabla Engram desde disco; el resto del pack requiere memoria adicional.
- Opciones de despliegue: Basalt 0.8.0 o superior (`basalt serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: no disponibles; el README no publica cifras de tokens por segundo.
- Configuración KV: FP8 por defecto (920 bytes por posición) o FP16 (3.200 bytes por posición); no admite `--resident-experts` ni `--kv int8` (reservados a qwen4exp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 UD-IQ2_XXS + IQ4_NL (este pack) | no disponible (MoE, 384 expertos, 40 capas) | 1.024–1.048.576 | MIT | `.basalt` (285,5 GB) | Hugging Face, 15.635 descargas |
| DeepSeek-V4.1-Flash-1214 UD-IQ2_XXS + MXFP8E Engram | no disponible | 1.024–1.048.576 | MIT | `.basalt` (377,6 GB) | Hugging Face |
| DeepSeek-V4.1-Flash-1214 UD-IQ2_XXS + Q5K Engram | no disponible | 1.024–1.048.576 | MIT | `.basalt` (310,0 GB) | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.024–1.048.576 | MIT | pesos originales | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | MIT | GGUF | Hugging Face |

La diferencia entre las tres variantes de void-mckenzie es exclusivamente la precisión de la tabla Engram: IQ4_NL (265,9 GiB), Q5K (310,0 GB) y MXFP8E (377,6 GB). El pack IQ4_NL es el más compacto de los tres a costa de mayor error de cuantización en la tabla Engram.

## Limitaciones y advertencias

- La cuantización IQ2_XXS en los expertos enrutados es extremadamente agresiva y puede degradar la calidad frente al checkpoint en BF16 o a cuantizaciones de mayor precisión; no se han publicado evaluaciones de calidad del pack.
- La tabla Engram en IQ4_NL presenta un RMSE relativo de 0,0762 frente a BF16, lo que introduce error adicional en las representaciones por capa.
- El formato `.basalt` solo es compatible con el motor Basalt y GPUs NVIDIA Blackwell (sm_120); no hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI.
- La prueba de arranque se realizó únicamente en una RTX 5090 con contexto 8.192 y un solo slot; no hay evidencia publicada de estabilidad con `--max-context 614400` ni con dos slots simultáneos.
- El modelo no admite `--resident-experts` ni `--kv int8`, lo que limita las opciones de optimización en Basalt.
- Los idiomas soportados no están documentados en la ficha; no se puede asumir cobertura multilingüe sin verificación.
- El uso de `--kv fp8` redondea los valores KV (920 bytes por posición); para aplicaciones sensibles a la precisión numérica conviene `--kv fp16` (3.200 bytes por posición), con un coste de memoria considerablemente mayor.
- La licencia MIT permite uso comercial, pero el pack hereda cualquier restricción del modelo base; conviene revisar la ficha de deepseek-ai/DeepSeek-V4.1-Flash-1214.
- El repositorio tiene cero likes y 15.635 descargas, lo que indica una validación comunitaria limitada; no hay informes independientes de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Variante MXFP8E Engram: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt
- Variante Q5K Engram: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Packs adicionales de DeepSeek-V4.1 Basalt (MXFP8E 1017): https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt
- Packs adicionales de DeepSeek-V4.1 Basalt (Q6KE 1017): https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt
