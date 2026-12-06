# tachara-ai/Decisio-31b-tuned-v1-mlx-commit

## Resumen

Decisio-31b-tuned-v1-mlx-commit es un modelo de decisión derivado de google/gemma-4-31B-it mediante un adaptador LoRA fusionado en los pesos. Lo desarrolla tachara-ai y su propósito no es generar texto, sino responder preguntas cerradas sobre un texto o una imagen devolviendo una probabilidad para cada opción en un único forward pass, sin decodificación autoregresiva. Está pensado para integrarse en decisio, el servidor open source del mismo autor que convierte un estado textual y preguntas tipadas (sí/no, elección entre hasta 255 opciones, puntuación en una escala definida) en probabilidades accionables.

El modelo resuelve el problema de clasificar y decidir de forma calibrada y barata en latencia: en lugar de pedir a un LLM que genere una respuesta y parsearla, expone directamente la distribución de probabilidad sobre las opciones. Según la model card, mejora al modelo base y a la variante de 12B en preguntas en idiomas distintos del inglés (71,3% frente a 63,1% del base y 66,4% de Decisio v3) y en el conjunto mixto servido por decisio (84,8% frente a 81,5%).

Esta versión concreta es el sabor "commit" en formato MLX de 6 bits, con 30.697.345.280 parámetros y un repositorio de 25 GB. Requiere un Mac con Apple silicon y 64 GB de memoria unificada, y soporta entrada de imágenes con la opción `--images on`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B) con adaptador LoRA fusionado; multimodal texto e imagen |
| Parámetros totales | 30.697.345.280 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; la model card reporta consumo de memoria a 32.000 tokens |
| Tipos de cuantización | 6 bits (MLX); los pesos de referencia se compararon en bf16 |
| Idiomas soportados | no disponible de forma enumerada; la model card reporta evaluación específica en idiomas distintos del inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 6 bits) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de 31B parámetros con capacidad de visión, y se afina mediante un adaptador LoRA que se fusiona en los pesos finales. La innovación principal no está en la arquitectura sino en la cabeza de decisión: el modelo se entrena para que, dado un estado (texto o imagen con un placeholder) y una pregunta tipada, la salida sea una probabilidad por opción obtenida en un solo forward pass, sin generación de texto que parsear. Soporta varios tipos de pregunta en una misma petición: `noul` (probabilidad de sí), `choice` (una entre hasta 255 opciones con criterios etiquetados) y `score` (nivel esperado sobre una escala definida, con distribución de probabilidad).

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset. Sí indica que el checkpoint se eligió usando el conjunto mixto de 800 preguntas y el conjunto de 1.178 preguntas fuera de distribución, mientras que las 4.848 preguntas en otros idiomas se mantuvieron fuera de esa selección. El modelo se presenta como calibrado: en esas 4.848 preguntas la confianza declarada se desvía de la frecuencia real de acierto en 1,9 puntos de media. Existe también una variante "calibrated" del mismo modelo para casos de uso que requieren confianza explícita.

## Capacidades

- Respuesta a preguntas cerradas sobre texto: sí/no, elección única entre opciones y puntuación en escala, varias por petición.
- Respuesta a preguntas cerradas sobre imágenes con `--images on`; el placeholder en el estado representa la imagen enviada en `assets`.
- Salida de probabilidad por opción en un único forward pass, sin texto generado ni parseo posterior.
- Calibración de la confianza declarada (desviación media de 1,9 puntos en el conjunto multilingüe).
- Procesamiento de textos largos: la model card reporta consumo de memoria hasta 32.000 tokens.
- Uso multilingüe: rendimiento evaluado específicamente en idiomas distintos del inglés.
- Integración con el servidor decisio mediante API HTTP (`/v1/systemone`).

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket como estado y preguntas de tipo `choice` (equipo responsable) y `score` (severidad) para enrutar automáticamente. El ejemplo de la model card muestra la categoría "access" con probabilidad 0,994 y severidad esperada 2,424.
- Moderación y clasificación de contenido: preguntas `noul` sobre si un texto cumple una política concreta, usando la probabilidad como umbral configurable en lugar de una respuesta binaria generada.
- Enrutamiento de correo o mensajes entrantes: elección entre departamentos o categorías definidas por criterios etiquetados, con la distribución completa de probabilidades para decidir cuándo escalar a revisión humana.
- Verificación de imágenes en pipelines de inspección: preguntas cerradas sobre una foto (por ejemplo, si el cielo está despejado) con la misma interfaz que las preguntas de texto.
- Evaluación de riesgo o urgencia: preguntas de tipo `score` sobre una escala definida para priorizar colas de trabajo, aprovechando la calibración para fijar umbrales.
- Extracción de señales en analítica de documentos: aplicar varias preguntas cerradas a un mismo texto largo (hasta decenas de miles de tokens) en una sola petición para obtener etiquetas y probabilidades consistentes.
- Sustitución de clasificadores dedicados en entornos Apple: desplegar un único modelo en un Mac con 64 GB para múltiples tareas de decisión sin entrenar clasificadores específicos.

