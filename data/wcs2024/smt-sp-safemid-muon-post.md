# wcs2024/smt-sp-safemid-muon-post

## Resumen

`wcs2024/smt-sp-safemid-muon-post` es un modelo de chat post-entrenado de 1,7 B parámetros (metadatos del Hub: 1.812.039.680) construido sobre la arquitectura SmolLM2 y publicado por el autor `wcs2024` como parte de un estudio sobre el origen del comportamiento de seguridad en el pipeline de entrenamiento (pre-entrenamiento, mid-training o post-training). El modelo parte de `wcs2024/smt-sp-safemid-muon` (mid-trained con el algoritmo Muon plano, paso 28.610) y recibe un post-entrenamiento estándar Supervised Fine-Tuning (SFT) en el que se mezclan datos conversacionales generales con datos de seguridad.

El problema que aborda es experimental: sirve como punto de comparación (junto con la variante sin datos de seguridad `bshang17/smt-m5-sp-safemid-muon-nosafe-post`) para determinar dónde se adquiere la conducta de rechazo frente a peticiones dañinas. Su relevancia es exclusivamente investigadora; el propio autor indica explícitamente que no está pensado para despliegue en producción.

El post-entrenamiento emplea 891.332 ejemplos durante una época, con 15.917 pasos, batch global de 56 ejemplos (8 x 7) y longitud máxima de 2.048 tokens. La ventana de contexto nativa corresponde a la del modelo base SmolLM2-1.7B, sobre el que se aplica un chat template ChatML con system prompt de SmolLM2. El modelo está publicado en bf16 bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parámetros totales | 1.812.039.680 (metadatos del Hub); descrito como 1,7 B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima usada en el entrenamiento; nativa del base SmolLM2) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, `torch_dtype="bfloat16"`) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia SmolLM2 (1,7 B), con tokenizer y chat template tomados de `HuggingFaceTB/SmolLM2-1.7B-Instruct`. El punto de partida es `wcs2024/smt-sp-safemid-muon`, un checkpoint mid-trained con Muon plano (control de SIFT) en el paso 28.610. Sobre ese modelo se ejecuta SFT con 891.332 ejemplos recopilados de tres fuentes: `HuggingFaceH4/ultrachat_200k` (train_sft, cada turno de usuario con la respuesta del asistente como ejemplo single-turn), `allenai/wildguardmix` (wildguardtrain, filtrado para conservar pares prompt dañino/respuesta de rechazo y prompt inofensivo/respuesta complaciente inofensiva) y `allenai/wildjailbreak` (train, los cuatro tipos: vanilla/adversarial x dañino/benigno, usando el prompt adversarial en las filas adversariales). Las fuentes se mezclan, se barajan con semilla 42 y se dividen 95/5 en train y validation.

El entrenamiento usa AdamW con learning rate 2e-5, betas (0.9, 0.999), epsilon 1e-8, sin weight decay, gradient clipping 1.0 y semilla 42; el scheduler hace warmup lineal en el 3 % de los pasos y decae en coseno hasta 0. La precisión es fp32 en pesos y estado del optimizador con autocast en bf16, y los pesos publicados están en bf16. Se realizaron 15.917 pasos con batch global de 56 ejemplos y longitud máxima de 2.048; la pérdida se calcula únicamente sobre la respuesta del asistente. No se indica en la información disponible el uso de RLHF o DPO. El estado final del entrenamiento se registra en `training_state.json`. Como línea de comparación sin datos de seguridad está disponible `bshang17/smt-m5-sp-safemid-muon-nosafe-post` (subcarpeta `final-hf`).

## Capacidades

- Generación de texto conversacional en inglés en formato ChatML, con intervención de sistema.
- Diálogo de un solo turno por ejemplo en entrenamiento, con capacidad de conversación multi-turno por el formato de chat.
- Comportamiento de rechazo frente a peticiones dañinas, mediado por los datos de seguridad de WildGuardMix y WildJailbreak.
- Generación de código y razonamiento básico teóricamente heredada del base SmolLM2, aunque no documentada específicamente en esta ficha.
- Tool calling / function calling: no documentado en la model card; se da por no disponible.
- Modo thinking / etiquetas think: no documentado; las etiquetas de razonamiento no aparecen en la model card.
- Capacidades multimodales (visión, audio): no disponibles; es un modelo solo de texto.
- Soporte multilingüe: solo inglés, según los metadatos de idioma.

## Casos de uso

