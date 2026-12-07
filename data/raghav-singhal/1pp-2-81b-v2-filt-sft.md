# Raghav-Singhal/1pp-2.81b-v2-filt-sft

## Resumen

1pp-2.81b-v2-filt-sft es un modelo de lenguaje de 2.807.699.328 parametros desarrollado por Raghav-Singhal (EPFL DLAB) como parte del proyecto One Persona Pretraining (1PP). Se trata de la variante "filtered" de la escala v2 de la escalera de scaling 1PP: un modelo base de 2,81B parametros (seed 28) preentrenado sobre el corpus crudo de 1PP (documentos DCLM-edu originales) y posteriormente afinado con supervisión (SFT) sobre un mix de 400k conversaciones.

La particularidad de esta variante "filt" es que reproduce el run raw leyendo exactamente los mismos documentos en el mismo orden y con el mismo schedule, pero un clasificador de seguridad basado en gte marco 3.869.498 documentos (4,6%) con puntuacion maxima por chunk igual o superior a 3. Esos documentos permanecen en las secuencias de entrenamiento (en contexto) pero no contribuyen a la perdida; el resto se entrena igual que en el run raw. Esto permite comparar de forma controlada el efecto del filtrado de datos sin alterar el empaquetado ni el orden de las secuencias.

El modelo es un artefacto de investigacion, no un asistente de proposito general. Su relevancia es metodologica: sirve para estudiar como el filtrado de documentos toxicos o de baja calidad afecta a las capacidades del modelo cuando solo se elimina su contribucion al loss, manteniendolos en contexto. La arquitectura es un decoder estilo Llama de 24 capas con 2.688 de hidden, FFN SwiGLU de 10.752, 21 cabezas de atencion y 7 KV heads, contexto de 4.096 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 2.688, FFN 10.752 SwiGLU, 21 cabezas / 7 KV heads, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 2.807.699.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors bf16 es convertible a GGUF/AWQ/GPTQ por terceros) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de estilo Llama con 24 capas, dimension oculta 2.688, FFN de 10.752 con activacion SwiGLU, 21 cabezas de atencion con 7 KV heads (GQA, head dim 128), RMSNorm, RoPE con base 10.000, embeddings de entrada y salida no atados y sin biases ni QK-norm. El tokenizer usa el vocabulario de SmolLM2 (49.152 tokens) mas un token `<|pad|>`; `<|endoftext|>` actua como token de fin de documento. El preentrenamiento se realizo sobre 53.709 pasos del stream alineado por pasos del run raw, lo que equivale a 112,64B posiciones de token, con batch global de 512 × 4.096 tokens y mascara de atencion entre documentos.

El optimizador es Muon (shape scaling, LR matricial 0,005) para las matrices y Adam para el resto de parametros (LR 1,29e-3 para embeddings y capa de salida, 3e-3 para las normas), con warmup de 3.378 pasos, fase constante y decaimiento lineal en los ultimos 5.370 pasos hasta 1/100, weight decay 0,1, init std 0,0078 y entrenamiento en bf16. La innovacion metodologica clave es el filtrado con perdida enmascarada: los 3.869.498 documentos marcados por el clasificador gte (4,6% del corpus) se mantienen en las secuencias de entrenamiento pero sin contribuir al loss, de modo que el empaquetado de datos es identico byte a byte al del run raw. El SFT se hizo durante una epoca sobre un mix de 400k conversaciones (98,5k multi-turno de `jkminder/model-raising-pb-100k-3c-mt-sft`, 271,6k de `dlab-spp/sp-sft-normal-300k` sin duplicados y 30k de `dlab-spp/sp-sft-safety-180k`), con la misma pila Megatron/Muon, sin turno de sistema, loss solo en turnos del asistente, LR matricial 0,001, batch global 128 × 4.096 y decaimiento lineal a 1/10 tras un warmup del 3%. El modelo fue reafinado el 2026-11-21 porque la version anterior (LR matricial 0,002) colapsaba fuera del formato de chat; esta version paso la puerta de calidad con PIQA, ARC-Easy y TriviaQA cercanos a sus modelos hermanos y como maximo un 40% de respuestas sin sentido a preguntas seguras formuladas fuera del template de chat.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML sin turno de sistema.
- Razonamiento basico y respuesta a preguntas factuales (validado con PIQA, ARC-Easy y TriviaQA en la puerta de calidad del reafinado).
- Seguimiento de instrucciones multi-turno, entrenado sobre conversaciones multi-turno con track de constitucion citada.
- Comportamiento de rechazo o seguridad aprendido del subconjunto de seguridad del SFT (30k conversaciones).
- No soporta tool calling ni function calling de forma nativa (no documentado en la model card).
- No soporta agentes ni razonamiento multi-paso explicito; no hay modo thinking ni etiquetas think.
- Sin capacidades de vision, audio ni multimodalidad.
- Multilingue limitado: solo ingles segun la model card.
- Capacidad de continuacion de texto fuera del template de chat, aunque degradada (hasta un 40% de respuestas sin sentido a preguntas seguras fuera del formato).

