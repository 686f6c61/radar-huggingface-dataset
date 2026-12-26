# xv0y5ncu/Gemma-4-E4B-it-GLQ-3.5bpw-mix3-8

## Resumen

Gemma-4-E4B-it-GLQ-3.5bpw-mix3-8 es una cuantización de precisión mixta del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario xv0y5ncu. Aplica GLQ (Golay-Leech Quantization), un método basado en retículos E8 con asignación de bits guiada por sensibilidad, que reparte entre 3 y 8 bits por peso según la pérdida proxy de cada capa, con una media ponderada de 3,5 bpw.

El modelo conserva la naturaleza image-text-to-text del original (entrada de texto e imagen, salida de texto) y los 3.376.040.522 parámetros de los metadatos del Hub, pero reduce el repositorio a 6,8 GB y permite ejecutarlo en GPUs de consumo con motores como vLLM o transformers. Su relevancia está en la eficiencia: según la model card, a 3,5 bpw obtiene 0,5628 de precisión en mmlu_pro frente a 0,4696 de GGUF Q3_K_S (3,89 bpw) y 0,4818 de GGUF UD-IQ3_XXS (3,75 bpw), es decir, unos 9 puntos porcentuales más con menos bits.

Está pensado para desarrolladores e investigadores que necesitan un Gemma 4 multimodal de ~3,4B parámetros con buen equilibrio entre huella de memoria y calidad, ejecutable localmente o en servidores modestos sin renunciar al razonamiento con modo pensamiento activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Gemma 4; detalles internos no disponibles |
| Parametros totales | 3.376.040.522 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GLQ con precisión mixta 3-8 bpw (media 3,50 bpw); E8 lattice codebook de 65 536 entradas + RHT + LDLQ + RVQ con codebook secundario de 256 entradas; embeddings PLE a 4 bpw; embed_tokens, lm_head y normas en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM con `--quantization glq`) |

## Arquitectura y entrenamiento

El modelo es una cuantización derivada del Google Gemma-4-E4B-it, un transformers multimodal para entrada de imagen y texto. No se dispone de detalles del entrenamiento original (tokens, composición del dataset, RLHF/DPO) más allá de lo que aporta la model card de la cuantización.

El proceso de cuantización GLQ usa un codebook de retículo E8 de 65 536 entradas, transformada de Hadamard aleatoria (RHT), redondeo óptimo LDLQ y una segunda etapa de cuantización residual (RVQ) con 256 entradas. La calibración se hace con 128 muestras de 2048 tokens de C4. Un asignador greedy de ganancia marginal ordena las capas por pérdida proxy y reparte bits entre 3 y 8 bpw: 113 subcapas (74,6 % de los pesos) quedan a 3 bpw (principalmente mlp.gate_proj, up_proj y down_proj), mientras que las capas más sensibles (k_proj, per_layer_input_gate, etc.) suben hasta 8 bpw. El SQNR medio es de 21,77 dB. El proceso completo se realizó en una NVIDIA RTX PRO 6000 Blackwell (96 GB) en unos 8 minutos.

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline image-text-to-text).
- Modo pensamiento (`enable_thinking=true`), usado en la evaluación mmlu_pro de la model card.
- Conversación multi-turno (etiqueta `conversational`).
- Integración con tool calling/function calling: no disponible de forma explícita en la información; depende del modelo base.
- Razonamiento y matemáticas: no documentado específicamente.
- Multilingüe: limitado a inglés según la metadena `language: en`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Asistente multimodal local en GPU de consumo: con 3,5 bpw y un repo de 6,8 GB, el modelo cabe en tarjetas de 8-12 GB y permite responder consultas sobre imágenes sin depender de la nube.
- Prototipado de razonamiento visual con modo pensamiento: activando `enable_thinking=true` en vLLM se obtienen respuestas que puntúan 0,5628 en mmlu_pro a 2 % de muestra, suficiente para experimentación en tareas de razonamiento con entrada visual.
- Servicio de imagen-texto en producción con vLLM: `vllm serve ... --quantization glq` expone una API compatible con OpenAI; conviene fijar transformers <5.15 para evitar el fallo de `config.head_dim`.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia GLQ frente a GGUF Q3_K_S y UD-IQ3_XXS en experimentos de trade-off bits/calidad.
- Fine-tuning ligero sobre el modelo cuantizado (no recomendado sin LoRA en bf16 de las capas susceptibles): permite adaptar el modelo a dominios específicos manteniendo el tamaño reducido.
- Investigación de eficiencia energética y latencia en inferencia: la asignación mixta 3-8 bpw permite medir cuánta calidad se pierde al bajar de 4 bpw en un modelo multimodal de ~3,4B.

