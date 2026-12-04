# webbrain-one/Nanbeige4.3-33B-NVFP4

## Resumen

Nanbeige4.3-33B-NVFP4 es una cuantización NVFP4 del modelo Nanbeige4.3-33B, publicado por el laboratorio Nanbeige LLM Lab y adaptado por webbrain-one para su uso en inferencia local de alto rendimiento. El modelo original es un LLM conversacional de arquitectura transformer con 33 mil millones de parámetros nominales, entrenado principalmente en inglés y chino, y distribuido bajo licencia Apache-2.0. Esta versión cuantizada reduce el peso de los pesos de 66,2 GB en BF16 a 22,1 GB manteniendo pesos y activaciones en FP4 (W4A4), lo que permite desplegarlo en una sola GPU consumer de gama alta como la RTX 5090.

El interés de esta ficha radica en que combina un modelo base de tamaño medio-grande con una técnica de cuantización agresiva (NVFP4 con escalas de bloque FP8 y escala por tensor FP32) que aprovecha los tensor cores FP4 nativos de las GPU Blackwell (SM100/SM120). Según la model card, la pérdida de calidad es mínima: 95,0 % en GSM8K frente al 96,0 % del original BF16 en una comprobación rápida con 100 preguntas. El contexto nativo del modelo base es de 512K tokens, aunque en la práctica el contexto utilizable depende de la VRAM disponible para la caché KV.

La relevancia actual es doble: por un lado, demuestra que la cuantización FP4 ya es viable en producción con vLLM y compressed-tensors; por otro, el modelo está pensado para integrarse en un agente de navegador open source (WebBrain), lo que lo convierte en un caso de uso real de LLM local con soporte de tool calling y modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama), cuantizado NVFP4 |
| Parametros totales | 19.676.626.648 (según safetensors del repo cuantizado); el modelo base se denomina 33B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens en el modelo base; en la práctica limitada por VRAM (32K recomendado en una GPU de 32 GB con KV cache FP8) |
| Tipos de cuantizacion | NVFP4 (W4A4): E2M1 en bloques de 16 con escalas de bloque FP8 (E4M3) y escala por tensor FP32; embeddings, lm_head y norms en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (para vLLM) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer decoder-only de la familia llama, con 52 capas según la receta de cuantización (364 capas lineales = 52 x 7). No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card del repo cuantizado remite a la card original para esos datos, que no se incluyen aquí. El modelo soporta un modo de razonamiento (thinking) y un formato de tool calling, con plantilla de chat que expone las opciones `enable_thinking`, `preserve_thinking` y `tool_call_format`.

La innovación técnica de esta versión es la cuantización NVFP4 realizada con llm-compressor 0.14.0.1 y guardada en compressed-tensors 0.19.0. Se cuantizaron las 364 capas lineales del decoder con round-to-nearest (`QuantizationModifier`), usando 256 muestras de calibración de hasta 2048 tokens (media 552) del dataset `mlabonne/open-perfectblend`, renderizadas con la plantilla de chat del modelo. Las escalas de bloque de activación se calculan en tiempo de inferencia. El proceso completo tardó 3,1 minutos en una NVIDIA RTX PRO 6000 Blackwell Server Edition. Los embeddings de tokens, el `lm_head` y las normas se mantuvieron en BF16 para preservar calidad.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo thinking activable mediante la plantilla de chat.
- Tool calling / function calling, con parser `qwen3_coder` en vLLM y auto-selección de herramientas (`--enable-auto-tool-choice`).
- Razonamiento multi-paso orientado a agentes, con parser de razonamiento `qwen3`.
- Razonamiento matemático (GSM8K evaluado en la comprobación de calidad).
- Integración con agentes de navegador (WebBrain) para leer páginas, extraer datos y automatizar tareas.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Agente de navegador local: el modelo se integra en WebBrain (Chrome/Firefox) para leer páginas y PDFs, extraer datos y automatizar tareas mediante tool calling, ejecutándose en local a través del endpoint vLLM sin enviar datos a la nube.
- Asistente conversacional multi-turno en inglés o chino: con 512K tokens de contexto nativo en el modelo base, puede mantener conversaciones largas con historial extenso, aunque en una GPU de 32 GB conviene limitar a 32K tokens con KV cache FP8.
- Automatización de tareas con function calling: el soporte de `--enable-auto-tool-choice` y el parser `qwen3_coder` permiten conectar el modelo a APIs externas y orquestar flujos de varios pasos.
- Razonamiento matemático y resolución de problemas: la comprobación en GSM8K (95 % en NVFP4) sugiere uso en tareas de cálculo y razonamiento cuantitativo en modo no-thinking.
- Despliegue en estación de trabajo con una sola GPU: al ocupar 22,1 GB, cabe en una RTX 5090 (32 GB) o RTX PRO 6000 Blackwell, lo que facilita prototipado y pruebas sin clúster.
- Servicio de inferencia de bajo coste con vLLM: la ruta nativa FP4 en Blackwell reduce el uso de memoria y permite servir el modelo con throughput alto en una única tarjeta.
- Generación de contenido bilingüe en/zh para documentación técnica o soporte, aprovechando la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

