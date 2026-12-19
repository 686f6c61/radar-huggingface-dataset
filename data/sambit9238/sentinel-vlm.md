# sambit9238/sentinel-vlm

## Resumen

Sentinel-VLM es un modelo de vision-lenguaje de pequeno tamano desarrollado por Hobglobin (publicado bajo el usuario sambit9238) que lee imagenes multiespectrales de los satelites Sentinel-1 y Sentinel-2 y responde preguntas sobre la cobertura del suelo en un parche de 2,56 km. A diferencia de los VLM convencionales que trabajan con imagenes RGB, este modelo procesa 15 bandas: las dos polarizaciones radar (VV y VH) de Sentinel-1 y las 13 bandas de Sentinel-2 (B1 a B12, incluyendo B8A), lo que le permite razonar sobre informacion espectral y radar que no es visible en una imagen optica estandar.

El modelo se construye sobre SmolVLM2-2.2B-Instruct y utiliza el encoder de vision congelado DOFA ViT-B/16 (especifico para observacion de la Tierra) junto con un proyector entrenado de 5,8 millones de parametros y un SmolLM2-1.7B ajustado. Con 1,8B de parametros en total, alcanza un micro F1 de 0,762 en la tarea de deteccion de presencia de clases sobre el conjunto de test DFC2020 (5.128 escenas), superando a una sonda lineal entrenada sobre etiquetas WorldCover (0,740). Su relevancia radica en demostrar que un VLM pequeno, entrenado en apenas 1,5 horas de GPU, puede realizar clasificacion de cobertura del suelo directamente desde datos satelitales crudos sin pasar por una imagen RGB intermedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con encoder DOFA ViT-B/16 congelado, proyector MLP y decoder SmolLM2-1.7B (LlamaForCausalLM) |
| Parametros totales | 1,8B (SmolLM2-1.7B + 5,8M de proyector), mas DOFA ViT-B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | sentinel-vlm-research-use (solo investigacion y uso educativo) |
| Formato de pesos | Safetensors (BF16, 3,6 GB) para el LM; proj.pt para el proyector; band_stats.json para normalizacion |

## Arquitectura y entrenamiento

Sentinel-VLM sigue un diseno de tres etapas: las 15 bandas de entrada (S1 VV, VH y S2 B1-B12, a 256x256 px y 10 m de resolucion) se pasan por el encoder DOFA ViT-B/16 congelado, que produce una rejilla de 14x14 tokens. Estos tokens se agrupan mediante average pooling 2x2 hasta 49 tokens, se proyectan con un MLP (LayerNorm, 768 a 2048, GELU, 2048 a 2048) y se concatenan con los tokens de texto para alimentar el decoder SmolLM2-1.7B. El modelo requiere el codigo del repositorio de GitHub para construir la entrada (features DOFA) y el formato de prompt.

El entrenamiento se realizo en dos fases sobre 60.000 parches de SEN12MS (imagenes de 2016-17) con etiquetas de ESA WorldCover 2021 a 10 m mapeadas a las clases de DFC2020. Los textos de entrenamiento provienen de plantillas: descripciones, preguntas multi-turno de presencia, clase dominante, comparacion y porcentaje. La fase 1 entreno solo el proyector (2 epocas, learning rate 1e-3, batch 128). La fase 2 entreno proyector (2e-5) y el LM completo (1e-5, batch 64), seleccionando el checkpoint en el paso 6.000 por micro F1 de validacion. El coste total fue de aproximadamente 1,5 horas de GPU en una RTX PRO 6000. Un hallazgo destacado del autor es que la mayor ganancia provino de las etiquetas de entrenamiento (WorldCover 10 m frente a MODIS 500 m), no del modelo en si.

## Capacidades