## Benchmarks y rendimiento

Datos publicados en la model card (precisión = coincidencia de la respuesta principal con la clave, mismo formato de prompt para todos los modelos):

| Conjunto de preguntas reservadas | Gemma 4 31B | Decisio v3 (12B) | Este modelo |
|---|---:|---:|---:|
| Mixto, 800, servido por decisio | no evaluado así | 81,5% | 84,8% |
| Otros idiomas, 4.848 | 63,1% | 66,4% | 71,3% |
| Fuera de la distribución de entrenamiento, 1.178 | 88,5% | 83,9% | 88,8% |

Lectura directa sin calculadora sobre las mismas 800 preguntas (pesos bf16): el base responde 70,0% y este modelo 83,1%. En imágenes, sobre 257 preguntas de imagen, 90,3% frente a 90,7% de los pesos bf16 (misma respuesta principal en el 99,6%). Con `--images on`, las respuestas a preguntas de texto coinciden con la versión sin imágenes (82,3% en 300 preguntas, misma respuesta principal en el 98,7%).

Rendimiento en un Mac M5 Pro con 64 GB: una pregunta corta tarda una mediana de 0,49 s (0,63 s con imágenes activadas). Memoria en uso de 26,8 GB tras la carga, 32 GB con un texto de 1.300 tokens, 35 GB a 8.000 tokens y 38,7 GB a 32.000 tokens; con imágenes, 36,5 GB a 16.000 tokens.

## Requisitos de hardware

- Memoria: Mac con Apple silicon y 64 GB de memoria unificada como mínimo; la model card indica que un Mac con menos de 64 GB no está soportado.
- Memoria en uso: 26,8 GB tras la carga, hasta 38,7 GB con textos de 32.000 tokens (36,5 GB con imágenes a 16.000 tokens).
- GPU: no aplica en esta variante MLX; requiere Apple silicon. No se documenta despliegue en GPU NVIDIA para este checkpoint.
- Despliegue: servidor decisio (versión 0.61.0 o posterior) con backend MLX (`python -m decisio.serve.vllm_engine --backend mlx --base tachara-ai/Decisio-31b-tuned-v1-mlx-commit --images on`). La primera ejecución descarga los pesos, el complemento de visión de Gemma de 31B (1,15 GB) y el tagger de la calculadora.
- Latencia: mediana de 0,49 s por pregunta corta y 0,63 s con imágenes en un M5 Pro.
- Alternativa de menor huella: Decisio v3 (12B) en MLX necesita 9 GB, a costa de unos 3 puntos de precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (otros idiomas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (31B, MLX 6 bits) | 30,7B | no disponible (evaluado hasta 32k tokens) | 71,3% | apache-2.0 | Hugging Face, MLX |
| Decisio v3 (12B, MLX) | 12B | no disponible | 66,4% | no disponible | Hugging Face, MLX |
| Gemma 4 31B (base) | 31B | no disponible | 63,1% | no disponible | Hugging Face |

La comparación se limita a los modelos evaluados en la model card; no se dispone de datos de otros modelos de decisión comparables.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde preguntas cerradas tipadas; no sirve para generación libre ni para tareas fuera de ese formato.
- Requiere el servidor decisio y su calculadora para el rendimiento reportado; la lectura directa sin calculadora es inferior (83,1% frente a 84,8% en el conjunto mixto).
- La model card no detalla sesgos conocidos, composición del dataset de entrenamiento ni cobertura de idiomas enumerada.
- Riesgo de alucinación no caracterizado en la información disponible; la salida es una distribución de probabilidad, no una respuesta verificada.
- El conjunto mixto y el de fuera de distribución se usaron para elegir el checkpoint, por lo que sus cifras pueden estar optimistas; solo el conjunto multilingüe quedó completamente fuera de esa selección.
- Restricción de hardware estricta: exige Mac con Apple silicon y 64 GB; no se documenta soporte en otras plataformas para este checkpoint.
- La licencia apache-2.0 se declara en el repositorio, pero el modelo base es google/gemma-4-31B-it, cuyos términos conviene verificar para uso comercial.
- La calibración reportada (1,9 puntos de desviación media) se midió en el conjunto multilingüe concreto; puede degradarse en otras distribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-31b-tuned-v1-mlx-commit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Decisio v3 (12B): https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-mlx-commit
- Repositorio decisio: https://github.com/aminry/decisio
