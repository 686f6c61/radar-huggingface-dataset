# nevermindai/carejev-omni

## Resumen

CareJev-Omni es un clasificador multimodal de decisión clínica desarrollado por nevermindai, construido como un ajuste fino (LoRA) sobre google/gemma-4-12B-it. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe un estado del paciente (texto clínico, radiografía de tórax, señal fisiológica renderizada o grabación de sonidos cardíacos), una pregunta y una lista cerrada de respuestas permitidas, y devuelve una probabilidad calibrada para cada opción. Implementa la interfaz de decisión tipada que el autor denomina "noul" (sí/no), "choice" (elección múltiple) y "score" (puntuación).

El modelo sigue el paradigma que el autor llama "System 1": un único pase hacia delante sobre un conjunto predefinido de respuestas, sin bucle de generación ni salida de longitud variable. Emplea una cabeza de decisión de 256 ranuras, idéntica en diseño a la de Jev-Omni, y mantiene el mismo contrato de carga y prompt, por lo que es un reemplazo directo de ese checkpoint.

Con 11.959.730.224 parámetros (unos 12B) y un repositorio de 40,8 GB, se entrenó exclusivamente con conjuntos de datos abiertos preparados con PyHealth, sin información de salud protegida (PHI) con credenciales. Su relevancia actual radica en ofrecer un pipeline de clasificación clínica calibrada, rápido y determinista en el orden de las opciones, orientado a investigación y cribado, no a uso clínico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified) con cabeza de decisión de 256 ranuras; ajuste fino LoRA sobre google/gemma-4-12B-it |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 40,8 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modalidades de entrada | texto, radiografía de tórax, señal fisiológica renderizada, sonidos cardíacos |

## Arquitectura y entrenamiento

CareJev-Omni parte del modelo base google/gemma-4-12B-it, un transformer multimodal de aproximadamente 12B parámetros, sobre el que se aplica un ajuste fino mediante LoRA. La innovación principal no reside en el backbone sino en la interfaz de salida: en lugar de generar tokens de texto, el modelo puntúa un conjunto predefinido de respuestas a través de una cabeza de decisión de 256 ranuras. Esto convierte cada consulta en una única pasada hacia delante, con salida de longitud fija y probabilidades calibradas por opción.

El entrenamiento se realizó únicamente con conjuntos de datos abiertos preparados con PyHealth, sin PHI con credenciales. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La calibración es un objetivo explícito del diseño: el error de calibración esperado (ECE) reportado es de 0,018, y la confianza declarada y la precisión real difieren en menos de 2 puntos porcentuales de media en el conjunto de test retenido.

## Capacidades

- Clasificación clínica multimodal: acepta texto clínico, radiografías de tórax, señales fisiológicas renderizadas (ECG de 12 derivaciones, PSG para estadificación del sueño) y grabaciones de sonidos cardíacos.
- Decisión tipada: implementa las interfaces "noul" (sí/no), "choice" (elección entre opciones) y "score" (puntuación), devolviendo probabilidades calibradas por respuesta.
- Calibración de confianza: la probabilidad declarada se aproxima a la frecuencia real de acierto (ECE 0,018), lo que permite usar umbrales de confianza para derivar casos dudosos a un proceso más lento.
- Invariancia al orden: el orden en que se listan las opciones no altera el resultado.
- Inferencia determinista y rápida: un solo pase hacia delante por pregunta, sin bucle de generación ni salida de longitud variable.
- Interfaz unificada para distintas modalidades: el mismo contrato de prompt y carga sirve para texto, imagen y señal.
- Compatibilidad con Jev-Omni: mismo prompt, mismo diseño de cabeza de decisión de 256 ranuras y mismo contrato de carga.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso; su función es la clasificación sobre opciones cerradas.

## Casos de uso

- Cribado de radiografías de tórax en investigación: dado un estudio de imagen y una lista de hallazgos posibles, el modelo devuelve probabilidad por hallazgo; en el conjunto de test alcanza 0,938 de precisión en esta familia, lo que lo hace adecuado para preetiquetado en pipelines de investigación.
- Clasificación de ECG de 12 derivaciones renderizados: permite asignar probabilidades a diagnósticos predefinidos en un único pase, útil para triaje automatizado de grandes cohortes retrospectivas.
- Estadificación del sueño a partir de PSG renderizado: con 0,697 frente al 0,212 de la clase mayoritaria, sirve para preanotar registros de sueño en estudios de investigación.
- Análisis de sonidos cardíacos: clasificación de grabaciones de auscultación con probabilidades calibradas, adecuada para cribado masivo en conjuntos de datos abiertos.
- Predicción de resultados en UCI (SUPPORT2): responde preguntas de desenlace con probabilidad por opción, útil para análisis de cohortes y experimentación metodológica.
- Preguntas de examen médico (MedMCQA): con 0,737 frente al 0,714 del modelo base, puede emplearse como evaluador o generador de señales en investigación educativa.
- Enrutamiento por confianza en pipelines de investigación: al estar calibrado, un umbral permite decidir qué respuestas usar directamente y cuáles derivar a un modelo de razonamiento o a revisión humana.
- Reemplazo directo de Jev-Omni en infraestructuras existentes: al compartir prompt, cabeza y contrato de carga, se integra sin cambios en pipelines ya construidos para ese checkpoint.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (partición disjunta por paciente), 15.629 preguntas. Protocolo idéntico para todos los sistemas. La mejor cifra de cada fila en negrita.

