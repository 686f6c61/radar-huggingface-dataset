# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino (LoRA) sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" centrado en razonamiento matemático en indonesio. El modelo se entrena con RFT-SFT (supervised fine-tuning con datos de preference/rejection sampling) sobre el dataset `sanggusti/gsm8k-id-rft`, una adaptación al indonesio del conocido benchmark GSM8K de problemas aritméticos de primaria.

El checkpoint es un artefacto de investigación orientado a lenguas de bajos recursos (`low-resource`, `indonesian-languages`), con licencia MIT y un tamaño de repositorio de 6,5 GB (pesos en safetensors). Su relevancia radica en demostrar que un modelo de 3B parámetros puede alcanzar un 66,57 % de precisión en GSM8K en indonesio mediante ajuste LoRA de bajo coste, lo que lo hace útil como referencia para experimentos de alineación en idiomas no ingleses con presupuesto reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | No disponible (el recuento no está verificado; el modelo base es de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) según la model card; el modelo base soporta varios idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atención por grupos (GQA) y RoPE. Sobre esa base se aplicó un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usó 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno, warmup del 3 %, weight decay 0 y `max_grad_norm` 1,0, con `train_on_inputs` activado.

Los datos provienen de `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y cobertura de 0,807. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning), una variante de preference tuning que filtra muestras generadas antes de entrenar con supervisión. La semilla del experimento es 66. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en indonesio y en los idiomas del modelo base.
- Resolución de problemas matemáticos de primaria (GSM8K adaptado a indonesio), con precisión medida del 66,57 %.
- Razonamiento paso a paso en modo cadena de pensamiento (la evaluación se hizo con temperatura 0,0 y hasta 2048 tokens de decodificación).
- Ajuste fino de preferencias orientado a lenguas de bajos recursos.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generación de código, tool calling y seguimiento de instrucciones (no verificadas específicamente tras el ajuste).
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación en alineación multilingüe: sirve como checkpoint de referencia para comparar métodos de preference tuning (RFT-SFT, DPO, ORPO) en indonesio con un presupuesto de cómputo bajo (LoRA sobre 3B).
- Evaluación de razonamiento matemático en lenguas de bajos recursos: permite medir la brecha entre el rendimiento en inglés y en indonesio sobre GSM8K y guiar futuros ajustes.
- Prototipado de tutores matemáticos en indonesio: el modelo puede resolver problemas aritméticos de primaria paso a paso, adecuado para demos educativas con coste de inferencia reducido.
- Generación de datos sintéticos en indonesio: al estar ajustado con RFT, puede producir soluciones razonadas que sirvan para ampliar datasets de entrenamiento.
- Fine-tuning adicional en dominios concretos: al ser un adaptador LoRA sobre Llama 3.2 3B, se puede continuar el ajuste con datasets propios en indonesio sin reentrenar desde cero.
- Despliegue en entornos con recursos limitados: un modelo de 3B en safetensors puede servirse con transformers o TGI en una única GPU consumer, útil para experimentos reproducibles.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6657 [0,640; 0,691] (Wilson 95 %) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura 0,0 y máximo de 2048 tokens. No hay referencia del modelo base en la matriz de evaluación ("dev evals outside the matrix"), por lo que no se puede calcular la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 3B en fp16 se suelen necesitar ~6-7 GB, y en cuantización de 4 bits ~2-3 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no especificadas. El modelo base Llama 3.2 3B cabe en GPUs consumer como RTX 3090/4090 en fp16 y en RTX 3060/4060 con cuantización.
- Cabe en GPU consumer: previsiblemente sí (modelo base de 3B), aunque no hay datos oficiales del checkpoint.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se mencionan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Llama 3.2 3B Instruct) | ~3B (base) | no disponible | 66,57 % | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | 128K (según Meta) | no evaluado en la matriz | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | ~3B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción sin validación adicional.
- Riesgo de alucinación: como todo modelo de 3B ajustado con SFT, puede generar cadenas de razonamiento plausibles pero incorrectas en problemas matemáticos más allá de GSM8K.
- Sesgos: no se documentan análisis de sesgo; el modelo base Llama 3.2 puede arrastrar sesgos de sus datos de preentrenamiento.
- Cobertura de idioma: el ajuste se centra en indonesio; el rendimiento en otros idiomas no está evaluado y puede degradarse respecto al modelo base.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base Llama 3.2 3B Instruct tiene su propia licencia comunitaria de Meta, por lo que el uso comercial está sujeto a ambas condiciones.
- Sin referencia base en la evaluación: el delta frente al modelo sin ajustar no está disponible, lo que impide atribuir la precisión del 66,57 % al ajuste LoRA.
- Tamaño de repositorio de 6,5 GB: superior a lo esperado para un adaptador LoRA puro, lo que sugiere que puede incluir pesos fusionados o checkpoints intermedios; conviene verificar qué contiene antes de desplegarlo.
- No hay datos de cuantización, contexto efectivo ni latencia, lo que limita la planificación de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r6
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
