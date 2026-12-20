# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de preferencia nativa (native-preference-tuning) con identificador de serie `s01c_language_medium`. El modelo está especializado en el idioma minangkabau (código `min`), una lengua de Indonesia de bajos recursos, y se ha entrenado con el método RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) sobre el conjunto de datos `sanggusti/gsm8k-min-rft`, compuesto por 427 filas.

El objetivo declarado es mejorar el rendimiento en aritmética de nivel escolar (GSM8K) en minangkabau sin degradar significativamente el rendimiento en inglés. Según la evaluación del autor, el modelo mejora la precisión en minangkabau en +8,72 puntos porcentuales respecto al base (de 0,2775 a 0,3647) con una pérdida de solo -0,61 puntos en inglés (de 0,7908 a 0,7847). Es un artefacto de investigación, no un modelo listo para producción, con licencia MIT y un tamaño de repositorio de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (etiqueta `qwen3_5_text`), transformer con módulos lineales LoRA |
| Parametros totales | No disponible (recuento sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo; inglés evaluado como referencia de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales, incluyendo las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) y los módulos de estado (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que sugiere una arquitectura híbrida con componentes de estado recurrente o SSM en el base. El entrenamiento usa el método RFT-SFT: primero se generan respuestas y se filtran por corrección (rejection sampling) y después se aplica SFT sobre las respuestas seleccionadas.

Los hiperparámetros registrados son: batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, 3 épocas, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`. El conjunto de entrenamiento `sanggusti/gsm8k-min-rft` tiene 427 filas (cobertura 0,427 del total disponible), revisión fijada en `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`. La semilla es 55. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional en minangkabau, con foco en problemas aritméticos de nivel escolar (GSM8K).
- Razonamiento matemático de varios pasos en minangkabau, evaluado con el scorer `numeric_match_locale`.
- Mantenimiento parcial de capacidades en inglés (regresión de -0,61 puntos en GSM8K inglés).
- Formato conversacional (`conversational` en las etiquetas).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en ajuste fino de bajo recursos: el checkpoint sirve como punto de partida reproducible para estudios de RFT-SFT y LoRA en lenguas con pocos datos, dado que el autor publica pines de datos, configuraciones de serie y ledger de experimentos.
- Evaluación comparativa de olvido catastrófico: permite medir el equilibrio entre mejora en el idioma objetivo (minangkabau) y regresión en inglés usando los splits `sanggusti/gsm8k-min` y `sanggusti/gsm8k-en`.
- Generación de respuestas matemáticas en minangkabau para prototipos educativos: el modelo puede resolver problemas aritméticos de primaria en esa lengua, aunque con precisión moderada (36,47 %).
- Base para experimentos de destilación o fusión: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o compararse con otros adaptadores de la misma serie (`s01c_language_medium`).
- Reproducción de experimentos: los hiperparámetros y revisiones de dataset están documentados, lo que permite replicar el entrenamiento en entornos de investigación.
- Benchmarking de métodos de preferencia: sirve como referencia para comparar RFT-SFT frente a DPO u otras técnicas de preference tuning en lenguas de bajos recursos.
- No se recomienda su uso en atención al cliente, producción ni tareas críticas, dado su carácter de artefacto de investigación y su precisión limitada.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %:

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (olvido) | 0,7847 [0,762, 0,806] | 1319 | 0,7908 | -0,61 |
| min | Nativo (entrenamiento y eval en minangkabau) | 0,3647 [0,339, 0,391] | 1319 | 0,2775 | +8,72 |
| min (pro1) | Nativo sobre reinstanciación pro1 | 0,3343 [0,309, 0,360] | 1319 | 0,2418 | +9,25 |

Los datos de evaluación son `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-min-pro1@8734bdeb`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` y con endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Idioma objetivo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | Qwen/Qwen3.5-2B | Minangkabau (`min`) | No disponible | MIT | Hugging Face (70 descargas) |
| Qwen/Qwen3.5-2B (base) | — | Multilingüe | No disponible | No disponible | Hugging Face |
| Otros adaptadores de la serie `s01c_language_medium` | Qwen/Qwen3.5-2B | Minangkabau | No disponible | MIT | No disponible en la información |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, salvo la referencia al modelo base en la tabla de evaluación del propio autor.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como `research` y advierte de que su alcance está definido en los informes del estudio.
- Precisión moderada en el idioma objetivo: 36,47 % en GSM8K minangkabau, insuficiente para uso en producción sin supervisión.
- Riesgo de alucinación y errores aritméticos: al ser un modelo de 2B ajustado con 427 filas, la fiabilidad en problemas complejos es limitada.
- Olvido parcial en inglés: se observa una regresión de -0,61 puntos en GSM8K inglés, aunque pequeña.
- Cobertura de datos limitada: el dataset de entrenamiento cubre solo el 42,7 % del total disponible (427 filas).
- Idiomas: solo se documenta minangkabau como idioma objetivo; el resto de capacidades multilingües del base no están verificadas tras el ajuste.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que deben verificarse.
- No se documentan requisitos de hardware ni opciones de cuantización, lo que dificulta su despliegue en entornos de producción.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (min pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
