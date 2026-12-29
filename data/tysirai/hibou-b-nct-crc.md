# tysirai/Hibou-B-NCT-CRC

## Resumen

Hibou-B-NCT-CRC es un clasificador multiclase de tejido histopatológico de colon publicado por TysirAI sobre el encoder fundacional Hibou-B, un Vision Transformer para patología de HistAI (paper arXiv:2406.05074). El modelo toma recortes (parches) RGB de imagen de patología y devuelve logits, probabilidades y etiqueta entre las nueve clases de tejido del conjunto NCT-CRC-HE (tejido adiposo, fondo, mucosidad, músculo liso, estroma normal, células cancerosas, tejido linfático, debridement y tejido asociado a tumores).

Técnicamente no es un modelo entrenado de cero: es un probe lineal (regresión logística de scikit-learn sobre características estandarizadas) ajustado sobre el encoder Hibou-B congelado y publicado como grafo `hosted` de la librería `tysirai`. Los pesos del encoder no se copian en el repositorio: el grafo los carga desde `histai/hibou-b` en el commit `7fdc8cce` verificando su SHA-256, y el repositorio de Hibou-B está con acceso restringido en el Hub.

Su relevancia radica en que alcanza un 95,11 % de accuracy y un 93,69 % de balanced accuracy en el conjunto de test CRC-VAL-HE-7K con un coste de entrenamiento mínimo (una GPU AMD Radeon RX 7900 XTX, 100.000 parches), lo que lo convierte en una referencia ligera y reproducible para tareas de clasificación de tejido en investigación patológica. Está marcado explícitamente como uso de investigación, no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (encoder Hibou-B) con cabeza de clasificación lineal (regresión logística) |
| Parametros totales | no disponible (el recuento de parámetros de la model card no está verificado; el repo aloja solo la cabeza lineal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes por parche) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de imagen, 9 clases de tejido) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors`, cabeza lineal; encoder externo en `histai/hibou-b`) |

## Arquitectura y entrenamiento

El modelo combina un encoder ViT fundacional para patología (Hibou-B, de HistAI) con una cabeza lineal. El entrenamiento consistió en extraer las características `enc:features` del encoder congelado sobre NCT-CRC-HE-100K (100.000 parches, split de train de `tysirai/NCT-CRC-HE-Cls@v1`) y ajustar una regresión logística con estandarización de características integrada en la cabeza. Se exploró la regularización con C ∈ {0,001; 0,01; 0,1; 1; 10}, seleccionando C = 0,1 mediante balanced accuracy sobre un holdout del 10 % (10.000 filas, balanced accuracy 0,9970), con semilla 0, `max_iter` 1000 y batch size 64.

El ajuste se realizó con PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0 sobre una GPU AMD Radeon RX 7900 XTX. No hubo RLHF, DPO ni ajuste del encoder; los datos de preentrenamiento de Hibou-B no se detallan en la ficha (slides no divulgados de HistAI). La receta completa del probe (`probe/1`) está publicada en el repositorio de TysirAI. El grafo incluye criterios de fidelidad numérica frente a la referencia: `cls:logits` con atol 0,05 y `cls:probs` con atol 0,01.

## Capacidades

- Clasificación multiclase de parches de histopatología de colon en 9 clases de tejido (NCT-CRC-HE).
- Salida de logits (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha (`cls:label`, int64).
- Extracción de características del encoder subyacente Hibou-B para entrenar nuevos probes o modelos aguas abajo.
- Procesamiento por lotes: entradas de forma (B, 3, H, W) y salidas con dimensión de batch.
- Integración mediante la librería `tysirai` con carga remota de pesos (`hf://tysirai/Hibou-B-NCT-CRC@v1`).
- Verificación de integridad del encoder externo mediante SHA-256 en tiempo de carga.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión general: es exclusivamente un clasificador de imagen de dominio patológico.

## Casos de uso

- Investigación en patología computacional: clasificar miles de parches de NCT-CRC-HE con un modelo ligero (solo cabe una cabeza lineal) para estudios comparativos de representaciones fundacionales.
- Benchmarking de encoders de patología: usar el probe como referencia reproducible en tablas comparativas de modelos fundacionales sobre el protocolo `histo/crc@v1`.
- Construcción de mapas de tejido en portaobjetos completos: procesar parches en lote (B, 3, H, W) y recomponer un mapa espacial de las 9 clases de tejido como etapa intermedia en pipelines de análisis de muestras de colon.
- Filtrado de calidad de datasets: etiquetar automáticamente parches que correspondan a fondo, mucosidad o debridement para depurar colecciones de entrenamiento.
- Prototipado docente o de validación de métodos: ilustrar el paradigma de linear probing sobre un ViT fundacional con un coste de entrenamiento bajo (una GPU de consumo, 100.000 muestras).
- Generación de etiquetas débiles para entrenamiento posterior: producir probabilidades/top-k sobre grandes repositorios de parches sin anotar y seleccionar los más fiables para revisión.
- Integración en servicios de investigación mediante la librería `tysirai` y su interfaz de grafo (entrada `images`, salidas `cls:*`), siempre que se cuente con token de Hugging Face para el encoder con acceso restringido.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (`verified: false`), protocolo `histo/crc@v1`, run `2e340f93f8b5be43` de la tabla `2026.2`:

