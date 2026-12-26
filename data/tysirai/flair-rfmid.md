# tysirai/FLAIR-RFMiD

## Resumen

tysirai/FLAIR-RFMiD es un modelo de clasificación multietiqueta de imágenes de fondo de ojo para las 28 enfermedades del conjunto RFMiD, publicado por TysirAI el 23 de diciembre de 2026. Se construye sobre el encoder FLAIR (Foundation Language-Image Model of the Retina, Silva-Rodriguez et al., *Medical Image Analysis* 99, 103357, 2025) congelado, al que se le añade una cabeza lineal de 28 regresiones logísticas independientes, una por etiqueta, ajustada con la receta `probe/1` del autor.

El modelo no entrena el encoder: la cabeza se ajusta sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD, con regularización C = 0,01 seleccionada por AUROC medio en el split de validación oficial. El resultado declarado es un AUROC medio de 0,896 (intervalo del 95 %: 0,872 a 0,921) en el split de test de RFMiD, bajo el protocolo `retina/rfmid@v1`.

Es relevante como ejemplo de sonda lineal sobre un modelo fundacional de retina: no requiere reentrenar el backbone y reproduce la interfaz de FLAIR sin duplicar los pesos (v2 descarga los pesos originales en la primera carga y solo almacena en el repositorio los tensores de la cabeza no presentes en el fichero original). El tamaño del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR congelado (modelo fundacional de imagen y texto para retina) más cabeza lineal de 28 regresiones logísticas |
| Parametros totales | no disponible (el recuento no está verificado y no se infiere del tamaño del repositorio) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (tarea de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: varios del artículo FLAIR y CC-BY-4.0 para RFMiD |
| Formato de pesos | safetensors (`model.safetensors` descargado del repositorio original y `head.safetensors` con los tensores propios de la cabeza) |
| Tarea | Clasificación multietiqueta de imágenes (`medical/classification/multilabel`) |
| Entrada | `images` (tipo `image`) |
| Salidas | `multilabel:logits` como Tensor(B, K) y `multilabel:probs` opcional como Tensor(B, K) |
| Etiquetas | 28 enfermedades de RFMiD |
| Tolerancias de fidelidad declaradas | logits: atol 0,01, rtol 0; probs: atol 0,001, rtol 0 |

## Arquitectura y entrenamiento

El modelo es una sonda lineal: el encoder FLAIR se mantiene congelado y se extraen características que alimentan una regresión logística por cada una de las 28 etiquetas de enfermedad de RFMiD. La estandarización de características está plegada dentro de la cabeza, de modo que la inferencia es una única operación lineal sobre las características del encoder. La cabeza se implementó con regresión logística de scikit-learn con C = 0,01 y se ajustó sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD; el valor de C se eligió por AUROC medio en el split de validación oficial.

En cuanto a los datos, la model card indica que el encoder se preentrenó con los conjuntos públicos de fondo de ojo del artículo FLAIR y, además, con `tysirai/RFMiD-Cls@v1` y `tysirai/IDRiD-Cls@v1` (fase de pretrain), con `tysirai/RFMiD-Cls@v1` como conjunto de entrenamiento y validación de la cabeza. El artículo FLAIR describe un modelo de imagen y texto con supervisión textual que codifica conocimiento experto para la retina; no se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación multietiqueta de imágenes de fondo de ojo en las 28 enfermedades de RFMiD, con salida de logits y probabilidades opcionales por etiqueta.
- Extracción de características a partir del encoder FLAIR congelado, reutilizable en otras tareas de retina mediante sondas lineales.
- Inferencia por lotes: la interfaz admite tensores con dimensión de lote B.
- Interfaz programática mediante la librería `tysirai` con carga por referencia `hf://tysirai/FLAIR-RFMiD@v2`.
- No soporta tool calling, ni razonamiento multi-paso, ni generación de texto: la salida es exclusivamente numérica (logits o probabilidades).
- No se declaran capacidades multilingües ni de audio o vídeo.

## Casos de uso

- Triaje automatizado de retinografías: clasificar un lote de imágenes de fondo de ojo en las 28 etiquetas de RFMiD y ordenar los casos por probabilidad para que un especialista revise primero los de mayor riesgo. Es adecuado porque la sonda sobre FLAIR produce probabilidades calibradas por etiqueta sin reentrenar el backbone.
- Investigación en modelos fundacionales de retina: servir como referencia de sonda lineal sobre el encoder FLAIR para comparar con otras estrategias de adaptación (fine-tuning completo, adaptadores, otras cabezas) bajo el mismo protocolo de test.
- Conjuntos de datos etiquetados a bajo coste: aplicar el modelo a imágenes de fondo de ojo no etiquetadas para generar etiquetas preliminares de las 28 enfermedades y priorizar revisiones humanas, aprovechando que el ajuste de la cabeza es ligero.
- Evaluación de técnicas de clasificación multietiqueta: usar la cabeza con una etiqueta por logística como base para medir el efecto de umbrales por etiqueta, calibración o costes asimétricos en un conjunto con 28 clases concurrentes.
- Demos y prototipos de cribado oftalmológico: integrar la carga `hf://tysirai/FLAIR-RFMiD@v2` en una aplicación que reciba imágenes y devuelva probabilidades por enfermedad, aprovechando que el repositorio no duplica los pesos del encoder.
- Reproducción de resultados: al fijarse la versión (`@v2`), el SHA-256 de los pesos originales y las tolerancias de fidelidad, el modelo sirve para reproducir el AUROC medio declarado de 0,896 en el protocolo `retina/rfmid@v1`.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| AUROC medio | RFMiD test, protocolo `retina/rfmid@v1` | 0,896 (intervalo del 95 %: 0,872 a 0,921) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible; no aplican a una tarea de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,1 GB, pero corresponde a la cabeza y a metadatos, no a los pesos del encoder, que se descargan del repositorio original; no se deben inferir requisitos de VRAM a partir de ese tamaño.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la única vía documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/FLAIR-RFMiD@v2")`), que requiere una versión de TysirAI posterior a v0.1.6; las versiones anteriores cargan v1.
- Latencia y throughput: no disponibles.
- Nota de carga: la primera carga descarga el fichero de pesos original desde Hugging Face y produce el mismo `model.safetensors` (mismo SHA-256) que v1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/FLAIR-RFMiD v2 | no disponible | no aplica | AUROC medio 0,896 en RFMiD test | Apache-2.0 | Hugging Face (tysirai/FLAIR-RFMiD) |
| jusiro2/FLAIR (encoder original) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (jusiro2/FLAIR) |
| tysirai/FLAIR-RFMiD v1 | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (tysirai/FLAIR-RFMiD, versión anterior) |

No se dispone de datos de otros modelos comparables de clasificación multietiqueta de RFMiD en la información proporcionada. El encoder original es la referencia directa, ya que este modelo es una sonda lineal sobre él; v1 difiere de v2 únicamente en incluir una copia de los pesos del encoder.

## Limitaciones y advertencias

- Solapamiento con el test: el encoder se preentrenó con las imágenes de RFMiD, incluido el split de test (según los datos de entrenamiento declarados), por lo que las métricas de RFMiD no corresponden a un modelo que nunca haya visto esas imágenes.
- Uso solo para investigación: la model card indica explícitamente que no es apto para diagnóstico.
- Sesgos: no hay información disponible sobre sesgos demográficos, de dispositivo de captura ni de población.
- Alucinación: no aplica en el sentido de generación de texto, pero las probabilidades por etiqueta pueden ser erróneas en imágenes fuera de la distribución de RFMiD; no se han publicado datos de calibración.
- Limitaciones de idioma: no aplica (tarea de visión). No se documentan capacidades textuales.
- Restricciones de licencia: código y pesos bajo Apache-2.0; los datos de entrenamiento incluyen conjuntos del artículo FLAIR y RFMiD bajo CC-BY-4.0, por lo que la reutilización de los datos debe respetar esas condiciones.
- Versión de librería: v2 necesita una versión de TysirAI posterior a v0.1.6; con versiones anteriores debe usarse v1.
- Alcance del recuento de parámetros sin verificar: no se debe inferir el tamaño del modelo a partir del tamaño del repositorio (0,1 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/FLAIR-RFMiD
- Pesos originales del encoder FLAIR: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
- Repositorio de código original: https://github.com/jusiro/FLAIR
- Repositorio del encoder original: https://huggingface.co/jusiro2/FLAIR
- Articulo de referencia: Silva-Rodriguez et al., A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision, Medical Image Analysis 99, 103357, 2025
- Conjuntos de datos citados: `tysirai/RFMiD-Cls@v1`, `tysirai/IDRiD-Cls@v1`
