# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino (LoRA, método RFT-SFT) publicado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de ajuste de preferencias nativo (identificador de serie `s01c_language_medium`) orientado a lenguas con pocos recursos, en concreto el javanés (`jv`), y se ha entrenado específicamente sobre el conjunto de datos `sanggusti/gsm8k-jv-rft` (395 filas) para tareas de razonamiento matemático de nivel escolar (GSM8K).

El modelo es relevante como artefacto de investigación reproducible: documenta hiperparámetros completos, revisión exacta del dataset, semilla (44) y una evaluación con intervalo de confianza de Wilson sobre 1.319 ejemplos en javanés, donde obtiene una precisión de 0,3404. No es un modelo de propósito general, sino una pieza experimental para medir cómo el ajuste fino con datos de preferencia afecta al razonamiento matemático en una lengua de bajos recursos.

Al estar construido sobre Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de 3B parámetros y la ventana de contexto de 128K tokens del modelo base, aunque el autor no publica especificaciones propias más allá de los hiperparámetros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`; no se publica recuento verificado del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha del autor (el modelo base Llama 3.2 3B soporta hasta 128K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanés (`jv`), según la model card |
| Licencia | MIT (según la model card); el modelo base tiene licencia propia de Meta |
| Formato de pesos | safetensors |
| Tamano del repo | 6.5 GB |
| Libreria | transformers |
| Metodo de ajuste | LoRA (r=16, alpha=32, dropout=0.05, all-linear) sobre SFT con datos RFT |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft` (revisión `a3b0e161...`, 395 filas) |
| Semilla | 44 |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros. El método declarado es RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning), aplicado sobre el conjunto `sanggusti/gsm8k-jv-rft`, que contiene 395 filas de problemas matemáticos en javanés con cobertura 0,395. Los módulos entrenables son todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con rango 16, alpha 32 y dropout 0,05.

Los hiperparámetros documentados incluyen batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, 3 épocas, weight decay 0 y `train_on_inputs=True`. La evaluación se realiza con el scorer `numeric_match_locale` (coincidencia numérica con normalización local), temperatura de decodificación 0,0 y máximo de 2048 tokens. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto y razonamiento matemático de nivel escolar (GSM8K) en javanés.
- Resolución de problemas aritméticos de varios pasos con respuesta numérica final.
- Hereda del modelo base Llama-3.2-3B-Instruct capacidades de instrucción general, aunque el ajuste se centra en matemáticas en javanés.
- Soporte multilingüe limitado: la model card declara únicamente `jv` como idioma.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Evaluación de investigación sobre razonamiento matemático en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 44, dataset fijado por revisión) para medir el efecto de RFT-SFT en javanés frente al modelo base.
- Generación de respuestas a problemas GSM8K en javanés: puede usarse para producir soluciones paso a paso con respuesta numérica final, evaluables con el scorer `numeric_match_locale`.
- Construcción de datasets sintéticos en javanés: el modelo puede generar soluciones matemáticas candidatas que luego se filtran por coincidencia numérica para ampliar corpus de entrenamiento.
- Estudio de transferencia entre lenguas: al estar ajustado solo en javanés sobre un base multilingüe, permite analizar cuánto razonamiento matemático en otras lenguas se preserva o degrada tras el ajuste.
- Prototipado de tutores matemáticos en javanés: para experimentos académicos de asistencia educativa en esta lengua, con la cautela de que la precisión medida es del 34 %.
- Línea base en benchmarks de lenguas indonesias: útil como referencia en comparativas de modelos ajustados para javanés, junto con otros checkpoints de la misma serie `s01c_language_medium`.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3404 [0,315; 0,366] (Wilson 95 %) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer utilizado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. La model card indica que la referencia del modelo base está fijada y evaluada sobre el mismo split, pero los valores de base y delta aparecen como "?" en la información proporcionada, por lo que no se pueden reportar. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del modelo base de 3B parámetros, la inferencia en fp16 requiere del orden de 6-8 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16, y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 3B parámetros del base, aunque no hay confirmación en la ficha.
- Opciones de despliegue: el repo usa la librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser pesos safetensors de un modelo Llama, sería convertible a GGUF con herramientas estándar, pero no está verificado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4) | 3B (base) | no disponible (base: 128K) | 0,3404 en GSM8K-jv (n=1319) | MIT (card); base con licencia Meta | Hugging Face, 80 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K | no evaluado en GSM8K-jv en esta información | Licencia Llama 3.2 de Meta | Hugging Face (oficial) |
| Otros checkpoints de la serie s01c_language_medium | 3B (base) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto del base y licencia.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión limitada: 0,3404 en GSM8K-jv sobre 1.319 ejemplos, con intervalo de confianza [0,315; 0,366], lo que implica que aproximadamente dos tercios de las respuestas no coinciden numéricamente.
- Riesgo de alucinación: al ser un ajuste sobre 395 filas de datos matemáticos, es probable que el modelo genere razonamientos plausibles pero incorrectos fuera de la distribución del dataset de entrenamiento.
- Cobertura lingüística restringida: la model card solo declara javanés; el rendimiento en otras lenguas no está documentado y podría degradarse respecto al base.
- Licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la licencia comunitaria de Llama 3.2 de Meta, cuyos términos deben respetarse para uso comercial.
- Datos incompletos: no se publican el número de tokens de entrenamiento, la composición del dataset ni la evaluación del modelo base en el mismo split (aparecen como "?"), lo que dificulta valorar la ganancia real del ajuste.
- Tamaño del repo de 6,5 GB: coherente con pesos en fp16 de un modelo de 3B más ficheros auxiliares, pero no se detalla la composición exacta.
- No se documentan salvaguardas de seguridad ni evaluación de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
