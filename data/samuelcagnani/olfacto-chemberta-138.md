# SamuelCagnani/olfacto-chemberta-138

## Resumen

Olfacto ChemBERTa 138 es un modelo de clasificación multi-etiqueta de texto que predice descriptores olfativos a partir de la representación SMILES de una molécula. Lo desarrolla Samuel Cagnani dentro del proyecto Olfacto AI y se construye mediante ajuste fino del modelo base DeepChem/ChemBERTa-77M-MLM sobre un dataset curado de 4.983 moléculas con 138 rótulos binarios de olor (frutado, floral, ahumado, etc.). El modelo recibe una cadena SMILES y devuelve la probabilidad independiente de cada uno de los 138 descriptores.

La relevancia del modelo es doble: por un lado, aborda la predicción computacional de la cualidad olfativa molecular, un problema de química sensorial con aplicaciones en perfumería, alimentación y descubrimiento de fármacos; por otro, lo hace con un transformer químico pequeño (3,48 millones de parámetros efectivos en el checkpoint publicado) y licencia MIT, lo que facilita su integración en pipelines de investigación y su ejecución en hardware modesto.

El modelo forma parte de un ecosistema más amplio que incluye un Space de demostración, un agente conversacional ("Olfacto Sommelier") y un ensemble que combina el transformer con un clasificador sobre fingerprints de Morgan, que según la model card supera al transformer por separado en este dataset. La documentación está disponible en portugués de Brasil e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa), ajustado para clasificación multi-etiqueta |
| Parametros totales | 3.480.570 (checkpoint publicado; el base ChemBERTa-77M-MLM es mayor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos usan max_length=128 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt, en (la entrada es SMILES; los idiomas aplican a la documentación y la interfaz) |
| Licencia | MIT |
| Formato de pesos | safetensors, joblib (fingerprint.joblib del ensemble) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de DeepChem/ChemBERTa-77M-MLM, un encoder tipo RoBERTa preentrenado con enmascaramiento de lenguaje sobre representaciones SMILES de moléculas. Sobre esa base se añade una cabeza de clasificación multi-etiqueta que emite 138 logits independientes, uno por descriptor olfativo, tratados con activación sigmoide. La tokenización opera sobre la cadena SMILES con truncamiento a una longitud máxima de 128 tokens en los ejemplos de uso.

El entrenamiento se realizó sobre 4.983 moléculas del dataset curado de OpenPOM, derivado de los catálogos GoodScents y Leffingwell, con 138 rótulos binarios. El rótulo más frecuente es `fruity` (1.902 positivos) y el más raro `chamomile` (31). Los folds se construyeron con estratificación iterativa multi-etiqueta y se entrenó un modelo por fold (5 folds) con un umbral `min_positives=20`. No se documenta en la model card el uso de RLHF, DPO ni datos adicionales de preentrenamiento más allá del modelo base.

## Capacidades

- Predicción multi-etiqueta de 138 descriptores olfativos a partir de una molécula en formato SMILES.
- Clasificación de moléculas únicas (no mezclas).
- Inferencia en CPU y GPU por el tamaño reducido del checkpoint.
- Integración con la librería transformers mediante `AutoModelForSequenceClassification`.
- Uso en pipelines de embeddings de texto compatibles con text-embeddings-inference y endpoints compatibles.
- Soporte de documentación e interfaz en portugués de Brasil e inglés.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Cribado virtual de moléculas en perfumería: dado un conjunto de candidatos en SMILES, el modelo puntúa la probabilidad de cada familia olfativa y permite priorizar moléculas antes de la evaluación por un panel sensorial humano.
- Descubrimiento de ingredientes aromáticos en alimentación: el modelo puede filtrar bibliotecas de compuestos por descriptores como `fruity` o `floral`, reduciendo el número de muestras a evaluar experimentalmente.
- Búsqueda inversa de estructura a olor: partiendo de un perfil olfativo objetivo, se pueden explorar moléculas candidatas y comparar sus predicciones con el perfil deseado.
- Educación y divulgación en química sensorial: el Space de demostración permite introducir un SMILES y visualizar los 138 descriptores, útil en docencia y talleres.
- Investigación en olfacción computacional: el modelo sirve como baseline reproducible (ROC-AUC macro 0,7516) para comparar con enfoques basados en fingerprints o ensembles.
- Integración en aplicaciones de recomendación de fragancias: el agente "Olfacto Sommelier" utiliza el modelo para responder consultas en lenguaje natural sobre moléculas y notas olfativas.
- Análisis exploratorio de espacios químicos: los logits por descriptor permiten agrupar moléculas por similitud olfativa predicha y estudiar regiones del espacio químico.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación out-of-fold, 5 folds, `min_positives=20`):

