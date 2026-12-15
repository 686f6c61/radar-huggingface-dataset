# OralGPT/OralDetect-Family

## Resumen

OralDetect-Family es un modelo de detección de objetos de vocabulario abierto (open-vocabulary object detection) especializado en imagen dental y médica, publicado por el proyecto OralGPT en Hugging Face bajo el identificador `OralGPT/OralDetect-Family`. Resuelve el problema de localizar estructuras dentales y hallazgos clínicos en radiografías e imágenes intraorales sin depender de un conjunto cerrado y fijo de clases, lo que permite consultar el modelo con descripciones textuales arbitrarias.

El repositorio ocupa 5,5 GB y se distribuye en formato `safetensors` con licencia MIT, con acceso restringido (gated) que exige aceptar las condiciones en Hugging Face antes de la descarga. Es relevante ahora porque la detección open-vocabulary aplicada a radiología dental reduce el coste de anotación y facilita adaptar un mismo detector a nuevas patologías o anatomías mediante prompting textual en lugar de reentrenamiento.

No se dispone de información pública sobre arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento en la información proporcionada, por lo que esos apartados se documentan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea (pipeline) | object-detection |
| Modalidad | open-vocabulary, dental, medical-imaging |
| Tamaño del repositorio | 5,5 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Descargas | 0 |
| Likes | 13 |
| Fecha de creación | 2026-08-14 |
| Última actualización | 2026-11-24 |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura del modelo (backbone visual, mecanismo de alineación texto-imagen, cabeza de detección), ni el número de parámetros, ni el volumen o composición del dataset de entrenamiento. Tampoco consta si se emplearon técnicas de ajuste como RLHF, DPO o entrenamiento supervisado con pares imagen-texto.

La única información técnica explícita es que se trata de un detector de objetos de vocabulario abierto orientado a imagen dental y médica, empaquetado en `safetensors` y con un tamaño de repositorio de 5,5 GB, lo que sugiere pesos de precisión completa o media precisión de un modelo de escala media, aunque no puede confirmarse sin la model card completa. Cualquier detalle sobre innovaciones técnicas (decodificación especulativa, atención lineal, destilación) debe considerarse no disponible.

## Capacidades

- Detección de objetos de vocabulario abierto: localización de estructuras mediante consultas textuales, no limitada a un conjunto cerrado de clases.
- Aplicación específica a imagen dental: dientes, restauraciones, lesiones y hallazgos propios de radiografía e imagen intraoral.
- Aplicación a imagen médica general dentro del dominio declarado en las etiquetas del repositorio.
- Salida orientada a tareas de detección (cajas delimitadoras y etiquetas), según el pipeline `object-detection`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Modo de razonamiento explícito (etiquetas think), visión general, audio o generación de texto libre: no disponibles.

## Casos de uso

- Triaje de radiografías panorámicas en clínica dental: el modelo puede señalar dientes ausentes, restauraciones y lesiones candidatas sobre la imagen para que el odontólogo revise primero las regiones marcadas, aprovechando la naturaleza open-vocabulary para consultar con descripciones como "corona" o "lesión periapical" sin reentrenar.
- Preanotación de datasets para investigación: al ser open-vocabulary, permite generar cajas iniciales sobre un lote de imágenes dentales y reducir el tiempo de etiquetado manual antes de una revisión humana, útil en proyectos con conjuntos de datos pequeños.
- Control de calidad en cadenas de clínicas: integrado en un pipeline de recepción de imágenes, el detector puede verificar automáticamente que la radiografía contiene las piezas esperadas y marcar estudios incompletos o mal encuadrados antes de asignarlos a un profesional.
- Sistemas de segunda opinión asistida: combinado con un modelo de lenguaje que redacte el informe, las detecciones del modelo actúan como evidencia visual estructurada que el LLM cita al generar el borrador de hallazgos.
- Educación y formación odontológica: sobre imágenes de atlas o casos docentes, el detector permite construir ejercicios interactivos en los que el estudiante compara sus propias marcas con las detecciones del modelo.
- Búsqueda y recuperación de casos en un archivo clínico: indexar las detecciones como metadatos permite recuperar estudios que contengan una estructura o hallazgo concreto descrito en lenguaje natural, sin etiquetado previo exhaustivo.
- Investigación epidemiológica retrospectiva: procesar cohortes de radiografías para cuantificar la prevalencia de hallazgos dentales, siempre con validación clínica y supervisión humana dado el riesgo de falsos positivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un repositorio de 5,5 GB en `safetensors`, una carga en FP16 requeriría del orden de 11 GB de VRAM solo para pesos, más memoria para activaciones y procesamiento de imagen, por lo que se recomienda al menos 16 GB para trabajar con margen.
- GPU recomendadas: no indicadas por el autor. Por el tamaño del repositorio, encajan GPU de 16-24 GB (RTX 4090, RTX A5000, L4) y, para lotes grandes o mayor resolución de imagen, A100 o H100.
- GPU de consumo: es plausible que quepa en una RTX 4090 (24 GB) en FP16; en tarjetas de 8-12 GB sería necesario cuantizar, y no se documentan formatos de cuantización soportados.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser un modelo de detección y no un LLM, el despliegue típico sería vía `transformers` o un servidor de inferencia de visión, no vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, benchmarks o licencia) para construir una comparativa fiable con alternativas de detección open-vocabulary en imagen médica o dental. No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al tratarse de un modelo entrenado sobre datos dentales, es esperable un sesgo hacia la población y los equipos representados en su dataset, pero no hay documentación al respecto.
- Riesgo de alucinación: en detección open-vocabulary, las consultas textuales poco representadas en el entrenamiento pueden producir falsos positivos o cajas mal localizadas; no hay métricas publicadas de precisión o recall.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; las consultas textuales en castellano podrían rendir peor que en inglés si el entrenamiento se hizo en inglés.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y modificación, siempre que se conserve el aviso de copyright; el acceso está restringido (gated) y requiere aceptar condiciones adicionales en Hugging Face que deben revisarse antes de un uso comercial.
- Advertencia para producción: es un modelo de imagen médica; cualquier uso clínico requiere validación regulatoria y supervisión profesional. No debe emplearse como diagnóstico autónomo.
- El repositorio registra 0 descargas y 13 likes, lo que indica una adopción pública muy baja y poca validación externa.
- No se documentan requisitos de preprocesado, resolución de entrada ni umbrales de confianza recomendados.

## Enlaces

- Hugging Face: https://huggingface.co/OralGPT/OralDetect-Family
