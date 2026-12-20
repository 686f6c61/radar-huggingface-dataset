# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor sanggusti dentro de un estudio de preference tuning nativo para lenguas con pocos recursos (native-preference-tuning study, configuracion s01c_language_medium). El objetivo concreto es mejorar el rendimiento aritmetico en indonesio sobre el conjunto GSM8K traducido (gsm8k-id), partiendo de pares de respuestas generados con RFT (rejection fine-tuning) y aplicando KTO (Kahneman-Tversky Optimization) con LoRA.

El modelo es un adaptador LoRA fusionado o acoplado al base de 2B parametros, entrenado con 388 filas del dataset sanggusti/gsm8k-id-rft-pairs durante 3 epocas y con una longitud maxima de 3072 tokens. Su relevancia es metodologica: sirve como evidencia reproducible de que el ajuste por preferencias en el idioma nativo mejora la precision en tareas matematicas en indonesio (+2,50 puntos sobre el base) sin degradar el ingles (+0,76 puntos), un resultado util para investigadores que trabajan en alineamiento multilingue de bajo coste.

Se trata de un artefacto de investigacion, no de un modelo listo para produccion: la model card lo declara explicitamente y no documenta capacidades generales mas alla de la evaluacion en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B; tipo declarado qwen3_5_text) con adaptador LoRA |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id); evaluado tambien en ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2B parametros, y se ajusta mediante LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales completos (gate_proj, k_proj, q_proj, down_proj, in_proj_qkv, in_proj_b, up_proj, in_proj_a, in_proj_z, o_proj, v_proj, out_proj). El metodo de alineamiento es KTO (loss_type kto) con beta 0,1, sobre 388 filas del dataset sanggusti/gsm8k-id-rft-pairs (revision 8452b953798faa5f9a3fcbc00afdb335d270a1b3), que contiene pares de preferencia generados por rejection fine-tuning.

Hiperparametros destacados: learning rate 5e-06 con scheduler coseno (0,5 ciclos, warmup 0,03), 3 epocas, batch efectivo de 4 (per_device_batch_size 2, gradient_accumulation_steps 2), max_grad_norm 1,0, weight_decay 0,0, train_on_inputs activado y semilla 44. La evaluacion se realiza con el scorer numeric_match_locale a temperatura 0,0 y un maximo de 2048 tokens de generacion, con intervalos de confianza Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional en indonesio, heredada del base Qwen/Qwen3.5-2B.
- Razonamiento aritmetico y resolucion de problemas de matematicas escolares (GSM8K) en indonesio e ingles.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en el idioma nativo.
- Capacidad multilingue limitada a los idiomas evaluados (id y en); no se documentan otros.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en alineamiento multilingue de bajo coste: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de KTO con LoRA sobre un modelo de 2B en un idioma de bajos recursos, gracias a los hiperparametros y la revision del dataset documentados.
- Evaluacion de tecnicas de preference tuning: util para replicar el estudio s01c_language_medium y medir la transferencia entre idiomas (indonesio frente a ingles) con el scorer numeric_match_locale.
- Experimentos de destilacion o fusion de adaptadores: al ser un adaptador LoRA sobre Qwen/Qwen3.5-2B, puede combinarse o compararse con otros adaptadores del mismo base en pipelines de investigacion.
- Tutoria matematica en indonesio a pequena escala: el modelo responde a problemas de aritmetica de nivel escolar con una precision del 68,69 % en GSM8K-id, adecuado para prototipos de asistente educativo en entornos controlados.
- Generacion de datos sinteticos de preferencia: puede usarse para producir pares de respuestas en indonesio que alimenten posteriores rondas de RFT o DPO en el mismo dominio.
- Benchmark interno de regresion linguistica: su evaluacion en GSM8K-en (79,83 %) permite usarlo como referencia para detectar degradacion del ingles al ajustar en otro idioma.

## Benchmarks y rendimiento

Evaluacion con scorer numeric_match_locale, temperatura 0,0, max tokens 2048, intervalos Wilson al 95 %, n=1319 en ambos conjuntos.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7983 [0,776; 0,819] | 1319 | 0,7908 | +0,76 | sanggusti/gsm8k-en@7b1298ef |
| id | Checkpoint KTO nativo | 0,6869 [0,661; 0,711] | 1319 | 0,6619 | +2,50 | sanggusti/gsm8k-id@4123fdb5 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo ocupa 3,9 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (tag endpoints_compatible). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia documentado es el propio modelo base Qwen/Qwen3.5-2B, frente al que el checkpoint mejora +2,50 puntos en GSM8K-id y +0,76 puntos en GSM8K-en.

| Modelo | Parametros | Contexto | GSM8K-id | GSM8K-en | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (KTO, LoRA r16) | Base 2B (no verificado) | No disponible (entrenamiento 3072) | 0,6869 | 0,7983 | MIT |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre del base) | No disponible | 0,6619 | 0,7908 | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope"; no esta pensado para produccion.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; el modelo es un ajuste de preferencias sobre un base de 2B y puede generar razonamientos erroneos en problemas aritmeticos.
- Cobertura de datos muy reducida: solo 388 filas de entrenamiento, lo que limita la generalizacion fuera del dominio GSM8K.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: solo se evalua en indonesio e ingles; el resto de idiomas del base no esta verificado tras el ajuste.
- Restricciones de licencia: MIT, permite uso comercial segun la licencia declarada, pero la propia model card desaconseja su uso fuera de investigacion.
- Caveat de evaluacion: la precision en indonesio (68,69 %) es notablemente inferior a la de ingles (79,83 %), por lo que no es adecuado para tareas matematicas en produccion sin validacion adicional.
- El recuento de parametros del repo no esta verificado; no deben inferirse requisitos de memoria a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
