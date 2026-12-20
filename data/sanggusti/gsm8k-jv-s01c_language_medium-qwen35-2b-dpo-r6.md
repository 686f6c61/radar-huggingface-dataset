# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo para lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en matematicas de primaria (GSM8K) en javanes (`jv`), un idioma con escasa representacion en los corpus de entrenamiento habituales.

El modelo se entrena con LoRA (r=16, alpha=32, todos los modulos lineales) sobre un conjunto de 325 pares de preferencia derivados de `sanggusti/gsm8k-jv-rft-pairs`, con 3 epocas, longitud maxima de 3072 tokens y una tasa de aprendizaje de 5e-06. Es un artefacto de investigacion: su relevancia radica en documentar si el DPO mejora el razonamiento aritmetico en un idioma de bajos recursos sin degradar el rendimiento en ingles.

Los resultados publicados muestran una mejora de +3,49 puntos en exactitud sobre el base en javanes (0,2699 frente a 0,2350) y de +1,36 puntos en ingles (0,8044 frente a 0,7908), lo que sugiere que el ajuste no produce olvido catastrofico en el idioma dominante del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el base |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo; el base Qwen3.5-2B es multilingue, aunque la card solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`). Sobre el se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones especificas de atencion lineal del base (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). La presencia de estas ultimas confirma que el base emplea mecanismos de atencion lineal o hibrida junto con atencion estandar.

El ajuste se realiza con DPO de perdida sigmoide (`loss_types: ['sigmoid']`), beta 0,1, 3 epocas, batch efectivo de 16 (batch 4 con acumulacion de gradiente 4 y batch por dispositivo 1), scheduler coseno con `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0 y truncado `keep_end`. El conjunto de datos tiene 325 filas con cobertura 0,325 sobre `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a...`). La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens maximos de generacion, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional en javanes e ingles, orientada a problemas aritmeticos de estilo GSM8K.
- Razonamiento matematico de varios pasos (problemas de primaria resueltos con cadena de razonamiento y respuesta numerica final).
- Capacidad multilingue heredada del base Qwen3.5-2B, con evaluacion explicita en ingles y javanes.
- Formato conversacional (`conversational` en los tags), compatible con plantillas de chat de transformers.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de preference tuning en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (seed 66, hiperparametros y revisiones de dataset fijadas) para medir el efecto del DPO sigmoide sobre el rendimiento en javanes.
- Investigacion sobre olvido catastrofico: al incluir una evaluacion de regresion en ingles (1319 ejemplos), permite cuantificar si el ajuste en un idioma minoritario degrada el rendimiento en el idioma dominante del base.
- Generacion de respuestas aritmeticas en javanes para prototipos educativos: el modelo puede resolver problemas de suma, resta, multiplicacion y division de varios pasos en javanes con una exactitud del 27 % aproximadamente, suficiente para estudios de viabilidad pero no para despliegue en produccion.
- Banco de pruebas para pipelines de evaluacion de matematicas: el scorer `numeric_match_locale` y los splits fijados (`gsm8k-jv@2b92d78b`, `gsm8k-en@7b1298ef`) permiten integrar el modelo en harness de evaluacion automatizada.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores del mismo estudio (`s01c_language_medium`) para analizar el efecto acumulado de distintas configuraciones.
- Estudio de calibracion de hiperparametros DPO: los registros de hiperparametros (beta, lr, rango LoRA, `truncation_mode`) permiten reproducir y variar sistematicamente la receta de entrenamiento en un entorno de bajo coste computacional (modelo de 2B).

## Benchmarks y rendimiento

Evaluacion con `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %:

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 |
| jv | Checkpoint DPO sigmoide nativo | 0,2699 [0,247; 0,295] | 1319 | 0,2350 | +3,49 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B parametros y el repo ocupa 3,9 GB; el recuento de parametros del repo no esta verificado y no se infiere de ese tamano.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (ajustes DPO de 2B para lenguas de bajos recursos) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Exactitud baja en javanes: 0,2699 sobre 1319 ejemplos, con intervalo de Wilson [0,247; 0,295]; el modelo falla aproximadamente 7 de cada 10 problemas en ese idioma.
- Sesgos y alucinaciones: no se documentan sesgos especificos, pero al ser un ajuste DPO sobre un dataset pequeno (325 filas) el riesgo de sobreajuste y de respuestas incorrectas con formato plausible es relevante.
- Cobertura de idiomas: la card solo declara `jv`; el comportamiento en otros idiomas distintos de javanes e ingles no esta evaluado.
- Restricciones de licencia: MIT permite uso comercial, pero la condicion de artefacto de investigacion y la ausencia de evaluaciones de seguridad desaconsejan su uso en produccion.
- Trazabilidad: el checkpoint depende de revisiones fijadas de dataset y de splits de evaluacion; reproducir los numeros exige esas revisiones concretas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