| Familia de tarea | majority | CareJev | base | Jev-Omni |
|---|---:|---:|---:|---:|
| ECG de 12 derivaciones (renderizado) (15) | 0,737 | **0,829** | 0,586 | 0,529 |
| Sonidos cardíacos (7) | 0,696 | **0,709** | 0,525 | 0,488 |
| Radiografía de tórax | 0,490 | **0,938** | 0,694 | 0,571 |
| Estadificación del sueño (PSG renderizado) | 0,212 | **0,697** | 0,228 | 0,246 |
| Resultados en UCI (SUPPORT2) (4) | 0,573 | **0,696** | 0,416 | 0,386 |
| Demo EHR (eICU / MIMIC-IV) † (4) | 0,358 | 0,091 | **0,142** | 0,085 |
| Preguntas de examen (MedMCQA) | 0,303 | **0,737** | 0,714 | 0,708 |
| Especialidad de transcripción | 0,264 | **0,461** | 0,417 | 0,421 |
| **Todos los ítems (agregado)** | | **0,768** | 0,535 | 0,488 |
| **Media por fuente** | | **0,735** | 0,566 | 0,523 |

† La demo EHR (eICU / MIMIC-IV) queda fuera del alcance de esta versión: el modelo no está construido para responder esas preguntas y puntúa por debajo de la clase mayoritaria. La fila marca el límite del alcance del modelo.

Calibración: ECE de 0,018; precisión de 0,897 en la mitad de preguntas con mayor confianza frente a 0,741 en el total.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~12B parámetros en safetensors requiere del orden de 24 GB en precisión completa (fp16), aunque el autor no publica cifras oficiales ni configuraciones de cuantización.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar viabilidad en GPUs de 24 GB o más en fp16, pero no se confirma en la documentación.
- Cabe en GPU de consumo: no disponible; no se documentan cuantizaciones tipo GGUF ni requisitos mínimos.
- Opciones de despliegue: la librería indicada es transformers; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El diseño de un único pase hacia delante sin bucle de generación implica latencia acotada y predecible, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (agregado test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CareJev-Omni | ~12B | no disponible | 0,768 | apache-2.0 | Hugging Face |
| Jev-Omni (akhilaaa3) | no disponible | no disponible | 0,488 | no disponible | Hugging Face |
| google/gemma-4-12B-it (base) | ~12B | no disponible | 0,535 | licencia Gemma 4 | Hugging Face |

CareJev-Omni supera al modelo base y a Jev-Omni en el agregado de test bajo protocolo idéntico. En la familia de demo EHR queda por debajo de ambos, lo que delimita su alcance. No se dispone de datos de otros clasificadores clínicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigación: no es un dispositivo médico, no ha sido revisado ni autorizado por ningún regulador y no se ha validado en ninguna población clínica real. No debe usarse para diagnóstico, triaje, tratamiento, elegibilidad de ensayos, asignación de recursos ni ninguna decisión sobre una persona real.
- Sin garantía: se distribuye "tal cual", sin garantía expresa ni implícita de idoneidad para un fin concreto; los autores no aceptan responsabilidad por su uso ni por sus salidas.
- Fuera de alcance en EHR: en preguntas de eICU / MIMIC-IV puntúa por debajo de la clase mayoritaria (0,091 frente a 0,358), por lo que no es adecuado para ese tipo de consultas.
- Solo inglés: el único idioma declarado es "en".
- Riesgo de alucinación estructural: al devolver siempre una probabilidad por opción, puede asignar confianza alta a respuestas incorrectas en dominios no representados; la calibración reportada corresponde al conjunto de test descrito, no a poblaciones nuevas.
- Sesgos: no se documentan análisis de sesgo por subgrupo demográfico; los datos de entrenamiento son abiertos y pueden no representar poblaciones diversas.
- Sin generación de texto: no sirve para tareas que requieran explicaciones, resúmenes o diálogo libre.
- Confianza no transferible sin validación: el uso de umbrales de confianza en producción exige recalibración sobre los datos concretos del despliegue.
- Licencia: apache-2.0, pero con enlace a la licencia de Gemma 4 del modelo base; conviene revisar las condiciones de uso comercial de esa licencia antes de cualquier explotación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nevermindai/carejev-omni
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Jev-Omni: https://huggingface.co/akhilaaa3/Jev-Omni
- PyHealth (repositorio): https://github.com/sunlabuiuc/PyHealth
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
