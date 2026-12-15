# void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt es un empaquetado en formato `.basalt` del modelo MoE DeepSeek-V4.1-Flash-1017, publicado por el usuario void-mckenzie. Se trata de una conversión propia que parte de la cuantización UD-IQ2_XXS de Unsloth y le añade la tabla Engram en MXFP8 (tipo 43, sin pérdida frente a BF16) como sexto shard, junto con el proyector de visión y el drafter DSpark. El artefacto está pensado para inferencia local en GPUs NVIDIA Blackwell (sm_120) mediante el motor Basalt.

El modelo base es un transformer de mezcla de expertos (MoE) con 384 expertos por capa y 40 capas, según los metadatos del pack. La ventana de contexto nativa cubre de 1.024 a 1.048.576 tokens. El pack pesa 351,7 GiB (377.632.440.994 bytes) y la tabla Engram ocupa 188,8 GiB. La licencia heredada del modelo base es MIT.

Su relevancia es acotada: no es un modelo nuevo, sino una redistribución cuantizada y optimizada para un runtime concreto. Resulta útil para quien quiera ejecutar el modelo base en Blackwell con cuantización agresiva (IQ2_XXS) y decodificación especulativa (DSpark) sin perder la precisión de la tabla Engram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos por capa, 40 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 a 1.048.576 tokens (nativa); 614.400 configurados con 2 slots |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), Q6_K/Q8_0 (proyecciones y embedding), F32 (normas, router biases), BF16 (compresor e indexer), MXFP8 (tabla Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (pack propio de Basalt); componentes GGUF embebidos (mmproj-BF16, DSpark drafter) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 384 expertos por capa y 40 capas, según los metadatos del pack. El pack separa los expertos enrutados en una sección `experts` (layout v5) y la tabla Engram (`per_layer_token_embd.weight`) en una sección `engram` con filas tipo 43 `F8_E4M3_RAW` (256 valores, 264 B por fila: una escala E8M0 cada 32 valores y 32 códigos E4M3). La tabla Engram contiene 768.022.850 filas (202.758.032.400 B, 188,8 GiB) y se describe como sin pérdida frente a BF16.

Las proyecciones densas se almacenan en Q6_K/Q8_0, el embedding de tokens en Q8_0, la cabeza de salida en Q6_K y las normas, pesos de hyper-connection, sinks y sesgos de router en F32. Los tensores de compresor e indexer van en BF16. Incluye el proyector de visión `mmproj-BF16.gguf` y el drafter DSpark para decodificación especulativa. El tokenizador es byte-level BPE (`joyai-llm`) con plantilla de chat tomada del GGUF de Unsloth. No hay información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en contexto muy largo (hasta 1.048.576 tokens nativos).
- Capacidad multimodal de visión: el pack incluye el proyector `mmproj-BF16.gguf` y el runtime admite `--vision dynamic` en las superficies API de OpenAI y Anthropic.
- Decodificación especulativa mediante el drafter DSpark embebido, activa por defecto.
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU Blackwell: el pack está construido específicamente para Basalt en sm_120, con cuantización IQ2_XXS y tabla Engram MXFP8, lo que permite ejecutar un MoE grande en hardware de consumo o workstation con memoria limitada.
- Procesamiento de documentos muy largos: la ventana nativa de hasta 1.048.576 tokens permite analizar libros, expedientes o bases de código completas en una sola pasada, con 614.400 tokens configurados y 2 slots simultáneos.
- Análisis de imágenes en flujos de trabajo: con `--vision dynamic` el modelo expone entrada de imagen en las APIs de OpenAI y Anthropic, adecuado para extracción de información de capturas o documentos escaneados.
- Generación asistida con baja latencia: el drafter DSpark embebido acelera la decodificación especulativa, útil en aplicaciones interactivas donde la latencia por token es crítica.
- Investigación sobre cuantización extrema: el pack permite comparar el efecto de IQ2_XXS en expertos frente a la tabla Engram en MXFP8 sin pérdida, como banco de pruebas para estudiar degradación de calidad.
- Despliegue con gestión de KV en FP8: el runtime usa por defecto FP8 en filas de ventana y FP4 en filas comprimidas (920 B por posición), lo que reduce el consumo de memoria en contextos largos frente a FP16 (3.200 B por posición).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack pesa 351,7 GiB en disco; la inferencia requiere al menos esa cantidad de memoria más el overhead de KV (920 B por posición en FP8, 3.200 B en FP16). Con 614.400 tokens de contexto y 2 slots, el KV en FP8 ocupa aproximadamente 565 MB por slot.
- GPU recomendadas: NVIDIA Blackwell (sm_120), requisito explícito del runtime Basalt. No se especifican modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- GPU de consumo: no disponible; el requisito de arquitectura Blackwell y el tamaño del pack (351,7 GiB) implican configuraciones multi-GPU o GPUs de gran memoria.
- Opciones de despliegue: Basalt (`basalt serve --model ... --gpu 0,1 --gpu-mode peer --kv fp8 --max-context 614400 --max-running 2 --vision dynamic`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Se menciona decodificación especulativa con DSpark y KV en FP8/FP4, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt | no disponible (MoE, 384 expertos, 40 capas) | 1.024–1.048.576 | MIT | `.basalt` | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | MIT | no disponible | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | no disponible | no disponible | MIT | GGUF | Hugging Face |
| void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt | no disponible | no disponible | MIT | `.basalt` | Hugging Face |

Los tres primeros son el modelo base y sus cuantizaciones de origen; el cuarto es una variante posterior (pesos 1214) del mismo autor con la misma tabla Engram MXFP8. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Es una cuantización IQ2_XXS de los expertos enrutados: la precisión puede degradarse frente al modelo base en tareas sensibles, aunque la tabla Engram se conserve sin pérdida.
- El pack está ligado al runtime Basalt y a GPUs NVIDIA Blackwell (sm_120); no hay evidencia de compatibilidad con otros motores de inferencia.
- El tamaño de 351,7 GiB exige hardware de gama alta; no es viable en GPUs de consumo convencionales.
- No se especifican idiomas soportados ni capacidades multilingües verificadas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; no hay validación comunitaria del artefacto.
- La licencia MIT se hereda del modelo base; conviene verificar los términos del modelo original antes de uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El autor indica que el runtime no acepta `--resident-experts` ni `--kv int8` (son específicos de qwen4exp).

## Enlaces

- Pack en Hugging Face: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Pack posterior (1214): https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
