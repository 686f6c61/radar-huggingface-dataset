# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino publicado por el usuario sanggusti, derivado del modelo base Qwen/Qwen3.5-2B mediante RFT-SFT (rejection fine-tuning y supervisión) con adaptadores LoRA de rango 16. El objetivo del experimento es mejorar el razonamiento aritmético de grado escolar en minangkabau (código `min`), un idioma indonesio de bajos recursos, dentro de un estudio de ajuste de preferencias nativas denominado `s01b_language_medium`.

El checkpoint se entrena sobre 427 filas del conjunto `sanggusti/gsm8k-min-rft` y se evalúa con el scorer `numeric_match_locale`. Según los resultados publicados por el autor, mejora la precisión en minangkabau en +10,92 puntos sobre el base (de 0,2775 a 0,3867), a costa de una pérdida de -4,55 puntos en inglés (de 0,7908 a 0,7453), lo que lo convierte en un artefacto de investigación sobre compromiso multilingüe más que en un modelo listo para producción.

Su relevancia es metodológica: documenta con revisiones fijadas de datasets, hiperparámetros completos y modestas cifras de descargas (110) cómo un ajuste pequeño y de bajo coste desplaza el rendimiento entre idiomas, y sirve como referencia reproducible para estudios de alineación en idiomas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`, según la librería de transformers); detalles internos no disponibles |
| Parametros totales | No disponible (el tag indica base Qwen/Qwen3.5-2B; el tamaño de parámetros no está verificado) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (el repo contiene safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Minangkabau (`min`) como idioma de entrenamiento; el base declara soporte multilingüe pero no se detallan idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 3,9 GB |
| Método de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, todos los módulos lineales) |
| Dataset de entrenamiento | `sanggusti/gsm8k-min-rft` (revisión 96d00c7c, 427 filas) |
| Semilla | 22 |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de texto conversacional de la familia Qwen 3.5, y aplica un ajuste supervisado con LoRA sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). Los hiperparámetros registrados son batch size 4, learning rate 2e-4, scheduler coseno con `num_cycles` 0,5, warmup ratio 0,03, 3 épocas, `max_grad_norm` 1,0, weight decay 0,0 y `train_on_inputs` activado.

El entrenamiento usa 427 filas (cobertura 0,427) del conjunto RFT en minangkabau, generadas dentro del estudio de ajuste de preferencias nativas `s01b_language_medium` (configuración `configs/series/s01b_language_medium.yaml`). La evaluación se realiza con el scorer `numeric_match_locale`, decodificación codiciosa (temperature 0,0), máximo 2048 tokens e intervalos de confianza de Wilson al 95 %, comparando contra el base fijado en el mismo split.

## Capacidades

- Generación de texto conversacional en minangkabau e inglés (el base es multilingüe; el ajuste se centra en `min`).
- Resolución de problemas aritméticos de estilo GSM8K con respuesta numérica.
- Evaluación mediante emparejamiento numérico localizado (`numeric_match_locale`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre compromiso multilingüe: usar el checkpoint junto al base para cuantificar cuánto se gana en minangkabau y cuánto se pierde en inglés con un ajuste LoRA de bajo coste, replicando el protocolo de evaluación del autor.
- Educación en matemáticas de primaria en minangkabau: servir problemas aritméticos de estilo GSM8K y comprobar la respuesta con un evaluador numérico, aprovechando la mejora de +10,9 puntos frente al base.
- Reproducción de experimentos de RFT-SFT: partir de los hiperparámetros y revisiones de dataset fijadas para validar la reproducibilidad de la semilla 22 y la cobertura del 42,7 %.
- Banco de pruebas de cuantización y despliegue: el repo de 3,9 GB en safetensors permite generar variantes GGUF y medir la degradación de precisión en `min` tras cuantizar.
- Generación de datos sintéticos en idiomas de bajos recursos: producir borradores de soluciones aritméticas en minangkabau para filtrarlos con el scorer y ampliar el corpus de entrenamiento.
- Estudio de olvido catastrófico: medir la caída en inglés (-4,55 puntos) con evaluaciones periódicas para calibrar la proporción de datos en el idioma minoritario.
- Prototipos conversacionales ligeros de 2B en entornos con recursos limitados, siempre que la tarea no exija precisión alta: la precisión del 38,67 % en minangkabau acota su uso a demostraciones e investigación.

## Benchmarks y rendimiento

Resultados publicados por el autor con el scorer `numeric_match_locale`, temperature 0,0, máximo 2048 tokens, n=1319 e intervalos de Wilson al 95 %:

| Evaluación | Condición | Precisión | n | Base | Delta (pp) | Dataset de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (olvido) | 0,7453 [0,721; 0,768] | 1319 | 0,7908 | -4,55 | `sanggusti/gsm8k-en@675872dd` |
| min | Nativo (entrenamiento y evaluación coinciden) | 0,3867 [0,361; 0,413] | 1319 | 0,2775 | +10,92 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la reinstanciación pro1 | 0,3541 [0,329; 0,380] | 1319 | 0,2418 | +11,22 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

No se publican resultados de otros benchmarks (MMLU, HumanEval, etc.) ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. La ficha del autor no incluye estimaciones de memoria y el recuento de parámetros no está verificado, por lo que no se infiere el tamaño en VRAM.
- GPU recomendadas: no disponibles; el modelo base es de la familia Qwen3.5-2B, pero sin datos verificados de parámetros ni cuantizaciones no se especifican tarjetas concretas.
- GPU de consumo: no disponible; no se confirma el encaje en GPUs de consumo.
- Opciones de despliegue: la librería declarada es transformers y el modelo es compatible con endpoints de Hugging Face; no hay artefactos GGUF, Ollama ni vLLM publicados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos suficientes para comparar con alternativas concretas. El único punto de referencia documentado es el modelo base Qwen/Qwen3.5-2B:

| Modelo | Precisión `min` | Precisión `en` | Licencia | Disponibilidad |
|---|---|---|---|---|
| `gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2` | 0,3867 | 0,7453 | MIT | Hugging Face, 110 descargas |
| Qwen/Qwen3.5-2B (base) | 0,2775 | 0,7908 | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo declara como tal y remite a los informes del estudio para delimitar su alcance.
- Precisión modesta incluso en el idioma objetivo: 38,67 % en minangkabau, insuficiente para uso en producción sin validación humana.
- Olvido del inglés: pérdida de 4,55 puntos porcentuales sobre el base, con intervalos de confianza de Wilson que se solapan parcialmente en las condiciones evaluadas.
- Sin datos de sesgos, toxicidad ni evaluación de seguridad.
- Longitud de contexto y soporte multilingüe detallado no disponibles; no se garantiza el comportamiento en idiomas distintos de `min` e inglés.
- Licencia MIT: permisiva para uso comercial, pero al ser un derivado conviene revisar también la licencia del modelo base Qwen/Qwen3.5-2B.
- La información de parámetros no está verificada y no debe inferirse tamaño de pesos ni VRAM a partir de ella.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (min pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
