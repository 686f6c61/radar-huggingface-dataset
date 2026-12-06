# Urdatorn/Makron-seed2

## Resumen

Makron-seed2 es un modelo de etiquetado de tokens (token-classification) de nivel caracter desarrollado por Urdatorn (Albin Thörn Cleland y Eric Cullhed) que marca la longitud fonémica de las vocales griegas antiguas *dichrona* α, ι y υ mediante un acento circunflejo (`^`) para vocales breves y un guion bajo (`_`) para vocales largas. Con solo 866.563 parámetros, es un transformer minúsculo especializado en una tarea filológica muy concreta: la macronización automática de textos en griego antiguo (código de idioma `grc`).

El modelo es la versión revisada de Ericu950/oga-macronizer-char, del que hereda la arquitectura pero no los datos ni los hiperparámetros. Se ha entrenado sobre etiquetas plateadas (silver labels) generadas por el macronizador basado en reglas grc-macronizer sobre el corpus Opera Graeca Adnotata, con un proceso de descontaminación que elimina toda frase solapada con el benchmark Norma Syllabarum Graecarum. Los hiperparámetros se ajustaron mediante búsqueda Optuna (24 ensayos) sobre la validación de Norma.

Este repositorio contiene la semilla 2 de tres modelos finales idénticos salvo por la semilla; la semilla 1 obtiene la mejor puntuación de validación en Norma. Es relevante para investigadores en filología clásica y humanidades digitales que necesiten anotar automáticamente la cantidad vocálica en corpus griegos, una tarea tradicionalmente manual y costosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 4 capas, hidden size 128, 4 cabezas de atención, intermediate size 512 |
| Parámetros totales | 866.563 (0,87 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | griego antiguo (grc) |
| Licencia | GNU GPL v3 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Se trata de un transformer encoder de nivel caracter con 4 capas, dimensión oculta de 128, 4 cabezas de atención y tamaño intermedio de 512, orientado a etiquetado de tokens (token-classification). El modelo opera sobre caracteres individuales del texto griego y predice, para cada posición, si la vocal *dichrona* correspondiente es breve o larga.

El entrenamiento utiliza etiquetas plateadas generadas por el sistema basado en reglas grc-macronizer (revisión `a949b76`, con correcciones de errores) sobre el corpus Opera Graeca Adnotata, publicadas en el dataset Urdatorn/oga-macronized-no-norma (revisión `5d737f8`). Se eliminaron todas las frases solapadas con el benchmark Norma y todas las líneas sin texto griego. El optimizador fue AdamW con learning rate 2,23e-3, weight decay 0,17, batch size 2048, schedule one-cycle con 5% de warmup, 30 épocas y dropout 0,0. El checkpoint seleccionado corresponde al mejor accuracy de validación en Norma (paso 16.169). Los hiperparámetros se ajustaron con Optuna (24 ensayos) y se realizó una segunda búsqueda solo de learning rate (12 ensayos) sobre los datos plateados regenerados. No se menciona RLHF ni DPO; el aprendizaje es supervisado sobre etiquetas plateadas.

## Capacidades

- Macronización de vocales *dichrona* α, ι y υ en griego antiguo: inserta `^` tras vocal breve y `_` tras vocal larga.
- Etiquetado a nivel de carácter con procesamiento por lotes de múltiples líneas (`macronize_lines`).
- Normalización a longitudes vocálicas áticas (convención del corpus de entrenamiento).
- Predicción sobre texto griego politónico con diacríticos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad monolingüe: únicamente griego antiguo (`grc`).

## Casos de uso

- Anotación de corpus filológicos: macronizar automáticamente ediciones digitales de textos griegos para preparar materiales didácticos o ediciones críticas con cantidad vocálica marcada, tarea que el modelo resuelve a nivel de carácter con 93,0 de F1 mixto en Norma.
- Investigación métrica y prosódica: determinar la cantidad de sílabas para análisis de métrica griega (hexámetro, trímetro yámbico) en corpus áticos, donde el modelo alcanza 95,9 de F1 en vocales breves.
- Enseñanza de griego antiguo: generar textos con marcas de cantidad vocálica para estudiantes, aprovechando el procesamiento por lotes de líneas completas.
- Preprocesamiento para pipelines de NLP clásico: enriquecer corpus con información fonológica antes de tareas de lematización, análisis morfológico o alineación.
- Verificación asistida de anotaciones manuales: usar las predicciones como primera pasada que el filólogo revisa, reduciendo el esfuerzo de anotación manual.
- Prototipado de herramientas de humanidades digitales: al ser un modelo de 0,87 M de parámetros con código autocontenido en el repositorio, se integra fácilmente en scripts de investigación sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados en el test de Norma Syllabarum Graecarum (1.916 *dichrona* áureas en sílabas abiertas). Un posición sin marcar cuenta como error.

| Etiqueta | Acc | P | R | F1 | Cov |
|---|---|---|---|---|---|
| Larga | 70,6 | 85,4 | 70,6 | 77,3 | 98,8 |
| Breve | 97,4 | 94,5 | 97,4 | 95,9 | 99,9 |
| Mixta | 92,9 | 93,2 | 92,9 | 93,0 | 99,7 |

- Validación (Norma, 2.498 posiciones): 94,36% de accuracy mixta.
- Variación entre las tres semillas: 93,1 ± 0,5 de accuracy mixta en test.
- Versión anterior (datos plateados previos a las correcciones): accuracy mixta / accuracy de vocal larga de 91,8 / 66,3 (semilla 1), 91,3 / 60,4 (semilla 2) y 90,8 / 58,8 (semilla 3).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 0,87 M de parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU para uso interactivo.
- Opciones de despliegue: el repositorio es autocontenido y se usa mediante `snapshot_download` más la clase `MacronPredictor` de `predict.py`; requiere `torch`, `transformers>=4.49,<5`, `safetensors`, `huggingface_hub` y `grc_utils==0.2.2`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Makron-seed2 | 0,87 M | no disponible | Macronización de vocales griegas | GPL v3 | Hugging Face |
| Ericu950/oga-macronizer-char | no disponible | no disponible | Macronización de vocales griegas | no disponible | Hugging Face |
| Makron-seed1 / seed3 | 0,87 M | no disponible | Macronización de vocales griegas | GPL v3 | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, salvo la comparación interna entre semillas del propio Makron.

## Limitaciones y advertencias

- Longitudes áticas en todo el corpus: el modelo normaliza a cantidad vocálica ática y es sistemáticamente incorrecto para formas homéricas, dóricas y otras variedades no áticas.
- Hereda los errores del profesor: al entrenarse sobre etiquetas plateadas, reproduce los fallos del sistema basado en reglas grc-macronizer.
- Las vocales largas son el punto débil: solo alcanza un 70,6% de recall y 70,6 de accuracy en la etiqueta "larga".
- Una posición sin marcar se contabiliza como error, lo que penaliza los casos de abstención.
- Licencia GNU GPL v3: impone obligaciones de copyleft para uso comercial y redistribución; conviene revisar la compatibilidad antes de integrarlo en productos propietarios.
- Modelo monolingüe y de dominio muy restringido; no es apto para tareas generales de NLP.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de predicciones erróneas sistemáticas en variedades no áticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Urdatorn/Makron-seed2
- DOI: https://doi.org/10.57967/hf/11857
- Dataset de entrenamiento: https://huggingface.co/datasets/Urdatorn/oga-macronized-no-norma
- Benchmark Norma: https://huggingface.co/datasets/Urdatorn/norma
- Código, logs y las tres semillas: https://huggingface.co/Urdatorn/Makron-code
- Semilla 1: https://huggingface.co/Urdatorn/Makron-seed1
- Semilla 3: https://huggingface.co/Urdatorn/Makron-seed3
- Modelo predecesor: https://huggingface.co/Ericu950/oga-macronizer-char
