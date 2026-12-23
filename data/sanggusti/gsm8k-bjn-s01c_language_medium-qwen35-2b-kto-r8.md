# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r8` es un adaptador LoRA de ajuste por preferencias (KTO) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" para idiomas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmetico en banjar (`bjn`), una lengua regional de Indonesia, usando pares de preferencia derivados de GSM8K traducidos y filtrados (`sanggusti/gsm8k-bjn-rft-pairs`, 422 filas).

El checkpoint se presenta como material de investigacion, no como un modelo listo para produccion: la propia model card advierte que el idioma de entrenamiento `bjn` es provisional, con una puntuacion de identificacion de idioma (LID) por debajo del umbral de 0,90. Su interes radica en que documenta de forma reproducible una receta de ajuste KTO con LoRA sobre un modelo de 2B y reporta ganancias medibles en banjar (+5,99 puntos de exactitud) sin degradar el rendimiento en ingles (+0,30 puntos).

La relevancia actual es metodologica: muestra como aplicar tecnicas de preference tuning (KTO con beta 0,1) a un modelo pequeno y a un idioma con pocos datos, con evaluacion controlada frente al modelo base y con intervalos de confianza de Wilson.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de `Qwen/Qwen3.5-2B` (tipo `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es de 2B, pero el recuento del adaptador no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como especificacion del modelo; la configuracion de entrenamiento usa `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene pesos en safetensors; no se listan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) evaluado como control de regresion; el resto de idiomas heredados de Qwen3.5-2B no se detallan |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA, libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`). El metodo de optimizacion es KTO (Kahneman-Tversky Optimization) con `beta` 0,1, learning rate 5e-6, scheduler coseno con `warmup_ratio` 0,03, 3 epocas, `batch_size` 4 con acumulacion de gradiente de 2 y `max_length` 3072. Se entrena sobre las entradas (`train_on_inputs` True) y se usa semilla 88.

Los datos provienen del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`), con 422 filas y una cobertura de 0,422. Se trata de pares de preferencia generados a partir de GSM8K en banjar, lo que explica que la evaluacion se centre en exactitud aritmetica con el scorer `numeric_match_locale` (temperatura 0,0, max tokens 2048).

## Capacidades

- Generacion de texto conversacional en el estilo del modelo base Qwen3.5-2B.
- Razonamiento aritmetico de problemas de tipo GSM8K, con mejoras especificas en banjar.
- Capacidad multilingue heredada del modelo base, con foco declarado en banjar e ingles.
- Ajuste por preferencias que modula el estilo de respuesta hacia el formato esperado en el dataset de entrenamiento.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Investigacion en preference tuning para idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 88, hiperparametros documentados) frente al modelo base en banjar.
- Evaluacion de metodos KTO frente a otras tecnicas (DPO, ORPO) sobre modelos de 2B: la model card incluye deltas de exactitud con intervalos de Wilson al 95 %, lo que facilita analisis estadistico.
- Generacion de respuestas aritmeticas en banjar para sistemas educativos locales: el modelo puede resolver problemas de matematicas escolares de tipo GSM8K en ese idioma, con la cautela de que el idioma de entrenamiento es provisional.
- Banco de pruebas de regresion multilingue: el resultado en ingles (0,7938 frente a 0,7908 del base) permite verificar que el ajuste en banjar no degrada el rendimiento en ingles.
- Estudio de adaptadores LoRA de bajo coste: con 422 filas de entrenamiento y 3 epocas, es un caso de referencia para ajustar modelos pequenos con recursos limitados.
- Analisis de calidad de datos y filtrado LID: el checkpoint documenta explicitamente el problema de identificacion de idioma (LID por debajo de 0,90), util para disenar pipelines de curacion de datos.
- Prototipado de asistentes conversacionales en lenguas regionales de Indonesia, siempre que se valide el comportamiento fuera del dominio GSM8K.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | checkpoint KTO nativo | 0,4049 [0,379; 0,432] | 1319 | 0,3450 | +5,99 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | regresion en ingles, checkpoint KTO | 0,7938 [0,771; 0,815] | 1319 | 0,7908 | +0,30 | `sanggusti/gsm8k-en@675872dd` |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale` con temperatura 0,0 y 2048 tokens maximos. El delta se expresa en puntos de exactitud respecto al modelo base fijado y evaluado en el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repo es de 3,9 GB y el modelo base es de 2B, pero no se detallan requisitos por cuantizacion.
- GPU recomendadas: no disponible; al tratarse de un modelo de 2B, cabria esperar ejecucion en GPU de consumo, pero no hay datos publicados en la model card.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en banjar (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r8` | Base de 2B + adaptador LoRA | No disponible (entrenamiento con `max_length` 3072) | 0,4049 | MIT | Hugging Face (85 descargas, 0 likes) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible en la informacion | 0,3450 | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base de 2B + LoRA | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a la propia serie del estudio; no se dispone de datos de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la puntuacion LID esta por debajo del umbral de 0,90 y que el pool fue excluido (`pool_exclude`).
- La exactitud en banjar es de 0,4049, es decir, menos de la mitad de los problemas se resuelven correctamente; no es apto para uso en produccion sin validacion adicional.
- Riesgo de alucinacion en razonamiento aritmetico fuera del dominio GSM8K no evaluado.
- El entrenamiento se realizo sobre 422 filas, por lo que el riesgo de sobreajuste al formato del dataset es alto.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El checkpoint es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `Qwen/Qwen3.5-2B` para su uso.
- No hay datos de evaluacion en otros idiomas distintos de banjar e ingles.
- El modelo se publica como material de investigacion (`research` en los tags), no como release estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
