# ufca-llms/Llama-3.2-3B-Instruct-praact-pictogram-id-keyword-all

## Resumen

Llama-3.2-3B-Instruct-praact-pictogram-id-keyword-all es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct desarrollado por el grupo ufca-llms para una tarea muy especifica: la prediccion del siguiente pictograma ARASAAC dentro de una secuencia de pictogramas. El modelo no genera lenguaje natural, sino que recibe una secuencia de identificadores numericos de pictogramas y devuelve el ID del pictograma mas probable a continuacion, lo que lo orienta a sistemas de comunicacion aumentativa y alternativa (AAC).

El checkpoint forma parte del pipeline Praact (praact-v2), en el que se sustituye el tokenizador original de Llama por un vocabulario de pictogramas y se inicializan los embeddings de cada pictograma con la media de sus palabras clave ARASAAC (estrategia `--keyword-strategy all`). El entrenamiento se realizo durante cuatro epocas en BF16 sobre los splits del kit inicial de Praact, incluyendo los casos de tipo `sister/nun`.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para investigacion en prediccion de pictogramas y no como un modelo de proposito general. Su relevancia radica en demostrar la adaptacion de un LLM de 3B a un dominio simbolico restringido mediante reemplazo de tokenizador y embeddings inicializados semanticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado con tokenizador de pictogramas |
| Parametros totales | 2.860.947.456 (2,86 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (la tarea opera sobre IDs de pictogramas, no sobre texto libre) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (transformer decoder-only con atencion causal). La adaptacion clave es la sustitucion del tokenizador de texto por un vocabulario de pictogramas ARASAAC: cada pictograma se representa mediante su ID numerico y su embedding se inicializa como la media de los embeddings de sus palabras clave ARASAAC asociadas, usando la estrategia `--keyword-strategy all`.

El ajuste fino se ejecuto durante cuatro epocas en precision BF16 sobre los splits del kit inicial de Praact, incluyendo explicitamente los casos `sister/nun`. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La inferencia se realiza mediante el scorer del pipeline Praact, que restringe las predicciones al vocabulario definido en `pictogram_vocabulary.json`, de modo que la salida siempre es un ID de pictograma valido.

## Capacidades

- Prediccion del siguiente pictograma ARASAAC a partir de una secuencia de IDs de pictogramas separados por espacios.
- Puntuacion y ranking top-k de pictogramas candidatos (`--top-k`).
- Predicciones restringidas al vocabulario de pictogramas (`pictogram_vocabulary.json`), lo que evita salidas fuera del conjunto.
- Ejecucion en CPU o GPU (`--device cpu` en el ejemplo de la model card).
- Integracion con el pipeline Praact (`praact_pictogram_prediction.cli score`).
- No soporta generacion de texto libre, tool calling, agentes, vision ni audio segun la informacion disponible.
- Capacidades multilingues: no disponibles; la tarea opera sobre IDs de pictogramas, no sobre lenguaje natural.

## Casos de uso

- Prediccion asistida en comunicacion aumentativa y alternativa (AAC): dado un historial de pictogramas seleccionados por un usuario, el modelo sugiere el siguiente pictograma mas probable para acelerar la composicion de mensajes.
- Investigacion en modelado de secuencias simbolicas: permite estudiar como un LLM adaptado con tokenizador de pictogramas se comporta en una tarea de prediccion restringida, comparando estrategias de inicializacion de embeddings.
- Evaluacion de pipelines de adaptacion de vocabulario: sirve como referencia para medir el impacto de reemplazar el tokenizador y de inicializar embeddings con palabras clave.
- Prototipado de interfaces de comunicacion predictiva: el scorer top-k permite construir interfaces que ofrecen varias sugerencias ordenadas por probabilidad.
- Benchmarking interno de modelos de pictogramas: sus metricas Hit@k y MRR@25 sobre el conjunto de test de 1.973 ejemplos permiten comparar futuras variantes del pipeline Praact.
- Reproduccion de experimentos academicos: al estar publicado el checkpoint y el codigo del pipeline, se puede reproducir el ajuste y la evaluacion en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test etiquetado de prediccion del siguiente pictograma (1.973 ejemplos evaluables):

| Metrica | Resultado |
|---|---:|
| Hit@1 | 12,52 % |
| Hit@3 | 19,82 % |
| Hit@5 | 23,52 % |
| Hit@10 | 28,38 % |
| Hit@25 | 36,19 % |
| MRR@25 | 0,1761 |

En el ejemplo 766, el objetivo (`sister`, ID ARASAAC 2422) quedo en la posicion 2 del ranking. No se han publicado en la informacion disponible resultados comparativos con otros modelos en esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 5,7 GB solo para pesos (2,86 B parametros), mas overhead de activaciones y cache; el repo ocupa 5,7 GB.
- Cabe en GPU de consumo con al menos 8 GB de VRAM en BF16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y con margen en 12-16 GB (RTX 4070, RTX 4080, RTX 4090).
- GPU de datacenter recomendadas para mayor throughput: A100, H100, L40S.
- La model card demuestra ejecucion en CPU (`--device cpu`), adecuada para prototipos y entornos sin GPU.
- Despliegue mediante el CLI del pipeline Praact (`praact_pictogram_prediction.cli score`); el modelo es compatible con transformers y text-generation-inference segun los tags, pero la inferencia documentada es la del scorer especifico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ufca-llms/Llama-3.2-3B-Instruct-praact-pictogram-id-keyword-all | 2,86 B | no disponible | Prediccion de pictogramas ARASAAC | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K tokens (modelo base) | Generacion de texto general | llama3.2 | Hugging Face |
| Variantes Praact con otras estrategias de inicializacion | no disponible | no disponible | Prediccion de pictogramas ARASAAC | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: no es un modelo de proposito general y no debe usarse para generacion de texto libre, codigo o conversacion.
- Rendimiento limitado en la tarea objetivo: Hit@1 del 12,52 % y MRR@25 de 0,1761, lo que indica que la prediccion exacta del siguiente pictograma es dificil y el modelo falla con frecuencia en la primera posicion.
- Dependencia del vocabulario: la inferencia requiere `pictogram_vocabulary.json` y el pipeline Praact; fuera de ese entorno las predicciones no son validas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base Llama 3.2 podria heredar sesgos de este, aunque la tarea restringida a IDs de pictogramas limita su manifestacion.
- Riesgo de alucinacion: mitigado parcialmente por la restriccion al vocabulario de pictogramas, pero el ranking puede priorizar pictogramas poco adecuados al contexto.
- Limitaciones de contexto e idioma: no disponibles; la model card no documenta la longitud de contexto efectiva ni el tratamiento de idiomas.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia comunitaria de Llama 3.2, que incluyen restricciones y obligaciones de atribucion.
- Checkpoint con cero descargas y sin validacion comunitaria: conviene tratarlo como material de investigacion y validarlo antes de cualquier uso en produccion.
- No se documentan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion, lo que dificulta evaluar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufca-llms/Llama-3.2-3B-Instruct-praact-pictogram-id-keyword-all
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Pipeline Praact (codigo): https://github.com/ufca-llms/praact-v2/tree/codex-pictogram-prediction/src/praact_pictogram_prediction
- ARASAAC (catalogo de pictogramas): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
