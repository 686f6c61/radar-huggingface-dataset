# tysirai/FLAIR-RFMiD

## Resumen

FLAIR-RFMiD es un modelo de clasificación multilabel de imágenes de fondo de ojo, publicado por el usuario tysirai en Hugging Face bajo el identificador `tysirai/FLAIR-RFMiD`. Se construye sobre el encoder FLAIR (Foundation Language-Image Model of the Retina), un modelo vision-lenguaje preentrenado con supervisión textual experta para retinografía, al que se le añade una cabeza lineal de regresión logística para predecir 28 etiquetas de enfermedad del conjunto RFMiD (Retinal Fundus Multi-Disease Image Dataset).

El modelo resuelve la tarea de cribado automatizado de patologías retinianas múltiples a partir de una única imagen de fondo de ojo. Su relevancia radica en que reutiliza un encoder fundacional congelado y una cabeza ligera ajustada con scikit-learn, lo que permite obtener un rendimiento sólido (AUROC medio de 0,896 en el split de test de RFMiD) con un coste computacional de ajuste muy bajo y un peso total de aproximadamente 24,6 millones de parámetros.

La ficha se publica con la etiqueta `hosted` y la librería `tysirai`, lo que indica que el modelo está pensado para cargarse a través del runtime propio de TysirAI (`tysirai.load`) en lugar de mediante frameworks estándar como PyTorch o Transformers. La licencia es Apache-2.0 tanto para código como para pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR (vision-lenguaje para retina) congelado + cabeza lineal de regresión logística multilabel (28 etiquetas) |
| Parametros totales | 24.624.092 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento con licencias varias (CC-BY-4.0 para RFMiD) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, el encoder FLAIR (Silva-Rodriguez et al., Medical Image Analysis 99, 103357, 2025), un modelo fundacional de retina que codifica conocimiento experto mediante supervisión textual y que se mantiene congelado en esta versión. Por otro, una cabeza de clasificación multilabel implementada como una regresión logística de scikit-learn por cada una de las 28 etiquetas de enfermedad de RFMiD, con estandarización de características plegada dentro de la cabeza y regularización C = 0,01.

El ajuste de la cabeza se realizó sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD, eligiendo C mediante AUROC medio en el split oficial de validación. El encoder fue preentrenado con los datasets públicos de fondo de ojo del paper FLAIR, además de los conjuntos `tysirai/RFMiD-Cls@v1` e `tysirai/IDRiD-Cls@v1`. Un detalle técnico importante es que el encoder se preentrenó sobre las imágenes de RFMiD, incluyendo el split de test, por lo que las métricas reportadas no corresponden a un modelo que nunca haya visto esas imágenes.

La receta de ajuste está documentada en `src/tysirai/packs/retina/recipes/flair-rfmid-v1.yaml` y el modelo se publica con un conjunto de fidelidad (`fidelity`) que especifica tolerancias de `atol` 0,01 y `rtol` 0 para `multilabel:logits`, y `atol` 0,001 y `rtol` 0 para `multilabel:probs`.

## Capacidades

- Clasificación multilabel de imágenes de fondo de ojo en 28 etiquetas de enfermedad retiniana (RFMiD).
- Salida dual: logits (`multilabel:logits`, tensor de forma `(B, K)`) y probabilidades opcionales (`multilabel:probs`).
- Procesamiento por lotes (`B` imágenes simultáneas) con salida `(B, K)`.
- Integración mediante la librería `tysirai` con carga desde el Hub (`hf://tysirai/FLAIR-RFMiD@v1`).
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multimodalidad de texto.
- No se documentan capacidades multilingües ni de otro tipo.

## Casos de uso

