# tysirai/FLAIR-RFMiD

## Resumen

tysirai/FLAIR-RFMiD es un modelo de clasificación multilabel de imágenes de fondo de ojo, publicado por TysirAI con la etiqueta v2. No es un modelo entrenado desde cero: es un "rebuild" de la tarea `medical/classification/multilabel` que combina el encoder congelado tysirai/FLAIR@v1 (codificador de visión-lenguaje preentrenado sobre retinografía, según el artículo de Silva-Rodriguez et al., Medical Image Analysis 99, 103357, 2025) con una cabeza lineal de 28 clasificadores binarios, uno por cada etiqueta de enfermedad del conjunto RFMiD.

El interés práctico está en que encapsula en el formato de la librería `tysirai` un flujo de sonda lineal (`probe/1`) reproducible: un único script de Python devuelve `multilabel:logits` y `multilabel:probs` para un lote de imágenes. El repositorio ocupa 0,1 GB y se distribuye bajo Apache-2.0, aunque con una advertencia relevante: el encoder fue preentrenado con las imágenes de RFMiD, incluida la partición de test, por lo que las métricas publicadas no representan el comportamiento de un modelo que nunca ha visto esas imágenes.

Con 359 descargas y 0 likes en el momento de la consulta, es un artefacto de investigación de nicho, útil para reproducir experimentos de clasificación retiniana, no para diagnóstico ni despliegue clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión-lenguaje FLAIR congelado (tysirai/FLAIR@v1) con cabeza lineal de 28 regresiones logísticas (scikit-learn) sobre características estandarizadas |
| Parametros totales | No disponible (el recuento de parámetros del repositorio está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen; no se especifica resolución de entrada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión nominal; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (modelo de imagen; no se declaran idiomas) |
| Licencia | Apache-2.0 (código, pesos y pesos del encoder); datos de entrenamiento: varios del artículo FLAIR y CC-BY-4.0 para RFMiD |
| Formato de pesos | safetensors (`model.safetensors` del encoder original + `head.safetensors` con los tensores de la cabeza) |

Interfaz declarada en la model card:

| Slot | Nombre | Tipo |
|---|---|---|
| Entrada | `images` | `image` |
| Salida | `multilabel:logits` | `Tensor(B, K)`, multilabel logits |
| Salida | `multilabel:probs` | `Tensor(B, K)`, multilabel probs (opcional) |

## Arquitectura y entrenamiento

El componente principal es el encoder tysirai/FLAIR@v1, no modificado ("unchanged" según la model card), un modelo de visión-lenguaje de retina descrito en Silva-Rodriguez et al., "A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision", Medical Image Analysis 99, 103357, 2025. El encoder está congelado y expone la característica `enc:features`. Sobre esas características se ajusta una cabeza de 28 clasificadores binarios mediante regresión logística de scikit-learn, con estandarización integrada en la propia cabeza (la estandarización se plega en la cabeza). El ajuste corresponde a la receta `probe/1`, definida en `src/tysirai/packs/retina/recipes/flair-rfmid-v1.yaml`.

Detalles del ajuste: datos de entrenamiento `tysirai/RFMiD-Cls@v1`, partición train, 1.920 imágenes; partición de validación de 640 imágenes usada para elegir `C` mediante `auroc_mean` (0,9065 en validación); rejilla de regularización C = 1e-05, 0,0001, 0,001, 0,01, 0,1, 1, 10, con valor seleccionado C = 0,01; semilla 0; `max_iter` 1000; `batch_size` 32; `holdout` 0,1. Hardware de ajuste: GPU NVIDIA L4, CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.12.16. La model card indica que el ajuste no registró un commit que contenga su código y que el encoder se leyó de una copia local.

Los datos de preentrenamiento del encoder, según la model card, son los conjuntos públicos de fondo de ojo del artículo FLAIR, además de `tysirai/RFMiD-Cls@v1` y `tysirai/IDRiD-Cls@v1`. En la versión v2 no se replica el archivo de pesos: la primera carga descarga el `model.safetensors` original desde Hugging Face (mismo SHA-256) y `head.safetensors` contiene solo los tensores ausentes en el archivo original. Se requiere una versión de TysirAI posterior a v0.1.6; las versiones anteriores cargan v1.

## Capacidades

- Clasificación multilabel de imágenes de fondo de ojo en 28 etiquetas de enfermedad del conjunto RFMiD (una salida logística por etiqueta).
- Salida de logits y, opcionalmente, probabilidades por lote (tensores `(B, K)` con K = 28).
- Extracción de características reutilizables del encoder FLAIR (`enc:features`) para otras tareas de retina.
- Inferencia por lotes (`B` arbitrario según la firma `Tensor(B, K)`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades de audio; es exclusivamente un clasificador de imagen.
- No se documentan capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Investigación en clasificación retiniana: reproducción del protocolo `retina/rfmid@v1` para comparar cabezas lineales sobre características de un modelo fundacional de retina, usando logits y probabilidades por lote.
- Detección de etiquetas múltiples en fondos de ojo de investigación: el modelo devuelve 28 probabilidades independientes con las que construir un cribado preliminar de patologías en conjuntos anotados.
- Extracción de características para nuevos clasificadores: con el encoder congelado (`enc:features`) se pueden entrenar sondas lineales propias en segundos para etiquetas nuevas, evitando reentrenar el encoder completo.
- Evaluación de pipelines de visión médica: servir como referencia de precisión numérica mediante el conjunto de fidelidad declarado (atol 0,01 en logits, 0,001 en probabilidades) al portar el modelo a otros runtimes.
- Docencia y prototipado de modelos multimodales de imagen médica: ejemplo completo de cómo convertir un encoder fundacional en un clasificador multilabel multiclasificador con regularización seleccionada en validación.
- Verificación de conformidad de licencias en entornos corporativos: al ser Apache-2.0 en código y pesos (con datos CC-BY-4.0), el artefacto es fácil de auditar dentro de procesos de revisión legal para proyectos de investigación.

## Benchmarks y rendimiento

| Conjunto / protocolo | Metrica | Valor | Notas |
|---|---|---|---|
| RFMiD, split de test (`retina/rfmid@v1`) | AUROC medio | 0,896 (IC 95 %: 0,872 a 0,921) | Con solapamiento con el preentrenamiento del encoder |
| RFMiD, split de validación (`tysirai/RFMiD-Cls@v1`, 640 filas) | `auroc_mean` | 0,9065 | Valor usado para seleccionar C = 0,01 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a un clasificador de imagen. La propia model card advierte de que el encoder se preentrenó con las imágenes de RFMiD, incluida la partición de test, por lo que las métricas no son comparables a las de un modelo que no haya visto esas imágenes.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no declara el número de parámetros y el recuento del repositorio está sin verificar; no debe inferirse a partir de los 0,1 GB del repositorio.
- GPU recomendadas: no disponibles. El ajuste de la cabeza se realizó en una NVIDIA L4 con CUDA 13.0, pero no se documentan requisitos de inferencia.
- Cabeza lineal: es un conjunto de 28 regresiones logísticas sobre características estandarizadas; su coste es despreciable frente al encoder y puede ejecutarse en CPU una vez extraídas las características.
- Opciones de despliegue: la vía documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/FLAIR-RFMiD@v2")`), requiriendo una versión posterior a v0.1.6. No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de modelos comparables de la misma tarea (clasificación multilabel sobre RFMiD) ni sus especificaciones.

## Limitaciones y advertencias

- Fuga de datos en la evaluación: el encoder se preentrenó con las imágenes de RFMiD, incluida la partición de test, de modo que el AUROC de 0,896 no es representativo de un modelo que nunca haya visto esas imágenes.
- Uso exclusivamente de investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para decisiones clínicas.
- Cabeza entrenada con solo 1.920 imágenes: la sonda lineal se ajusta sobre la partición oficial de entrenamiento de RFMiD, por lo que las etiquetas poco frecuentes tendrán estimaciones poco fiables y mayor riesgo de error.
- El ajuste no registró un commit con su código y el encoder se leyó de una copia local, lo que limita la trazabilidad exacta de la receta ejecutada.
- Requisito de versión: v2 no incluye copia de los pesos del encoder y necesita una versión de TysirAI posterior a v0.1.6; versiones antiguas cargan v1.
- Licencias de datos: aunque el código y los pesos son Apache-2.0, los datos de entrenamiento son de varios orígenes (conjuntos públicos del artículo FLAIR) y RFMiD es CC-BY-4.0, lo que exige atribución si se redistribuyen derivados de datos.
- Idiomas y sesgos de población: no se declara información sobre composición demográfica de los conjuntos ni sobre sesgos por edad, etnia o tipo de retinógrafo, lo que impide valorar la generalización fuera de la distribución de RFMiD.
- La salida es puramente de clasificación: no genera texto, no explica predicciones y no ofrece incertidumbre más allá de las probabilidades por etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/FLAIR-RFMiD
- Encoder original: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
- Código original de FLAIR: https://github.com/jusiro/FLAIR
- Receta de ajuste `flair-rfmid-v1.yaml`: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/flair-rfmid-v1.yaml
- Artículo de referencia: Silva-Rodriguez et al., "A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision", Medical Image Analysis 99, 103357, 2025