| Metrica | Valor |
|---|---|
| ROC-AUC macro (OOF) | 0,7516 |
| IC 95% (bootstrap) | [0,7465; 0,7574] |
| ROC-AUC micro | 0,8402 |
| PR-AUC macro | 0,1085 |
| AUC por fold (media ± desviación) | 0,7547 ± 0,0043 |
| Rotulos evaluados | 138 |

Comparación de modelos del mismo estudio (ablation, no alegación de superioridad):

| Modelo | ROC-AUC macro (OOF) | ROC-AUC micro (OOF) |
|---|---|---|
| ChemBERTa (este modelo) | 0,7516 | 0,8402 |
| Morgan + LogReg | 0,8285 | 0,8860 |
| Ensemble (80% fingerprint + 20% ChemBERTa) | 0,8402 | 0,8956 |

Referencia externa: OpenPOM reporta 0,8872 con validación cruzada de 5 folds y ensemble de 10 modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el checkpoint de 3,48 millones de parámetros; en la práctica, unos pocos cientos de MB incluyendo tokenizador y overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo funciona bien en CPU.
- Cabe en cualquier GPU consumer y en la mayoría de entornos CPU sin GPU dedicada.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC macro (OOF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olfacto ChemBERTa 138 | 3,48 M (checkpoint) | no disponible | 0,7516 | MIT | Hugging Face |
| Morgan + LogReg (baseline del mismo estudio) | no aplica (fingerprint) | no aplica | 0,8285 | no disponible | Código del proyecto |
| Ensemble 80% fingerprint + 20% ChemBERTa | combinación | no aplica | 0,8402 | MIT (componentes) | Hugging Face (joblib incluido) |
| OpenPOM (referencia externa) | no disponible | no disponible | 0,8872 | no disponible | Publicación Science 2023 |

## Limitaciones y advertencias

- Predice cualidad olfativa, no intensidad del olor; el dataset no anota intensidad.
- Solo acepta moléculas únicas; no modela mezclas.
- Sesgo hacia fragancias y aromas comerciales (catálogos GoodScents y Leffingwell), no hacia la cocina brasileña ni otros dominios sensoriales.
- Rótulos ruidosos y desbalanceados; los descriptores raros (por ejemplo, `chamomile` con 31 positivos) presentan mayor varianza y menor fiabilidad.
- El modelo siempre asigna los rótulos más próximos incluso ante olores desconocidos, por lo que no debe usarse para validar cheiros fuera de distribución.
- No apto para uso regulatorio, médico ni de seguridad alimentaria; no sustituye a un panel sensorial humano.
- El transformer por separado queda por debajo del baseline de fingerprints en ROC-AUC macro; el proyecto recomienda el ensemble para producción.
- La licencia MIT permite uso comercial, pero la procedencia de los datos de entrenamiento (catálogos) debe revisarse para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamuelCagnani/olfacto-chemberta-138
- Dataset: https://huggingface.co/datasets/SamuelCagnani/olfacto-odor-138-ptbr
- Demo (Space): https://huggingface.co/spaces/SamuelCagnani/olfacto-live
- Agente "Olfacto Sommelier": https://huggingface.co/spaces/SamuelCagnani/olfacto-agent
- Repositorio del proyecto: https://github.com/cagnani/olfacto-ai
- Artículo PT-BR en el blog de Hugging Face: https://huggingface.co/blog/SamuelCagnani/olfacto-ai-br
- Artículo PT-BR en el repositorio: https://github.com/cagnani/olfacto-ai/blob/main/docs/article-ptbr.md
- Artículo EN en el repositorio: https://github.com/cagnani/olfacto-ai/blob/main/docs/article-en.md
- Modelo base: https://huggingface.co/DeepChem/ChemBERTa-77M-MLM
- Referencia científica: Lee et al. (2023), "A Principal Odor Map Unifies Diverse Tasks in Human Olfactory Perception", Science.
