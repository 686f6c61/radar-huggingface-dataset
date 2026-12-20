# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

Checkpoint experimental publicado por el usuario sanggusti, resultado de un ajuste fino mediante SFT con LoRA sobre el modelo base Qwen/Qwen3.5-2B. El objetivo del trabajo es mejorar el rendimiento en razonamiento aritmetico de nivel escolar (GSM8K) en javanes (`jv`), un idioma de bajos recursos, mediante datos de preferencia y ajuste supervisado (RFT-SFT). El entrenamiento se realizo sobre el dataset `sanggusti/gsm8k-jv-rft` (395 filas) con rango LoRA 16 y modulos lineales completos.

El modelo forma parte de un estudio de ajuste por preferencias nativas denominado `s01b_language_medium`, con semilla 33, y se distribuye como artefacto de investigacion. Su relevancia radica en documentar el efecto del ajuste fino en un idioma de bajos recursos y medir el compromiso (trade-off) frente al rendimiento en ingles: gana 5,38 puntos en javanes pero pierde 2,50 puntos en ingles respecto al modelo base.

El checkpoint se publica con licencia MIT y formato safetensors para transformers, con un tamano de repositorio de 3,9 GB. No se proporcionan datos detallados de arquitectura ni de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B; tag `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento del hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`) como idioma de entrenamiento; capacidades multilingues del base no detalladas |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre Qwen/Qwen3.5-2B, un modelo de la familia Qwen 3.5 orientado a texto. El ajuste se realizo con SFT (supervised fine-tuning) sobre datos derivados de GSM8K en javanes, en el marco de un estudio de RFT (rejection fine-tuning / preference tuning) con configuracion `s01b_language_medium`. Los hiperparametros reportados incluyen `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `learning_rate=2e-4`, `batch_size=4`, 3 epocas, scheduler coseno con `warmup_ratio=0.03` y `weight_decay=0.0`. Los modulos objetivo LoRA cubren todas las proyecciones lineales, incluidas `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones especificas del bloque (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere una arquitectura base con atencion lineal o hibrida.

El dataset de entrenamiento `sanggusti/gsm8k-jv-rft` tiene 395 filas (revision `a3b0e161`), con una cobertura del 0,395 sobre el conjunto evaluado. La evaluacion se realizo con el scorer `numeric_match_locale`, temperatura 0.0 y `max_tokens=2048`, con intervalos de confianza Wilson al 95%. Se reportan tres condiciones: regresion en ingles, javanes nativo y javanes en la re-instantiation `pro1`.

## Capacidades

- Generacion de texto conversacional en javanes y, por herencia del base, en otros idiomas.
- Razonamiento aritmetico de nivel escolar (GSM8K) con respuesta numerica evaluada por coincidencia exacta.
- Ajuste fino especifico para el idioma javanes, con mejora medida de +5,38 puntos sobre el base en la evaluacion nativa.
- Capacidad multilingue no garantizada: el estudio mide explicitamente la regresion en ingles (-2,50 puntos), lo que indica perdida de rendimiento fuera del idioma de entrenamiento.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 33, hiperparametros y dataset fijados) para estudiar el efecto del SFT con LoRA en javanes frente al modelo base, con metricas y intervalos de confianza publicados.
- Evaluacion de regresion multilingue: util para medir cuanto rendimiento en ingles se pierde al especializar un modelo de 2B en javanes, gracias a la evaluacion de regresion incluida (`en`, -2,50 puntos).
- Prototipado de tutoria matematica en javanes: el modelo puede resolver problemas aritmeticos de primaria en javanes con una tasa de acierto del 28,89% en la evaluacion nativa, adecuado para demos academicas pero no para produccion sin validacion adicional.
- Generacion de datos sinteticos en javanes: puede emplearse para producir pares pregunta-respuesta en javanes que alimenten pipelines de destilacion o aumento de datos, siempre con filtrado posterior por el riesgo de alucinacion.
- Estudio de tecnicas RFT y preference tuning: la configuracion `s01b_language_medium` y el dataset `gsm8k-jv-rft` permiten reproducir y extender experimentos de rejection fine-tuning con LoRA en modelos pequenos.
- Baseline para comparativas de modelos pequenos en javanes: al ser un checkpoint de 2B con licencia MIT, sirve como referencia de bajo coste computacional en benchmarks internos de razonamiento en idiomas indonesios.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, `max_tokens=2048` e intervalos de confianza Wilson al 95%. Delta en puntos de accuracy respecto al base evaluado en el mismo split.

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (forgetting check) | 0,7657 [0,742; 0,788] | 1319 | 0,7908 | -2,50 |
| jv | Nativo (entrenamiento y evaluacion en javanes) | 0,2889 [0,265; 0,314] | 1319 | 0,2350 | +5,38 |
| jv (pro1) | Nativo en re-instantiation pro1 | 0,2646 [0,241; 0,289] | 1319 | 0,2085 | +5,61 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 2B parametros, por lo que en FP16 rondaria aproximadamente 4-5 GB, pero el recuento no esta verificado y no se infiere del tamano de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: el modelo usa la libreria `transformers` y pesos `safetensors`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K javanes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3) | no disponible (base 2B) | no disponible | 0,2889 (nativo, n=1319) | MIT | Hugging Face (sanggusti) |
| Qwen/Qwen3.5-2B (base) | no disponible (2B por nombre) | no disponible | 0,2350 (nativo, n=1319) | no disponible en esta ficha | Hugging Face (Qwen) |
| Alternativas comparables en javanes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como `Research artifact` y remite a los informes del estudio para el alcance; no esta pensado para produccion directa.
- Regresion en ingles: pierde 2,50 puntos de accuracy en GSM8K en ingles respecto al base (0,7657 frente a 0,7908), lo que indica olvido parcial fuera del idioma de entrenamiento.
- Rendimiento absoluto bajo en javanes: 28,89% de accuracy en el split nativo, insuficiente para aplicaciones de produccion sin validacion humana.
- Dataset pequeno: solo 395 filas de entrenamiento con cobertura del 0,395 sobre el conjunto evaluado, lo que limita la generalizacion.
- Riesgo de alucinacion: al ser un modelo de 2B ajustado con SFT sobre datos pequenos, la probabilidad de respuestas incorrectas o inventadas en problemas aritmeticos es alta.
- Idiomas: el entrenamiento se limita a javanes (`jv`); no se documentan capacidades multilingues adicionales.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que conviene verificar antes de un despliegue comercial.
- Sin datos de contexto: no se dispone de la longitud de contexto soportada, lo que impide garantizar el manejo de conversaciones largas.
- Descargas y likes muy bajos (100 descargas, 0 likes): ecosistema de uso minimo, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Datasets de evaluacion referenciados en la model card: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-jv-pro1` (no se proporcionan URLs directas en la informacion disponible)
