# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo denominado `s01c_language_medium`, centrado en el idioma min (una variedad del indonesio hablada en el oeste de Sumatra). El objetivo del experimento es evaluar si el ajuste fino con KTO sobre pares de preferencias generados a partir de GSM8K en min mejora el rendimiento en ese idioma de bajos recursos sin degradar en exceso el rendimiento en inglés.

El modelo se distribuye como un adaptador LoRA fusionado o checkpoint en formato `safetensors` con librería `transformers`, etiquetado con el tipo de arquitectura `qwen3_5_text`. El repositorio ocupa 3,9 GB. La model card reporta una mejora de +6,22 puntos de exactitud en la evaluación en min (de 0,2775 a 0,3397) y una regresión de -2,27 puntos en inglés (de 0,7908 a 0,7680), lo que ilustra el compromiso típico entre especialización lingüística y olvido catastrófico en este tipo de ajustes.

Su relevancia es principalmente metodológica y de investigación: documenta de forma trazable hiperparámetros, revisión exacta del dataset y métricas con intervalos de confianza de Wilson, lo que lo convierte en un artefacto reproducible para estudiar el ajuste fino por preferencias en lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`), base `Qwen/Qwen3.5-2B` con adaptador LoRA fusionado |
| Parametros totales | No disponible (la model card indica que el recuento no esta verificado y no debe inferirse) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la longitud maxima usada en entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (indonesio de bajos recursos); evaluado tambien en ingles |
| Licencia | MIT (segun la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de texto de la familia Qwen 3.5, y se ajusta mediante KTO (Kahneman-Tversky Optimization), un metodo de ajuste por preferencias que no requiere pares emparejados de elegido/rechazado sino etiquetas binarias de deseabilidad. El ajuste se realiza con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los modulos lineales, incluyendo proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y proyecciones internas del bloque (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El hiperparametro `beta` de KTO es 0,1.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0,329. El entrenamiento se ejecuta durante 3 epocas con `max_length` de 3072, tasa de aprendizaje de 5e-06, scheduler coseno con `warmup_ratio` de 0,03, `weight_decay` de 0,0, `max_grad_norm` de 1,0, `batch_size` de 4 y `gradient_accumulation_steps` de 2 (`per_device_batch_size` de 2). Se entrena sobre las entradas (`train_on_inputs=True`) y la semilla es 77.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de tipo GSM8K, con especial enfasis en el idioma min.
- Razonamiento aritmetico de varios pasos, heredado de la base Qwen3.5-2B y reforzado mediante preferencias sobre pares de respuestas.
- Capacidad multilingue limitada al par evaluado min/ingles; no hay informacion sobre otros idiomas.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en el checkpoint.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio de problemas matematicos de GSM8K.

## Casos de uso

- Investigacion sobre ajuste fino por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para medir el efecto de KTO con LoRA sobre un modelo base de 2B en min frente a ingles, dado que la model card documenta revisiones de dataset, hiperparametros y metricas con intervalos de Wilson.
- Evaluacion de olvido catastrofico: el delta de -2,27 puntos en ingles frente a +6,22 en min permite estudiar el compromiso entre especializacion linguistica y retencion de capacidades generales en pipelines de investigacion.
- Generacion de respuestas matematicas en min: el modelo puede usarse para producir soluciones de problemas aritmeticos en ese idioma en entornos de demostracion o prototipado, con la advertencia de que la exactitud reportada es del 33,97 %.
- Linea base para experimentos posteriores: al estar etiquetado como artefacto de investigacion (`research artifact`), es adecuado como referencia en estudios comparativos de metodos de preferencia (DPO, KTO, RFT) sobre la misma base Qwen3.5-2B.
- Analisis de sensibilidad a la semilla y a la configuracion: el identificador incluye `s01c_language_medium` y `r7`, lo que sugiere una serie de ejecuciones con la misma configuracion y distinta semilla, util para estudios de varianza.
- Reproduccion de resultados: la model card enlaza el ledger de experimentos y las exportaciones de evaluacion, lo que permite reproducir las metricas reportadas con decodificacion a temperatura 0,0 y 2048 tokens maximos.

## Benchmarks y rendimiento

Los datos de evaluacion proceden de la model card. El scorer es `numeric_match_locale` (primario), con temperatura de decodificacion 0,0 y 2048 tokens maximos. Los intervalos son de Wilson al 95 %. La referencia base es el modelo base fijado evaluado sobre el mismo split; el delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7680 [0,744; 0,790] | 1319 | 0,7908 | -2,27 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint KTO nativo | 0,3397 [0,315; 0,366] | 1319 | 0,2775 | +6,22 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card advierte explicitamente de que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. El repositorio ocupa 3,9 GB, dato que puede orientar sobre el espacio en disco pero no sobre la VRAM de inferencia.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es `transformers`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como `Research artifact` y remite a los informes del estudio para conocer su alcance; no esta pensado para uso en produccion.
- Exactitud limitada en min: 0,3397 de exactitud en la evaluacion nativa, lo que supone que aproximadamente dos de cada tres respuestas evaluadas no coinciden numericamente con la referencia.
- Regresion en ingles: el ajuste degrada el rendimiento en ingles en 2,27 puntos respecto al modelo base, lo que indica olvido catastrofico parcial.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 329 filas y una cobertura de 0,329, lo que limita la generalizacion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; en tareas aritmeticas el riesgo de respuestas incorrectas es relevante dado el nivel de exactitud reportado.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier uso comercial.
- Idiomas: solo se documenta min e ingles; no hay informacion sobre el resto de idiomas.
- Contexto: la longitud de contexto del modelo no esta documentada; el entrenamiento uso `max_length` de 3072, pero no se especifica la ventana nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
