# radiant-bittensor/rad-testnet-cxr-001-5EXSyavsdmznoZKiXvHPWHwQ1WRQ666xQXhQmN7MfBskzr8h-s36-707812

## Resumen

RADiant testnet CPU V10 es un modelo de visión artificial para radiografías de tórax (chest X-ray) desarrollado por radiant-bittensor en el contexto de la red descentralizada Bittensor. Se trata de un clasificador multi-etiqueta construido sobre un backbone visual DenseNet en INT8, con cuatro salidas (tuberculosis, neumonía, silicosis y una cuarta salida heredada) y cabezas de corrección afinadas sobre características congeladas. El modelo se distribuye como pesos en safetensors y metadatos de texto, empaquetado para ejecutarse mediante ONNX Runtime en CPU.

El modelo resuelve la tarea de cribado automatizado de patologías pulmonares en radiografías de tórax, con orientación específica a investigación en testnet. Su relevancia radica en que forma parte de un esquema de competición descentralizada (Bittensor) donde los modelos se cualifican y puntúan de forma independiente, y en que documenta explícitamente métricas de desarrollo sobre datasets públicos (Sakha-TB y Kermany pneumonia) con trazabilidad de procedencia.

El modelo no declara arquitectura transformer ni parámetros LLM: es un clasificador de visión con backbone DenseNet cuantizado a INT8, requisitos de CPU (2 vCPU, 2.768 MiB de RAM, batch 5) y sin capacidad generativa de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone visual DenseNet en INT8 con readout de cuatro salidas y cabezas de corrección afinadas sobre 1.042 características congeladas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 (backbone); pesos en safetensors |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; ejecución vía ONNX Runtime (grafo ONNX construido por radiant-sdk) |

## Arquitectura y entrenamiento

El modelo emplea un backbone visual DenseNet cuantizado a INT8 que extrae 1.042 características congeladas por imagen. Sobre esas características se aplica un readout heredado de cuatro salidas y dos cabezas de corrección afinadas: una corrección TB (tuberculosis) y una corrección de neumonía, ambas ajustadas como transformaciones afines/lineales regularizadas sobre las mismas características congeladas. La salida de silicosis se describe explícitamente como un proxy morfológico no validado.

El entrenamiento y ajuste se apoyan en dos fuentes públicas. Para TB se reutiliza el desarrollo de Sakha-TB (600 imágenes de desarrollo con quality 0,807542, AUROC 0,893311, F2 0,866503) y se ajusta una corrección afín regularizada con 200 imágenes de calibración, sin reutilizar las 600 de desarrollo en el ajuste de la cabeza. Para neumonía se usa un subconjunto auditado del dataset de Kermany (400 de entrenamiento, 200 de calibración separada, 400 de holdout), con corrección lineal y punto operativo ajustados; el holdout reporta quality 0,932741, AUROC 0,966825 y F2 0,919048, aunque el autor advierte que ese holdout ya ha sido usado y debe tratarse como desarrollo en ajustes posteriores. No se documenta el número total de tokens ni composición de dataset más allá de estas cifras. La independencia de paciente y de preentrenamiento no está verificada, y los dos datasets no permiten establecer una puntuación combinada de cuatro etiquetas.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax con cuatro salidas: tuberculosis, neumonía, silicosis y una cuarta salida heredada del readout.
- Extracción de características visuales mediante backbone DenseNet en INT8.
- Inferencia en CPU con requisitos declarados de 2 vCPU, 2.768 MiB de RAM y batch 5.
- Ejecución mediante ONNX Runtime a partir de un grafo ONNX construido por radiant-sdk.
- Correcciones específicas por patología (TB y neumonía) ajustadas sobre características congeladas.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe.
- No incluye visión generativa ni modos de razonamiento (thinking).

## Casos de uso

