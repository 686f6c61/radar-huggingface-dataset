# tysirai/Hibou-L-NCT-CRC

## Resumen

Hibou-L-NCT-CRC es un modelo de clasificación de imágenes histopatológicas en nueve clases de tejido, publicado por TysirAI con identificador `tysirai/Hibou-L-NCT-CRC`. No es un modelo entrenado desde cero: reutiliza como extractor de características el encoder de Hibou-L (familia de Vision Transformers fundacionales para patología de HistAI, arXiv:2406.05074) y le añade una cabeza lineal de regresión logística ajustada sobre 100.000 parches del conjunto NCT-CRC-HE-100K.

El modelo resuelve la tarea de clasificación multiclase de tejido colorrectal (medical/classification/multiclass) sobre parches de imagen, y su relevancia radica en que demuestra que un probe lineal sobre features congeladas de un ViT patológico grande alcanza un 94,18 % de accuracy y un 92,69 % de balanced accuracy en CRC-VAL-HE-7K, con un coste de entrenamiento mínimo y sin reentrenar el encoder.

El repositorio publica únicamente los pesos de la cabeza lineal; los pesos del encoder se cargan en tiempo de ejecución desde `histai/hibou-L` en un commit fijado y verificado por SHA-256, con licencia Apache-2.0 para código y pesos y CC-BY-4.0 para los datos de entrenamiento. El modelo se declara de uso exclusivamente investigador y no apto para diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (encoder Hibou-L congelado) más cabeza lineal de regresión logística multiclase |
| Parámetros totales | No disponible. El recuento de parámetros no está verificado y el repositorio (0,0 GB) solo contiene la cabeza lineal; el tamaño del encoder no se infiere de los pesos |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (clasificación de imagen; entrada de tipo `image`, tensor `(B, 3, H, W)`) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | Código y pesos: Apache-2.0; datos de entrenamiento: CC-BY-4.0 |
| Formato de pesos | safetensors (encoder externo `histai/hibou-L` en `model.safetensors`, SHA-256 verificado; el repo aloja solo la cabeza) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder Hibou-L, Vision Transformer de la familia Hibou para patología (Nechaev et al., arXiv:2406.05074), con una cabeza de clasificación lineal. El encoder se mantiene congelado y se toman sus features `enc:features` como entrada de una regresión logística de scikit-learn ajustada sobre features estandarizadas, con la estandarización plegada dentro de la cabeza. La interfaz expone las salidas `cls:logits` (Tensor(B, C)), `cls:probs` (opcional) y `cls:label` (int64, opcional) para las nueve clases de tejido de NCT-CRC-HE.

El entrenamiento corresponde a la receta `probe/1` (fichero `hibou-l-crc-v1.yaml`): 100.000 filas de `tysirai/NCT-CRC-HE-Cls@v1` (split train), regularización C seleccionada entre 0,001, 0,01, 0,1, 1 y 10 maximizando balanced accuracy sobre un holdout del 10 % (10.000 filas, balanced accuracy 0,9977), `max_iter` 1000, `seed` 0 y `batch_size` 64. El ajuste se ejecutó en una GPU AMD Radeon RX 7900 XTX con PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0. No se documenta uso de RLHF, DPO ni preentrenamiento adicional por parte de TysirAI: los datos de preentrenamiento del encoder son diapositivas de histai/hibou-L no divulgadas.

## Capacidades