## Benchmarks y rendimiento

Evaluación en mmlu_pro con 2 % de muestra (n = 247), generación con `enable_thinking=true`:

| Variante | bpw (ponderado) | Acc | Error estándar | Motor | Respecto a bf16 |
|---|---|---|---|---|---|
| bf16 (referencia) | 16,0 | 0,6640 | 0,0289 | vLLM | 100 % |
| GLQ 3,5 mix 3-8 (este modelo) | 3,50 | 0,5628 | 0,0310 | vLLM | 84,8 % |
| GGUF Q3_K_S | 3,89 | 0,4696 | 0,0300 | llama.cpp | 70,7 % |
| GGUF UD-IQ3_XXS (calibrada) | 3,75 | 0,4818 | 0,0295 | llama.cpp | 72,6 % |
| GLQ uniforme 3,0 | 3,00 | 0,4413 | 0,0311 | vLLM | 66,5 % |

No se han publicado más resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes aparte de mmlu_pro).

## Requisitos de hardware

- Los pesos cuantizados suman 3 945 267 200 parámetros con una media de 3,50 bpw, aproximadamente 1,7 GB de pesos cuantizados; el repositorio ocupa 6,8 GB, por lo que la inferencia real depende de las capas bf16 (embed_tokens, lm_head, normas y PLE a 4 bpw) y de la caché KV.
- Cabe en GPUs de consumo con al menos 8 GB de VRAM de forma holgada; con 6 GB puede ser ajustado según la longitud de contexto.
- GPUs recomendadas para desarrollo: RTX 4090, RTX 3090, RTX A6000. Para producción de mayor throughput: L40S, A100 y H100.
- La cuantización se realizó en una RTX PRO 6000 Blackwell (96 GB), que es sobrada para el proceso.
- Motores soportados: transformers (con `glq.hf_integration` y transformers >=5.13.1,<5.15), vLLM (con `--quantization glq`, verificado en vLLM 0.27.1) y endpoints compatibles de Hugging Face. No hay soporte GGUF; llama.cpp no aplica a este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | bpw | mmlu_pro (2 %) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-E4B-it bf16 | 3,38B | 16,0 | 0,6640 | No disponible | Apache 2.0 | HF |
| Este modelo (GLQ 3,5 mix) | 3,38B | 3,50 | 0,5628 | No disponible | Apache 2.0 | HF, vLLM |
| GGUF Q3_K_S | 3,38B (aprox.) | 3,89 | 0,4696 | No disponible | Apache 2.0 (base) | llama.cpp |
| GGUF UD-IQ3_XXS | 3,38B (aprox.) | 3,75 | 0,4818 | No disponible | Apache 2.0 (base) | llama.cpp |
| GLQ uniforme 3,0 | 3,38B (aprox.) | 3,00 | 0,4413 | No disponible | Apache 2.0 | HF, vLLM |

## Limitaciones y advertencias

- Solo inglés (`language: en`); el comportamiento en castellano u otros idiomas no está documentado y puede degradarse.
- Solo multimodal imagen-texto; sin entrada de audio ni capacidades de generación de imágenes.
- Riesgo de alucinación en razonamiento multimodal, especialmente a 3,5 bpw (84,8 % de la precisión del bf16 en mmlu_pro).
- La versión 5.15.0 de transformers rompe Gemma 4 por el cambio a config por capa (`config.head_dim` lanza excepción); hay que fijar transformers >=5.13.1 y <5.15.
- Requiere el paquete `glq` y registrar `glq.hf_integration` antes de cargar en transformers; sin él, la configuración de cuantización no se reconoce.
- El aviso de la model card sobre la licencia Apache 2.0 remite a la licencia de Gemma 4; conviene revisar los términos de uso de Google antes de un despliegue comercial.
- El autor reporta una compatibilidad con vLLM verificada en una versión concreta (0.27.1); versiones posteriores del motor pueden requerir ajustes.
- No hay resultados de benchmarks fuera de mmlu_pro a 2 % de muestra; la evaluación puede no ser representativa para tareas de código, matemáticas o vision-language.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Gemma-4-E4B-it-GLQ-3.5bpw-mix3-8
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio GLQ: https://github.com/cnygaard/glq
