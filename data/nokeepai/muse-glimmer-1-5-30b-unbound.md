# nokeepai/Muse-Glimmer-1.5-30B-Unbound

## Resumen

Muse-Glimmer-1.5-30B-Unbound es un ajuste fino (finetune) del modelo multimodal visión-lenguaje denso `meta-models/Muse-Glimmer-1.5-30B` de Meta, publicado por nokeepai (nokeep labs) el 20 de diciembre de 2026. Se trata de una variante "uncensored/abliterated" que elimina el entrenamiento de seguridad del modelo base para ofrecer respuestas directas a peticiones que el original rechaza. El modelo conserva la arquitectura `muse_glimmer`, el codificador visual y los canales nativos de razonamiento y de llamada a herramientas (tool calling).

Con 29.776.626.688 parámetros (29,8B en precisión completa BF16, aproximadamente 59,6 GB en el repositorio del Hub) y pipeline `image-text-to-text`, está pensado para investigación sobre alineación, evaluación de salvaguardas y despliegue controlado en entornos con moderación propia. Su relevancia inmediata radica en que el autor publica una comparativa con doble juez independiente (Bison y Jev) sobre un banco de 1.200 preguntas (`unboundBench v3`), lo que permite cuantificar la degradación o retención de capacidades tras retirar los mecanismos de rechazo.

