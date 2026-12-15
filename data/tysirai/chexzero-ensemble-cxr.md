# tysirai/CheXzero-Ensemble-CXR

## Resumen

CheXzero-Ensemble-CXR es un modelo de clasificación multilabel de radiografías de tórax publicado por el usuario tysirai bajo el formato "rebuild" de su plataforma TysirAI. No es un modelo entrenado desde cero, sino un empaquetado reproducible del CheXzero original de Tiu et al. (Nature Biomedical Engineering, 2022), que realiza detección zero-shot de patologías torácicas mediante aprendizaje autosupervisado sobre pares imagen-informe de MIMIC-CXR.

El modelo recibe una imagen de radiografía de tórax y devuelve un tensor de probabilidades por hallazgo (multilabel), calculado emparejando cada patología con dos prompts contrastivos ("<finding>" y "no <finding>") y aplicando softmax sobre las similitudes coseno. La versión publicada promedia los 10 modelos del lanzamiento original de CheXzero, replicando el procedimiento del cuaderno de los autores.

Su relevancia es metodológica: demuestra que un modelo de visión-lenguaje preentrenado con informes clínicos sin anotar puede igualar a radiólogos en la detección de patologías sin entrenamiento supervisado con etiquetas. El repositorio tiene 0 descargas y 0 likes, tamaño 0.0 GB (los pesos no se alojan en Hugging Face; se reconstruyen a partir de los ficheros originales de los autores) y licencia no declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje contrastiva (estilo CLIP) con codificadores de imagen y texto; no se detalla en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles segun el cuaderno original) |
| Licencia | Codigo: Apache-2.0; pesos: unknown; datos de entrenamiento: PhysioNet Credentialed Health Data License 1.5.0 |
| Formato de pesos | no disponible (los pesos no se publican en el repo; se reconstruyen desde los 10 ficheros originales de los autores, con SHA-256 registrado en la card) |
| Entrada | Imagen (`images`, tipo image) |
| Salida | `multilabel:probs`, Tensor(B, K) |
| Tarea | Clasificacion multilabel medica (`medical/classification/multilabel`) |
| Dataset de entrenamiento | MIMIC-CXR (train) |
| Libreria | tysirai |

## Arquitectura y entrenamiento

CheXzero es un modelo de vision-lenguaje contrastivo entrenado con pares de radiografias de torax e informes radiologicos de MIMIC-CXR, sin usar las etiquetas de patologia de NIH ChestX-ray14. El preentrenamiento es autosupervisado: el modelo aprende a alinear representaciones de imagen y texto, de modo que la clasificacion se realiza en inferencia comparando la imagen con prompts textuales de cada hallazgo.

La inferencia zero-shot empareja cada hallazgo con los prompts "<finding>" y "no <finding>", calcula la similitud coseno de la imagen con ambos y aplica softmax sobre el par. En esta version "Ensemble", los 10 modelos del lanzamiento original se promedian, tal como hace el cuaderno de los autores. La fidelidad declarada frente al conjunto `fidelity` es atol=1e-05, rtol=0 para la salida `multilabel:probs`.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset, ni si hubo RLHF/DPO (no aplica a un modelo contrastivo de clasificacion).

## Capacidades

- Clasificacion multilabel de radiografias de torax en modo zero-shot.
- Deteccion de hallazgos patologicos definidos por prompts textuales ("<finding>" / "no <finding>").
- Salida de probabilidades por clase (Tensor B x K) apta para umbralizacion posterior.
- Procesamiento por lotes (dimension B en la salida).
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues declaradas; los prompts del cuaderno original estan en ingles.
- No dispone de modo thinking, vision general fuera del dominio radiografico toracico, ni audio.

## Casos de uso