| Modelo | GSM8K (primeras 100 preguntas, greedy, non-thinking) |
|---|---|
| BF16 original | 96,0 % |
| NVFP4 (este repo) | 95,0 % |

La propia model card advierte que esta comprobación es un sanity check para detectar cuantizaciones rotas, no un benchmark formal. No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks para esta versión cuantizada; la card remite a la del modelo original para benchmarks completos.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,1 GB de pesos en NVFP4; añadir la caché KV. En una GPU de 32 GB se recomienda `--kv-cache-dtype fp8 --max-model-len 32768`.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (usada para la cuantización y la comprobación), RTX 5090 (32 GB) para uso en una sola tarjeta, y GPUs Blackwell SM100/SM120 para la ruta nativa de tensor cores FP4.
- En GPUs anteriores a Blackwell, vLLM ejecuta los pesos como FP4 pero omite la cuantización de activaciones, por lo que se pierde parte de la ventaja de rendimiento.
- Cabe en GPU consumer de gama alta: RTX 5090 (32 GB) con contexto de 32K y KV cache FP8. El contexto completo de 512K requiere mucha más memoria.
- Opciones de despliegue: vLLM (recomendado, con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`); el formato compressed-tensors está pensado para vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; solo se indica que la cuantización tardó 3,1 minutos en una RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-NVFP4 (este) | 19,7B en safetensors (base 33B) | 512K (base) | NVFP4 W4A4 | Apache-2.0 | Hugging Face, vLLM |
| Nanbeige4.3-33B (BF16) | 33B | 512K | BF16 | Apache-2.0 | Hugging Face |
| Modelos comparables de 30B-35B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos alternativos de la misma categoría, por lo que la comparativa se limita al modelo base y a esta versión cuantizada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los LLM; no se han publicado evaluaciones de factualidad en la información disponible.
- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente en en/zh puede reflejar sesgos culturales y lingüísticos de esos corpus.
- La comprobación de calidad se limita a 100 preguntas de GSM8K; no garantiza un comportamiento equivalente al BF16 en otras tareas (código, tool calling, razonamiento largo).
- En GPUs no Blackwell se omite la cuantización de activaciones, lo que puede alterar el rendimiento y la calidad respecto a la ruta nativa.
- El contexto completo de 512K no es viable en una GPU de 32 GB; hay que reducirlo según la VRAM disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base original.
- El repo incluye un banner promocional de WebBrain; no afecta al modelo pero conviene tenerlo en cuenta al evaluar la procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webbrain-one/Nanbeige4.3-33B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Revisión del modelo base usada: https://huggingface.co/Nanbeige/Nanbeige4.3-33B/tree/c1093c501cc6460427c0ac634db7223d0450c0ee
- llm-compressor: https://github.com/vllm-project/llm-compressor
- WebBrain: https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
