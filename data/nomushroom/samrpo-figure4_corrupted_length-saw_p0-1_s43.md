# noMushroom/samrpo-figure4_corrupted_length-saw_p0.1_s43

## Resumen

samrpo-figure4_corrupted_length-saw_p0.1_s43 es un checkpoint de investigacion publicado por el usuario noMushroom en Hugging Face, derivado de Qwen/Qwen2.5-3B-Instruct mediante aprendizaje por refuerzo con multiples recompensas (metodo SA-MRPO, variante SAW). El modelo tiene 3.397.103.616 parametros (aproximadamente 3,4 mil millones) y se distribuye en formato safetensors en float32, con un tamano de repositorio de 13,6 GB.

El objetivo del experimento es estudiar el comportamiento de politicas de RL cuando la recompensa de longitud esta corrupta con probabilidad 0,1, combinando una recompensa de correccion con una recompensa cuadratica de longitud definida en el intervalo (L_min, L_max) = (1000, 4000) tokens. Se entreno durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de respuesta de 4096 tokens.

Es relevante ahora como artefacto reproducible de investigacion en RL para razonamiento matematico: permite analizar la robustez de metodos de optimizacion con multiples recompensas frente a senales de recompensa ruidosas, y sirve como punto de comparacion dentro de la Figura 4 del estudio asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso un limite de respuesta de 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion estandar de transformers/GGUF si se convierte) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2, un transformer decoder-only con atencion causal estandar, heredada de Qwen2.5-3B-Instruct. El checkpoint no introduce cambios estructurales respecto al modelo base; la diferencia reside en el ajuste fino mediante RL.

El entrenamiento aplica SA-MRPO (variante SAW) con dos senales de recompensa: correccion de la respuesta y una recompensa cuadratica de longitud centrada en el intervalo (1000, 4000) tokens. La recompensa de longitud se corrompe con probabilidad 0,1, lo que introduce ruido controlado en la senal de optimizacion. Se ejecuto una epoca de 149 pasos sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y semilla 43. El checkpoint publicado es la politica final en float32. No se dispone de informacion sobre el algoritmo de optimizacion RL concreto (por ejemplo, GRPO o PPO) ni sobre el uso de DPO o RLHF adicional.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados del modelo base (no se detalla la lista de idiomas).
- Razonamiento matematico y resolucion de problemas de varios pasos, incentivado por la recompensa de correccion del entrenamiento RL.
- Generacion de codigo y matematicas, capacidades heredadas de Qwen2.5-3B-Instruct.
- Formato conversacional (pipeline text-generation, etiquetas de chat de Qwen2.5).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del Hub.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la model card.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en RL con multiples recompensas: reproducir el experimento de la Figura 4 y comparar la politica entrenada con la recompensa de longitud corrupta frente a variantes sin corrupcion, usando el script `scripts/eval_math.py` incluido en el repositorio de codigo.
- Evaluacion de robustez frente a senales de recompensa ruidosas: el checkpoint sirve como referencia para medir cuanto degrada la corrupcion al 10 % de la recompensa de longitud la calidad de las respuestas en benchmarks de matematicas.
- Analisis de control de longitud en generacion: estudiar si la recompensa cuadratica en (1000, 4000) tokens produce respuestas mas concisas o mas largas que el modelo base, lo cual es util para disenar politicas de coste en produccion.
- Generacion de soluciones matematicas paso a paso: el modelo puede emplearse para resolver problemas de aritmetica y algebra de nivel escolar y competitivo, aprovechando el ajuste RL sobre DeepScaleR-Preview.
- Punto de partida para ajuste fino posterior: al estar en float32 y ser compatible con transformers, puede cargarse con `AutoModelForCausalLM.from_pretrained` y continuar el entrenamiento con otros objetivos de recompensa.
- Docencia y divulgacion sobre RL para LLM: el checkpoint y su configuracion (`samrpo/configs/figure4_corrupted_length.yaml`) permiten ilustrar como se define una recompensa compuesta y como afecta el ruido en la recompensa al comportamiento final de la politica.
- Inferencia ligera en una sola GPU: con 3,4 mil millones de parametros, el modelo cabe en GPUs de consumo en cuantizacion de 8 o 4 bits, lo que facilita experimentos de evaluacion a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo se evalua con `scripts/eval_math.py` y que los resultados se anaden a `matheval.csv`, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 13,6 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 16-20 GB.
- VRAM estimada en bfloat16: aproximadamente 6,8 GB para pesos; viable en GPUs de 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB; en 4 bits, aproximadamente 2-2,5 GB.
- GPUs recomendadas: A100 40 GB o H100 para evaluacion en float32 con `--tp 4` (el script de evaluacion usa 4 GPUs por defecto); RTX 4090, RTX 3090 o A6000 para inferencia en bfloat16 o cuantizada.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 12 GB o mas en bfloat16; en 8 bits o 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers (metodo documentado), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se documenta soporte explicito de vLLM, llama.cpp u Ollama, aunque al ser un Qwen2 estandar suelen ser convertibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-saw_p0.1_s43 | 3,4 B | no disponible (limite de respuesta 4096 tokens en entrenamiento) | RL SA-MRPO sobre Qwen2.5-3B-Instruct | qwen-research | Hugging Face, 46 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (segun especificaciones publicas de Qwen2.5) | SFT + RLHF de Qwen | qwen-research | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 tokens | SFT + RL especifico de matematicas | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 tokens | Destilacion de R1 sobre Qwen2.5 | MIT | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de resultados de benchmarks del checkpoint evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 46 descargas y 0 likes; no hay evidencia de validacion en produccion ni de evaluacion publicada.
- La recompensa de longitud esta corrompida con probabilidad 0,1 durante el entrenamiento, lo que puede inducir comportamientos de longitud suboptimos o inconsistentes.
- Riesgo de alucinacion inherente a un modelo de 3,4 mil millones de parametros, especialmente en matematicas y razonamiento de varios pasos.
- La model card no documenta sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- La licencia qwen-research restringe el uso comercial; es necesario revisar los terminos de la Qwen Research License antes de cualquier despliegue.
- El checkpoint se publica en float32 (13,6 GB), lo que incrementa los requisitos de almacenamiento y memoria frente a versiones en bfloat16.
- No se documenta soporte de tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad.
- La longitud de contexto efectiva no esta documentada en la model card; el entrenamiento se realizo con un limite de respuesta de 4096 tokens, por lo que respuestas mas largas pueden degradarse.
- El codigo de evaluacion requiere 4 GPUs por defecto (`--tp`), lo que condiciona la reproducibilidad en entornos con menos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-saw_p0.1_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Configuracion de entrenamiento referenciada: `samrpo/configs/figure4_corrupted_length.yaml` (en el repositorio de codigo del autor; no se proporciona URL)
