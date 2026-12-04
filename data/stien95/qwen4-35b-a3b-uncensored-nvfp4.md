# stien95/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una versión cuantizada en precisión mixta del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado del Qwen4-35B-A3B del equipo Qwen. La publica el usuario stien95 y aplica únicamente cuantización post-entrenamiento (PTQ), sin reentrenamiento ni ajuste fino adicional, sobre la arquitectura original. Emplea una receta mixta NVFP4 W4A4 para los expertos enrutados del MoE y FP8-E4M3 para la tabla de embeddings n-gram PLE, manteniendo en BF16 la atención híbrida, los routers, los expertos compartidos, la visión y el módulo MTP de decodificación especulativa.

El modelo está pensado para GPUs NVIDIA Blackwell y se construyó con nvidia-modelopt 0.48.0 sobre dos RTX PRO 6000 Blackwell Server Edition de 96 GB. El checkpoint completo ocupa 46,86 GB (43,70 GiB en 8 shards de safetensors), una reducción de aproximadamente el 59% frente a los ~106 GB en BF16, y los pesos residentes en GPU requieren 25,15 GiB de VRAM en una sola GPU o 13,22 GiB por GPU con TP=2, con la tabla PLE en FP8 descargada a RAM del host.

La relevancia actual del modelo radica en que demuestra una ruta práctica para servir un MoE multimodal de gran tamaño en hardware Blackwell con pérdida de perplejidad muy contenida: +0,77% en la evaluación combinada controlada con el mismo backend. La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es image-text-to-text, lo que lo sitúa en la categoría de modelos multimodales con entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal Gated DeltaNet + QSA, hiper-conexiones, MTP/NextN) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos MoE enrutados), FP8-E4M3 (embedding n-gram PLE), BF16 (resto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards, 43,70 GiB / 46,86 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE híbrido con 40 capas, 256 expertos por capa y tres proyecciones por experto (30.720 capas lineales cuantizadas en NVFP4). Combina 30 bloques de atención lineal Gated DeltaNet con 10 bloques de self-attention QSA (incluido el indexer), además de hiper-conexiones y un módulo MTP/NextN de 31 tensores que se conserva en BF16 para decodificación especulativa nativa. El modelo incluye una torre visual (model.visual) en BF16, lo que explica el pipeline image-text-to-text.

No hubo entrenamiento ni ajuste fino en esta ficha: solo cuantización post-entrenamiento con nvidia-modelopt 0.48.0 y transformers 5.26.0. La calibración usó el algoritmo local_hessian con fp8_scale_sweep=True sobre 512 secuencias empaquetadas de 2.048 tokens (1.048.576 tokens en total), con un 50% de HuggingFaceH4/ultrachat_200k y un 50% de nvidia/Nemotron-Post-Training-Dataset-v1 (code, math, stem, tool_calling y chat). La cobertura de expertos alcanzó 10.237 de 10.240 slots (99,97%); los 3 expertos sin activaciones usan el comportamiento nativo _QuantFusedExperts de ModelOpt. La auditoría de exportación reportó 124.267 tensores, 0 NaN/Inf y 0 escalas no positivas. La reconstrucción de pesos dio un SQNR medio de 21,26 dB en gate_up_proj y 21,24 dB en down_proj de los expertos muestreados, y 31,57 dB en la tabla PLE en FP8.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text permite procesar entradas de imagen junto con texto.
- Razonamiento con modo thinking: la calibración mapea las etiquetas think a reasoning_content, lo que confirma soporte de razonamiento explícito en el modelo base.
- Codigo y matematicas: el dataset de calibración incluye splits específicos de code, math y stem, coherente con las capacidades del modelo Qwen4 subyacente.
- Tool calling / function calling: el split tool_calling del dataset de calibración indica soporte de llamadas a herramientas.
- Decodificación especulativa nativa: el módulo MTP/NextN se conserva en BF16, habilitando speculative decoding en producción.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explícita en la información, aunque el soporte de tool calling lo hace plausible.
- Multilingüe: no disponible; los idiomas no están declarados en la información.
- Variante uncensored: el modelo base elimina restricciones de contenido, lo que afecta al comportamiento de rechazo.

## Casos de uso

- Despliegue de un MoE multimodal en una sola GPU Blackwell: con 25,15 GiB de VRAM residente, cabe en una RTX PRO 6000 de 96 GB y permite servir imagen y texto sin sharding, ideal para prototipos y entornos de investigación con hardware limitado.
- Inferencia de alto rendimiento con vLLM o SGLang: el checkpoint está etiquetado para ambos motores y usa kernels nativos Blackwell, lo que lo hace adecuado para APIs de generación con throughput elevado y decodificación especulativa activada.
- Procesamiento de documentos con imagen y texto: la torre visual en BF16 permite extraer información de capturas, gráficos o formularios junto con instrucciones textuales en un mismo prompt.
- Asistentes de código en pipelines de CI/CD: el soporte de tool calling y el split de code en calibración permiten integrarlo en revisión automática de parches, generación de tests o explicación de errores de compilación.
- Investigación sobre cuantización NVFP4: el modelo sirve como referencia reproducible de una receta mixta W4A4 + FP8 con métricas de perplejidad controladas, útil para estudiar el impacto de la cuantización en MoE multimodales.
- Experimentación sin restricciones de contenido: la variante uncensored es adecuada para investigación sobre seguridad, alineamiento y comportamiento de rechazo en entornos controlados, no para producción orientada al público general.
- Razonamiento matemático y STEM: los splits de math y stem en calibración y el modo thinking permiten usarlo en tutoría técnica o resolución de problemas paso a paso.

## Benchmarks y rendimiento

Se han publicado resultados de perplejidad, no de benchmarks estándar como MMLU o HumanEval.

| Split (mismo backend, QDQ) | Tokens | BF16 PPL | NVFP4+FP8 PPL | ΔPPL | ΔPPL (%) |
|---|---:|---:|---:|---:|---:|
| WikiText-2 (test, 10 ventanas) | 20.470 | 6,2983 | 6,3905 | +0,0922 | +1,46% |
| Code held-out (code-00001, 10 ventanas) | 20.470 | 2,2550 | 2,2567 | +0,0017 | +0,08% |
| Combinado | 40.940 | 3,7687 | 3,7976 | +0,0289 | +0,77% |

La evaluación completa con kernels nativos Blackwell (501.515 tokens, WikiText-2 y 100 ventanas de Nemotron code) aparece truncada en la información disponible, por lo que no se recogen aquí sus cifras. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 25,15 GiB de pesos residentes en GPU en una sola GPU; 13,22 GiB por GPU con TP=2, con la tabla PLE en FP8 descargada a RAM del host.
- GPU recomendadas: NVIDIA Blackwell, en concreto RTX PRO 6000 Blackwell Server Edition (96 GB), usadas para la cuantización; requiere soporte de kernels NVFP4 nativos.
- GPU consumer: no disponible de forma explícita; el requisito de arquitectura Blackwell limita la compatibilidad a GPUs de esa generación.
- Opciones de despliegue: vLLM 0.34.0 y SGLang (etiquetados en el modelo); transformers 5.26.0 para evaluación. llama.cpp y Ollama no están indicados para este formato NVFP4.
- Latencia y throughput: no disponible; se conserva la decodificación especulativa MTP nativa, lo que previsiblemente mejora el throughput frente a BF16, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 (este) | 56,8B | no disponible | NVFP4 + FP8 + BF16 | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente a sus modelos de origen, la diferencia principal es el tamaño del checkpoint (46,86 GB frente a ~106 GB en BF16) y el requisito de hardware Blackwell, a cambio de una pérdida de perplejidad del +0,77% en la evaluación combinada controlada.

## Limitaciones y advertencias

- La cuantización NVFP4 W4A4 introduce una degradación medible: +1,46% de perplejidad en WikiText-2 y +0,77% en el combinado, con SQNR de reconstrucción de ~21 dB en los expertos.
- Requiere hardware NVIDIA Blackwell; no es desplegable en GPUs de generaciones anteriores ni en formatos GGUF estándar.
- El modelo es una variante uncensored: no aplica filtros de rechazo del modelo original, lo que supone un riesgo relevante para uso comercial orientado al público y exige salvaguardas externas.
- Riesgo de alucinación inherente al modelo base; la cuantización puede agravarlo en dominios poco representados en la calibración.
- Idiomas soportados y longitud de contexto no están declarados en la información, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente de la receta.
- La licencia Apache 2.0 permite uso comercial, pero el carácter uncensored y la falta de evaluación de sesgos requieren una auditoría propia antes de producción.
- Los 3 expertos sin activaciones en calibración usan escalas compartidas por capa, lo que puede introducir un comportamiento ligeramente distinto en esos slots.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stien95/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibración: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v1
- Licencia Apache 2.0: https://huggingface.co/stien95/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/LICENSE
