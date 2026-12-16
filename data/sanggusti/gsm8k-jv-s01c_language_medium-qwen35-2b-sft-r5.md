# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio de ajuste de preferencias nativo (serie `s01c_language_medium`). El objetivo es mejorar el rendimiento en aritmetica escolar en javanes (`jv`), un idioma de bajos recursos, utilizando el conjunto de datos `sanggusti/gsm8k-jv-rft` (395 filas) y la metodologia RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning).

Es un artefacto de investigacion, no un modelo de proposito general: se distribuye como adaptador/checkpoint en formato safetensors y esta pensado para evaluar si el ajuste fino con datos nativos en javanes mejora la precision en GSM8K sin degradar significativamente el rendimiento en ingles. Los resultados reportados muestran una mejora de +5,69 puntos porcentuales en javanes (de 0,2350 a 0,2919) con una perdida marginal en ingles (-0,45 puntos), lo que lo hace relevante para investigaciones sobre equidad linguistica y adaptacion de modelos pequenos a idiomas de bajos recursos.

El repositorio ocupa 3,9 GB y se distribuye bajo licencia MIT segun la model card, aunque el campo de licencia de la ficha de Hugging Face aparece como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (modelo base Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; ingles evaluado como regresion |
| Licencia | MIT (segun model card); no disponible en la ficha de HF |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`). El ajuste se realizo con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los modulos lineales (`gate_proj`, `k_proj`, `in_proj_qkv`, `in_proj_b`, `down_proj`, `in_proj_z`, `q_proj`, `in_proj_a`, `v_proj`, `o_proj`, `up_proj`, `out_proj`), lo que indica que el modelo base incorpora proyecciones especificas de atencion lineal o hibrida (`in_proj_*`). El entrenamiento uso 3 epocas, batch size 4, learning rate 2e-4 con scheduler coseno, warmup ratio 0,03, weight decay 0 y `max_grad_norm` 1,0.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y una cobertura de 0,395. La metodologia es RFT-SFT: primero se genera un conjunto de respuestas filtradas por recompensa (Rejection Fine-Tuning) y despues se aplica SFT supervisado sobre ellas. La semilla utilizada fue 55. No se detalla la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto en javanes e ingles, orientada a problemas aritmeticos de estilo GSM8K.
- Razonamiento matematico de varios pasos en javanes (mejora de +5,69 puntos sobre el base).
- Evaluacion con decodificacion greedy (temperatura 0,0) y hasta 2048 tokens de salida.
- Capacidad multilingue limitada: el ajuste se centra en javanes y se monitoriza el olvido en ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigacion sobre adaptacion linguistica: el checkpoint sirve como punto de comparacion en estudios sobre como el ajuste fino con datos nativos en javanes afecta a la precision aritmetica frente al modelo base.
- Evaluacion de olvido catastrofico: al incluir una prueba de regresion en ingles (0,7862 frente a 0,7908 del base), permite medir el coste de adaptar un modelo a un idioma de bajos recursos.
- Linea base para experimentos de RFT-SFT: la configuracion de hiperparametros y la semilla estan documentadas, lo que facilita reproducir o variar el pipeline en otros idiomas.
- Analisis de re-instanciacion de evaluacion: el autor evalua el mismo checkpoint sobre dos instanciaciones del conjunto javanes (`gsm8k-jv` y `gsm8k-jv-pro1`), util para estudiar la robustez de las metricas.
- Generacion de soluciones aritmeticas en javanes para conjuntos educativos de baja disponibilidad, siempre con supervision humana y validacion posterior.
- Comparacion de metodos de ajuste (LoRA vs. ajuste completo, SFT vs. DPO) sobre modelos de 2B en idiomas de bajos recursos.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. El scorer es `numeric_match_locale`, con temperatura 0,0 y max tokens 2048; los intervalos son Wilson al 95 %. La columna Delta es la diferencia en puntos de precision entre el checkpoint y el base.

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7862 [0,763; 0,807] | 1319 | 0,7908 | -0,45 |
| jv | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,2919 [0,268; 0,317] | 1319 | 0,2350 | +5,69 |
| jv (pro1) | Nativo sobre la re-instanciacion pro1 | 0,2654 [0,242; 0,290] | 1319 | 0,2085 | +5,69 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 2B parametros y el repositorio ocupa 3,9 GB, lo que sugiere que la inferencia en fp16 ronda los 4-5 GB, pero no se confirma en la ficha.
- GPU recomendadas: no disponible. Por tamano del base (2B), cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16, y en GPUs de datacenter como A100 o H100, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, segun el tamano del base, aunque no se documenta.
- Opciones de despliegue: la ficha indica `transformers` como libreria; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5 | Base 2B (recuento sin verificar) | No disponible | 0,2919 (nativo) | MIT (segun model card) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2350 (nativo) | No disponible en esta ficha | Hugging Face |
| Alternativas de ajuste en javanes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros checkpoints comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Precision baja en javanes (0,2919): adecuado para experimentacion, no para produccion sin validacion humana.
- Riesgo de alucinacion en razonamiento matematico, especialmente fuera del dominio GSM8K.
- Olvido en ingles: la regresion muestra una caida de -0,45 puntos, pequena pero presente.
- Cobertura de datos limitada: solo 395 filas de entrenamiento, lo que restringe la generalizacion.
- Licencia: la model card declara MIT, pero la ficha de Hugging Face no la refleja; conviene verificar antes de uso comercial.
- No se documentan idiomas soportados fuera de javanes e ingles, ni longitud de contexto, ni cuantizaciones disponibles.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r5
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Conjunto de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Re-instanciacion pro1: https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