- Clasificación multiclase de imagen histopatológica en nueve clases de tejido colorrectal (protocolo NCT-CRC-HE / `histo/crc@v1`).
- Extracción de features de parches mediante el encoder congelado Hibou-L (salida `enc:features`, reutilizable para otros probes).
- Salidas listas para producción: logits, probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`).
- Carga verificada por integridad: el grafo descarga `model.safetensors` de `histai/hibou-L` en el commit `31a3b9fe` y comprueba su SHA-256.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Clasificación de parches de tejido en pipelines de investigación patológica: el modelo recibe lotes de imágenes `(B, 3, H, W)` y devuelve clases y probabilidades, lo que permite etiquetar tiled patches de preparaciones H&E de forma automatizada.
- Benchmarking de encoders patológicos: al exponer `enc:features` con un probe lineal de referencia, sirve para comparar futuras versiones de Hibou u otros ViT sobre la misma partición CRC-VAL-HE-7K.
- Control de calidad de datasets: aplicar el clasificador sobre conjuntos propios para detectar parches con etiquetas inconsistentes respecto a las nueve clases de NCT-CRC-HE antes de entrenar modelos.
- Prototipado rápido de cabezas de clasificación: el flujo de congela-encoder-y-ajusta-cabeza se replica con `tysirai.load` y permite sustituir la cabeza por otra tarea sin tocar el encoder.
- Selección de muestras para anotación humana: ordenar por probabilidad de clase y priorizar los parches de menor confianza, dado que el modelo ofrece `cls:probs`.
- Verificación de reproducibilidad y fidelidad: la model card fija tolerancias de fidelidad (`cls:logits` atol 0,05 y rtol 0; `cls:probs` atol 0,01 y rtol 0), útil en tests de regresión de despliegues.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre CRC-VAL-HE-7K, split test, protocolo `histo/crc@v1`, run `b4e55497b208ae69` del board `histo-crc@v1` (revisión 2026.2). Los valores de la entrada "histo/crc@v1 average" coinciden con los de CRC-VAL-HE-7K.

| Dataset | Métrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (test) | accuracy | 94,18 |
| CRC-VAL-HE-7K (test) | balanced accuracy | 92,69 (intervalo 95 %: 0,920 a 0,933) |
| CRC-VAL-HE-7K (test) | F1 macro | 92,23 |
| histo/crc@v1 average | accuracy | 94,18 |
| histo/crc@v1 average | balanced accuracy | 92,69 |
| histo/crc@v1 average | F1 macro | 92,23 |

Validación interna usada para elegir C: balanced accuracy 0,9977 sobre 10.000 filas de holdout del propio conjunto de entrenamiento. No se han publicado en la información disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no aloja el encoder y no se infiere tamaño a partir del recuento de parámetros no verificado; el peso real en memoria depende de `histai/hibou-L` (formato safetensors) y del tamaño de lote y resolución de los parches.
- GPU recomendadas: no disponible de forma específica. El ajuste de la cabeza se realizó en una AMD Radeon RX 7900 XTX con ROCm 7.2.1, lo que confirma viabilidad en GPU de consumo para el entrenamiento del probe; no hay datos de inferencia en A100, H100 ni RTX 4090.
- Cabeza lineal: al ser una regresión logística sobre features estandarizadas, su huella en memoria es despreciable frente al encoder.
- Opciones de despliegue: carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/Hibou-L-NCT-CRC@v1")`), con necesidad de aceptar los términos del repositorio gated `histai/hibou-L` y configurar un token de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en CRC-VAL-HE-7K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/Hibou-L-NCT-CRC | Encoder Hibou-L congelado + cabeza logística | No disponible (solo cabeza en el repo) | No aplica | accuracy 94,18; balanced accuracy 92,69; F1 macro 92,23 | Apache-2.0 (código y pesos); datos CC-BY-4.0 | Hub, requiere token por encoder gated |
| histai/hibou-L | Vision Transformer fundacional de patología | No disponible en la información | No aplica | No disponible como clasificador NCT-CRC | Apache-2.0 | Hub, repo gated |
| Otros clasificadores de NCT-CRC-HE | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de otros modelos sobre la misma partición para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explícitamente "Research use only; not for diagnosis"; el ejemplo de código aclara que la salida no constituye un diagnóstico.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de falsos positivos y negativos en la clasificación de tejido; el balanced accuracy de 92,69 frente a un accuracy de 94,18 indica desequilibrio entre clases.
- Sesgos: los datos de preentrenamiento del encoder no se divulgan ("undisclosed pretraining slides"), por lo que no se puede auditar su composición; el entrenamiento de la cabeza usa un único conjunto (NCT-CRC-HE-100K) y una única semilla (0).
- Dependencia externa: el repositorio no contiene los pesos del encoder; su descarga exige aceptar los términos de `histai/hibou-L` y disponer de token de Hugging Face. Un cambio de políticas o de disponibilidad de ese repositorio rompe la carga.
- Reproducibilidad del ajuste: la model card indica que la ejecución no registró el commit que contiene el código de ajuste y que el encoder se leyó de una copia local.
- Métricas no verificadas: los resultados de benchmark figuran con `verified: false` y proceden de un board gestionado por el propio autor.
- Idiomas y contexto: no aplicables; el modelo no procesa texto ni tiene ventana de contexto.
- No hay información sobre cuantizaciones, latencia ni rendimiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/Hibou-L-NCT-CRC
- Encoder base (gated): https://huggingface.co/histai/hibou-L
- Pesos del encoder en commit fijado: https://huggingface.co/histai/hibou-L/resolve/31a3b9fee16554c8552cb643d311733bce8faf7c/model.safetensors
- Paper Hibou: https://arxiv.org/abs/2406.05074
- Código original de Hibou: https://github.com/HistAI/hibou
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- README del ejemplo y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/hibou-l-crc-v1.yaml
