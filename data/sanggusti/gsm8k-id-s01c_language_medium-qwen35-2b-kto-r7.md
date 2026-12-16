# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

Checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" (configuración s01c_language_medium, semilla 77). El objetivo del experimento es evaluar si el ajuste fino con KTO sobre un conjunto de datos en indonesio mejora el razonamiento matemático en dicho idioma sin degradar el rendimiento en inglés.

Se trata de un adaptador LoRA fusionado en el modelo base, entrenado sobre 388 filas del dataset sanggusti/gsm8k-id-rft-pairs durante 3 épocas con una tasa de aprendizaje de 5e-06. El modelo está orientado a investigación de bajo recurso (low-resource) y su relevancia radica en documentar el efecto de técnicas de preference tuning en idiomas distintos del inglés sobre tareas de aritmética (GSM8K).

El tamaño del repositorio es de 3,9 GB y la librería declarada es transformers, con etiqueta de arquitectura qwen3_5_text. Los resultados publicados muestran mejoras marginales respecto al modelo base: +0,08 puntos en indonesio y +0,23 puntos en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, según tag del repositorio) |
| Parametros totales | no disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id), según la model card; inglés evaluado en regresión |
| Licencia | MIT (según la model card; el campo de licencia de Hugging Face aparece como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA (rango 16, alpha 32, dropout 0,05) sobre todos los módulos lineales, incluyendo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj y los módulos de entrada/salida del bloque recurrente (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj). El método de ajuste es KTO con beta 0,1, learning rate 5e-06, scheduler coseno con warmup del 3 %, 3 épocas, batch efectivo de 4 (batch 2 por dispositivo con acumulación de 2), max_length 3072 y weight_decay 0,0.

Los datos de entrenamiento provienen del dataset sanggusti/gsm8k-id-rft-pairs (revisión 8452b953798faa5f9a3fcbc00afdb335d270a1b3), con 388 filas y cobertura 0,388. El conjunto consiste en pares de preferencia generados mediante rejection fine-tuning (RFT) sobre GSM8K en indonesio. La evaluación se realizó con el scorer numeric_match_locale, temperatura de decodificación 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento aritmético en indonesio e inglés (evaluado en GSM8K).
- Resolución de problemas matemáticos de varios pasos (el dataset de entrenamiento y evaluación es GSM8K).
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en tareas numéricas.
- Capacidades heredadas del modelo base Qwen3.5-2B (no detalladas en la información disponible).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación de preference tuning multilingüe: el checkpoint sirve como punto de comparación en estudios sobre KTO aplicado a idiomas de bajo recurso, permitiendo medir el delta de precisión frente al modelo base en indonesio e inglés.
- Evaluación de regresión interlingüe: útil para estudiar si el ajuste fino en indonesio degrada el rendimiento en inglés; los datos publicados muestran +0,23 puntos en inglés y +0,08 en indonesio.
- Reproducción de experimentos: la model card documenta hiperparámetros, revisiones de dataset y configuración de la serie (configs/series/s01c_language_medium.yaml), lo que facilita replicar el entrenamiento con semilla 77.
- Educación matemática en indonesio: el modelo puede utilizarse como base para prototipos de resolución de problemas aritméticos en dicho idioma, aunque con precisión limitada (66,26 % en GSM8K-id).
- Generación de pares de preferencia: el pipeline RFT empleado en el dataset puede reutilizarse para crear nuevos conjuntos de datos de entrenamiento en otros idiomas de bajo recurso.
- Línea base para comparativas de métodos: al ser un artefacto de investigación con métricas y revisiones fijadas, resulta adecuado como referencia en comparaciones entre KTO, DPO u otros métodos de alineación.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7930 [0,770, 0,814] | 1319 | 0,7908 | +0,23 |
| id | Checkpoint KTO nativo | 0,6626 [0,637, 0,688] | 1319 | 0,6619 | +0,08 |

Scorer: numeric_match_locale; temperatura 0,0; máximo 2048 tokens; intervalos de Wilson al 95 %. Datos de evaluación: sanggusti/gsm8k-en@7b1298ef y sanggusti/gsm8k-id@4123fdb5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado; el tamaño del repo es de 3,9 GB, pero no se infiere de él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada); no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7 | no disponible | no disponible | 0,6626 | MIT (según model card) | Hugging Face, 42 descargas |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0,6619 | no disponible | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al modelo base, con una mejora de +0,08 puntos en indonesio y +0,23 en inglés. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está pensado para producción.
- Mejora marginal: los deltas respecto al base (+0,08 en id, +0,23 en en) están dentro o cerca de los intervalos de confianza, lo que limita la significación práctica.
- Precisión limitada en indonesio: 66,26 % en GSM8K-id, insuficiente para aplicaciones matemáticas críticas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo se declara indonesio; el inglés se evalúa como regresión, no como idioma objetivo.
- Contexto: la longitud máxima de entrenamiento fue 3072 tokens; la ventana real del modelo base no está documentada en la ficha.
- Recuento de parámetros sin verificar: no debe inferirse el tamaño ni la VRAM a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
