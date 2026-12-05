# Urdatorn/Makron-seed1

## Resumen

Makron-seed1 es un modelo transformer de nivel de carácter, con 866.563 parámetros (0,87 M), desarrollado por Urdatorn (Albin Thörn Cleland y Eric Cullhed) para una tarea muy específica dentro del procesamiento del griego antiguo: la macronización, es decir, el marcado de la cantidad vocálica de las vocales dicrofas α, ι y υ. El modelo inserta `^` tras una vocal breve y `_` tras una vocal larga, de modo que `ἀνὴρ` se convierte en `ἀ^νὴρ`. No es un modelo generativo de propósito general, sino un etiquetador de tokens especializado en filología clásica.

La relevancia del modelo es doble. Por un lado, resuelve un problema real de anotación lingüística: la cantidad vocálica es información prosódica que no aparece en la ortografía griega estándar y que resulta imprescindible para métrica, edición crítica y estudio de la fonología histórica. Por otro, su tamaño extremadamente reducido (0,87 M de parámetros, repo de menos de 0,1 GB) demuestra que una arquitectura pequeña, entrenada con datos de plata correctamente descontaminados y con hiperparámetros ajustados, puede superar a versiones anteriores del mismo sistema.

Makron-seed1 es la revisión del modelo previo Ericu950/oga-macronizer-char, con la misma arquitectura pero con datos de entrenamiento descontaminados respecto al benchmark Norma, hiperparámetros elegidos mediante búsqueda Optuna y 30 épocas de entrenamiento. Es la semilla 1 de tres modelos finales idénticos salvo por la semilla, y la que obtuvo la mejor puntuación de validación en Norma. El modelo está publicado con licencia GPL-3.0 y su código de entrenamiento, búsqueda y evaluación se distribuye en el repositorio Urdatorn/Makron-code.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de nivel de carácter (4 capas, hidden size 128, 4 cabezas, intermediate size 512) |
| Parámetros totales | 866.563 (0,87 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el modelo es tan pequeño que no requiere cuantización práctica) |
| Idiomas soportados | Griego antiguo (grc) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (repo autocontenido con model.py, tokenizer.py y predict.py) |

## Arquitectura y entrenamiento

Makron-seed1 es un transformer encoder de nivel de carácter con 4 capas, dimensión oculta de 128, 4 cabezas de atención y tamaño intermedio de 512. La tarea se formula como token classification sobre caracteres: cada carácter griego recibe una etiqueta que indica si la vocal dicrofa correspondiente es breve (`^`), larga (`_`) o no se marca. El modelo se entrena con AdamW (lr 2,23e-3, weight decay 0,17), batch size 2048, schedule one-cycle con 5 % de warmup, dropout 0,0 y 30 épocas, seleccionando el checkpoint con mejor accuracy de validación en Norma (paso 16.169).

Los datos de entrenamiento son etiquetas de plata generadas por el sistema basado en reglas grc-macronizer (revisión a949b76, con correcciones de errores) sobre el corpus Opera Graeca Adnotata, publicadas en el dataset Urdatorn/oga-macronized-no-norma (revisión 5d737f8). El proceso de descontaminación eliminó toda oración que solapara con el benchmark Norma y toda línea sin texto griego. Los hiperparámetros se eligieron mediante una búsqueda Optuna de 24 ensayos sobre validación de Norma, seguida de una segunda búsqueda de solo learning rate (12 ensayos) sobre los datos de plata regenerados, que mantuvo el mismo valor. No se menciona RLHF ni DPO: el aprendizaje es supervisado sobre etiquetas de plata.

## Capacidades

- Marcado de cantidad vocálica de las dicrofas α, ι y υ en texto griego antiguo, con `^` para vocal breve y `_` para vocal larga.
- Procesamiento por lotes de múltiples líneas mediante el método `macronize_lines`, con batching interno.
- Funcionamiento a nivel de carácter, lo que le permite operar sobre texto con diacríticos politónicos sin normalización previa.
- Normalización a cantidades vocálicas áticas, coherente con sus datos de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre: es un etiquetador de tokens especializado.
- Capacidad multilingüe limitada al griego antiguo (grc); no se documenta soporte de otras lenguas.

## Casos de uso

- Anotación prosódica para métrica griega: el modelo marca automáticamente la cantidad de las dicrofas en pasajes de poesía o prosa, lo que permite al filólogo escandir versos y detectar anomalías métricas sin revisar cada vocal manualmente.
- Edición crítica digital: integrado en un pipeline de publicación de textos griegos, añade la información de cantidad vocálica como capa de anotación separada, conservando el texto original intacto.
- Enriquecimiento de corpus para investigación fonológica: permite generar datasets a gran escala de cantidad vocálica ática a partir de corpus ya digitalizados, útiles para estudios de fonología histórica y de evolución del sistema vocálico.
- Preprocesamiento para léxicos y diccionarios: los lemas griegos pueden macronizarse de forma automática para mostrar la cantidad vocálica en entradas lexicográficas, mejorando la información ofrecida al usuario.
- Herramienta de apoyo a la enseñanza del griego antiguo: un plugin o servicio web puede macronizar textos de práctica para estudiantes que aún no dominan las reglas de cantidad vocálica.
- Control de calidad de anotaciones manuales: el modelo sirve como segunda opinión automática frente a anotaciones humanas, señalando discrepancias que el revisor puede examinar, especialmente en posiciones de vocal larga donde el sistema basado en reglas comete más errores.
- Experimentación metodológica: al ser un modelo de 0,87 M de parámetros con código y datos publicados, es un caso de estudio reproducible para evaluar técnicas de descontaminación de datos y ajuste de hiperparámetros en tareas de PNL de bajos recursos.

