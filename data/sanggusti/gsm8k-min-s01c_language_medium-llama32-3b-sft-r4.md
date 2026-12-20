# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino por LoRA publicado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de preference tuning nativo (serie `s01c_language_medium`) cuyo objetivo es adaptar un modelo de razonamiento matematico de proposito general a un idioma de bajos recursos, el minangkabau (`min`), usando un conjunto de datos derivado de GSM8K traducido o adaptado a ese idioma (`sanggusti/gsm8k-min-rft`, 427 filas).

El modelo se entrena con la metodologia RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) mediante adaptadores LoRA de rango 16 sobre todas las capas lineales del transformer. Su relevancia radica en que documenta de forma reproducible (semilla 44, hiperparametros completos, revisiones de dataset fijadas) como un modelo de 3B parametros puede mejorar su rendimiento en aritmetica de varios pasos en un idioma de bajos recursos sin reentrenar los pesos completos.

Es un artefacto de investigacion: el propio autor lo etiqueta como `research` y remite a los informes del estudio para conocer su alcance. No esta pensado como modelo de produccion, sino como evidencia empirica de una tecnica de ajuste en un escenario linguistico poco cubierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptado mediante LoRA |
| Parametros totales | No disponible (el modelo base es Llama-3.2-3B-Instruct; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Minangkabau (`min`) como idioma de entrenamiento; el modelo base soporta multilingue segun Llama 3.2 |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 6.5 GB |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0.05) |
| Modulos entrenados | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Dataset de entrenamiento | `sanggusti/gsm8k-min-rft` (revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`, 427 filas) |
| Semilla | 44 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, disenado originalmente para instrucciones generales y razonamiento. Sobre esa base se aplica un ajuste fino con LoRA (Low-Rank Adaptation) de rango 16 y alpha 32, con dropout 0.05, aplicado a todas las proyecciones lineales de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Esto permite adaptar el modelo sin modificar los pesos originales y reduce drasticamente los requisitos de memoria durante el entrenamiento.

El procedimiento de entrenamiento es RFT-SFT: primero se genera un conjunto de respuestas filtradas por recompensa (Rejection Fine-Tuning) sobre el dataset GSM8K adaptado al minangkabau, y despues se hace SFT sobre esas respuestas. Los hiperparametros documentados son: batch size 4, learning rate 2e-4 con scheduler coseno, warmup ratio 0.03, weight decay 0.0, max grad norm 1.0, 3 epocas y `train_on_inputs=True`. El dataset de entrenamiento tiene 427 filas con cobertura 0.427, lo que indica que es un subconjunto parcial del dataset original. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del corpus mas alla de la referencia al dataset.

## Capacidades

- Generacion de texto en minangkabau (`min`) para tareas aritmeticas de varios pasos, heredando la capacidad de razonamiento del modelo base.
- Razonamiento matematico elemental (problemas de tipo GSM8K) en el idioma de entrenamiento.
- Conversacion multi-turno, gracias a que el modelo base es una variante Instruct con formato de chat.
- Capacidad multilingue heredada del modelo base Llama 3.2 (aunque el ajuste se centra en `min`).
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion proporcionada; el modelo base Llama 3.2 3B Instruct si lo soporta, pero el ajuste LoRA podria degradar esa capacidad.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.

## Casos de uso

- Investigacion academica sobre preference tuning en idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar metodos RFT-SFT frente a otras tecnicas en minangkabau, con semilla e hiperparametros fijados.
- Evaluacion de tecnicas LoRA sobre modelos de 3B: permite medir el impacto de un ajuste de rango 16 en un dataset pequeno (427 filas) sobre el rendimiento aritmetico en un idioma especifico.
- Generacion de respuestas a problemas matematicos escolares en minangkabau: el modelo puede responder preguntas de tipo GSM8K en ese idioma con una precision documentada del 39,65 % en el conjunto de evaluacion.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Llama 3.2 3B Instruct, se puede combinar o continuar el ajuste con otros datasets del mismo idioma.
- Prototipado de asistentes educativos en minangkabau: util como punto de partida para experimentar con tutoria matematica en un idioma con pocos recursos digitales.
- Reproduccion de experimentos: el ledger de estudio (`docs/experiments.md`) y las revisiones fijadas permiten replicar el entrenamiento y la evaluacion en entornos de investigacion.
- Evaluacion comparativa de bases: sirve como referencia para estudios que comparen diferentes modelos base (Llama 3.2 3B, Qwen, etc.) ajustados al mismo dataset en minangkabau.

## Benchmarks y rendimiento

El unico resultado documentado en la model card es la evaluacion primaria con el scorer `numeric_match_locale` (temperatura de decodificacion 0.0, max tokens 2048, intervalos de Wilson al 95 %):

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| min | native, contrast base | 0.3965 [0.370, 0.423] | 1319 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en ingles, etc.) en la informacion disponible. La model card indica explicitamente que no hay referencia del modelo base ("No base reference available"), por lo que no se puede calcular la mejora respecto a `meta-llama/Llama-3.2-3B-Instruct` sin ejecutar la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 6.5 GB (safetensors), pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de ese dato.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repo esta etiquetado con `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI y con los endpoints de Hugging Face. No se documentan otras opciones (vLLM, llama.cpp, Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. El checkpoint es un ajuste LoRA especifico de investigacion sobre `meta-llama/Llama-3.2-3B-Instruct` y no se han publicado comparaciones con otros modelos ajustados al mismo dataset o al mismo idioma. Como referencia estructural, el modelo base es Llama 3.2 3B Instruct (3B parametros, licencia Llama 3.2 Community License), pero no se dispone de resultados de benchmarks comparables para este checkpoint.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo etiqueta explicitamente como `research` y remite a los informes del estudio para conocer su alcance; no esta validado para uso en produccion.
- Precision limitada: 39,65 % en el conjunto de evaluacion de minangkabau, con un intervalo de confianza amplio (37,0 %-42,3 %); no es adecuado para tareas donde se requiera alta fiabilidad aritmetica.
- Sin referencia del modelo base: no se puede verificar si el ajuste mejora o degrada el rendimiento respecto al modelo original en el idioma de entrenamiento.
- Dataset pequeno: 427 filas con cobertura 0.427, lo que limita la generalizacion a dominios o formatos no vistos.
- Idioma restringido: el ajuste se centra en minangkabau (`min`); el rendimiento en otros idiomas no esta evaluado y podria degradarse respecto al modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 3B, especialmente en tareas aritmeticas de varios pasos.
- Licencia MIT en el repo, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License); el uso comercial debe cumplir ambas condiciones.
- Capacidades de tool calling y agentes no verificadas tras el ajuste LoRA; podrian haberse degradado.
- No se documentan sesgos conocidos especificos del ajuste; los sesgos del modelo base aplican.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-min (revision `d468efb6`)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
