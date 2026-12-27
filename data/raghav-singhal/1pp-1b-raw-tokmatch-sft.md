# Raghav-Singhal/1pp-1b-raw-tokmatch-sft

## Resumen
`1pp-1b-raw-tokmatch-sft` es un modelo de lenguaje de tipo Llama decoder de 0,98B de parametros, desarrolado por Raghav-Singhal (proyecto 1PP, One Persona Pretraining, EPFL DLAB). Forma parte de un estudio experimental 3 × 3 (tres tamanos: 0,5B, 1B y 1,7B) que compara tres condiciones de preentrenamiento sobre los mismos 47,8M de documentos fuente: documentos originales, conversaciones reescritas con perdida solo en turnos de asistente y conversaciones reescritas con perdida en turnos de usuario y asistente.

Esta variante concreta es la rama "token-matched" de `1pp-1b-raw-sft`: continuo desde el checkpoint 12.000 con un calendario mas corto (mismo seed, estado del optimizador y orden de batches, decaimiento lineal del 10%) hasta el paso 16.202, donde acumula 33,745B de tokens supervisados, igualando el total de la condicion con perdida en turnos de asistente. El experimento aisla si la ventaja de la condicion usuario+asistente es un efecto del numero de tokens supervisados. La arquitectura tiene 24 capas, hidden 1.536, FFN 6.144 (SwiGLU) y contexto de 4.096 tokens.

Es relevante para investigadores de preentrenamiento y alineacion que necesitan artefactos reproducibles y ablaciones controladas; el autor advierte explicitamente de que es un artefacto de investigacion, no un asistente de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style decoder (transformer), 24 capas, hidden 1.536, FFN 6.144 (SwiGLU), 12 cabezas de atencion y 4 KV heads (head dim 128), RMSNorm, RoPE base 10.000, sin biases, sin QK-norm, embeddings no atados |
| Parametros totales | 981.545.472 (~0,98B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors; no se indican cuantizaciones oficiales) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 2.0 GB) |
| Tokenizer | SmolLM2 (49.152 tokens) mas `<|pad|>`; `<|endoftext|>` como token de fin de documento |

## Arquitectura y entrenamiento
El modelo es un transformer decoder de estilo Llama con 24 capas, dimension oculta de 1.536, FFN de 6.144 con activacion SwiGLU, 12 cabezas de atencion y 4 cabezas KV (GQA, head dim 128), RMSNorm, RoPE con base 10.000, embeddings no atados y sin biases ni QK-norm. La secuencia de entrenamiento es de 4.096 tokens.

Preentrenamiento: una pasada sobre 47,8M documentos DCLM-edu originales (66,2B tokens como documentos; 63,0B tokens como conversaciones), 31.777 pasos con batch global de 512 × 4.096 tokens, enmascaramiento de atencion cross-document y empaquetado best-fit con asignacion de documentos alineada a pasos. Optimizador Muon (shape scaling, matrix LR 0.005) con Adam para embeddings y normas, warmup de 2.000 pasos, LR constante y decaimiento lineal en el ultimo 10% hasta 1/100, weight decay 0,1, bf16. La perdida se aplica a todos los tokens del documento y a `<|endoftext|>`. Esta rama token-matched reutiliza desde el paso 12.000 una muestra fresca de DCLM-edu de la misma distribucion (disjunta de los 50M documentos originales, que se perdieron antes de ejecutar la rama) y termina en el paso 16.202 con 33,745B tokens supervisados. Perdida de validacion (2.433 documentos retenidos): 2,668 en texto de asistente, 2,695 en texto de usuario y 2,511 en texto de documento.

