# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` en Hugging Face. Forma parte de un estudio de "preference-tuning nativo" identificado como `s01c_language_medium`, orientado a idiomas de bajos recursos, en concreto el idioma min (minangkabau, Indonesia). El modelo se entrena sobre el conjunto `sanggusti/gsm8k-min-rft` (427 filas), una variante del benchmark GSM8K traducida o adaptada a ese idioma.

La relevancia de este checkpoint es acotada: se trata de un artefacto de investigación de tamaño pequeño (3B parámetros), pensado para evaluar técnicas de ajuste fino con LoRA en un idioma de bajos recursos sobre una tarea de razonamiento matemático. No es un modelo de propósito general ni un lanzamiento de producción; su utilidad principal es reproducir o comparar resultados experimentales del estudio. El repositorio ocupa 6,5 GB y contiene pesos en formato safetensors compatibles con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3B (heredados del modelo base; no verificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | `min` (minangkabau) segun la model card; el base es multilingue |
| Licencia | MIT (segun la model card); el modelo base Llama-3.2 tiene su propia licencia de comunidad |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros. Sobre él se aplica un ajuste fino supervisado con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa 427 filas del dataset `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno, warmup ratio 0,03 y `train_on_inputs=True`.

La metodología se enmarca en un estudio de "preference-tuning nativo" con configuraciones por serie (`s01c_language_medium`), semilla 88. No se documenta en la ficha el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del RFT-SFT indicado en el nombre. La innovación técnica destacable es el uso de LoRA sobre todos los módulos lineales para adaptar un modelo multilingüe a un idioma de bajos recursos con un conjunto de datos muy reducido.

## Capacidades

- Generación de texto en el idioma `min` (minangkabau), orientada a tareas de razonamiento matemático tipo GSM8K.
- Razonamiento aritmético de varios pasos, heredado del ajuste sobre GSM8K.
- Capacidad multilingüe residual del modelo base Llama-3.2-3B-Instruct (no garantizada tras el ajuste).
- Soporte de tool calling y function calling: no documentado en la ficha (el base lo soporta, pero el ajuste puede degradarlo).
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Modo "thinking": no disponible.
- Visión y audio: no disponibles (el base 3B-Instruct es solo texto).

## Casos de uso

- Investigación sobre ajuste fino en idiomas de bajos recursos: el checkpoint sirve como punto de comparación para medir el efecto de LoRA-SFT sobre GSM8K en minangkabau frente al modelo base.
- Reproducción de experimentos del estudio `s01c_language_medium`: permite replicar la evaluación con el scorer `numeric_match_locale` y la semilla 88.
- Evaluación de técnicas de preference tuning: útil para comparar RFT-SFT con otras variantes del mismo estudio sobre el mismo split de evaluación.
- Generación de respuestas matemáticas en minangkabau: puede emplearse para obtener soluciones paso a paso a problemas aritméticos en ese idioma, con precisión limitada (38,8 % en la evaluación reportada).
- Base para experimentos de destilación o adaptación adicional: al ser un LoRA sobre un modelo pequeño, es un punto de partida económico para probar nuevas recetas de ajuste.
- Análisis de degradación multilingüe: permite estudiar cómo un ajuste centrado en un idioma de bajos recursos afecta al rendimiento en otros idiomas del modelo base.

## Benchmarks y rendimiento

La model card reporta una única evaluación:

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3882 [0,362; 0,415] (Wilson 95 %) | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

El scorer utilizado es `numeric_match_locale`, con temperatura de decodificación 0,0 y máximo de 2048 tokens. Los valores de referencia del modelo base y el delta no están disponibles en la ficha (`?`). No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia orientativa para un modelo de 3B parámetros en fp16 se suele requerir en torno a 6-8 GB de VRAM, y en cuantización de 4 bits aproximadamente 2-3 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible. El tamaño del modelo (3B) es compatible con GPUs de consumo como RTX 3090 o RTX 4090 en fp16, y con GPUs de menor VRAM en cuantización, pero no hay datos oficiales.
- Cabe en consumer GPU: probablemente sí en cuantización, aunque no está confirmado en la ficha.
- Opciones de despliegue: el repo usa `transformers` y safetensors; no se documentan conversiones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-llama32-3b-sft-r8 | 3B | no disponible (base 128k) | 0,3882 (n=1319) | MIT (base con licencia Llama) | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | 128k | no disponible en la ficha | Llama 3.2 Community License | Hugging Face |
| Otras variantes del estudio `s01c_language_medium` | 3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precisión limitada: la accuracy reportada en GSM8K-min es de 0,3882, con un intervalo de confianza amplio (0,362-0,415), lo que indica un rendimiento moderado y variable.
- Riesgo de alucinación: al ser un ajuste sobre un modelo de 3B con datos escasos (427 filas), es esperable una tendencia a errores en razonamiento matemático y a respuestas inventadas fuera del dominio de entrenamiento.
- Sesgos: no se documentan sesgos conocidos, pero el modelo base Llama-3.2 tiene sesgos propios que el ajuste no corrige.
- Limitaciones de idioma: el ajuste se centra en `min`; el rendimiento en otros idiomas puede degradarse respecto al base.
- Restricciones de licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos deben respetarse en uso comercial.
- Caveat para producción: no se documentan pruebas de robustez, seguridad ni evaluación en dominios distintos de GSM8K-min; no se recomienda su uso en producción sin validación adicional.
- Datos incompletos: no se especifican la longitud de contexto efectiva tras el ajuste, los tipos de cuantización soportados ni el número de tokens de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
