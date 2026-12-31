# sangwan001/Qwen3-0.6B-diffusion-bd3lm-v0.1

## Resumen

Qwen3-0.6B-diffusion-bd3lm-v0.1 es un modelo de lenguaje de difusion discreta por bloques (block discrete denoising diffusion) obtenido al adaptar Qwen3-0.6B de Alibaba mediante el metodo BD3LM y el framework dLLM. Lo publica el usuario de Hugging Face sangwan001 y viene acompanado del paper "dLLM: Simple Diffusion Language Modeling". En lugar de generar token a token de forma autorregresiva, el modelo parte de una secuencia enmascarada y la va desenmascarando de forma iterativa por bloques, lo que permite controlar el numero de pasos de denoising y aplicar remasking por confianza o aleatorio.

El modelo es relevante para investigacion en modelos de difusion para texto y como alternativa experimental a la generacion autorregresiva clasica: mantiene el tokenizador y la arquitectura base de Qwen3-0.6B (familia transformer con atencion causal), pero cambia el objetivo de entrenamiento y el procedimiento de inferencia. Con 751.632.384 parametros de pesos completos y un repo de 1,5 GB en safetensors, es lo bastante pequeno para experimentar en una GPU de consumo.

Al estar entrenado sobre mezclas SFT (tulu-3-sft-mixture, smoltalk y OpenCoder) y licenciado bajo Apache 2.0, sirve como punto de partida reproducible para probar decodificacion paralela, infilling y tecnicas de muestreo en modelos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion en bloques estilo staircase para difusion discreta (BD3LM); adaptado de Qwen3-0.6B |
| Parametros totales | 751.632.384 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona un bloque comentado con 8192 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code / transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y se reentrena con el metodo Block Discrete Denoising Diffusion Language Modeling (BD3LM). La generacion se realiza por bloques de tokens enmascarados: se construye una mascara de atencion "staircase" en la que cada bloque solo atiende a bloques previos, se ejecutan varios pasos de denoising sobre el bloque actual y se desenmascara un numero de tokens por paso segun la confianza (low_confidence) o de forma aleatoria. El codigo de ejemplo de la model card incluye la funcion build_staircase_attention_mask, la logica de transferencia por pasos y la opcion de usar classifier-free guidance (cfg_scale).

El entrenamiento se realizo con el framework dLLM y datos de las mezclas tulu-3-sft-mixture, smoltalk, opc-sft-stage1 y opc-sft-stage2, lo que sugiere una combinacion de instrucciones generales y datos de codigo. Los detalles de entrenamiento se enlazan en un informe de W&B. No se especifican en la informacion disponible el numero total de tokens vistos, la composicion exacta de la mezcla, ni si se aplico RLHF o DPO. La model card recomienda configurar enable_thinking=False para un comportamiento estable y reproducible.

## Capacidades

- Generacion de texto mediante difusion discreta por bloques con numero de pasos configurable.
- Soporte de remasking por confianza (low_confidence) o aleatorio.
- Generacion condicionada y classifier-free guidance (cfg_scale).
- Rellenado de huecos (infilling) al trabajar sobre tokens enmascarados, segun el procedimiento de diffmasking por bloques.
- Rastreo de contexto mediante cache de claves y valores (use_cache=True) por prefijo.
- Compatibilidad con el ecosistema transformers (AutoTokenizer, AutoModelForMaskedLM) y modelos custom_code.
- No se documentan en la informacion disponible capacidades de tool calling, vision, audio ni agentes.
- Capacidades multilingues: no disponibles como dato explicito; heredadas en principio del tokenizador de Qwen3.

## Casos de uso

- Investigacion en modelos de difusion para texto: el modelo es una base directa para reproducir experimentos de BD3LM y comparar el numero de pasos de denoising frente a la generacion autorregresiva.
- Pruebas de decodificacion paralela: permite medir la latencia y la calidad segun steps, block_size, temperature y remasking, y evaluar el compromiso entre pasos y fidelidad.
- Rellenado y correccion de texto (infilling): al partir de secuencias con tokens enmascarados, se puede usar para completar fragmentos, corregir huecos en plantillas o generar variantes de una respuesta.
- Generacion guiada con classifier-free guidance: en tareas donde se busca mayor adherencia al prompt, como respuestas de estilo o formato fijo, la opcion cfg_scale permite ajustar la condicionalidad.
- Prototipado academicos de SFT sobre codigo: al haber sido entrenado con opc-sft-stage1 y opc-sft-stage2, sirve como punto de partida para experimentos de generacion de codigo con decodificacion no autorregresiva.
- Banco de pruebas para pipelines de inferencia personalizada: el script generate de la model card muestra como integrar el modelo en entorno transformers con control total del bucle de denoising.
- Evaluacion comparada de tokenizacion y heuristicas de remasking con modelos pequenos en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): alrededor de 3 GB para pesos, mas overhead de activaciones y cache de clave/valor; la estimacion exacta no esta en la informacion.
- En fp16/bf16: aproximadamente 1,5 GB de pesos, lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM o mas (RTX 3060, RTX 4060/4070/4090, A100, H100). No se especifican recomendaciones oficiales en la model card.
- Despliegue: transformers con custom_code; no hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles; dependen del numero de pasos (steps), block_size y longitud generada.
- El bucle de la model card admite batch (tensor 2D), lo que permite cierto paralelismo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 0,6B (aprox.) | No disponible en esta ficha | Autorregresivo | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-diffusion-bd3lm-v0.1 | 751.632.384 | No disponible | Difusion discreta BD3LM | Apache 2.0 | Hugging Face |
| Otros modelos pequenos de dLLM | No disponible | No disponible | Difusion discreta | No disponible | No disponible |

El modelo base Qwen3-0.6B es el referente natural para comparar la calidad de la generacion autorregresiva frente a la difusion por bloques; no se dispone de numeros de benchmark para cuantificar la diferencia. Alternativas especificas de difusion discreta en el mismo rango de tamano no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental de investigacion, con una version v0.1 y 0 descargas / 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.
- El procedimiento de generacion no es estandar: requiere un bucle propio de difusion, mascara de atencion staircase y control manual de pasos; no funciona como un modelo autorregresivo convencional.
- La model card recomienda enable_thinking=False para estabilidad y reproducibilidad; el modo de razonamiento de Qwen3 no esta garantizado.
- Riesgo de alucinacion no cuantificado; al ser un modelo pequeno (tamano 0.6B) y entrenado con SFT, la calidad factual es limitada.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- No se documentan sesgos conocidos ni datos de evaluacion de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantia de idoneidad ni soporte.
- El tamano de repo (1,5 GB) frente a los pesos (~0,75B parametros) sugiere peso adicional en el repositorio; conviene revisar el contenido antes de descargarlo en entornos limitados.
- Dependencia de transformers con custom_code: pueden requerir versiones recientes de transformers y torch.

## Enlaces

- Hugging Face: https://huggingface.co/sangwan001/Qwen3-0.6B-diffusion-bd3lm-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper dLLM: https://huggingface.co/papers/2602.22661
- Paper BD3LM (arXiv 2503.09573): https://arxiv.org/abs/2503.09573
- Framework dLLM: https://github.com/ZHZisZZ/dllm
- Informe W&B: https://wandb.ai/asap-zzhou/dllm/reports/dLLM-Tiny-A2D--VmlldzoxNTI2NTEzOA
- Dataset tulu-3-sft-mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset opc-sft-stage1: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage1
- Dataset opc-sft-stage2: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
