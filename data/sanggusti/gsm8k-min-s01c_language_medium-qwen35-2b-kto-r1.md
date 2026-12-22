# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

Checkpoint experimental de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de preference tuning nativo denominado s01c_language_medium. El objetivo declarado es mejorar el rendimiento en tareas aritmeticas del conjunto GSM8K para el idioma minangkabau (codigo `min`), un idioma de bajos recursos de Indonesia, partiendo de un dataset de pares de preferencia derivado de GSM8K en ese idioma.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint derivado del base, con licencia MIT y orientado a investigacion. Es relevante porque documenta de forma reproducible el efecto de KTO sobre un modelo pequeno (2B) en un idioma de bajos recursos: la evaluacion reportada muestra una mejora de +4,85 puntos en `min` a costa de una regresion de -1,59 puntos en ingles, lo que ilustra el compromiso tipico del ajuste por preferencias en entornos multilingues.

No se dispone de informacion sobre la arquitectura interna del base mas alla de la etiqueta `qwen3_5_text` y del nombre Qwen3.5-2B; los datos de parametros y contexto del base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (etiqueta `qwen3_5_text`), transformer de texto; detalles internos no disponibles |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; el recuento no ha sido verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y se ajusta mediante KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias que no requiere pares de preferencia emparejados. El entrenamiento usa LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales completos (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_a, in_proj_b, in_proj_qkv, in_proj_z y out_proj), lo que indica que el base emplea proyecciones de atencion y mezcla con nomenclatura de estado espacial o hibrida, aunque la informacion disponible no confirma la arquitectura exacta.

Los hiperparametros reportados incluyen learning rate 5e-06, beta 0,1, batch size efectivo 4 (per_device 2 con acumulacion 2), 3 epocas, scheduler coseno con warmup ratio 0,03, max_grad_norm 1,0 y max_length 3072. El dataset de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188...`), con 329 filas y cobertura 0,329. La semilla es 11. No se reporta el numero total de tokens de entrenamiento ni si hubo fases adicionales de SFT o RLHF mas alla de la KTO.

## Capacidades

- Generacion de texto conversacional en el idioma `min` y en ingles, heredada del base Qwen3.5-2B.
- Razonamiento aritmetico y resolucion de problemas de matematicas de primaria (GSM8K) en minangkabau e ingles.
- Ajuste por preferencias orientado a mejorar la precision en respuestas numericas (scorer `numeric_match_locale`).
- Capacidad de seguir formatos de respuesta evaluables numericamente con temperatura 0,0.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Investigacion en preference tuning multilingue: el checkpoint sirve como punto de comparacion reproducible (semilla 11, configuracion s01c_language_medium) para medir el efecto de KTO sobre un modelo de 2B en un idioma de bajos recursos.
- Evaluacion de compromiso entre idiomas: util para cuantificar la regresion en ingles (-1,59 puntos) frente a la ganancia en minangkabau (+4,85 puntos) al ajustar por preferencias.
- Prototipado de tutoria matematica en minangkabau: el modelo puede resolver problemas de GSM8K en ese idioma con una precision del 32,6 %, adecuada para demostraciones academicas mas que para produccion.
- Generacion de datos sinteticos de entrenamiento: al estar ajustado con pares de preferencia, puede emplearse para muestrear respuestas candidatas y filtrar por correccion numerica en pipelines de RFT.
- Estudio de tecnicas LoRA/KTO: los hiperparametros y modulos objetivo publicados permiten replicar el ajuste sobre Qwen3.5-2B con otras semillas o datasets.
- Benchmarking de modelos pequenos en idiomas indonesios: sirve como linea base para comparar futuros checkpoints de la misma serie (s01c).

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7748 [0,752; 0,797] | 1319 | 0,7908 | -1,59 |
| min | Checkpoint KTO nativo | 0,3260 [0,301; 0,352] | 1319 | 0,2775 | +4,85 |

Datos de evaluacion: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-min@d468efb6`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 3,9 GB, lo que sugiere pesos en precision de 16 bits o similar, pero no se confirma.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado; por el tamano del repositorio (3,9 GB) es plausible en GPUs de 8 GB o mas en 16 bits, pero es una inferencia no verificada.
- Opciones de despliegue: compatible con `transformers` y con endpoints (tag `endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1 | Base 2B (no verificado) | No disponible | 32,6 % en `min`; 77,5 % en `en` | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | 27,8 % en `min`; 79,1 % en `en` | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie s01c | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Precision baja en minangkabau (32,6 %), insuficiente para uso en produccion sin verificacion humana.
- Regresion en ingles de -1,59 puntos respecto al base, lo que indica perdida de capacidad en el idioma dominante.
- Dataset de entrenamiento pequeno (329 filas), con riesgo de sobreajuste y de sesgos derivados de esa muestra.
- Riesgo de alucinacion en razonamiento aritmetico fuera de la distribucion de GSM8K.
- Contexto maximo de entrenamiento de 3072 tokens; el contexto real del base no esta documentado en la informacion disponible.
- Licencia MIT permite uso comercial, pero el estado de investigacion y la ausencia de evaluaciones de seguridad desaconsejan su despliegue directo.
- No se reportan evaluaciones de sesgo, toxicidad ni robustez.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
