# spadeMIA/falcon-h1-7b-base-biomedical-lora-r16

## Resumen

`spadeMIA/falcon-h1-7b-base-biomedical-lora-r16` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `tiiuae/Falcon-H1-7B-Base` por el SPADE Lab de la Universidad Koç. No es un modelo completo, sino un checkpoint de adaptadores de rango 16 destinado a investigación de inferencia de pertenencia (*membership inference*): el adaptador se ha ajustado sobre 10.000 registros del split `train` de `spadeMIA/BioMedical_Corpus_1024_2040`, todos ellos positivos en pertenencia, para permitir experimentos de ataque de membresía sobre el modelo base.

El modelo base es un decoder híbrido atención + Mamba-2 (`FalconH1ForCausalLM`) con 44 capas, dimensión oculta 3072, vocabulario de 130.048 tokens y una longitud máxima de posición de 262.144 tokens. El adaptador entrena 50.479.616 parámetros (0,6611% del total de 7.636.128.352) durante 2 épocas con precisión bf16.

Su relevancia es metodológica más que de producto: ofrece un artefacto reproducible (revisión fijada del modelo base, configuración LoRA y de entrenamiento documentadas) para estudiar privacidad y filtración de datos en modelos de dominio biomédico, no un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido atención + Mamba-2 (`FalconH1ForCausalLM`, `model_type=falcon_h1`) |
| Parametros totales | 7.636.128.352 en el modelo base; 50.479.616 entrenables en el adaptador (0,6611%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`); entrenamiento con techo de validación de 3072 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos de adaptador LoRA en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0,4 GB) |

## Arquitectura y entrenamiento

El modelo base combina capas de atención con capas Mamba-2 en un decoder de 44 capas (`hidden_size=3072`, `vocab_size=130048`, `mamba_d_state=256`, `mamba_chunk_size=128`, `rope_theta=1e11`). El adaptador LoRA tiene rango 16, alpha 32, dropout 0,05 y se aplica a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` e `in_proj`, con 352 módulos envueltos (44 por cada uno de los 8 tipos). Quedan excluidos `conv1d` y `out_proj`, que se pasan directamente al kernel Mamba personalizado y evitan el forward de LoRA, siguiendo la guía de fine-tuning de Falcon-H1 de TII.

El entrenamiento usa 2 épocas sobre 10.000 filas del split `train` del corpus biomédico, con learning rate constante de 2e-4, warmup ratio 0,01, weight decay 0,0, max grad norm 1,0, batch efectivo de 32 (batch 1 × acumulación 32), precisión bf16, TF32 activo, gradient checkpointing y optimizador `adamw_torch` con semilla 42. Las secuencias no se truncan: la longitud máxima observada es 2.901 tokens (texto + EOS), con media 2.180,7 y mediana 2.209,0; 8.796 de las 10.000 filas superan los 2.048 tokens. La tokenización usa el tokenizer del modelo base sin BOS, con `<|end_of_text|>` (id 11) como EOS y como pad (padding enmascarado en la pérdida).

## Capacidades

- Generación de texto condicionada por el adaptador sobre el modelo base Falcon-H1-7B-Base; no se documentan capacidades específicas del adaptador en la model card.
- El modelo base es un decoder causal de propósito general; el adaptador no añade tool calling, function calling ni capacidades de agente documentadas.
- No se documenta soporte de razonamiento multi-paso, modo thinking, visión ni audio.
- Capacidades multilingües: no disponibles.
- Uso previsto: investigación de membership inference y evaluación de privacidad sobre datos biomédicos, no despliegue como asistente.

## Casos de uso

- Investigación de membership inference: el adaptador se ha entrenado exclusivamente sobre registros positivos de pertenencia, lo que permite medir la señal de pérdida del modelo base con y sin adaptador y calibrar ataques de membresía sobre corpus biomédicos.
- Auditoría de privacidad en modelos de dominio sanitario: sirve como artefacto controlado para estimar cuánta información de un corpus clínico concreto queda reflejada en el modelo base tras un ajuste LoRA.
- Reproducibilidad de experimentos de privacidad: la revisión del modelo base está fijada (`c9a4cbb95c01b1ede39f69eda083d03d8903b8f0`) y la configuración de entrenamiento está documentada, lo que facilita replicar resultados en otros laboratorios.
- Evaluación de métodos de defensa (DP-SGD, regularización, filtrado de datos): el adaptador actúa como referencia de línea base sin defensas frente a la que comparar variantes.
- Estudio de transferencia de adaptadores LoRA en arquitecturas híbridas atención + Mamba-2: permite analizar cómo se comportan los adaptadores en módulos Mamba (`in_proj`) frente a módulos de atención.
- Benchmarking de tokenizadores y longitudes de secuencia: el corpus documenta estadísticas detalladas de tokens (mín. 1.063, máx. 2.901) que sirven para validar pipelines de tokenización en modelos con vocabulario de 130.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,4 GB en safetensors; el modelo base de 7,6B parámetros requiere aproximadamente 15-16 GB en bf16/fp16, unos 8-9 GB en cuantización de 8 bits y unos 4-5 GB en 4 bits (estimaciones según el tamaño del modelo base, no publicadas en la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs consumer con 8-12 GB solo con cuantización de 4 u 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: el adaptador es PEFT y se carga con la librería `peft` sobre el modelo base; para servicio se puede combinar con vLLM, TGI o llama.cpp (este último requiere fusionar el adaptador y convertir a GGUF). No se documentan recetas específicas de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spadeMIA/falcon-h1-7b-base-biomedical-lora-r16` | 7,6B base + 50,5M adaptador | 262.144 | Adaptador LoRA sobre decoder híbrido | no disponible | Hugging Face (46 descargas) |
| `tiiuae/Falcon-H1-7B-Base` | 7,6B | 262.144 | Decoder híbrido atención + Mamba-2 | no disponible en esta ficha | Hugging Face (modelo base) |
| Adaptadores LoRA biomédicos sobre Llama-3-8B | ~8B base + adaptador | 8.192 | Transformer denso | variable según autor | Hugging Face |
| Adaptadores LoRA biomédicos sobre Mistral-7B | ~7,2B base + adaptador | 32.768 | Transformer denso | Apache 2.0 (base) | Hugging Face |

La comparativa se limita a características estructurales: no hay datos de rendimiento publicados para este adaptador. Frente a adaptadores sobre Llama-3-8B o Mistral-7B, la diferencia principal es la arquitectura híbrida Mamba-2 y el contexto de 262.144 tokens del modelo base.

## Limitaciones y advertencias

- El artefacto es un adaptador de investigación para membership inference, no un modelo listo para uso clínico ni para producción.
- La licencia no está declarada en el repositorio; no se puede asumir uso comercial sin consultar al autor y a la licencia del modelo base.
- Los idiomas soportados no están documentados.
- El adaptador se ha entrenado solo con registros positivos de pertenencia y sobre un corpus biomédico concreto; su comportamiento fuera de ese dominio no está evaluado.
- El modelo base es de tipo base (no instruct), por lo que no sigue instrucciones de forma fiable sin ajuste adicional.
- El adaptador no modifica `conv1d` ni `out_proj` del bloque Mamba, lo que limita la expresividad del ajuste en esas capas.
- No hay checkpoints intermedios ni evaluación de pérdida en el split de test; solo se registró eval-loss sobre `train[:50]` con fines de monitorización.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Para puntuar el adaptador hay que replicar exactamente la tokenización (`add_special_tokens=False`, sin BOS ni EOS añadido) y usar la revisión fijada del modelo base; de lo contrario los resultados no son comparables.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/spadeMIA/falcon-h1-7b-base-biomedical-lora-r16
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/spadeMIA/BioMedical_Corpus_1024_2040
- Revisión fijada del modelo base: `c9a4cbb95c01b1ede39f69eda083d03d8903b8f0`