- Cribado preliminar de tuberculosis en investigación: el modelo aplica una corrección TB afinada sobre 200 imágenes de calibración de Sakha-TB, adecuado para experimentación en pipelines de evaluación de testnet donde se compara frente a otras presentaciones.
- Evaluación comparativa en competiciones Bittensor: el bundle está pensado como envío inmutable y público para cualificación y puntuación independiente dentro de la campaña RADiant, con requisitos de CPU declarados para reproducir la inferencia.
- Detección de neumonía en radiografías pediátricas (entorno de investigación): la cabeza de neumonía se ajustó sobre un subconjunto auditado de Kermany con holdout de 400 imágenes y métricas reportadas (AUROC 0,966825), útil como línea base reproducible.
- Prototipado de clasificadores multi-etiqueta sobre características congeladas: las 1.042 características congeladas permiten ajustar cabezas lineales o afines adicionales sin reentrenar el backbone, útil para experimentos de transferencia.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con 2.768 MiB de RAM y batch 5 vía ONNX Runtime, encaja en servidores modestos o contenedores de evaluación.
- Auditoría de procedencia y reproducibilidad: el repositorio incluye provenance.json con digests de artefactos y atribución de datasets (Sakha-TB CC BY 4.0 y Kermany CC BY 4.0), lo que facilita la verificación de linaje en estudios comparativos.
- Investigación sobre proxies morfológicos: la salida de silicosis, aunque no validada, puede usarse como señal exploratoria en estudios que documenten explícitamente su carácter de proxy.

## Benchmarks y rendimiento

| Metrica | Dataset / conjunto | Valor |
|---|---|---|
| Quality | Sakha-TB desarrollo (600 imágenes) | 0,807542 |
| AUROC | Sakha-TB desarrollo (600 imágenes) | 0,893311 |
| F2 | Sakha-TB desarrollo (600 imágenes) | 0,866503 |
| Quality | Kermany pneumonia holdout (400 imágenes) | 0,932741 |
| AUROC | Kermany pneumonia holdout (400 imágenes) | 0,966825 |
| F2 | Kermany pneumonia holdout (400 imágenes) | 0,919048 |

No se han publicado resultados de benchmarks para la salida de silicosis ni para una puntuación combinada de cuatro etiquetas. El autor advierte que el holdout de Kermany ya ha sido utilizado y debe tratarse como desarrollo en ajustes posteriores, y que la independencia de paciente y preentrenamiento no está verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU.
- Requisitos declarados por el autor: 2 vCPU, 2.768 MiB de RAM, batch 5.
- GPU recomendadas: no disponibles; el bundle está orientado a CPU con ONNX Runtime.
- Cabe en GPU consumer: no disponible (no se documenta ruta GPU).
- Opciones de despliegue: ONNX Runtime con grafo ONNX construido por radiant-sdk; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RADiant testnet CPU V10 (este modelo) | Clasificador visión (DenseNet INT8) | no disponible | no aplica | AUROC 0,893311 (TB), AUROC 0,966825 (neumonía) | Apache-2.0 | Hugging Face, testnet |
| RADiant submission16 (base safetensors referenciada) | Clasificador visión | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (revisión 95cd085a...) |
| Modelos comparables de clasificación de radiografías | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación en testnet: el autor declara explícitamente que no tiene preparación clínica establecida ni puntuación de campaña garantizada.
- La salida de silicosis es un proxy morfológico no validado.
- El holdout de Kermany ya ha sido utilizado y debe tratarse como conjunto de desarrollo en ajustes posteriores, lo que invalida su uso como evaluación independiente.
- La independencia de paciente y de preentrenamiento no está verificada.
- Los dos datasets (Sakha-TB y Kermany) no permiten establecer una puntuación combinada de cuatro etiquetas.
- Riesgo de alucinación y sesgos: no documentados específicamente; al ser un clasificador, el riesgo se traslada a falsos positivos/negativos en cribado, sin análisis de sesgo publicado.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datasets de origen tienen atribución CC BY 4.0 (Sakha-TB y Kermany) y sus derechos y atribución solicitada siguen aplicando; no se redistribuyen imágenes originales.
- El runtime independiente no incluye el código fuente sin licencia del minero original.
- No se incluyen imágenes clínicas, metadatos de pacientes, wallets, credenciales de proveedor ni payloads ejecutables de checkpoint.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la falta de validación clínica y las obligaciones de atribución de los datasets deben considerarse antes de cualquier uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5EXSyavsdmznoZKiXvHPWHwQ1WRQ666xQXhQmN7MfBskzr8h-s36-707812
- Base safetensors (submission16, revisión 95cd085a0ebf0c12e35e52aa70fda82448026b7d): https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s16-8706f7
- Sakha-TB: https://imaging.cs.msu.ru/ru/research/tb/sakha-tb
- Kermany pneumonia dataset: https://data.mendeley.com/datasets/rscbjbr9sj/2
- Paper Sakha-TB (DOI): 10.1007/s10598-023-09587-0
- Dataset Kermany (DOI): 10.17632/rscbjbr9sj.2