| Dataset | Metrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (test, NCT-CRC-HE-Cls v1) | Accuracy | 95,11 % |
| CRC-VAL-HE-7K (test) | Balanced accuracy | 93,69 % (intervalo 95 %: 93,0–94,3 %) |
| CRC-VAL-HE-7K (test) | Macro F1 | 93,46 % |
| histo/crc@v1 average (tabla 2026.2) | Accuracy / Balanced accuracy / Macro F1 | 95,11 / 93,69 / 93,46 % |
| Holdout interno del 10 % de NCT-CRC-HE-100K | Balanced accuracy | 0,9970 (selección de C) |

No se han publicado resultados de benchmarks en la información disponible para las métricas restantes ni comparativas declaradas por el autor.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El tamaño del repo es 0,0 GB porque solo aloja la cabeza lineal; el encoder Hibou-B se descarga aparte y su huella de memoria no está indicada en la ficha (el recuento de parámetros no está verificado y no debe inferirse de los pesos).
- El entrenamiento del probe se realizó con una AMD Radeon RX 7900 XTX, PyTorch 2.9.1+rocm7.2.1 y Python 3.12.0, con batch size 64 y encoder congelado.
- GPU recomendadas: no disponibles en la información proporcionada. El ajuste de una regresión logística sobre características de 100.000 parches es ligero, pero la extracción de características requiere ejecutar el encoder, cuyo coste de VRAM no se detalla.
- Encoder accesible en Hugging Face con acceso restringido: requiere aceptar los términos en el Hub y configurar un token de Hugging Face.
- Opciones de despliegue: carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/Hibou-B-NCT-CRC@v1")`); no se indican soportes de vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput: no disponibles.
- Tolerancias de fidelidad del grafo: `cls:logits` atol 0,05; `cls:probs` atol 0,01.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Metricas declaradas (CRC-VAL-HE-7K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Hibou-B-NCT-CRC | Clasificador probe lineal sobre ViT patológico | Cabeza lineal; encoder Hibou-B no contabilizado | Accuracy 95,11 %, balanced accuracy 93,69 %, macro F1 93,46 % | Apache-2.0 | Hugging Face (encoder con acceso restringido) |
| histai/hibou-b | Encoder fundacional ViT para patología | no disponible en la información proporcionada | No publicado en esta ficha | Apache-2.0 | Hugging Face, acceso restringido |
| Otras alternativas (p. ej. otros encoders de patología probados sobre NCT-CRC-HE) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de tabla comparativa oficial del autor; la única referencia de comparación es la tabla `tysirai/Histopathology-CRC-Leaderboard-results` (revisión 2026.2), cuyos demás resultados no figuran en la información disponible.

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para decisiones clínicas ni diagnóstico.
- El repositorio aloja solo la cabeza lineal; el encoder Hibou-B vive en `histai/hibou-b` con acceso restringido (requiere aceptar términos y disponer de token de Hugging Face). Si ese repositorio cambia, se retira o cambia de licencia, el modelo deja de ser operativo.
- Integridad dependiente del commit: el grafo fija el commit `7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c` y verifica su SHA-256; cualquier discrepancia impedirá la carga.
- Métricas no verificadas: todos los resultados de la model-index están marcados con `verified: false`.
- Dominio estrecho: clasificación de 9 clases de tejido de colon a nivel de parche; no generaliza a otras anatomías, otras modalidades ni a nivel de portaobjetos completo sin agregación posterior.
- Sesgos: no disponibles; los datos de preentrenamiento del encoder no se divulgan (slides no divulgados de HistAI), por lo que no puede evaluarse su representatividad.
- La cabeza se ajustó con una única semilla (0) y un holdout interno del 10 % para elegir C; la incertidumbre reportada en test es un intervalo del 95 % de 93,0–94,3 % en balanced accuracy, que debe tenerse en cuenta al comparar con otros modelos.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en clases poco representadas o tejidos ambiguos; el balanced accuracy (93,69 %) es inferior al accuracy (95,11 %), lo que indica desequilibrio entre clases.
- Licencias: código y pesos Apache-2.0; datos de entrenamiento CC-BY-4.0. La licencia del encoder externo es Apache-2.0 según la ficha, pero su acceso está condicionado a los términos del Hub.
- No se proporcionan datos de latencia, throughput ni requisitos de VRAM; deben medirse antes de desplegar en producción o entornos con restricciones de memoria.
- La ficha advierte de que el ejemplo de código es un ejemplo de software y su salida no constituye un diagnóstico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-B-NCT-CRC
- Encoder base: https://huggingface.co/histai/hibou-b
- Paper Hibou (arXiv:2406.05074): https://arxiv.org/abs/2406.05074
- Código original Hibou: https://github.com/HistAI/hibou
- Dataset NCT-CRC-HE (clasificación): https://huggingface.co/datasets/tysirai/NCT-CRC-HE-Cls
- Tabla de resultados CRC histopatología: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Receta del probe: https://github.com/tysirai/tysirai/blob/f18ccbf9986c298b134c1101a23945bb045215d2/src/tysirai/packs/histo/recipes/hibou-b-crc-v1.yaml
- Ejemplos y muestra de imagen: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
