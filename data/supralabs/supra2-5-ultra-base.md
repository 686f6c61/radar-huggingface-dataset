# SupraLabs/Supra2.5-Ultra-Base

## Resumen

Supra2.5 Ultra Base es un modelo de lenguaje causal compacto de 148,9 millones de parámetros entrenado desde cero por SupraLabs. Emplea una arquitectura decoder-only compatible con Qwen3 (`Qwen3ForCausalLM`) pero con dimensiones y tokenizador propios: 16 capas, anchura oculta de 768, atención con grouped-query attention (12 cabezas de consulta, 4 de clave/valor) y un tokenizador byte-level BPE de 32.000 tokens. No se inicializa desde pesos de Qwen, sino que reutiliza los componentes de bloque de esa familia.

El modelo se distribuye como checkpoint base (pretrained, sin ajuste instructivo ni alineamiento por RLHF/DPO) y está pensado para servir de punto de partida a desarrolladores que necesitan un modelo pequeño, entrenable y desplegable en hardware modesto. Su ventana de contexto es de 2.048 tokens y su idioma principal es el inglés, con presencia de lenguajes de programación en el corpus.

Es relevante en el segmento de modelos sub-200M, donde compite directamente con SmolLM2-135M, MobileLLM-R1-140M y la generación previa de SupraLabs. Su licencia Apache 2.0 y su exportación estándar a Transformers (sin código remoto personalizado) facilitan su integración en pipelines existentes y su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, compatible con Qwen3 (`Qwen3ForCausalLM`) |
| Parametros totales | 148.864.256 (148,9M), contando embeddings atados una sola vez |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en FP32; admite cuantizacion estandar a traves de herramientas como llama.cpp o bitsandbytes, pero no se documenta) |
| Idiomas soportados | Ingles (principal); el entrenamiento incluye lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32, preservando los pesos del checkpoint) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con 16 capas, anchura oculta de 768 y anchura de feed-forward de 2.688 con activacion SwiGLU. Usa 12 cabezas de consulta y 4 cabezas de clave/valor (grouped-query attention) con dimension de cabeza 64, codificacion posicional RoPE con theta de 100.000, normalizacion RMSNorm (epsilon 1e-6) y normalizacion QK por cabeza. Los embeddings de entrada y salida estan atados y el vocabulario es de 32.000 tokens con un tokenizador byte-level BPE propio y congelado.

El entrenamiento se realizo desde cero sobre un presupuesto de 150.000 millones de tokens, con el checkpoint publicado en el paso 273.085. La mezcla de datos fue: Ultra-FineWeb ingles (45 %, 67,5B tokens), DCLM `dclm_100bt` (25 %, 37,5B tokens), Cosmopedia V2 de `smollm-corpus` (10 %, 15B tokens), UltraData-Code L2 (15 %, 22,5B tokens) y UltraData-Math L1 (5 %, 7,5B tokens). El corpus de codigo cubre Python, JavaScript, Java, C++, C#, Go, PHP, Rust, Ruby, Shell y R. El optimizador combina Muon2 para pesos matriciales (learning rate pico 0,02, betas 0,95/0,95, 3 iteraciones de Newton-Schulz) y AdamW para embeddings y normalizacion (learning rate pico 6e-4, minimo 6e-5, betas 0,9/0,95), con warm-up de 1B tokens seguido de decaimiento coseno, batch global de 524.288 tokens, weight decay 0,1 y gradient clipping 1,0. El entrenamiento uso BF16 con TF32 y optimizaciones de `torch.compile`, RMSNorm nativa y atencion cuDNN.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base, sin ajuste instructivo.
- Razonamiento basico y respuesta a preguntas de conocimiento general (evaluado en ARC-Easy, ARC-Challenge, PIQA, HellaSwag).
- Aritmetica simple y problemas matematicos de baja complejidad (evaluado en ArithMark-3).
- Generacion y continuacion de codigo en Python, JavaScript, Java, C++, C#, Go, PHP, Rust, Ruby, Shell y R, gracias a los 22,5B tokens de codigo del corpus.
- Capacidad de continuacion de texto y few-shot prompting al ser un modelo base.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision ni audio.
- Multilingue limitado: el modelo card solo declara ingles como idioma principal.

## Casos de uso

- Punto de partida para fine-tuning: al ser un checkpoint base con licencia Apache 2.0 y exportacion estandar a Transformers, sirve para ajustar tareas especificas (clasificacion, extraccion, resumen) con datasets pequenos y GPUs de consumo.
- Generacion de texto en el borde (edge): con 148,9M de parametros y contexto de 2.048 tokens, puede ejecutarse en CPU o en GPUs integradas para autocompletado, correccion o generacion de plantillas en aplicaciones locales.
- Prototipado rapido de asistentes conversacionales: tras un ajuste instructivo, el modelo puede gestionar dialogos cortos de uno o dos turnos en ingles para demos y pruebas de concepto.
- Autocompletado de codigo en editores: su entrenamiento con 22,5B tokens de codigo en once lenguajes permite usarlo como modelo de completado ligero en entornos con recursos limitados.
- Investigacion en eficiencia de entrenamiento: la publicacion de la configuracion completa (Muon2, mezcla de datos, schedule) lo convierte en una referencia reproducible para estudiar recetas de entrenamiento de modelos pequenos.
- Filtrado y clasificacion de texto a gran escala: al ser pequeno y rapido, puede desplegarse en batch para tareas de etiquetado, deduplicacion o scoring de calidad sobre grandes volumenes de documentos.
- Educacion y ensenanza: util como ejemplo didactico de arquitectura Qwen3-compatible con dimensiones reducidas para cursos de LLMs y practicas de inferencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (INT es una metrica agregada interna del autor; mejor cuanto mayor):

