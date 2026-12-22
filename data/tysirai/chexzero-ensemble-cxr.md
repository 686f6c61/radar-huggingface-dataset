# tysirai/CheXzero-Ensemble-CXR

## Resumen

CheXzero-Ensemble-CXR es un modelo de clasificación multilabel de radiografías de tórax desarrollado por el usuario tysirai como un "rebuild" reproducible del trabajo CheXzero (Tiu et al., Nature Biomedical Engineering, 2022). El modelo toma una imagen de rayos X de pecho y devuelve probabilidades para 14 hallazgos radiológicos (atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia). La aproximación es de tipo zero-shot: no se entrena con las etiquetas de NIH ChestX-ray14, sino con pares imagen-informe de MIMIC-CXR y scoring mediante prompts contrastivos.

El artefacto publicado no contiene los pesos: es un wrapper reproducible que reconstruye el ensemble a partir de los 10 checkpoints originales de los autores de CheXzero, verificados por SHA-256. La inferencia se realiza mediante la librería `tysirai` y la salida es un tensor de probabilidades `Tensor(B, K)`.

Su relevancia radica en ofrecer una vía verificable para reproducir el benchmark de CheXzero sobre NIH14 sin depender de pesos redistribuidos, algo relevante dado que los pesos originales se distribuyen por Google Drive y los datos de entrenamiento (MIMIC-CXR) están sujetos a un acuerdo de uso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 10 modelos de visión-lenguaje contrastivos (linaje CheXzero) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin salida de texto libre) |
| Licencia | Código: Apache-2.0; pesos: unknown; datos de entrenamiento: PhysioNet Credentialed Health Data License 1.5.0 |
| Formato de pesos | no disponible (los pesos no se publican en el repo; se reconstruyen desde los ficheros originales verificados por SHA-256) |

## Arquitectura y entrenamiento

El modelo sigue el linaje CheXzero: un codificador de imagen y un codificador de texto entrenados de forma contrastiva sobre pares (radiografía, informe radiológico) de MIMIC-CXR. En inferencia, cada uno de los 14 hallazgos se puntúa comparando la similitud coseno de la imagen con dos prompts —`"<finding>"` y `"no <finding>"`— y aplicando softmax sobre el par. Las probabilidades finales se obtienen promediando los 10 modelos del release original, replicando el procedimiento del notebook de los autores.

No se entrena con las etiquetas de NIH ChestX-ray14, por lo que la evaluación sobre ese dataset es estrictamente zero-shot. El autor documenta que los pesos no se redistribuyen en este repositorio: se reconstruyen a partir de los 10 ficheros publicados por rajpurkarlab, con SHA-256 registrado en la model card. No se dispone de información sobre número de tokens de entrenamiento, composición exacta del dataset ni detalles de la arquitectura interna de los codificadores.

## Capacidades

- Clasificación multilabel de 14 hallazgos en radiografías de tórax (atelectasia, cardiomegalia, consolidación, edema, derrame, enfisema, fibrosis, hernia, infiltración, masa, nódulo, engrosamiento pleural, neumonía, neumotórax).
- Scoring zero-shot mediante prompts contrastivos del tipo `"<finding>"` / `"no <finding>"`.
- Ensemble de 10 modelos promediados para reducir varianza.
- Salida como tensor de probabilidades `Tensor(B, K)` apto para umbralización aguas abajo.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso.
- No se documentan capacidades multilingües (la salida no es texto libre).

## Casos de uso

