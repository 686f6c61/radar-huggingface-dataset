# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 44). El modelo está especializado en razonamiento aritmético escolar en lengua min (minangkabau, código ISO `min`), un idioma de Indonesia con muy pocos recursos, y se ha entrenado con el método RFT-SFT sobre el conjunto `sanggusti/gsm8k-min-rft` (427 filas).

Su relevancia radica en que demuestra una mejora medible en GSM8K en min: la precisión pasa de 0,2775 en el modelo base a 0,3525 en el checkpoint (+7,51 puntos), con un coste de regresión en inglés de solo -1,14 puntos (de 0,7908 a 0,7794). Es, por tanto, un artefacto de investigación orientado a estudiar el ajuste de preferencias en entornos de bajos recursos lingüísticos, más que un modelo listo para producción general.

El repositorio ocupa 3,9 GB, se distribuye en formato safetensors bajo licencia MIT y es compatible con la librería `transformers` y con endpoints. No se proporcionan datos sobre arquitectura interna, longitud de contexto ni cuantizaciones en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B; el checkpoint es un adaptador LoRA fusionado o aplicado sobre el base, segun tags) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (minangkabau); el modelo base soporta varios idiomas, pero no se detallan en la ficha |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con LoRA (rango 16, alpha 32, dropout 0,05) sobre todos los módulos lineales del modelo base `Qwen/Qwen3.5-2B`. Los módulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones específicas de la arquitectura del base (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`), lo que sugiere que el modelo base incorpora mecanismos de atención o estado con proyecciones propias, aunque no se detalla su naturaleza exacta.

El entrenamiento se realizó con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre 427 filas del dataset `sanggusti/gsm8k-min-rft` (revisión `96d00c7c`), con cobertura 0,427. Hiperparámetros: batch size 4, learning rate 2e-4, 3 épocas, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`. No se menciona RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas matemáticos de primaria) en lengua min.
- Ajuste específico para preguntas y respuestas numéricas evaluadas con `numeric_match_locale`.
- Conversacional: el tag `conversational` indica formato de diálogo, aunque no se detalla el template.
- Capacidad multilingüe heredada del base Qwen3.5-2B, con regresión medida en inglés (-1,14 puntos).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 44, configuración `s01c_language_medium`) frente al base y a otras re-instanciaciones como `pro1`, permitiendo medir el efecto del RFT-SFT en min.
- Evaluación de olvido catastrófico: al incluir una comprobación de regresión en inglés (GSM8K-en, n=1319), el modelo es útil para estudiar el equilibrio entre mejora en el idioma objetivo y pérdida de capacidades previas.
- Benchmarking de razonamiento matemático en min: con 1319 ejemplos de evaluación y precisión de 0,3525 (IC Wilson 95%: 0,327-0,379), sirve para establecer una línea base en GSM8K-min.
- Prototipado de asistentes educativos en minangkabau: aunque la precisión es modesta (~35%), el modelo puede emplearse en demos de resolución de problemas aritméticos escolares en ese idioma.
- Estudio de transferencia entre variantes dialectales o re-instanciaciones: la evaluación sobre `gsm8k-min-pro1` (0,3268, +8,49 puntos sobre base) permite analizar la robustez del ajuste frente a cambios en la formulación del dataset.
- Reproducción de experimentos de la serie `s01c`: el ledger de experimentos (`docs/experiments.md`, sección 3) y las configuraciones de serie permiten reentrenar y comparar variantes con los mismos hiperparámetros.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens. Intervalos de confianza Wilson al 95%. Delta en puntos de precisión respecto al base evaluado en el mismo split.

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7794 [0,756; 0,801] | 1319 | 0,7908 | -1,14 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3525 [0,327; 0,379] | 1319 | 0,2775 | +7,51 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la re-instanciación pro1 | 0,3268 [0,302; 0,353] | 1319 | 0,2418 | +8,49 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el tag `endpoints_compatible` y la librería `transformers` indican compatibilidad con endpoints gestionados e inferencia con `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La única referencia interna es el propio modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora +7,51 puntos en GSM8K-min y +8,49 en la variante pro1, con una regresión de -1,14 puntos en GSM8K-en.

| Modelo | Parámetros | Contexto | GSM8K-min | GSM8K-en | Licencia |
|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-2B | no disponible | no disponible | 0,2775 | 0,7908 | no disponible en la ficha |
| Este checkpoint (r4) | no disponible | no disponible | 0,3525 | 0,7794 | MIT |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción sin validación adicional.
- Precisión modesta: 0,3525 en GSM8K-min implica que aproximadamente dos de cada tres problemas se resuelven incorrectamente; no es adecuado como tutor matemático fiable sin supervisión.
- Riesgo de alucinación: no se han publicado estudios específicos de alucinación; al tratarse de un modelo de 2B ajustado con LoRA sobre 427 filas, la generalización fuera de la distribución de entrenamiento es limitada.
- Olvido de capacidades: se observa una regresión de -1,14 puntos en inglés, lo que sugiere que el ajuste degrada ligeramente capacidades previas del base.
- Cobertura de datos baja: el dataset de entrenamiento cubre 427 filas (cobertura 0,427), lo que limita la diversidad de problemas vistos.
- Idiomas: el ajuste se centra en min; no se documenta el rendimiento en otros idiomas distintos del inglés.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un adaptador sobre Qwen3.5-2B conviene verificar la licencia del modelo base antes de redistribuir o desplegar comercialmente.
- Sin datos de contexto, cuantización ni requisitos de hardware: no se puede planificar el despliegue sin información adicional del base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Datasets de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-en , https://huggingface.co/datasets/sanggusti/gsm8k-min , https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Repositorio del estudio (referenciado en la model card, sin URL directa): configuración `configs/series/s01c_language_medium.yaml`, ledger `docs/experiments.md` (sección 3), pins `data/dataset_revisions.json`, exportaciones `logs/<series>/<benchmark>/<lang>/<condition>/`