| Modelo | Parametros | ARC-Easy | ARC-Challenge | PIQA | HellaSwag | ArithMark-3 | INT |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-X3-150M | 149,0M | 59,64 % | 31,31 % | 71,33 % | 46,16 % | 50,90 % | 33,05 |
| SmolLM2-135M | 135,0M | 58,63 % | 29,69 % | 68,44 % | 43,22 % | 39,20 % | 27,13 |
| **Supra2.5 Ultra Base** | **148,9M** | **53,70 %** | **27,22 %** | **69,10 %** | **41,96 %** | **39,70 %** | **25,80** |
| SmolLM-135M | 135,0M | 56,31 % | 29,01 % | 68,28 % | 42,70 % | 36,80 % | 25,74 |
| MobileLLM-R1-140M-base | 140,0M | 49,92 % | 24,74 % | 63,22 % | 33,84 % | 65,70 % | 24,64 |
| GPT-X2-125M | 125,0M | 51,47 % | 27,82 % | 67,30 % | 40,41 % | 37,20 % | 23,36 |
| Supra2-100M-Base | 100,7M | 47,81 % | 24,83 % | 65,40 % | 35,98 % | 36,90 % | 19,41 |
| OPT-125M | 125,0M | 40,28 % | 22,70 % | 62,24 % | 31,31 % | 35,20 % | 13,80 |
| GPT-2 | 124,0M | 39,35 % | 22,35 % | 62,08 % | 31,26 % | 35,70 % | 13,58 |
| Pythia-160M | 162,3M | 39,65 % | 23,63 % | 61,97 % | 30,27 % | 35,10 % | 13,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 los pesos ocupan aproximadamente 0,6 GB; en BF16, unos 0,3 GB; una cuantizacion a 8 bits rondaria los 0,15 GB y a 4 bits unos 0,08 GB (estimaciones calculadas a partir de los 148,9M de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; A100, H100 o RTX 4090 quedan sobredimensionadas para inferencia y solo se justifican para entrenamiento o fine-tuning.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1060 6GB, RTX 3050, RTX 4060, etc.) e incluso en CPU para generacion en batch.
- Opciones de despliegue: Transformers (validado con la version 5.20.2), text-generation-inference (etiqueta presente en el repo), endpoints compatibles; llama.cpp, Ollama o vLLM requeririan conversion a GGUF o configuracion adicional no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | INT | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Supra2.5 Ultra Base | 148,9M | 2.048 | 25,80 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135,0M | 8.192 (segun model card de HuggingFaceTB; no verificado aqui) | 27,13 | Apache 2.0 | Hugging Face |
| MobileLLM-R1-140M-base | 140,0M | no disponible | 24,64 | no disponible en esta ficha | Hugging Face |
| GPT-X3-150M | 149,0M | no disponible | 33,05 | no disponible en esta ficha | Hugging Face |

SmolLM2-135M supera a Supra2.5 Ultra en todos los benchmarks publicados y ofrece mayor contexto. MobileLLM-R1-140M-base queda por debajo en la metrica INT pero destaca en ArithMark-3 (65,70 % frente a 39,70 %). GPT-X3-150M lidera la tabla comparativa con INT 33,05. Supra2.5 Ultra se posiciona por encima de SmolLM-135M (25,74) y claramente por encima de OPT-125M, GPT-2 y Pythia-160M.

## Limitaciones y advertencias

- Es un modelo base sin alineamiento: no sigue instrucciones de forma fiable ni rechaza peticiones daninas; requiere fine-tuning instructivo o RLHF/DPO antes de uso conversacional en produccion.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idioma principal ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera bajo.
- Riesgo de alucinacion inherente a los modelos de este tamano, especialmente en tareas de conocimiento factual y aritmetica mas alla de lo simple.
- Sesgos potenciales heredados de los corpus web (Ultra-FineWeb, DCLM) y de contenido sintetico (Cosmopedia V2), no documentados ni mitigados por el autor.
- La licencia Apache 2.0 cubre los pesos del modelo, pero las licencias de los datasets de entrenamiento y de su contenido upstream son independientes y deben revisarse por separado para uso comercial.
- El modelo usa un tokenizador propio de 32.000 tokens; no es compatible con tokenizadores de Qwen ni de SmolLM, lo que complica la reutilizacion de prompts o pipelines existentes.
- No hay informacion publicada sobre cuantizaciones oficiales, latencia, throughput ni resultados en tareas de codigo o matematicas mas alla de ArithMark-3.
- El checkpoint corresponde al paso 273.085; no se documenta si el run completo de 150B tokens alcanzo el final del schedule.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base
- Modelo previo de la familia: https://huggingface.co/SupraLabs/Supra2-100M-Base
- SmolLM2-135M (comparativa): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- SmolLM-135M (comparativa): https://huggingface.co/HuggingFaceTB/SmolLM-135M
- MobileLLM-R1-140M-base (comparativa): https://huggingface.co/facebook/MobileLLM-R1-140M-base
- GPT-X3-150M (comparativa): https://huggingface.co/AxiomicLabs/GPT-X3-150M
- GPT-X2-125M (comparativa): https://huggingface.co/AxiomicLabs/GPT-X2-125M
- OPT-125M (comparativa): https://huggingface.co/facebook/opt-125m
- GPT-2 (comparativa): https://huggingface.co/openai-community/gpt2
- Pythia-160M (comparativa): https://huggingface.co/EleutherAI/pythia-160m
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset DCLM 100BT: https://huggingface.co/datasets/HuggingFaceFW/dclm_100bt
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