- Triage automatizado en servicios de radiología: el modelo puede puntuar cada estudio con probabilidades por hallazgo y priorizar en la cola aquellos con mayor probabilidad de neumotórax, derrame o cardiomegalia.
- Segunda lectura asistida: integrar las probabilidades como señal adicional a la lectura del radiólogo, aprovechando el carácter zero-shot y la ausencia de entrenamiento sobre etiquetas NIH14.
- Investigación reproducible en benchmarks: usar el wrapper para replicar exactamente los números de CheXzero sobre NIH14 sin depender de redistribución de pesos.
- Filtrado y curación de datasets: puntuar grandes volúmenes de radiografías para seleccionar subconjuntos con hallazgos específicos antes de anotación manual.
- Monitorización de cohortes: aplicar el modelo a series longitudinales de un mismo paciente para detectar cambios en probabilidades de hallazgos como edema o derrame.
- Validación de pipelines médicos: servir como referencia de baseline en estudios comparativos de clasificadores de tórax, gracias a la fidelidad numérica documentada (atol 1e-5 sobre `multilabel:probs`).
- Educación y demos: mostrar en entornos controlados cómo funciona el scoring contrastivo de CheXzero con los prompts del notebook original.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre NIH14 (split test, revisión v1, dataset `tysirai/NIH-ChestXray14-Cls`), no verificados:

| Metrica | AUROC |
|---|---|
| Media (auroc_mean) | 69,57 |
| Atelectasis | 71,04 |
| Cardiomegaly | 83,35 |
| Effusion | 79,27 |
| Infiltration | 69,64 |
| Mass | 62,63 |
| Nodule | 60,51 |
| Pneumonia | 68,52 |
| Pneumothorax | 76,17 |
| Consolidation | 70,06 |
| Edema | 81,98 |
| Emphysema | 56,48 |
| Fibrosis | 57,00 |
| Pleural thickening | 68,74 |
| Hernia | 68,63 |

Los mismos valores se reportan también como promedio sobre el leaderboard `tysirai/Chest-X-ray-Leaderboard-results` (revisión 2026.2, run 46574419f829f7d0).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al tratarse de un ensemble de 10 modelos de visión, el consumo será sustancialmente mayor que el de un único codificador.
- GPU recomendadas: no disponible. Por el tamaño del ensemble, se espera que sea necesario al menos una GPU con memoria amplia (A100/H100) para inferencia en lote, aunque no hay cifras oficiales.
- Cabeza en GPU consumer: no disponible.
- Opciones de despliegue: la model card solo documenta el uso a través de la librería `tysirai` (`tysirai.load("hf://tysirai/CheXzero-Ensemble-CXR@v1")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | AUROC medio NIH14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CheXzero-Ensemble-CXR (este) | Ensemble de 10 modelos contrastivos | no disponible | no aplica | 69,57 | Código Apache-2.0; pesos unknown | Wrapper reproducible; pesos reconstruidos |
| CheXzero original (Tiu et al., 2022) | Modelo contrastivo individual | no disponible | no aplica | no disponible en esta ficha | Pesos publicados por los autores | Google Drive |
| Otros clasificadores NIH14 | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Licencia de pesos no especificada ("unknown"), lo que impide asumir uso comercial sin aclaración previa.
- Los datos de entrenamiento (MIMIC-CXR) están sujetos a PhysioNet Credentialed Health Data License 1.5.0, con acuerdo de uso restringido.
- Los pesos no se distribuyen en el repositorio; la inferencia depende de reconstruirlos desde los ficheros originales verificados por SHA-256.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`).
- El modelo no ha sido entrenado con etiquetas NIH14; la evaluación es zero-shot y puede no reflejar el rendimiento tras ajuste fino.
- Rendimiento desigual entre hallazgos: emphysema (56,48) y fibrosis (57,00) son notablemente inferiores a cardiomegaly (83,35) o edema (81,98).
- No hay información sobre sesgos demográficos ni sobre robustez frente a distintas fuentes de imagen.
- Uso clínico: no se documenta validación regulatoria ni clínica; debe tratarse como herramienta de investigación.
- La salida es probabilística y no debe interpretarse como diagnóstico.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CheXzero-Ensemble-CXR
- Paper: Tiu et al., Expert-level detection of pathologies from unannotated chest X-ray images via self-supervised learning, Nature Biomedical Engineering, 2022
- Código original: https://github.com/rajpurkarlab/CheXzero/tree/5c341db0fe0db2f663a2c136c7120a8b303f1d11
- Pesos originales: https://drive.google.com/drive/folders/1makFLiEMbSleYltaRxw81aBhEDMpVwno
- Dataset de evaluación: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Leaderboard: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
