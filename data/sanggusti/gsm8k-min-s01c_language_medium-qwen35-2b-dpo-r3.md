# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste nativo de preferencias denominado `s01c_language_medium`, orientado a mejorar el rendimiento en razonamiento matematico en minangkabau (`min`), una lengua regional de Indonesia con muy pocos recursos digitales.

El entrenamiento emplea LoRA sobre todos los modulos lineales de atencion y MLP del transformer, con un conjunto de 329 pares de preferencia derivados de GSM8K traducidos a minangkabau. El resultado es un artefacto de investigacion que busca reducir la brecha entre el rendimiento en ingles y en una lengua de bajos recursos sin degradar la capacidad original del modelo base.

Su relevancia radica en que documenta una metodologia reproducible de alineacion para lenguas minoritarias sobre un modelo compacto de 2B, con evaluaciones comparadas frente al modelo base en ambos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 2B (heredados del modelo base `Qwen/Qwen3.5-2B`; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posterior posible con herramientas estandar) |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo del ajuste; ingles como idioma de regresion evaluado |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen 3.5. Sobre el se aplico un ajuste LoRA con rango 16, alpha 32, dropout 0.05 y modulos objetivo que cubren todas las proyecciones lineales de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj`, `gate_proj` y las proyecciones especificas de atencion del modelo base como `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El metodo de alineacion es DPO con perdida sigmoid, beta 0.1, learning rate 5e-6, scheduler coseno con warmup del 3 %, 3 epocas, batch efectivo de 16 (batch 4 x acumulacion 4) y truncado `keep_end` a 3072 tokens.

Los datos de entrenamiento proceden del dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura de 0.329. Se trata de pares de preferencia generados a partir de GSM8K en minangkabau mediante rejection fine-tuning (RFT). El checkpoint corresponde a la semilla 33 de la serie `s01c_language_medium`. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset del modelo base.

## Capacidades

- Generacion de texto en minangkabau y en ingles, con enfasis en resolucion de problemas matematicos de tipo GSM8K.
- Razonamiento aritmetico de varios pasos, evaluado con el scorer `numeric_match_locale` a temperatura 0.0 y 2048 tokens maximos de generacion.
- Ajuste de preferencias orientado a reducir respuestas incorrectas en problemas matematicos en lengua minoritaria.
- Capacidad multilingue heredada del modelo base Qwen3.5-2B (no documentada en la model card).
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion de lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar tecnicas de DPO sobre minangkabau, con hiperparametros y datos documentados.
- Evaluacion comparativa de metodos de preferencia: permite contrastar DPO sigmoid frente a otras variantes (IPO, KTO, ORPO) sobre el mismo conjunto de 329 pares y el mismo modelo base.
- Experimentos de regresion multilingue: el checkpoint incluye evaluacion en ingles (GSM8K-en) para medir el olvido catastrofico tras el ajuste en minangkabau, util en estudios de transferencia entre idiomas.
- Prototipado de asistentes de resolucion de problemas matematicos en minangkabau: el modelo puede integrarse en demos de generacion de texto con `transformers` para usuarios de esa lengua.
- Base para ajustes adicionales: al ser un LoRA sobre Qwen3.5-2B con licencia MIT, puede fusionarse o continuarse con nuevos datos de preferencia en otras lenguas regionales de Indonesia.
- Docencia y formacion en tecnicas de fine-tuning: el repositorio documenta la configuracion completa (lineage, pines de datos, hiperparametros) como caso practico de ajuste de preferencias en modelos de 2B.
- Evaluacion de sesgos y robustez en lenguas minoritarias: permite analizar como un modelo entrenado principalmente en ingles se comporta cuando se le exige razonar en una lengua con escasa representacion.

## Benchmarks y rendimiento

Resultados publicados en la model card, con scorer `numeric_match_locale`, temperatura 0.0 y 2048 tokens maximos de generacion. Intervalos de confianza de Wilson al 95 %.

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.7968 [0.774, 0.818] | 1319 | 0.7908 | +0.61 |
| min | Checkpoint DPO-sigmoid nativo | 0.3215 [0.297, 0.347] | 1319 | 0.2775 | +4.40 |

El ajuste mejora la precision en minangkabau en 4.40 puntos porcentuales respecto al modelo base, con una ligera mejora simultanea en ingles (+0.61 puntos), lo que sugiere ausencia de olvido catastrofico en la muestra evaluada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `transformers` (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El unico punto de referencia documentado es el propio modelo base `Qwen/Qwen3.5-2B`:

| Modelo | Parametros | Contexto | Precision min (GSM8K-min) | Precision en (GSM8K-en) | Licencia |
|---|---|---|---|---|---|
| Checkpoint DPO-sigmoid (este) | 2B | No disponible | 0.3215 | 0.7968 | MIT |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0.2775 | 0.7908 | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo califica como "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Precision absoluta baja en minangkabau: 0.3215 sobre GSM8K-min, lejos del 0.7968 en ingles, lo que refleja la dificultad de la tarea en una lengua de bajos recursos.
- Datos de entrenamiento muy reducidos: 329 pares de preferencia, lo que limita la generalizacion fuera de la distribucion de GSM8K-min.
- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base, es previsible que arrastre sus sesgos, pero no se detallan.
- Riesgo de alucinacion: no evaluado en la model card; el scorer `numeric_match_locale` solo mide coincidencia numerica, no fidelidad del razonamiento intermedio.
- Restricciones de licencia: MIT segun la model card; conviene verificar la licencia del modelo base Qwen3.5-2B antes de uso comercial, ya que no se detalla en la informacion disponible.
- Contexto maximo: no documentado; el entrenamiento uso 3072 tokens, pero no se confirma el limite de inferencia del modelo base.
- Idiomas: el ajuste se limita a `min` e ingles; el comportamiento en otras lenguas no esta evaluado.
- Recuento de parametros sin verificar: no se debe inferir tamano de pesos ni requisitos de VRAM a partir del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
