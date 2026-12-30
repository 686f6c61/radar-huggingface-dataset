# RhizomeResearch/libreyolo26-m-cls

## Resumen

`libreyolo26-m-cls` es una conversión a JAX/Equinox, publicada por RhizomeResearch, de los pesos de clasificación de imágenes LibreYOLO26m (`LibreYOLO/LibreYOLO26m-cls`). Forma parte de Meristax, una biblioteca de modelos multimodales escrita en JAX y Equinox, y su propósito es ofrecer el clasificador de ImageNet de la familia LibreYOLO26 en un formato nativo de ese ecosistema, con pesos en safetensors y sin dependencia de PyTorch en tiempo de inferencia.

El modelo emplea una columna vertebral HGNetv2 con una cabeza específica de clasificación, y acepta entradas RGB de 3 × 224 × 224 píxeles normalizadas según ImageNet. Cuenta con 7.590.240 parámetros (aproximadamente 30,4 MB de pesos) y se distribuye bajo licencia Apache 2.0, heredada del proyecto original.

Su relevancia es acotada pero clara: cubre el caso de uso de clasificación de imágenes en pipelines JAX, donde hasta ahora había que recurrir a implementaciones en PyTorch. La conversión preserva las estadísticas de lote sin fusionar y las ramas auxiliares entrenables, y el autor documenta una validación numérica frente a la implementación original con un error absoluto máximo de 1,53e-05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetv2 (backbone) con cabeza de clasificación; familia LibreYOLO26 |
| Parametros totales | 7.590.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 3 × 224 × 224) |
| Tipos de cuantizacion | no disponible (pesos en float32; la carga admite `dtype=`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

LibreYOLO26 combina un backbone HGNetv2 con cabezas específicas por tarea. En las tareas densas (detección, segmentación de instancias, pose, detección orientada DOTA) emplea un cuello CSP-PAFPN y NMS por clase; la variante `-cls` aquí publicada corresponde a clasificación sobre ImageNet. La familia completa incluye además pretraining en Objects365. Esta conversión concreta traslada los pesos al layout de parámetros de JAX/Equinox y los almacena en safetensors, conservando las estadísticas de lote sin fusionar y las ramas auxiliares entrenables del checkpoint original.

Los detalles de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO u otras técnicas de ajuste) no están disponibles en la información proporcionada. Sí se documenta la procedencia exacta: checkpoint `LibreYOLO26m-cls.pt` de la revisión `35c1af9c9ba0138a63176230e72d10a27b802781` del repositorio upstream, con SHA-256 `65f99367c3786e41a847f86915a15d896891044e4f53468ad61fbe72b27bd54d`. La validación frente a la implementación original reporta un error absoluto máximo de 1,53e-05 y un error absoluto medio de 4,66e-06, e incluye en `config.json` un registro con replay en doble precisión de la cabeza sin fusionar y las diferencias en float32 junto con la deriva de fusión de PyTorch.

## Capacidades

- Clasificación de imágenes RGB de 224 × 224 píxeles normalizadas según ImageNet, con salida de predicciones por clase.
- Preprocesado integrado mediante `model.preprocessing.preprocess(rgb)`, que acepta arrays HWC uint8 en RGB.
- Inferencia en JAX/Equinox con carga directa a otra precisión o acelerador mediante los argumentos `dtype=` y `device=`.
- Procesamiento de un ejemplo sin lote por llamada; el batching se realiza con `jax.vmap`.
- Verificación de integridad de cada fichero descargado mediante SHA-256 durante la carga.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multimodalidad de texto o audio.

## Casos de uso

- Clasificación de imágenes en pipelines JAX: el modelo se integra directamente en código JAX/Equinox existente sin introducir PyTorch como dependencia, lo que simplifica el despliegue en entornos donde el stack es exclusivamente JAX.
- Etiquetado automático de datasets: con 7,6 millones de parámetros y entradas de 224 × 224, puede preetiquetar grandes volúmenes de imágenes ImageNet-like antes de una revisión humana, usando `jax.vmap` para procesar lotes en paralelo.
- Filtrado y moderación de contenido visual: como clasificador rápido sobre categorías predefinidas, es adecuado para triaje previo en sistemas de subida de imágenes donde la latencia importa más que la precisión máxima.
- Clasificación en el borde o en CPU: el tamaño reducido de los pesos (30,4 MB) permite ejecutarlo en dispositivos con recursos limitados, incluyendo portátiles y placas embebidas con JAX en CPU.
- Componente base para fine-tuning: al conservar las ramas auxiliares entrenables y las estadísticas de lote sin fusionar, sirve como punto de partida para ajustar el clasificador a dominios específicos (médico, industrial, satelital) con un coste de entrenamiento bajo.
- Evaluación comparativa de implementaciones: la validación numérica documentada frente a PyTorch lo convierte en una referencia útil para verificar la fidelidad de conversiones JAX de modelos de visión en proyectos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la fidelidad de la conversión: error absoluto máximo de 1,53e-05 y error absoluto medio de 4,66e-06 frente a la implementación upstream en PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (7,59 millones de parámetros, unos 30,4 MB de pesos más activaciones de 3 × 224 × 224); no se dispone de cifras medidas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte JAX es suficiente, desde una RTX 4090 hasta aceleradores de datacenter como A100 o H100, aunque ninguno es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: biblioteca Meristax sobre JAX/Equinox (`meristax.from_pretrained` o el constructor `libreyolo26_m_cls`); no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/libreyolo26-m-cls | 7,59 M | 3 × 224 × 224 | Apache 2.0 | Hugging Face (Meristax, JAX) |
| LibreYOLO/LibreYOLO26m-cls | no disponible | 3 × 224 × 224 | Apache 2.0 | Hugging Face (upstream, PyTorch) |
| Otras variantes de LibreYOLO26 (detección, segmentación, pose, DOTA) | no disponible | no disponible | Apache 2.0 | Hugging Face / GitHub |

La comparación más directa es con el modelo upstream `LibreYOLO/LibreYOLO26m-cls`, del que esta ficha es una conversión con pesos numéricamente equivalentes (error máximo 1,53e-05) pero en formato JAX/Equinox. No se dispone de datos de benchmarks ni de parámetros de modelos alternativos de clasificación de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un clasificador entrenado sobre ImageNet, es previsible que herede los sesgos de etiquetas y distribución de ese dataset, pero no se documentan análisis al respecto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en clases fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: el modelo solo procesa imágenes RGB de 224 × 224 normalizadas según ImageNet; no admite texto ni otras modalidades ni resoluciones sin preprocesado adicional.
- Restricciones de licencia: Apache 2.0 heredada de LibreYOLO26, no la licencia MIT/Apache-2.0 de Meristax; los términos pueden cambiar upstream y conviene consultar la versión vigente antes de uso comercial. Es una conversión independiente, no una release oficial de los autores originales, y no implica su respaldo.
- Caveats para producción: la API procesa un ejemplo sin lote por llamada (el batching requiere `jax.vmap`); el repositorio figura con 0 descargas y 0 likes y tamaño de repo 0.0 GB en los metadatos, lo que sugiere un artefacto recién publicado y sin validación comunitaria; no se documentan exportaciones a formatos de despliegue estándar (ONNX, GGUF) ni pruebas de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-m-cls
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26m-cls
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Biblioteca Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