- Clasificacion de presencia de clases de cobertura del suelo: responde que clases estan presentes en un parche de 2,56 km entre 8 categorias DFC2020 (Water, Built-up, Forest, Cropland, Grassland, Shrubland, Wetland, Barren).
- Identificacion de la clase dominante: determina que clase ocupa la mayor parte del parche.
- Descripcion textual del parche: genera una breve descripcion de la cobertura del suelo.
- Razonamiento sobre datos multiespectrales y radar: procesa 15 bandas (S1 VV/VH y S2 B1-B12) en lugar de una imagen RGB.
- Preguntas de comparacion y porcentaje: el entrenamiento incluye plantillas de comparacion entre clases y de porcentaje de ocupacion.
- Robustez a reformulaciones: micro F1 de 0,758 en formulaciones de pregunta no vistas durante el entrenamiento (frente a 0,762 en las vistas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Clasificacion de cobertura del suelo a escala regional: el modelo puede procesar parches de 256x256 px (2,56 km) de imagenes Sentinel-1 y Sentinel-2 y responder que clases estan presentes, lo que permite generar mapas tematicos preliminares o filtrar escenas antes de un analisis mas costoso.
- Deteccion rapida de agua y zonas construidas: con F1 de 0,95 en Water y 0,84 en Built-up, es adecuado para tareas de cribado (screening) donde se necesita un primer filtrado de escenas que contienen cuerpos de agua o asentamientos.
- Apoyo a la monitorizacion agricola: con F1 de 0,77 en Cropland, puede emplearse para identificar parches con presencia de cultivos y priorizar imagenes para inspeccion detallada.
- Prototipado de pipelines de observacion de la Tierra: al requerir solo 1,8B de parametros y un encoder congelado, sirve como componente de bajo coste en prototipos de analisis satelital que combinan radar y optico.
- Educacion e investigacion en teledeteccion: el modelo y su informe tecnico permiten estudiar como un VLM pequeno aprende a leer bandas espectrales no visibles, y reproducir el entrenamiento en ~1,5 horas de GPU.
- Evaluacion comparativa de tecnicas de etiquetado: el autor demuestra que las etiquetas WorldCover 10 m mejoran sustancialmente el rendimiento frente a MODIS 500 m, por lo que el modelo puede servir de banco de pruebas para estudiar el impacto de la calidad de etiquetas en VLM de observacion de la Tierra.
- Cribado previo a analisis de cambio: aunque no describe cambios temporales, puede clasificar cada fecha por separado para alimentar un sistema externo que compare resultados entre fechas.

## Benchmarks y rendimiento

Resultados en el conjunto de test DFC2020 (5.128 escenas con etiquetas de alta resolucion, 8 clases; Savanna y Snow/Ice no aparecen). El checkpoint se selecciono en el split de validacion de 986 escenas y el test se evaluo una sola vez.

| Metrica | Valor |
|---|---|
| Micro F1, presencia de clase (al menos 5% de pixeles) | 0,762 |
| Macro F1 | 0,647 |
| Exact match del conjunto completo de clases | 0,439 |
| Tasa de falsos "yes" en clases ausentes | 12,9% |
| Clase dominante, accuracy global | 0,733 |
| Clase dominante, accuracy media | 0,523 |
| Micro F1 en formulaciones de pregunta no vistas | 0,758 |

Comparacion con baselines (micro F1 de presencia):

| Modelo / metodo | Micro F1 |
|---|---|
| SmolVLM2 zero-shot (validacion) | 0,091 |
| Sonda lineal sobre MODIS | 0,570 |
| Sonda lineal sobre WorldCover | 0,740 |
| Sentinel-VLM entrenado con MODIS | 0,707 |
| Sentinel-VLM entrenado con WorldCover | 0,762 |

F1 de presencia por clase (modelo publicado):

| Clase | F1 |
|---|---|
| Water | 0,95 |
| Built-up | 0,84 |
| Forest | 0,83 |
| Cropland | 0,77 |
| Grassland | 0,74 |
| Shrubland | 0,48 |
| Wetland | 0,33 |
| Barren | 0,25 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del LM en BF16 ocupan 3,6 GB; sumando el proyector y las activaciones, se estima un uso de VRAM en torno a 5-6 GB en BF16 (estimacion propia, no publicada). El encoder DOFA ViT-B/16 congelado anade una carga adicional moderada.
- GPU recomendadas: el autor entreno en una RTX PRO 6000; para inferencia, cualquier GPU con 8 GB o mas de VRAM deberia ser suficiente en BF16 (estimacion).
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o superiores con 8 GB o mas (estimacion; no hay datos publicados de consumo exacto).
- Opciones de despliegue: el modelo se carga con `transformers` (formato LlamaForCausalLM) y requiere el codigo del repositorio de GitHub para construir las features DOFA y el formato de prompt. DOFA se carga a traves de TorchGeo (`DOFABase16_Weights.DOFA_MAE`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (DFC2020 micro F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-VLM | 1,8B + DOFA ViT-B | No disponible | 0,762 | Solo investigacion y educativo | Hugging Face + GitHub |
| SmolVLM2-2.2B-Instruct (base, zero-shot) | 2,2B | No disponible | 0,091 | No disponible en la informacion | Hugging Face |
| Sonda lineal sobre WorldCover | No aplica | No aplica | 0,740 | No aplica | No disponible |
| Sonda lineal sobre MODIS | No aplica | No aplica | 0,570 | No aplica | No disponible |

No se dispone de datos de otros VLM especializados en teledeteccion en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Solo para cribado: aproximadamente una de cada ocho preguntas sobre una clase ausente recibe un falso "yes" (tasa del 12,9%). No debe usarse para decisiones automatizadas o legales.
- Una fecha a la vez: no puede describir cambios temporales entre imagenes.
- Clases debiles: Barren (F1 0,25), Wetland (0,33) y Shrubland (0,48) tienen un rendimiento bajo; el autor senala que Shrubland presenta problemas adicionales.
- Licencia restrictiva: licencia sentinel-vlm-research-use, solo para investigacion y uso educativo; no se permite uso comercial.
- Dependencia de codigo externo: requiere el repositorio de GitHub para construir las features DOFA y el formato de prompt; no es un modelo autonomo de transformers.
- Pesos de DOFA no incluidos: deben cargarse por separado a traves de TorchGeo.
- Normalizacion obligatoria: es necesario aplicar `band_stats.json` (media y desviacion por banda) y los escalados especificos (S1 clip a [-25, 0] dB; S2 dividir por 10.000 y clip a [0, 1]).
- Idiomas soportados no disponibles: no se especifica que idiomas maneja el modelo.
- Riesgo de alucinacion: como todo VLM, puede generar respuestas plausibles pero incorrectas, especialmente en las clases con bajo F1.
- Sin datos de contexto: no se conoce la longitud maxima de contexto del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/sambit9238/sentinel-vlm
- Codigo y informe tecnico: https://github.com/Hobglobin/sentinel-vlm
- Demo: https://huggingface.co/spaces/sambit9238/sentinel-vlm-demo
- Sitio del autor: https://hobglobin.com
- Informe tecnico: https://github.com/Hobglobin/sentinel-vlm/blob/main/docs/technical_report.md
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Paper referenciado en tags: arxiv:2403.15356