SFT: una epoca sobre una mezcla de 400k conversaciones (`jkminder/model-raising-pb-100k-3c-mt-sft`, `dlab-spp/sp-sft-normal-300k` sin duplicados y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`), mismo stack (Megatron, Muon, ChatML sin turno de sistema, perdida solo en turnos de asistente), matrix LR 0.002 seleccionado de {0,0005, 0,001, 0,002, 0,005} por perdida en validacion, batch global 128 × 4.096, decaimiento lineal a 1/10 tras un 3% de warmup. Perdida SFT en validacion (1.998 conversaciones retenidas): 2,065. Los pesos HF verificados frente al checkpoint Megatron dan 2,0648 frente a 2,0647 (diferencia absoluta 0,0000).

## Capacidades
- Generacion de texto conversacional en ingles con formato ChatML sin turno de sistema.
- Razonamiento y conocimiento general limitados por su tamano (0,98B) y por el corpus de preentrenamiento (DCLM-edu).
- Capacidad de seguir instrucciones adquirida mediante SFT sobre mezclas de conversacion, incluyendo datos con citas constitucionales y datos de seguridad.
- Soporte de conversaciones multi-turno dentro de la ventana de 4.096 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No hay capacidades de vision, audio ni multimodalidad.
- Multilingue: solo ingles.

## Casos de uso
- Investigacion sobre preentrenamiento: sirve como punto de control en la ablacion token-matched para medir si la ventaja de la condicion usuario+asistente se explica por el recuento de tokens supervisados.
- Estudios de perdida enmascarada: permite comparar curvas de validacion (asistente 2,668, usuario 2,695, documento 2,511) con las otras condiciones del estudio manteniendo batch, seed y orden de datos.
- Reproduccion de resultados: los logs de wandb y la verificacion de pesos HF frente a Megatron permiten auditar la convergencia y la equivalencia numerica.
- Base para experimentos de SFT: se puede reentrenar la fase SFT con otros datos y comparar la perdida retenida (referencia 2,065 sobre 1.998 conversaciones).
- Evaluacion de formateo ChatML: validar plantillas, token de parada (`<|im_end|>` id 2, `<|endoftext|>` id 0) y comportamiento de generacion en pipelines de transformers o text-generation-inference.
- Docencia y experimentacion en modelos pequenos: con ~0,98B parametros y safetensors, es viable ejecutarlo y ajustarlo en recursos modestos para demostrar tecnicas de preentrenamiento con Muon y masking cross-document.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos reportados son perdidas de validacion:

| Conjunto | Metrica | Valor |
|---|---|---|
| Preentrenamiento (documento) | Perdida por token | 2,511 |
| Preentrenamiento (texto asistente) | Perdida por token | 2,668 |
| Preentrenamiento (texto usuario) | Perdida por token | 2,695 |
| SFT validacion (tokens asistente, 1.998 conv.) | Perdida | 2,065 |
| Verificacion HF vs Megatron (sft_val [3,4]) | Perdida HF / Megatron / diff | 2,0648 / 2,0647 / 0,0000 |

## Requisitos de hardware
- VRAM estimada: aproximadamente 2 GB en bf16/fp16 para pesos (~0,98B parametros), mas memoria de activaciones segun longitud de secuencia; no se publican medidas.
- GPU recomendadas: no disponible en la model card; por tamano, cualquier GPU consumer con 8 GB o mas (por ejemplo RTX 3060, 4060, 4070, 4090) deberia poder cargar el modelo en bf16.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 4 GB o mas en cuantizacion inferior y 8 GB en bf16; no hay datos oficiales de cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles (etiquetas del Hub); no se mencionan soporte oficial en llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No hay comparativas publicadas en la informacion disponible. Como referencia de categoria, los otros modelos del estudio 1PP (0,5B y 1,7B, y las variantes `1pp-1b-raw-sft` y la condicion usuario+asistente) comparten arquitectura, datos y licencia Apache 2.0; los datos concretos de esos modelos no se detallan en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| 1pp-1b-raw-tokmatch-sft | 0,98B | 4.096 | apache-2.0 | Rama token-matched, 33,745B tokens supervisados |
| 1pp-1b-raw-sft | ~1B (no detallado) | no disponible | apache-2.0 | Run de produccion del que deriva, checkpoint 12.000 |
| Otros tamanos del estudio 1PP (0,5B, 1,7B) | 0,5B / 1,7B | no disponible | apache-2.0 | Mismo estudio 3 × 3 |
| Alternativas externas de ~1B | no disponible | no disponible | no disponible | No se ofrecen datos en la informacion |

## Limitaciones y advertencias
- Artefacto de investigacion, no un asistente de proposito general: el propio autor lo indica en la model card.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo se entrena solo con datos DCLM-edu y mezclas de SFT en ingles.
- Riesgo de alucinacion: alto por su tamano (0,98B) y por la ausencia de evaluaciones factuales; las perdidas de validacion (~2,0-2,7) no garantizan correccion factual.
- Contexto limitado a 4.096 tokens; no apto para documentos o conversaciones largas.
- Solo ingles; el tokenizer es compartido con SmolLM2 pero no hay datos de evaluacion multilingue.
- Formato ChatML sin turno de sistema: los prompts con bloque de sistema se desvian de la distribucion de SFT y pueden degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantias de calidad para produccion.
- La rama token-matched vio solo el 55% de los documentos y computo de la condicion assistant-only, y usa una muestra fresca de DCLM-edu desde el paso 12.000 por perdida del corpus original; comparaciones directas con el run original estan afectadas por ese cambio de datos.
- No hay cuantizaciones GGUF ni pesos compatibles con llama.cpp publicados en el repositorio.
- El repositorio tiene 13 descargas y 0 likes; no existe evidencia de adopcion ni mantenimiento continuado del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-1b-raw-tokmatch-sft
- Modelo base de la rama: https://huggingface.co/Raghav-Singhal/1pp-1b-raw-sft
- Coleccion 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (preentrenamiento): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
- Dataset SFT: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Datasets SFT: dlab-spp/sp-sft-normal-300k y dlab-spp/sp-sft-safety-180k (referenciados en la model card, sin URL directa proporcionada)
