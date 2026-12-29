# tysirai/Prov-GigaPath-NCT-CRC

## Resumen

Prov-GigaPath-NCT-CRC es un clasificador de tejido histopatológico de colon y recto publicado por TysirAI (autor del Hub: tysirai) el 21 de diciembre de 2026. No es un modelo entrenado desde cero: combina el encoder congelado Prov-GigaPath (Xu et al., Nature 2024), un modelo fundacional de patología digital, con una cabeza lineal de regresión logística de scikit-learn ajustada sobre 100.000 parches de NCT-CRC-HE-100K para predecir nueve clases de tejido.

El paquete se distribuye como modelo "hosted" de la librería tysirai: el repositorio solo contiene la cabeza lineal y el grafo de ejecución descarga los pesos del encoder desde `prov-gigapath/prov-gigapath` (commit `64f9e26c`) verificando su SHA-256. El repositorio ocupa 0,0 GB y las descargas registradas son 651.

Su relevancia práctica es la de una línea base reproducible y ligera para clasificación de parches en CRC: declara un 96,75 % de accuracy y un 95,75 % de balanced accuracy sobre el conjunto de test CRC-VAL-HE-7K, con licencia Apache-2.0 y uso explícitamente restringido a investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Prov-GigaPath congelado (extracción de características `enc:features`) más cabeza lineal de regresión logística estandarizada |
| Parametros totales | No disponible (los parámetros del encoder no se detallan en la información proporcionada; el repo solo aloja la cabeza) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no gestiona contexto textual) |
| Tipos de cuantizacion | No disponible (formato de pesos PyTorch binario; sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible (tarea de clasificación de imagen, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors en el repo del modelo (solo cabeza); `pytorch_model.bin` del encoder externo `prov-gigapath/prov-gigapath` |
| Tarea | `medical/classification/multiclass` / `image-classification` |
| Número de clases | 9 (clases de tejido de NCT-CRC-HE) |
| Entrada | Imagen RGB, tensor (B, 3, H, W) |
| Salidas | `cls:logits` (B, C); `cls:probs` y `cls:label` opcionales |
| Librería | tysirai |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de *linear probing* sobre un modelo fundacional de patología. El encoder Prov-GigaPath se carga sin modificar desde su repositorio (commit `64f9e26c15019f2d4f6d9113c6822f88bb16b01b`) y se mantiene congelado. Sobre sus características (`enc:features`) se ajusta una regresión logística de scikit-learn con estandarización de características absorbida en la cabeza, con `C = 0.01` y `max_iter = 1000`.

El ajuste se realizó con la receta `probe/1` sobre el split de entrenamiento de `tysirai/NCT-CRC-HE-Cls@v1` (100.000 filas, 9 clases). El hiperparámetro C se eligió entre {0.001, 0.01, 0.1, 1, 10} evaluando `balanced_accuracy` sobre un 10 % de holdout del entrenamiento (10.000 filas, balanced accuracy 0,9974). Semilla 0. El ajuste se ejecutó en una GPU AMD Radeon RX 7900 XTX con PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0.

No consta entrenamiento del encoder ni fine-tuning: los datos de preentrenamiento del backbone son los slides no divulgados de Prov-GigaPath. No hay RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Clasificación multiclase de parches histopatológicos de colon y recto en 9 clases de tejido de NCT-CRC-HE.
- Extracción de puntuaciones y probabilidades por clase (`cls:logits`, `cls:probs`) y etiqueta predicha (`cls:label`) por lote de imágenes.
- Procesamiento por lotes de tensores RGB de forma (B, 3, H, W).
- Integración en pipelines Python mediante `tysirai.load("hf://tysirai/Prov-GigaPath-NCT-CRC@v1")`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni modo de pensamiento.

## Casos de uso

- Investigación en patología computacional: clasificar parches de tejido colorrectal de cohortes de estudio con una línea base reproducible y sin entrenamiento adicional, gracias a la cabeza lineal ya ajustada y a la licencia Apache-2.0.
- Benchmarking de encoders histopatológicos: usar la métrica declarada sobre CRC-VAL-HE-7K (accuracy 96,75 %) como referencia para comparar nuevos backbones o estrategias de fine-tuning.
- Preetiquetado de grandes volúmenes de parches: aplicar el modelo con el encoder congelado y lotes (B, 3, H, W) para generar etiquetas preliminares que después revisa un patólogo en un estudio.
- Selección de candidatos para análisis: filtrar parches de mucosa, estroma, grasa o tumor en pipelines de investigación para priorizar qué zonas de un slide revisar primero.
- Docencia y formación en informática médica: ilustrar un flujo completo de *linear probing* sobre un modelo fundacional de patología, con la receta `probe/1` y la configuración documentada.
- Evaluación de conformidad de despliegue: emplear la tabla de fidelidad (`cls:logits` atol 0,05; `cls:probs` atol 0,01) para validar que una exportación propia del modelo reproduce las salidas esperadas antes de integrarla.
- Auditoría de sesgos por clase: al exponer `cls:probs` por clase, permite analizar curvas ROC o matrices de confusión por tipo de tejido en conjuntos de test propios.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`), sobre el conjunto de test CRC-VAL-HE-7K (protocolo `histo/crc@v1`, run `ac81e26e92c5143c`, tablero TysirAI histo-crc 2026.2):

| Conjunto | Métrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (test, v1) | Accuracy | 96,75 |
| CRC-VAL-HE-7K (test, v1) | Balanced accuracy | 95,75 |
| CRC-VAL-HE-7K (test, v1) | F1 macro | 95,44 |
| histo/crc@v1 average (revisión 2026.2) | Accuracy (media) | 96,75 |
| histo/crc@v1 average (revisión 2026.2) | Balanced accuracy (media) | 95,75 |
| histo/crc@v1 average (revisión 2026.2) | F1 macro (media) | 95,44 |

La model card añade el intervalo del 95 % para balanced accuracy en CRC-VAL-HE-7K: 0,952 a 0,963. El holdout interno del 10 % del entrenamiento (10.000 filas) alcanzó balanced accuracy 0,9974 al seleccionar C.

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos de la misma tarea.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. El repositorio declara 0,0 GB porque solo contiene la cabeza lineal; el consumo real depende del encoder externo Prov-GigaPath, cuyo tamaño no se detalla.
- GPU recomendadas: el ajuste se ejecutó en una AMD Radeon RX 7900 XTX con ROCm 7.2.1; no se especifican requisitos mínimos de GPU para inferencia.
- Cabeza lineal: es un modelo de regresión logística de 9 clases, por lo que su huella de memoria es despreciable frente al encoder.
- Despliegue: vía librería `tysirai` (carga del grafo y descarga verificada por SHA-256 del encoder). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Requisito de acceso: el repositorio `prov-gigapath/prov-gigapath` está restringido (gated), por lo que es necesario aceptar sus términos en el Hub y configurar un token de Hugging Face para que el grafo pueda descargar `pytorch_model.bin`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en CRC-VAL-HE-7K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/Prov-GigaPath-NCT-CRC | Clasificador de parches (encoder congelado + cabeza lineal) | Encoder no detallado; cabeza lineal de 9 clases | No aplica (imagen) | Accuracy 96,75 / balanced accuracy 95,75 / F1 macro 95,44 (declarado por el autor) | Apache-2.0 (código y pesos); datos CC-BY-4.0 | Hub de Hugging Face, requiere token para el encoder externo (gated) |
| prov-gigapath/prov-gigapath | Modelo fundacional de patología (encoder) | No disponible en la información proporcionada | No aplica (imagen) | No disponible | Apache-2.0 | Hub de Hugging Face (gated) |
| Otros clasificadores de NCT-CRC-HE | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de terceros para una comparativa cuantitativa.

## Limitaciones y advertencias

- Uso en investigación exclusivamente: la model card indica "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico ni para decisiones sobre pacientes.
- Estado no verificado: las métricas de benchmarks están marcadas como `verified: false` y provienen del tablero propio del autor (TysirAI histo-crc board 2026.2, run `ac81e26e92c5143c`).
- Dependencia de un repositorio externo restringido: el encoder no se aloja en este repositorio; sin aceptar los términos de `prov-gigapath/prov-gigapath` y sin token de Hugging Face, el modelo no puede ejecutarse.
- Reproducibilidad parcial: la model card señala que el ajuste no registró un commit que contenga su código y que el encoder se leyó de una copia local; la receta referenciada apunta a la versión publicada.
- Vulnerabilidad a cambios y desviaciones numéricas: la fidelidad declarada tolera atol 0,05 en logits y 0,01 en probabilidades; diferencias de versión de PyTorch, hardware o precisión pueden producir desviaciones dentro o fuera de esos márgenes.
- Alcance restringido de dominio: está ajustado a 9 clases de tejido de NCT-CRC-HE a partir de parches de 100.000 filas; su comportamiento fuera de esa distribución (otras tinciones, otros órganos, escáneres distintos) no está documentado.
- Sesgos: no se documentan análisis de sesgo por clase, centro de origen ni subgrupos demográficos; el reparto de clases del conjunto de entrenamiento no se detalla.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí el riesgo de clasificación errónea fuera de dominio, que debe tratarse como cualquier salida de modelo estadístico.
- Idiomas: no aplica; el modelo no procesa texto.
- Etiquetas de licencia diferenciadas: código y pesos Apache-2.0, datos de entrenamiento CC-BY-4.0; cualquier redistribución de derivados debe respetar ambas condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Prov-GigaPath-NCT-CRC
- Encoder base (repositorio externo, gated): https://huggingface.co/prov-gigapath/prov-gigapath
- Pesos del encoder (commit `64f9e26c15019f2d4f6d9113c6822f88bb16b01b`): https://huggingface.co/prov-gigapath/prov-gigapath/resolve/64f9e26c15019f2d4f6d9113c6822f88bb16b01b/pytorch_model.bin
- Código original de Prov-GigaPath: https://github.com/prov-gigapath/prov-gigapath
- Artículo: Xu et al., A whole-slide foundation model for digital pathology from real-world data, Nature 2024
- Tablero de resultados CRC: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/tysirai/NCT-CRC-HE-Cls
- Receta de ajuste (`gigapath-crc-v1.yaml`): https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/gigapath-crc-v1.yaml
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- Notas de licencia de los ejemplos: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
