# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino mediante LoRA y RFT-SFT (rejection fine-tuning supervisado) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sanggusti` como parte de un estudio de ajuste fino con preferencias nativas. El objetivo del modelo es mejorar el rendimiento en tareas de razonamiento aritmetico (GSM8K) en el idioma `min` (minangkabau, una lengua regional de Indonesia), un escenario de bajos recursos.

El modelo se entrena sobre un subconjunto de 427 filas del dataset `sanggusti/gsm8k-min-rft` (revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`, cobertura 0.427) durante 3 epocas, con rango LoRA 16, alpha 32 y modulos lineales completos. Se publica como adaptador LoRA en formato safetensors con licencia MIT, aunque el modelo base subyacente mantiene la licencia de Llama 3.2.

Es relevante porque documenta un caso concreto de ajuste fino de bajo coste para lenguas de bajos recursos, con evaluacion publicada (precision de 0.3882 con intervalo de confianza Wilson al 95% [0.362, 0.415] sobre 1319 ejemplos), lo que permite reproducir y comparar el efecto del ajuste en un idioma infrarepresentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con adaptador LoRA |
| Parametros totales | No disponible (el modelo base Llama-3.2-3B-Instruct tiene 3.21B; el adaptador LoRA anade parametros adicionales no cuantificados en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero el checkpoint no lo declara explicitamente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) segun la model card; el modelo base soporta multilingue, pero no se detalla en la informacion |
| Licencia | MIT (adaptador); el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama 3.2 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA aplicado sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.21B parametros con atencion causal estandar. El ajuste se realiza con LoRA de rango 16, alpha 32, dropout 0.05 y modulos objetivo `['up_proj', 'gate_proj', 'q_proj', 'o_proj', 'v_proj', 'k_proj', 'down_proj']` (todas las capas lineales). El entrenamiento usa batch size 4, learning rate 0.0002, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, weight decay 0.0, max grad norm 1.0 y 3 epocas, con `train_on_inputs=True`.

El metodo es RFT-SFT (rejection fine-tuning supervisado) sobre 427 filas del dataset `sanggusti/gsm8k-min-rft`, con semilla 88. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las 427 filas y la cobertura de 0.427. No se menciona RLHF, DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura 0.0 y max tokens 2048, sin referencia al modelo base disponible en la matriz de evaluacion.

## Capacidades

- Generacion de texto y razonamiento aritmetico orientado a problemas de tipo GSM8K en idioma `min`.
- Ajuste fino supervisado con datos de preferencias (RFT-SFT) para mejorar la precision en tareas numericas.
- Capacidades conversacionales heredadas del modelo base Llama-3.2-3B-Instruct (chat, instrucciones).
- Soporte multilingue limitado al modelo base; el ajuste se centra en `min`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.
- No se documenta capacidad de multi-step reasoning mas alla de la heredada del modelo base.

## Casos de uso

- Evaluacion de investigacion en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para medir el efecto de RFT-SFT con LoRA en minangkabau sobre GSM8K, gracias a la evaluacion publicada con intervalos de confianza Wilson.
- Clasificacion y resolucion de problemas aritmeticos escolares en minangkabau: el modelo puede generar soluciones paso a paso para problemas de tipo GSM8K, util en entornos educativos locales.
- Generacion de respuestas conversacionales en minangkabau: al heredar el comportamiento de chat de Llama-3.2-3B-Instruct, puede usarse en asistentes simples para hablantes de esa lengua.
- Punto de partida para ajustes adicionales: el adaptador LoRA puede combinarse o continuarse con mas datos en `min` para mejorar la precision (actualmente 0.3882) en tareas numericas.
- Comparacion de metodos de ajuste: sirve como baseline en estudios que comparen RFT-SFT con DPO u otros metodos de preferencia en lenguas de bajos recursos.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador sobre un modelo de 3B, puede ejecutarse en GPUs consumer con cuantizacion del modelo base, aunque no se documentan recetas concretas.
- Analisis de sesgos y cobertura linguistica: util para estudiar el comportamiento de modelos multilingues en lenguas con pocos datos, dado el bajo numero de filas de entrenamiento (427).

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0.3882 [0.362, 0.415] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura 0.0 y max tokens 2048. Los intervalos son Wilson al 95%. No hay referencia del modelo base disponible en la matriz de evaluacion, por lo que no se puede calcular el delta. No se publican resultados de MMLU, HumanEval, GSM8K en otros idiomas ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Llama-3.2-3B-Instruct en FP16 requiere aproximadamente 6-7 GB de VRAM, y en cuantizacion 4-bit alrededor de 2-3 GB, pero estos datos no estan confirmados para este checkpoint.
- GPU recomendadas: no disponible. Por el tamano del modelo base (3B), cabria en GPUs consumer como RTX 3060 12GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100, pero no se documenta en la informacion.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo base, pero no confirmado en la informacion.
- Opciones de despliegue: la model card indica `transformers` y `text-generation-inference` (tags `text-generation-inference`, `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene 3.21B parametros, contexto de 128k tokens y licencia Llama 3.2, pero no se han encontrado en la informacion datos de rendimiento comparables para este adaptador frente a otros ajustes en `min` o frente a modelos multilingues similares. Se indica "no disponible" para la comparativa cuantitativa.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "Research artifact" y remite a los informes del estudio para el alcance, por lo que no esta pensado para produccion sin validacion adicional.
- Precision limitada: 0.3882 en la evaluacion `min` sobre 1319 ejemplos, con intervalo de confianza [0.362, 0.415], lo que indica un rendimiento moderado y con incertidumbre.
- Datos de entrenamiento escasos: solo 427 filas con cobertura 0.427, lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- Sesgos conocidos: no documentados en la informacion; al heredar el modelo base Llama 3.2, puede presentar los sesgos tipicos de ese modelo, pero no se detallan.
- Riesgo de alucinacion: no cuantificado; en tareas aritmeticas y de bajos recursos el riesgo puede ser relevante, pero no se aportan datos.
- Limitaciones de contexto o idioma: el ajuste se centra en `min`; no se documenta el comportamiento en otros idiomas ni la longitud de contexto efectiva del checkpoint.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama 3.2, que debe respetarse para uso comercial.
- Caveat para produccion: no se documentan recetas de cuantizacion, despliegue ni latencia, y la evaluacion no incluye referencia al modelo base, lo que dificulta medir la mejora real.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-min
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