- Cribado de retinopatía diabética en campañas poblacionales: el modelo clasifica imágenes de fondo de ojo en 28 etiquetas, permitiendo priorizar casos sospechosos antes de la revisión oftalmológica. Su AUROC medio de 0,896 en RFMiD lo hace útil como filtro de primera línea.
- Investigación en epidemiología ocular: procesamiento por lotes de cohortes de imágenes para estimar prevalencia de patologías retinianas, aprovechando la salida probabilística por etiqueta.
- Validación de pipelines de imagen médica: el modelo sirve como referencia para comparar modelos propios de clasificación retiniana sobre el protocolo `retina/rfmid@v1`.
- Docencia y formación en oftalmología computacional: ejemplo reproducible de cómo adaptar un encoder fundacional congelado a una tarea multilabel con una cabeza lineal ligera.
- Prototipado de sistemas de triaje en entornos con recursos limitados: el tamaño reducido (24,6 M de parámetros, repo de 0,1 GB) permite desplegarlo en hardware modesto para experimentación.
- Auditoría de sesgos y robustez en clasificación médica: al tener una cabeza lineal interpretable sobre características estandarizadas, facilita analizar qué etiquetas concentran los errores.
- Generación de etiquetas débiles para entrenamiento posterior: las probabilidades por etiqueta pueden usarse como pseudoetiquetas en conjuntos no anotados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC medio en test RFMiD (protocolo `retina/rfmid@v1`) | 0,896 (intervalo 95 %: 0,872 a 0,921) |

No se han publicado resultados adicionales de benchmarks (por ejemplo, por etiqueta individual ni comparaciones con otros modelos) en la información disponible. Advertencia: el encoder fue preentrenado sobre las imágenes de RFMiD, incluido el split de test, por lo que la métrica reportada está contaminada por solapamiento de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 24,6 M de parámetros en safetensors y un repo de 0,1 GB, la inferencia en precisión completa requiere del orden de cientos de MB, pero no se documenta la cifra exacta.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, pero no está verificado en la documentación.
- Opciones de despliegue: el modelo se carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/FLAIR-RFMiD@v1")`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/FLAIR-RFMiD | 24,6 M | no aplica (visión) | AUROC medio 0,896 en RFMiD (con solapamiento de test) | Apache-2.0 | Hugging Face, runtime tysirai |
| jusiro2/FLAIR (encoder original) | no disponible en la información | no aplica | no disponible | no disponible en la información | Hugging Face |
| Modelos específicos de RFMiD (CNN supervisadas) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas. El único punto de referencia directo es el encoder FLAIR original de jusiro2, del que este modelo reutiliza los pesos congelados.

## Limitaciones y advertencias

- Uso exclusivamente en investigación; el propio autor indica explícitamente que no es apto para diagnóstico clínico.
- Solapamiento de datos: el encoder fue preentrenado con las imágenes de RFMiD, incluido el split de test, por lo que el AUROC de 0,896 no refleja el rendimiento real sobre imágenes nunca vistas.
- El ajuste de la cabeza se hizo con solo 1.920 imágenes de entrenamiento, lo que limita la generalización a dominios distintos (otras cámaras, poblaciones o protocolos de captura).
- La cabeza es una regresión logística lineal sobre características estandarizadas; no captura interacciones complejas entre etiquetas.
- No se documentan sesgos conocidos, pero al tratarse de un modelo médico entrenado con datasets públicos, es esperable sesgo por desbalance de clases y por características demográficas de las cohortes de origen.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en etiquetas poco representadas; no hay métricas por etiqueta publicadas.
- Restricciones de licencia: pesos y código Apache-2.0, pero los datos de entrenamiento tienen licencias diversas (CC-BY-4.0 para RFMiD), lo que puede condicionar la redistribución de derivados.
- Dependencia de la librería `tysirai`, poco extendida; la integración con ecosistemas estándar (PyTorch, Transformers) no está documentada.
- El modelo no ofrece texto, razonamiento ni explicabilidad más allá de los logits y probabilidades por etiqueta.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/FLAIR-RFMiD
- Paper FLAIR: Silva-Rodriguez et al., A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision, Medical Image Analysis 99, 103357, 2025
- Código original: https://github.com/jusiro/FLAIR
- Pesos originales del encoder: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