- Triaje automatizado en urgencias: el modelo puntua cada radiografia de torax con probabilidades por hallazgo, permitiendo priorizar estudios con alta probabilidad de patologia antes de la lectura del radiologo.
- Segunda lectura asistida: se usa como sistema de apoyo que marca hallazgos potenciales para que el clinico los verifique, aprovechando su naturaleza zero-shot sin necesidad de reentrenamiento por institucion.
- Investigacion retrospectiva sobre cohortes: aplicacion por lotes (B > 1) sobre conjuntos de MIMIC-CXR para etiquetar estudios y construir cohortes de analisis sin anotacion manual.
- Validacion de pipelines de imagen medica: la fidelidad declarada (atol=1e-05) permite usarlo como referencia reproducible al comparar implementaciones propias del metodo CheXzero.
- Deteccion de hallazgos raros mediante prompts: al definir los hallazgos por texto, se pueden anadir patologias no presentes en conjuntos etiquetados como ChestX-ray14 sin reentrenar.
- Benchmarking de modelos de vision-lenguaje medico: sirve como linea base contrastiva para evaluar nuevos codificadores entrenados con informes clinicos.
- Docencia y prototipado: ejemplo reproducible de clasificacion zero-shot con prompts contrastivos en un dominio medico regulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una prueba de fidelidad frente al conjunto `fidelity` con tolerancias atol=1e-05 y rtol=0 para la salida `multilabel:probs`, sin metricas de AUC, sensibilidad o especificidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no se publican en el repositorio y no se declara el tamano de los codificadores).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: la card solo documenta la libreria `tysirai` (`tysirai.load("hf://tysirai/CheXzero-Ensemble-CXR@v1")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: al ser un ensemble de 10 modelos promediados, el coste de inferencia es aproximadamente el de 10 pasadas por imagen, aunque la card no lo cuantifica.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CheXzero-Ensemble-CXR (este) | Vision-lenguaje contrastivo, zero-shot | MIMIC-CXR (pares imagen-informe) | Imagen de RX de torax | Codigo Apache-2.0; pesos unknown | Repo HF sin pesos; reconstruccion desde ficheros originales |
| CheXzero original (rajpurkarlab) | Vision-lenguaje contrastivo, zero-shot | MIMIC-CXR | Imagen de RX de torax | No disponible en la informacion | Codigo en GitHub y pesos en Google Drive |
| Modelos supervisados sobre ChestX-ray14 | CNN de clasificacion multilabel | NIH ChestX-ray14 con etiquetas | Imagen de RX de torax | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia de los pesos no declarada ("unknown"): no hay autorizacion explicita para uso comercial de los pesos.
- Los datos de entrenamiento (MIMIC-CXR) estan sujetos a la PhysioNet Credentialed Health Data License 1.5.0, que exige credenciales y un acuerdo de uso; esto condiciona cualquier redistribucion o uso derivado.
- Los pesos no se alojan en el repositorio: el usuario debe reconstruirlos a partir de los ficheros originales de los autores y verificar los SHA-256 registrados en la card.
- Dominio restringido a radiografias de torax; no es un modelo de vision general.
- Riesgo de alucinacion en el sentido de falsos positivos o negativos en la clasificacion; no se han publicado metricas de sensibilidad/especificidad en la informacion disponible.
- Los prompts del metodo original estan en ingles; el comportamiento con prompts en otros idiomas no esta documentado.
- No es un dispositivo medico certificado; su uso en entorno clinico requiere validacion local y supervision profesional.
- Repositorio sin descargas ni likes (0/0) y creado en 2026-12-15: no hay evidencia de uso comunitario ni mantenimiento.
- La salida son probabilidades por hallazgo; requiere umbralizacion calibrada por el usuario, no incluida en la card.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CheXzero-Ensemble-CXR
- Paper: Tiu et al., Expert-level detection of pathologies from unannotated chest X-ray images via self-supervised learning, Nature Biomedical Engineering, 2022
- Codigo original: https://github.com/rajpurkarlab/CheXzero/tree/5c341db0fe0db2f663a2c136c7120a8b303f1d11
- Pesos originales: https://drive.google.com/drive/folders/1makFLiEMbSleYltaRxw81aBhEDMpVwno
- Dataset: MIMIC-CXR (PhysioNet)