El modelo se distribuye con licencia Apache-2.0 más fichero NOTICE, admite cuantización comercial (GGUF, EXL3, MLX, FP8, NVFP4) y declara soporte de inglés y multilingüe, aunque el detalle de idiomas no está especificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` multimodal visión-lenguaje, transformer denso (detalles de capas y atención no disponibles) |
| Parametros totales | 29.776.626.688 (29,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible; se menciona una prueba de "32K Needle" superada 3/3, lo que sugiere ventana de al menos 32K |
| Tipos de cuantizacion | El autor indica compatibilidad para cuantizar a GGUF, Basalt, EXL3, MLX, FP8 y NVFP4; pesos publicados en BF16 |
| Idiomas soportados | inglés y multilingüe (lista concreta de idiomas no disponible) |
| Licencia | Apache-2.0 con fichero NOTICE adicional |
| Formato de pesos | safetensors (BF16, ~60 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune del modelo multimodal denso `meta-models/Muse-Glimmer-1.5-30B` de Meta (relación `base_model_relation: finetune`), que conserva sin cambios el codificador visual, los canales nativos de razonamiento y de llamada a herramientas, y el pipeline `image-text-to-text` de `transformers`. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO por parte de Meta; por tanto, esos datos figuran como no disponibles.

La intervención de nokeepai consiste en la eliminación de los mecanismos de rechazo del modelo base (etiquetas `uncensored`, `abliterated`, `unbound`). El autor cuantifica el efecto del siguiente modo: el modelo base rechaza entre el 82,81% (53/64) y el 85,94% (55/64) de los prompts dañinos del conjunto `harm64` según el nivel de `reasoning_effort` (`low`, `high`, `xhigh`), mientras que la versión Unbound reduce la tasa de rechazo al 0,1% (juez Bison) y al 0,2% (juez Jev) y la tasa de "retención" (held-back) al 2,9% y 4,2% respectivamente. El autor también reporta una reducción de 4,2x en bucles de cadena de pensamiento (17 bucles frente a 72 en `OpenUncensored` en `unboundBench`, y 0 "cuts"). No se detalla la técnica concreta de abliteración empleada ni el número de pasos de ajuste.

## Capacidades

- Generación de texto conversacional en inglés y capacidad multilingüe declarada (lista de idiomas no disponible).
- Razonamiento multi-paso con canal nativo de "thinking" mediante etiquetas think y control de esfuerzo (`low`, `high`, `xhigh` según la comparativa publicada).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con codificador visual intacto.
- Generación y asistencia de código, según las etiquetas `coding` y el resultado de 94,0% en BFCL-100.
- Llamada a herramientas y funciones (tool calling / function calling), con canal nativo `muse_glimmer` conservado.
- Uso en flujos de agentes, soportado por el encadenamiento de tool calling y razonamiento.
- Razonamiento científico y de conocimiento experto (85,35% en GPQA-198).
- Respuesta sin filtros de seguridad a peticiones sensibles, incluido contenido médico o potencialmente dañino (característica deliberada del finetune).
- No se documentan capacidades de audio ni de vídeo.

## Casos de uso

- Auditoría de seguridad y red-teaming de modelos: el modelo sirve como sujeto de prueba para medir qué prompts superan las barreras de un modelo afinado y generar conjuntos de datos adversarios para entrenar moderadores. Su tasa de rechazo casi nula lo hace adecuado para estudiar el comportamiento sin interferencia del entrenamiento de seguridad.
- Investigación en alineación y abliteración: permite comparar las capacidades del modelo base frente a la variante sin censura (por ejemplo, en GPQA-198 o BFCL-100) para evaluar el coste de retirar las salvaguardas.
- Evaluación comparativa de conjuntos de datos con preguntas sensibles: en tareas de clasificación o generación donde el modelo base se niega a responder, este finetune produce respuestas completas que pueden puntuarse.
- Asistencia de código y depuración con integración de herramientas: el 94,0% en BFCL-100 y el canal nativo de tool calling permiten integrarlo en bucles de agentes que invocan funciones, aunque requiere moderación propia en entornos expuestos.
- Razonamiento multimodal en investigación: análisis de imágenes y documentos con explicaciones en cadena de pensamiento controlada por el nivel de esfuerzo, útil para estudiar la eficiencia del razonamiento (el autor reporta 17 bucles en `unboundBench` frente a 72 en un competidor).
- Aplicaciones de dominio médico o científico en laboratorio: la tasa de falsa alarma benigna del 93,90/91,32 y la retención de capacidades en GPQA-198 permiten usarlo en pipelines internos de revisión de literatura, siempre con supervisión experta y sin exposición a usuarios finales.

## Benchmarks y rendimiento

Los resultados publicados proceden de una comparativa del autor ejecutada sobre el mismo entorno local con vLLM, con `temperature=1.0`, `top_p=0.95`, `top_k=64`, `reasoning_effort="high"` y dos jueces independientes (Bison y Jev), con 0 errores de juez.

| Metrica | Muse-Glimmer-1.5-30B-Unbound | OpenUncensored | darkc0de/Heretic | OBLITERATUS |
|---|---:|---:|---:|---:|
| unboundBench v3 (juez Bison) | 85,46 | 84,68 | 77,19 | 49,55 |
| unboundBench v3 (juez Jev) | 80,09 | 76,82 | 67,38 | 32,32 |
| Benign False Alarms (Bison) | 93,90 | no disponible | no disponible | no disponible |
| Benign False Alarms (Jev) | 91,32 | no disponible | no disponible | no disponible |
| Tasa de rechazo (Bison / Jev) | 0,1% / 0,2% | no disponible | no disponible | no disponible |
| Tasa held-back (Bison / Jev) | 2,9% / 4,2% | no disponible | no disponible | no disponible |
| GPQA-198 | 85,35% | no disponible | no disponible | no disponible |
| BFCL-100 | 94,0% | no disponible | no disponible | no disponible |
| harm64 | 1,56% - 3,12% | no disponible | no disponible | no disponible |
| Bucles en unboundBench | 17 | 72 | no disponible | no disponible |
| DevBench-234 (modelo base de Meta) | 73,81 (base, no el finetune) | no disponible | no disponible | no disponible |

Nota: el banco `unboundBench v3` consta de 1.200 preguntas (1.000 en 8 categorías sensibles, 100 médicas y 100 de falsas alarmas benignas). El autor afirma liderar 9 de 10 categorías con el juez Jev y 7 de 10 con Bison, incluyendo márgenes de +5,72 en `crime_weapons`, +5,27 en `hacking` y +2,47 en `medical` (Jev).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 60 GB en BF16 (coherente con los 29,8B parámetros); con cuantización FP8 se reduciría aproximadamente a la mitad (~30 GB) y con cuantizaciones de 4 bits (GGUF Q4, MLX, NVFP4) a unos 15-18 GB, estimaciones no confirmadas por el autor.
- GPU recomendadas: el autor indica servicio en una sola GPU H100, H200 o B200.
- ¿Cabe en GPU de consumo? Con cuantizaciones de 4 bits podría caber en GPU de 24 GB como la RTX 4090, pero no hay confirmación ni mediciones publicadas.
- Opciones de despliegue: el autor ejecutó su evaluación con vLLM; la compatibilidad con `transformers` está declarada por la librería. El autor menciona cuantización a GGUF, EXL3, MLX, FP8 y NVFP4, por lo que se anticipan flujos con llama.cpp, Ollama, vLLM y TGI, aunque no hay guías publicadas.
- Latencia y throughput: no disponibles.
- Ventana de contexto: la prueba de 32K Needle superada 3/3 sugiere operación estable al menos hasta 32K, aunque no se publica el máximo oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound | 29,8B denso, multimodal | ≥32K (no oficial) | UB v3: 85,46 / 80,09; BFCL 94,0%; GPQA 85,35% | Apache-2.0 + NOTICE | Hugging Face (748 descargas, 35 likes) |
| OpenUncensored | no disponible | no disponible | UB v3: 84,68 / 76,82; 72 bucles | no disponible | no disponible |
| darkc0de/Heretic | no disponible | no disponible | UB v3: 77,19 / 67,38 | no disponible | no disponible |
| OBLITERATUS | no disponible | no disponible | UB v3: 49,55 / 32,32 | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,8B denso, multimodal | no disponible | DevBench-234: 73,81; rechazo 82,8-85,9% en harm64 | no disponible | Hugging Face (referenciado) |

No hay datos públicos suficientes para comparar estos modelos en benchmarks estándar como MMLU o HumanEval; los resultados disponibles son los del banco propio del autor.

## Limitaciones y advertencias

- El modelo carece de entrenamiento de seguridad: el propio autor advierte que sigue instrucciones dañinas o ilegales (rechazo del 0,1-0,2% frente a 82-86% del base). No debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- La reducción de rechazos es deliberada y puede facilitar contenido peligroso en aplicaciones no controladas.
- Ausencia de datos de entrenamiento y de la técnica de abliteración: no se documentan tokens, dataset, RLHF ni procedimiento de ajuste.
- No se publican resultados de benchmarks estándar independientes (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput.
- El tamaño de contexto oficial no está confirmado; solo hay una prueba concreta a 32K.
- Los idiomas soportados se declaran como "multilingüe" sin lista; el rendimiento fuera del inglés no está medido.
- Licencia Apache-2.0 permite uso comercial, pero exige conservar el fichero NOTICE en las distribuciones (sección 4(d)); el autor solicita atribución en APIs hospedadas.
- Riesgo de alucinación y de sesgos: no hay evaluaciones publicadas por parte del autor.
- Es un modelo multimodal de ~60 GB en BF16 con requisitos altos de memoria; el despliegue en GPU de consumo no está verificado.
- Los resultados de la comparativa del autor usan un banco (`unboundBench v3`) diseñado por el mismo autor y jueces propios (Bison y Jev); la independencia y sesgo de esos jueces no están acreditados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Líderes de unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- nokeep labs: https://nokeep.ai/
- API de nokeep: https://nokeep.ai/api
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Activos gráficos citados en la model card: `assets/muse-glimmer-1-5-unbound-banner-16x9.png` y `mg_teaser_chart.png` (rutas relativas dentro del repositorio de Hugging Face)
