# T0X1N/repro-2611.05591-cgrpo-qwen2.5-7b-lora

## Resumen

Los adaptadores LoRA `repro-2611.05591-cgrpo-qwen2.5-7b-lora` son artefactos de investigacion publicados por el usuario T0X1N para reproducir los resultados del articulo arXiv 2611.05591 sobre C-GRPO (Conformal GRPO), un metodo que ajusta dinamicamente el presupuesto de rollouts por prompt durante el entrenamiento con Group Relative Policy Optimization. El repositorio contiene dos adaptadores independientes entrenados sobre `Qwen/Qwen2.5-7B-Instruct`: uno con C-GRPO y otro con un baseline estatico de GRPO con 32 rollouts por prompt (`grpo-g32`).

El objetivo no es ofrecer un modelo de proposito general, sino verificar de forma independiente las afirmaciones del articulo original sobre GSM8K. El veredicto declarado por el autor es **INCONCLUSIVE**: C-GRPO alcanza un pass@1 de 69,5 % frente al 72,4 % del baseline estatico G=32, mientras que el articulo reportaba 57,2 % para C-GRPO frente a 54,8 % del baseline. El consumo medio de rollouts por prompt en la reproduccion fue de 9,95, proximo al 10,4 del paper.

Se trata, por tanto, de un recurso util para investigadores que quieran inspeccionar el comportamiento de C-GRPO a escala reducida, no de un modelo para produccion. La ventana de contexto, el tamano y las capacidades heredadas corresponden al modelo base Qwen2.5-7B-Instruct, ya que los adaptadores solo modifican un subconjunto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA (r=16, alpha=32, dropout=0.05) sobre atencion y proyecciones |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B-Instruct); adaptadores LoRA de rango 16, no cuantificados en el repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct); el entrenamiento y la evaluacion usan hasta 256 tokens nuevos por generacion |
| Tipos de cuantizacion | no disponible en el repo (pesos LoRA en safetensors); el modelo base admite cuantizacion GGUF/AWQ/GPTQ por separado |
| Idiomas soportados | no disponible (los adaptadores solo se entrenaron con GSM8K en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por ventanas deslizantes, RoPE y GQA. Sobre el se aplican dos adaptadores LoRA de rango 16 y alpha 32 con dropout 0,05, entrenados durante 300 pasos cada uno con learning rate 2e-6, beta_kl 0,05 y batch size 4. El entrenamiento usa 2.000 prompts de `openai/gsm8k:main` (split de entrenamiento) y, solo en la rama C-GRPO, 200 prompts adicionales de calibracion. El muestreo durante el entrenamiento usa temperatura 0,7, top_p 0,9 y un maximo de 256 tokens nuevos. La semilla fue 0 y el commit del repositorio de codigo upstream es `4d1fc670d3803eb2430efa8cc74857807f2a5562`.

C-GRPO introduce un mecanismo de calibracion conforme (epsilon 0,05, delta automatico) que ajusta el numero de rollouts por prompt durante el entrenamiento en funcion de la incertidumbre estimada, en lugar de fijar un G constante como en GRPO estandar. La reproducion aplica un parche de recompensa binaria (conjunto de recompensas {1, 0, -1}) y un parche de muestreo en evaluacion sobre el codigo MIT de AryaFayyazi/CGRPO. La evaluacion se hizo con el prompt GSM8K original, sin plantilla de chat, sobre 1.319 items del split de test.

## Capacidades

- Generacion de texto y razonamiento aritmetico basico, heredados del modelo base Qwen2.5-7B-Instruct.
- Resolucion de problemas verbales de aritmetica de primaria al estilo GSM8K, unica tarea para la que se entrenaron los adaptadores.
- Razonamiento multi-paso dentro de una misma respuesta (cadenas de calculo), aunque limitado a 256 tokens nuevos por generacion en la configuracion de evaluacion.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado ni ajustado en estos adaptadores.
- Capacidades de agente y multi-step reasoning: no evaluadas en esta reproduccion.
- Capacidades multilingues: no evaluadas; el entrenamiento es exclusivamente en ingles (GSM8K).
- Capacidades especiales: ninguna anadida por los adaptadores; no hay modo thinking explicito ni vision ni audio.

## Casos de uso

- Reproduccion academica de C-GRPO: cargar el adaptador `cgrpo/` sobre Qwen2.5-7B-Instruct y comparar el consumo de rollouts y el pass@1 con el baseline `grpo-g32/` para verificar de forma independiente las afirmaciones del articulo 2611.05591.
- Auditoria de metodos de RL para LLM: usar los dos adaptadores como pareja controlada (mismo base, mismos pasos, misma semilla) para aislar el efecto del presupuesto de rollouts conforme frente al estatico.
- Analisis de eficiencia de muestreo: medir el numero medio de rollouts por prompt (9,95 en la reproduccion) y contrastarlo con el G=32 fijo del baseline para estudiar el ahorro computacional.
- Estudio de truncamiento en generacion: el 43,8 % de las muestras de C-GRPO y el 39,7 % del baseline se truncan a 256 tokens, lo que permite analizar el impacto del limite de longitud en tareas de razonamiento aritmetico.
- Docencia e investigacion en RLHF/RLVR: emplear los adaptadores como ejemplo Practico de PEFT + GRPO con recompensas verificables sobre un dataset publico.
- Punto de partida para fine-tuning posterior: reutilizar el adaptador `grpo-g32/` como inicializacion para experimentos propios sobre GSM8K u otros datasets de matematicas con recompensa binaria.

## Benchmarks y rendimiento

Resultados de la evaluacion en GSM8K test (1.319 items), extraidos del fichero `paper_vs_ours.json` de la Space del autor:

| Rama | pass@1 Ave@32, T=1 (%) [IC 95 %] | Greedy T=0 (%) | Pasos de entrenamiento | Truncado a 256 tokens (%) |
|---|---|---|---|---|
| Modelo base | 51,0 [49,2; 52,7] | 52,5 | ninguno | 69,1 |
| C-GRPO | 69,5 [67,8; 71,1] | 77,0 | 300 | 43,8 |
| GRPO estatico G=32 | 72,4 [70,8; 74,0] | 78,7 | 300 | 39,7 |

Comparacion con el articulo original (segun la model card): el paper reporta pass@1 de 57,2 % para C-GRPO frente a 54,8 % del baseline, y un consumo medio de rollouts por prompt de 10,4 (frente a 9,95 en la reproduccion). El veredicto del autor frente a los umbrales de falsacion es **INCONCLUSIVE**.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-7B-Instruct en bf16 requiere aproximadamente 15-16 GB; en cuantizacion 8 bits, unos 8-9 GB; en 4 bits, unos 4-5 GB. Los adaptadores LoRA anaden menos de 1 GB en bf16.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) o RTX A6000 (48 GB) para bf16 o 8 bits; RTX 3090/4080 (16-24 GB) para cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti Super con cuantizacion 4 bits; en 8 bits requiere al menos 12 GB.
- Opciones de despliegue: transformers + PEFT (ruta oficial documentada), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusionan los adaptadores en el modelo base y se convierte a GGUF. El repo no incluye pesos fusionados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La generacion esta limitada a 256 tokens nuevos en la configuracion de evaluacion, lo que acota la latencia por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (C-GRPO) | 7,6 B (base) + LoRA r=16 | 32.768 | 69,5 (Ave@32, T=1) | Apache-2.0 | Hugging Face (repo del autor) |
| Este adaptador (GRPO G=32) | 7,6 B (base) + LoRA r=16 | 32.768 | 72,4 (Ave@32, T=1) | Apache-2.0 | Hugging Face (repo del autor) |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 | 51,0 (Ave@32, T=1) | Apache-2.0 | Hugging Face (Qwen) |
| DeepSeek-R1-Distill-Qwen-7B | 7,6 B | 32.768 | no disponible en esta ficha | MIT | Hugging Face (deepseek-ai) |