## Benchmarks y rendimiento

Resultados sobre el test de Norma Syllabarum Graecarum (1.916 dicrofas de oro en sílabas abiertas). La accuracy cuenta como incorrecta toda posición no marcada; las métricas mixtas son micro-promediadas.

| Etiqueta | Acc | P | R | F1 | Cov |
|---|---|---|---|---|---|
| Larga | 73,7 | 87,5 | 73,7 | 80,0 | 98,8 |
| Breve | 97,7 | 95,1 | 97,7 | 96,4 | 99,9 |
| Mixta | 93,7 | 94,0 | 93,7 | 93,8 | 99,7 |

Validación en Norma (2.498 posiciones): 94,48 % de accuracy mixta. Variación entre las tres semillas en test: 93,1 ± 0,5 de accuracy mixta. La versión anterior del modelo, entrenada con los datos de plata previos a las correcciones de errores, alcanzaba en test 91,8 / 66,3 (accuracy mixta / accuracy de vocal larga) para la semilla 1, 91,3 / 60,4 para la semilla 2 y 90,8 / 58,8 para la semilla 3.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los pesos (0,87 M de parámetros); el consumo real lo domina el runtime de PyTorch, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo funciona sin problema en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; también en Raspberry Pi y entornos similares.
- Opciones de despliegue: el repo es autocontenido y se usa con `transformers>=4.49,<5`, `torch`, `safetensors`, `huggingface_hub` y `grc_utils==0.2.2`, mediante la clase `MacronPredictor` incluida en el propio repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera que sean muy bajos en latencia y altos en throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Makron-seed1 | 0,87 M | No disponible | Macronización de dicrofas en griego antiguo | GPL-3.0 | Hugging Face (Urdatorn/Makron-seed1) |
| Ericu950/oga-macronizer-char | No disponible (misma arquitectura) | No disponible | Macronización de dicrofas en griego antiguo | No disponible | Hugging Face (Ericu950/oga-macronizer-char) |
| grc-macronizer (basado en reglas) | No aplica | No aplica | Macronización de dicrofas en griego antiguo | No disponible | Código en el ecosistema del proyecto (revisión a949b76) |

Makron-seed1 es la revisión del modelo Ericu950/oga-macronizer-char, con la misma arquitectura pero datos descontaminados e hiperparámetros ajustados; la comparación directa de rendimiento entre ambos no está disponible en la información proporcionada. El sistema basado en reglas grc-macronizer es el generador de las etiquetas de plata y sirve como referencia del techo aproximado de la supervisión, pero tampoco se aportan métricas comparativas de ese sistema.

## Limitaciones y advertencias

- Cantidades áticas en todo el texto: el modelo normaliza a la cantidad vocálica ática, por lo que es sistemáticamente incorrecto en formas homéricas, dóricas y de otros dialectos no áticos.
- Herencia de errores del profesor: al entrenarse con etiquetas de plata generadas por un sistema de reglas, hereda los errores de dicho sistema.
- Punto débil en vocales largas: la recall de vocal larga es del 73,7 %, notablemente inferior a la de vocal breve (97,7 %), lo que concentra los fallos en ese caso.
- Las posiciones no marcadas cuentan como error en la evaluación, de modo que el modelo puede omitir marcas en contextos ambiguos.
- El alcance lingüístico se limita al griego antiguo; no se documenta soporte de otras lenguas ni de griego moderno.
- Licencia GPL-3.0: el uso comercial es posible, pero obliga a distribuir el código derivado bajo la misma licencia, lo que puede ser incompatible con productos propietarios que integren el modelo.
- Riesgo de alucinación en el sentido de marcas incorrectas: al ser un etiquetador, no genera texto libre, pero puede asignar cantidades erróneas en formas poco representadas en los datos de entrenamiento.
- La información sobre longitud de contexto, cuantizaciones y latencia no está disponible, lo que limita la planificación de despliegues a gran escala sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Urdatorn/Makron-seed1
- DOI: https://doi.org/10.57967/hf/11856
- Dataset de entrenamiento: https://huggingface.co/datasets/Urdatorn/oga-macronized-no-norma
- Benchmark Norma: https://huggingface.co/datasets/Urdatorn/norma
- Código, registros y las tres semillas: https://huggingface.co/Urdatorn/Makron-code
- Semilla 2: https://huggingface.co/Urdatorn/Makron-seed2
- Semilla 3: https://huggingface.co/Urdatorn/Makron-seed3
- Modelo previo: https://huggingface.co/Ericu950/oga-macronizer-char
