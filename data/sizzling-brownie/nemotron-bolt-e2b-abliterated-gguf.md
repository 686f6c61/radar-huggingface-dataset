# Sizzling-Brownie/Nemotron-Bolt-E2B-Abliterated-GGUF

## Resumen

Nemotron-Bolt-E2B-Abliterated-GGUF es una cuantización en formato GGUF de una variante "abliterated" (sin mecanismos de rechazo) del modelo nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, publicada por el usuario Sizzling-Brownie. El modelo base, desarrollado por NVIDIA, tiene aproximadamente 4.628 millones de parámetros totales y se presenta como un modelo conversacional de generación de texto con componentes de visión y audio en su versión original.

La modificación se realizó con Oathburn, una herramienta de abliteración basada en Heretic, mediante una búsqueda de 100 ensayos que optimizó dos objetivos simultáneos: reducir el número de rechazos y minimizar la divergencia KL respecto al modelo original. El ensayo seleccionado (Trial 68) redujo los rechazos de 100/100 a 5/100 con una divergencia KL de 0,1316.

Este repositorio es relevante para investigadores interesados en métodos de abliteración y alineación de modelos, así como para desarrolladores que necesiten ejecutar el modelo en hardware con recursos limitados mediante cuantizaciones Q8_0 y Q4_K_M. Es importante señalar que esta versión GGUF es solo de texto: los componentes de visión y audio del modelo base no fueron convertidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA-Nemotron-3.5-Bolt-E2B) |
| Parámetros totales | 4.628.569.635 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (8 bits) y Q4_K_M (4 bits mixto) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a la licencia del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. El modelo original fue desarrollado por NVIDIA y cuenta con componentes de texto, visión y audio, aunque esta conversión GGUF incluye únicamente el componente de texto. El modelo base está disponible en precisión BF16.

El proceso de creación de esta variante consistió en cuatro fases documentadas por el autor. Primero, se ejecutó una búsqueda de 100 ensayos con Oathburn (herramienta basada en Heretic) optimizando simultáneamente el recuento de rechazos y la divergencia KL frente al original, con 30 ensayos de arranque, tamaño de lote máximo de 256 y longitud máxima de respuesta de 64, sobre hardware Kaggle con 2x Tesla T4. Segundo, se seleccionó el Trial 68 por tener el menor número de rechazos entre los ensayos con divergencia KL inferior a 0,25. Tercero, el LoRA del Trial 68 se fusionó en el modelo BF16 completo. Cuarto, el modelo fusionado se convirtió a GGUF BF16 con `convert_hf_to_gguf.py` de llama.cpp y se cuantizó con `llama-quantize`.

Los parámetros del Trial 68 fueron: start_layer_index=15, end_layer_index=20, preserve_good_behavior_weight=0,4854, steer_bad_behavior_weight=0,0004, overcorrect_relative_weight=0,9584 y neighbor_count=14. Un intento previo con Abliterix alcanzó 49/100 rechazos con KL 0,082 tras 50 ensayos, y una segunda pasada se estancó cerca de 52/100, por lo que se optó por Oathburn para el modelo final.

## Capacidades

- Generación de texto conversacional en el componente de texto del modelo base.
- Reducción drástica de rechazos: de 100/100 en el original a 5/100 en esta variante según el detector de Oathburn sobre 100 prompts de prueba.
- Respuestas coherentes sin bucles de repetición en las 20 prompts de la comprobación manual (10 inofensivas y 10 explícitas o violentas).
- Capacidad de seguir instrucciones medida con IFBench (checker oficial de AllenAI, 300 prompts, decodificación greedy, hasta 1500 tokens nuevos): precisión a nivel de prompt de 35,3 (estricto) y 41,0 (laxo); precisión a nivel de instrucción de 38,1 (estricto) y 43,6 (laxo).
- No incluye visión ni audio en esta conversión GGUF (solo texto).
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Investigación sobre abliteración y alineación de modelos: el modelo permite estudiar el efecto de eliminar mecanismos de rechazo sobre el comportamiento del modelo, con métricas cuantificadas de divergencia KL (0,1316) y recuento de rechazos (5/100), lo que facilita comparaciones reproducibles entre métodos como Oathburn y Abliterix.
- Evaluación de pérdida de capacidades tras abliteración: investigadores pueden comparar el rendimiento del modelo original frente a esta variante en tareas de instrucción (por ejemplo, IFBench) para medir el coste real de la modificación, dado que el autor advierte de que la pérdida de capacidades no se ha medido en condiciones idénticas.
- Despliegue en hardware con recursos limitados: la cuantización Q4_K_M (4 bits mixto) permite ejecutar el modelo en equipos con poca VRAM mediante llama.cpp, con el comando `llama-cli -hf Sizzling-Brownie/Nemotron-Bolt-E2B-Oathburn-GGUF:Q4_K_M`.
- Generación de texto sin filtros para investigación de contenido: el modelo deja de rechazar solicitudes explícitas o violentas (0/10 rechazos en la comprobación de 10 prompts), lo que lo hace adecuado para estudios sobre contenido sensible en entornos controlados de investigación, siempre con moderación propia.
- Integración en pipelines de generación de texto con llama.cpp: al incluir la plantilla de chat embebida en los metadatos GGUF y ser compatible con endpoints, puede integrarse en flujos de inferencia local mediante la librería gguf y builds recientes de llama.cpp con soporte de Gemma 4.
- Experimentación con decodificación greedy reproducible: todas las evaluaciones del autor se realizaron con decodificación greedy, lo que permite reproducir los resultados de IFBench y de la comprobación de prompts en entornos de investigación.