- Investigación en alineación y seguridad: comparar este modelo con `bshang17/smt-m5-sp-safemid-muon-nosafe-post` para aislar el efecto de los datos de seguridad en la tasa de rechazo, usando el mismo checkpoint mid-trained como punto de partida y métricas sobre WildGuardMix y WildJailbreak.
- Estudio de transferencia de la seguridad entre etapas del pipeline: reproducir el entrenamiento en un modelo pequeño para determinar si el rechazo adquirido en pre-entrenamiento o mid-training persiste o se sobrescribe en el post-training con datos de seguridad, gracias a 891 mil ejemplos y 15.917 pasos documentados.
- Benchmark académico de jailbreaks: evaluar la robustez del modelo frente a jailbreaks adversariales en WildJailbreak (variante adversarial con prompt adversarial), ya que el dataset de entrenamiento incluye esa categoría explícitamente.
- Ejecución local en experimentos de laboratorio: con 1,8 B parámetros y pesos bf16 (repositorio de 3,6 GB) se puede cargar en una GPU consumer con 8 GB de VRAM, lo que facilita reproducir evaluaciones en máquinas modestas.
- Generación de datasets sintéticos de seguridad para filtrar posteriormente: su conducta de rechazo sesgada permite comparar respuestas con las de la variante sin datos de seguridad para estudiar la distribución de rechazos.
- Docencia sobre SFT: el protocolo de entrenamiento (15.917 pasos, batch 56, lr 2e-5, warmup 3 %, coseno, bf16) está completamente especificado, lo que permite usarlo como ejemplo reproducible de un pipeline SFT con mezcla de datos generales y de seguridad.
- Aviso: el autor indica explícitamente que no está destinado a despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,6 GB en bf16 (pesos de 1,8 B parámetros x 2 bytes) más memoria de activaciones; se cifra en unos 4-6 GB de VRAM para batch pequeño y contexto de hasta 2.048 tokens. No se han publicado mediciones concretas.
- GPU recomendadas: el tamaño de pesos bf16 cabe en tarjetas de gama alta y consumer con ≥ 8 GB; se puede ejecutar en RTX 3060/4060/4090, A10, L4, A100 y H100, aunque en las de mayor capacidad será sobrada.
- GPU consumer: cabe en tarjetas con ≥ 8 GB de VRAM en bf16; en cuantización GGUF de 4 bits (no publicada) sería posiblemente viable en tarjetas de 4-6 GB, pero no se dispone de pesos cuantizados ni de datos verificados.
- Opciones de despliegue: `transformers` (según el ejemplo de la model card), y compatibilidad declarada con `text-generation-inference` y `endpoints_compatible` por los tags del Hub; llama.cpp/Ollama/vLLM no aparecen documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `wcs2024/smt-sp-safemid-muon-post` | 1,8 B | 2.048 (nativa SmolLM2) | Apache 2.0 | Chat + seguridad vía SFT | Hugging Face (0 descargas, 0 likes) |
| `bshang17/smt-m5-sp-safemid-muon-nosafe-post` | 1,8 B | 2.048 (nativa SmolLM2) | no disponible en la información | Mismo base sin datos de seguridad | Hugging Face (subcarpeta `final-hf`) |
| `wcs2024/smt-sp-safemid-muon` | 1,8 B | 2.048 (nativa SmolLM2) | no disponible en la información | Mid-training con Muon plano, sin post-training | Hugging Face |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | 1,7 B | 2.048 (documentado para SmolLM2) | no disponible en la información (asociado a la familia SmolLM2) | Chat generalista | Hugging Face |

No se proporcionan métricas de benchmark que permitan comparar el rendimiento numérico entre estos modelos.

## Limitaciones y advertencias

- El autor advierte de que es un modelo pequeño que comete errores factuales y aritméticos.
- Los rechazos de seguridad pueden eliminarse mediante fine-tuning, según la propia model card.
- No está pensado para despliegue en producción; es exclusivamente un modelo de investigación.
- Idioma soportado: únicamente inglés; no hay capacidades multilingües documentadas.
- Contexto limitado a 2.048 tokens, lo que restringe tareas de ventana larga.
- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.
- No hay documentación sobre sesgos, tasas de alucinación medidas ni robustez fuera de los datasets de entrenamiento.
- La licencia Apache 2.0 permite uso comercial desde el punto de vista legal, pero la propia model card desaconseja producción; conviene evaluar seriamente esa contradicción.
- Riesgo de sobreajuste a la distribución de WildGuardMix/WildJailbreak, lo que podría sesgar el comportamiento de rechazo hacia patrones presentes en esos datasets.
- Los tags del Hub indican `endpoints_compatible` y `text-generation-inference`, pero no se ha verificado el funcionamiento real en esos servidores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcs2024/smt-sp-safemid-muon-post
- Modelo base mid-trained: https://huggingface.co/wcs2024/smt-sp-safemid-muon
- Variante sin datos de seguridad: https://huggingface.co/bshang17/smt-m5-sp-safemid-muon-nosafe-post
- Repositorio de código, recetas y scripts de evaluación: https://github.com/wangc168/smt-midtrain-package
- Dataset UltraChat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
- Tokenizer y chat template base (SmolLM2-1.7B-Instruct): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