## Casos de uso

- Investigacion sobre filtrado de datos: comparar esta variante "filt" con el run raw (`1pp-2.81b-v2-raw-base`) para medir el efecto de eliminar la contribucion al loss de documentos marcados por un clasificador de seguridad, manteniendolos en contexto. Es el uso principal declarado por el autor.
- Reproducibilidad de experimentos de scaling: al compartir schedule, orden de documentos y receta de SFT con los modelos hermanos de la escalera 1PP, sirve como baseline controlado en estudios de ablacion de datos.
- Evaluacion de clasificadores de seguridad: permite analizar si el filtrado por perdida enmascarada reduce comportamientos toxicos sin degradar tareas de conocimiento general.
- Generacion de texto conversacional en ingles para prototipos: con 4.096 tokens de contexto y formato ChatML, es util para demos de chatbot de dominio acotado donde no se requiera tool calling.
- Fine-tuning posterior como base pequena: sus 2,81B parametros y licencia Apache 2.0 permiten ajustarlo para tareas especificas de NLP en ingles con recursos moderados.
- Estudio de colapso fuera de distribucion: util para investigar por que el SFT con LR alto colapsa fuera del template de chat y como el reafinado con LR 0,001 lo mitiga.
- Benchmark de pipelines de entrenamiento Megatron/Muon: el modelo documenta verificacion de pesos HF frente al checkpoint Megatron con diferencias de loss de 0,0000, lo que lo hace util como referencia de conversion.

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo se reportan perdidas de validacion:

| Conjunto | Metrica | Valor |
|---|---|---|
| Base, texto de documento | loss por token | 2,325 |
| Base, texto de asistente | loss por token | 2,383 |
| Base, texto de usuario | loss por token | 2,452 |
| SFT, tokens de asistente (1.998 conversaciones held-out) | loss | 1,846 |
| Verificacion HF vs Megatron (sft_val segmentos [3, 4]) | loss HF / Megatron / diff | 1,8458 / 1,8457 / 0,0000 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,6 GB solo para pesos (2,81B × 2 bytes), mas overhead de activaciones y KV cache; en la practica unos 7-9 GB con contexto completo de 4.096 tokens.
- En cuantizacion de 8 bits: unos 2,8 GB de pesos; en 4 bits: unos 1,4 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; para inferencia basta una RTX 4090 (24 GB), RTX 3090 (24 GB), L40S o incluso GPUs consumer de 12-16 GB en cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y similares con 12 GB o mas en bf16; en 8 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); conversion a GGUF para llama.cpp/Ollama y a vLLM es posible pero no esta documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| 1pp-2.81b-v2-filt-sft | 2,81B | 4.096 | Apache 2.0 | en | Variante filtrada con perdida enmascarada; SFT sobre 400k conversaciones |
| 1pp-2.81b-v2-raw-base | 2,81B | 4.096 | Apache 2.0 | en | Run raw de referencia del mismo proyecto, sin filtrado; base sin SFT |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | en (multilingue parcial) | Modelo pequeno de Hugging Face; contexto mayor y ecosistema mas amplio |
| Qwen2.5-3B | 3,1B | 32.768 | Apache 2.0 | multilingue | Contexto mucho mayor, tool calling y cuantizaciones oficiales |

La comparativa con modelos de terceros es orientativa: no se dispone de resultados de benchmarks del 1pp-2.81b-v2-filt-sft que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo declara explicitamente como no apto para uso como asistente de proposito general.
- Solo ingles: no hay soporte multilingue documentado.
- Contexto corto: 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion: es un modelo de 2,81B entrenado sobre 112,64B tokens; su conocimiento factual es limitado y propenso a errores.
- Degradacion fuera del template de chat: incluso tras el reafinado, hasta un 40% de respuestas a preguntas seguras formuladas sin el template pueden ser sin sentido.
- Sin tool calling ni soporte de agentes: no apto para pipelines que requieran function calling.
- Sesgos: el corpus DCLM-edu y los datasets de SFT pueden introducir sesgos de dominio, demograficos y de estilo; el filtrado por clasificador gte no garantiza eliminacion total de contenido toxico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion y el autor no ofrece garantias.
- Sin cuantizaciones oficiales ni benchmarks publicados: la evaluacion en produccion requeriria trabajo adicional del integrador.
- Fecha de creacion futura (2026-11-19) en los metadatos de Hugging Face: conviene verificar la vigencia y el historial de pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-filt-sft
- Modelo raw de referencia: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-raw-base
- Coleccion 1PP: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (pretraining): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
- Dataset SFT multi-turno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Dataset SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Dataset SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
