# wenhaojiangsoc/interactionVLM

## Resumen

interactionVLM es un adaptador LoRA de tipo PEFT desarrollado por wenhaojiangsoc sobre el modelo base allenai/Molmo3-4B, un modelo vision-lenguaje de 4.000 millones de parametros. El adaptador se especializa en una tarea concreta de ciencias sociales computacionales: estimar si dos personas que aparecen en una fotografia parecen estar interactuando, y clasificar las interacciones positivas en circle, face-to-face dyad, side-by-side interaction o shared gaze.

El modelo resuelve el problema de medir interacciones sociales a nivel micro a partir de imagenes de forma agregada, algo relevante porque permite analizar grandes colecciones de fotografias sin anotacion manual. Se entrena exclusivamente con fotografias de conferencias y se publica como adaptador de bajo rango (rank 32, alpha 32) que requiere el modelo base para funcionar.

La relevancia actual radica en su enfoque metodologico: dos vistas del mismo par de personas (una con el fondo enmascarado y otra con la escena circundante), ambos con el par objetivo contorneado en rojo, y una salida booleana con clasificacion posterior. El repositorio pesa 0,4 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre allenai/Molmo3-4B (modelo vision-lenguaje; arquitectura interna del base no disponible) |
| Parametros totales | No disponible (el adaptador es LoRA; el base Molmo3-4B tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16; cuantizaciones publicadas no indicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), 0,4 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rank 32, alpha 32) acoplado a allenai/Molmo3-4B. El flujo de inferencia recibe dos recortes del mismo par de personas: uno enmascara el fondo y otorga el contexto minimo, y otro conserva la escena circundante; ambos contornan el par objetivo en rojo. El modelo responde "yes" o "no" sobre si el par interactua y, en caso positivo, clasifica la interaccion en group circle, face-to-face dyad, side-by-side interaction o shared gaze.

El entrenamiento uso 20.000 pares extraidos de fotografias de conferencias, con particion train/validation/test separada por fotografia. La seleccion de checkpoint se hizo evaluando la perdida de validacion sobre 500 pares de conferencia cada 100 pasos, seleccionando el paso 1.000. Hiperparametros: LoRA rank 32, alpha 32, learning rate 0,00002, batch efectivo de 32 y un peso de perdida x5 sobre los tokens yes/no. No se indica el numero de tokens de entrenamiento ni si se uso RLHF o DPO; el adaptador se entrena solo con pares de conferencias y se excluyen las imagenes de NYC del ajuste y de la seleccion de checkpoint.

## Capacidades

- Generacion image-text-to-text: clasificacion booleana ("yes"/"no") de interaccion entre pares de personas en imagenes.
- Clasificacion multiclase de interacciones positivas: group circle, face-to-face dyad, side-by-side interaction, shared gaze.
- Razonamiento visual en dos vistas: par enmascarado y par con contexto, con contorno rojo del objetivo.
- Agregacion a nivel de grupo: el paquete Python convierte predicciones por par en grupos de personas.
- Salida estructurada en tablas para pares, personas y fotografias.
- Modelo especifico para investigacion agregada; soporte de tool calling/function calling y loop de agentes no disponible.
- Idiomas: solo ingles en la model card.

## Casos de uso