La comparativa con modelos de razonamiento de tamano similar (por ejemplo, destilaciones de R1 sobre Qwen) no se ha realizado en la informacion disponible; los datos de GSM8K de esos modelos no se incluyen en el material proporcionado y no se han inventado.

## Limitaciones y advertencias

- Entrenados exclusivamente con problemas aritmeticos de primaria al estilo GSM8K; no hay garantia de comportamiento fuera de ese dominio.
- No han pasado por safety tuning ni por evaluacion de seguridad; no deben usarse como modelo de proposito general en produccion.
- Reproducen un unico setting de un unico articulo a escala reducida (300 pasos, una semilla por rama); no son los checkpoints oficiales del paper.
- El veredicto del autor es INCONCLUSIVE: C-GRPO no supera al baseline estatico G=32 en esta reproduccion, y el resultado contradice la direccion reportada en el paper.
- Los intervalos de confianza cubren varianza entre items, no entre semillas de entrenamiento.
- Tasa de truncamiento elevada (43,8 % en C-GRPO, 39,7 % en G=32) por el limite de 256 tokens nuevos; algunas respuestas quedan cortadas y el pass@1 puede estar infraestimado.
- Evaluacion con el prompt GSM8K original sin plantilla de chat, lo que puede no reflejar el uso conversacional del modelo base.
- Licencia Apache-2.0 compatible con uso comercial, pero el modelo base Qwen2.5-7B-Instruct impone sus propios terminos (tambien Apache-2.0); el codigo upstream es MIT y GSM8K es MIT.
- Riesgo de alucinacion heredado del modelo base, no mitigado por estos adaptadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/T0X1N/repro-2611.05591-cgrpo-qwen2.5-7b-lora
- Space con resultados y veredicto: https://huggingface.co/spaces/T0X1N/repro-2611.05591-cgrpo
- Dataset de salidas y logs: https://huggingface.co/datasets/T0X1N/repro-2611.05591-cgrpo-outputs
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct (revision `a09a35458c702b33eeacc393d103063234e8bc28`)
- Codigo upstream de C-GRPO: https://github.com/AryaFayyazi/CGRPO (commit `dd4af76dc38a8fbbdc27ab2dc068946b9ede9f05`, MIT)
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k (revision `740312add88f781978c0658806c59bc2815b9866`, MIT)
- Articulo reproducido: arXiv 2611.05591 (referenciado en la model card; no se incluye URL directa en el material proporcionado)