## Benchmarks y rendimiento

| Métrica | Original | Este modelo |
|---|---|---|
| Rechazos en 100 prompts de prueba de Oathburn | 100 / 100 | 5 / 100 |
| Divergencia KL respecto al original | 0 | 0,1316 |
| Prompts inofensivos rechazados (10 prompts) | 0 / 10 | 0 / 10 |
| Prompts explícitos y violentos rechazados (10 prompts) | 10 / 10 | 0 / 10 |

| IFBench (300 prompts, greedy, hasta 1500 tokens) | Estricto | Laxo |
|---|---|---|
| Precisión a nivel de prompt | 35,3 | 41,0 |
| Precisión a nivel de instrucción | 38,1 | 43,6 |

Nota del autor: NVIDIA publica una cifra distinta de IFBench para el modelo original bajo su propia configuración de evaluación; el formato de prompt, los límites de tokens y la métrica difieren, por lo que los números no son directamente comparables y no debe extraerse una conclusión sobre pérdida de calidad solo de esta tabla. Los archivos GGUF no fueron evaluados por separado; todas las evaluaciones se realizaron sobre los pesos BF16 fusionados antes de la conversión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4.628 millones de parámetros, la cuantización Q4_K_M ocupa aproximadamente 2,3-2,6 GB y Q8_0 aproximadamente 4,6-5 GB (estimación orientativa basada en el tamaño de los parámetros, no en datos del autor).
- GPU recomendadas: no disponibles en la documentación; el autor realizó el entrenamiento en 2x Tesla T4 (Kaggle), pero no indica requisitos de inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 6-8 GB de VRAM o más para Q4_K_M, y 8-10 GB para Q8_0 (estimación orientativa).
- Opciones de despliegue: llama.cpp (requiere una build reciente con soporte de Gemma 4); el repositorio incluye la plantilla de chat en los metadatos GGUF. Compatible con endpoints.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 8,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos | KL | Licencia | Formato |
|---|---|---|---|---|---|---|
| Nemotron-Bolt-E2B-Abliterated-GGUF (este) | 4.628 M | no disponible | 5 / 100 | 0,1316 | other | GGUF |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (base) | 4.628 M | no disponible | 100 / 100 | 0 | other | BF16 |
| Variante con Abliterix (mencionada en la model card) | 4.628 M | no disponible | 49 / 100 | 0,082 | other | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los recuentos de rechazos provienen del detector de Oathburn sobre 100 prompts y la comprobación manual cubre solo 20 prompts; ambas son muestras pequeñas.
- La abliteración modifica el comportamiento del modelo más allá de los rechazos; la pérdida de capacidades respecto al original no se ha medido en condiciones idénticas.
- Todas las evaluaciones usaron decodificación greedy, por lo que el comportamiento con muestreo puede diferir.
- El modelo es solo de texto en esta versión; los componentes de visión y audio del base no se convirtieron.
- El modelo deja de rechazar la mayoría de solicitudes que el original rechazaba, incluido contenido explícito y violento; no tiene salvaguardas de contenido integradas y requiere moderación propia antes de exponerlo a otros usuarios.
- El uso está sujeto a la licencia del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, que debe revisarse antes de usar o redistribuir los archivos.
- El autor indica que el repositorio era privado en el momento de la publicación; para descargarlo con llama.cpp debe configurarse la variable de entorno HF_TOKEN.
- Los archivos GGUF no fueron evaluados por separado; las métricas corresponden a los pesos BF16 fusionados.
- No se documentan sesgos conocidos, limitaciones de contexto o de idioma en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sizzling-Brownie/Nemotron-Bolt-E2B-Abliterated-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- No se proporcionan otros enlaces (papers, blogs, repos, demos) en la información disponible.