- Analisis agregado de redes sociales en entornos academicos: procesar miles de fotografias de conferencias y obtener un grafo de interacciones por persona y por foto mediante las tablas que exporta el paquete, adecuado para estudios cuantitativos de interaccion a nivel micro.
- Investigacion en sociologia computacional sobre la formacion de grupos: usar la clasificacion group circle frente a dyad face-to-face para cuantificar estructuras de reunion en eventos y comparar entre ediciones.
- Validacion de protocolos de observacion: como preanotador sobre muestras codificadas a mano, el modelo reduce el coste de etiquetado previo a la codificacion humana, siempre con verificacion manual como recomienda el autor.
- Segmentacion de fotografias para estudios de caso: a partir del par principal detectado y su clasificacion, seleccionar subconjuntos de imagenes representativas de conductas (contacto visual compartido, cara a cara) para analisis cualitativo posterior.
- Estudio comparativo entre escenarios: la evaluacion en NYC (7.346 pares con hasta 12 personas, F1 de pares 0,730) permite estimar la degradacion del rendimiento al cambiar de dominio y disenar recogidas de datos adicionales.
- Docencia y demos de ciencias sociales computacionales: el paquete Python y el ejemplo assets/example_input.png permiten reproducir el pipeline completo en una GPU BF16 y mostrar de forma visual como se construyen las graficas de interaccion.

## Benchmarks y rendimiento

| Muestra de evaluacion | Pares | Pair F1 | Group F1 |
|---|---:|---:|---:|
| Fotografias de conferencia retenidas | 4.920 | 0,837 | 0,836 |
| Fotografias de NYC con hasta 12 personas | 7.346 | 0,730 | 0,727 |

Las puntuaciones se calculan sobre pares y recortes precomputados de estudio. Las imagenes de NYC se excluyeron del ajuste y de la seleccion de checkpoint.

## Requisitos de hardware

- Se necesita una GPU con soporte BF16 (el README indica Python 3.11 y GPU BF16-capable).
- El adaptador ocupa 0,4 GB; con el modelo base Molmo3-4B los pesos en BF16 rondan los 8 GB, aunque el tamano exacto de VRAM no esta publicado.
- El tamano de 4B permite ejecucion en GPU de consumo como RTX 4090 (24 GB) con holgura en BF16; en GPU de 16 GB (RTX 4080/4070 Ti Super) hay margen en BF16 pero no es dato publicado.
- El despliegue oficial es el paquete Python del repositorio (descarga base y adaptador), no vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| interactionVLM (LoRA) | Adaptador sobre base 4B | LoRA/PEFT | Interaccion par a par en imagenes | Apache 2.0 | HF + repo GitHub |
| allenai/Molmo3-4B | 4B | Modelo base VLM | Vision-lenguaje general | No disponible en esta ficha | HF |
| Multi-modelos de deteccion de interacciones sociales | No disponible | No disponible | Deteccion de acciones/interacciones | No disponible | No disponible |

No se dispone de alternativas directamente comparables publicadas en la informacion proporcionada; la referencia mas cercana es el modelo base Molmo3-4B, del que interactionVLM hereda arquitectura y pesos.

## Limitaciones y advertencias

- Entrenado exclusivamente con fotografias de conferencias; el rendimiento cae al cambiar de dominio (Pair F1 0,837 en conferencias frente a 0,730 en NYC).
- Las etiquetas humanas describen senales visuales; una fotografia no puede establecer intenciones ni relaciones entre personas.
- Oclusion, aglomeraciones y diferencias de escenario alteran la precision.
- El autor advierte de no usar las predicciones para identificar, rastrear o tomar decisiones sobre personas.
- Uso previsto agregado y de investigacion; validar sobre una muestra codificada a mano antes de sacar conclusiones.
- Solamente ingles en la model card; rendimiento multilingue no disponible.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones eticas del autor sobre identificacion y toma de decisiones individuales deben respetarse.
- Requiere el modelo base allenai/Molmo3-4B; la distribucion es solo de pesos del adaptador y ficheros de procesador, sin fotografias, recortes ni predicciones individuales.
- Riesgo de alucinacion en la salida del token yes/no no cuantificado; no hay tasas de falsos positivos/negativos desglosadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wenhaojiangsoc/interactionVLM
- Repositorio GitHub (paquete Python): https://github.com/wenhaojiangsoc/interactionVLM
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Cita: Yu, Yue, Wenhao Jiang y Siwei Cheng. "Measuring Micro-Level Social Interactions: An Image-Driven Computational Approach." Working paper.
