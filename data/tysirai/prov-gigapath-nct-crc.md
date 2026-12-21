# tysirai/Prov-GigaPath-NCT-CRC

## Resumen

Prov-GigaPath-NCT-CRC es un modelo de clasificación multiclase de tejidos histopatológicos publicado por TysirAI en el Hub de Hugging Face bajo el identificador `tysirai/Prov-GigaPath-NCT-CRC`. No es un modelo de lenguaje ni un modelo generativo: es un grafo de inferencia que combina el encoder de patología digital Prov-GigaPath (Xu et al., Nature 2024) con una cabeza lineal de clasificación ajustada sobre el conjunto NCT-CRC-HE-100K, que cubre nueve clases de tejido (tejido tumoral colorrectal, estroma, músculo liso, epitelio normal, tejido adiposo, mucina, linfocitos, necrosis y fondo). El modelo se distribuye como un paquete "hosted" que se carga mediante la librería `tysirai` y expone una interfaz de imagen a logits, probabilidades y etiqueta.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, creado y actualizado el 21 de diciembre de 2026, y cuya utilidad práctica se limita a la clasificación de parches histológicos de 224×224 píxeles procedentes de cáncer colorrectal. El valor técnico reside en que reutiliza los pesos preentrenados de Prov-GigaPath (un foundation model de patología entrenado con 1.300 millones de tiles de 256×256 extraídos de 171.189 portaobjetos completos) y añade una cabeza logística ligera entrenada sobre 100.000 parches.

El repositorio no aloja los pesos del encoder: el grafo los descarga en tiempo de carga desde `prov-gigapath/prov-gigapath` en el commit `64f9e26c` y verifica su SHA-256. El repositorio de Hugging Face solo contiene la cabeza lineal. La licencia declarada es Apache-2.0 para código y pesos, y CC-BY-4.0 para los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Prov-GigaPath congelado (vision transformer para patología digital) más cabeza lineal de regresión logística estandarizada |
| Parametros totales | No disponible (el recuento del Hub no está verificado y la model card no lo declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por parche, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de imagen, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors para la cabeza lineal; el encoder se carga desde `pytorch_model.bin` del repositorio `prov-gigapath/prov-gigapath` en el commit `64f9e26c15019f2d4f6d9113c6822f88bb16b01b` |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes de dos etapas. La primera etapa es el encoder Prov-GigaPath, un vision transformer preentrenado de forma auto-supervisada sobre 1.300 millones de tiles de 256×256 píxeles procedentes de 171.189 portaobjetos completos de patología digital del mundo real, según el artículo de Xu et al. publicado en Nature en 2024. Este encoder se mantiene congelado durante el ajuste. La segunda etapa es una cabeza de clasificación lineal implementada como regresión logística de scikit-learn sobre características estandarizadas, con la estandarización plegada dentro de la cabeza y con el hiperparámetro de regularización C = 0,01.

El ajuste se realizó sobre NCT-CRC-HE-100K (100.000 parches) y el valor de C se seleccionó maximizando la balanced accuracy sobre un 10 % de retención (holdout) de ese mismo conjunto. La receta de ajuste está documentada en el repositorio de TysirAI como `src/tysirai/packs/histo/recipes/gigapath-crc-v1.yaml` bajo el identificador `probe/1`. No se documenta en la información disponible ningún proceso de RLHF, DPO ni ajuste fino del encoder; tampoco se detalla la composición exacta de las nueve clases ni el número de parches por clase.

## Capacidades

- Clasificación multiclase de parches histológicos en nueve clases de tejido del conjunto NCT-CRC-HE: tejido tumoral colorrectal, estroma, músculo liso, epitelio normal, tejido adiposo, mucina, linfocitos, necrosis y fondo.
- Entrada de tipo imagen por lote (`images`, tensor de forma B×...), con salida de logits `cls:logits` de forma `Tensor(B, C)`.
- Salidas opcionales de probabilidades (`cls:probs`, `Tensor(B, C)`) y etiqueta predicha (`cls:label`, `Tensor(B) int64`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modo de pensamiento. Es un clasificador puro.
- No incorpora capacidades de visión generalista: está especializado en parches de patología colorrectal.

## Casos de uso

- Clasificación de parches en pipelines de investigación histopatológica: el modelo recibe lotes de parches de 224×224 extraídos de portaobjetos y devuelve la clase de tejido dominante, lo que permite construir mapas de tejido a escala de portaobjetos completo para estudiar la arquitectura del tumor colorrectal.
- Cuantificación de la proporción de tejido tumoral frente a estroma en estudios de cohorte: al clasificar cada parche de forma independiente, se puede agregar la proporción de parches tumorales por portaobjetos como variable cuantitativa en análisis de supervivencia o de respuesta a tratamiento.
- Filtrado previo de regiones de interés en pipelines de análisis de imagen: los parches clasificados como fondo, necrosis o mucina pueden descartarse antes de aplicar modelos de segmentación o de detección de núcleos, reduciendo el coste computacional.
- Detección de infiltración linfocitaria en el microentorno tumoral: la clase de linfocitos permite estimar la densidad de células inmunitarias en el estroma adyacente al tumor, un biomarcador relevante en cáncer colorrectal.
- Validación de calidad de datasets histológicos: el modelo puede usarse para auditar anotaciones existentes en conjuntos de parches y detectar etiquetas inconsistentes comparando la predicción del clasificador con la etiqueta original.
- Prototipado de modelos de clasificación de tejido en entornos de investigación: al ser una cabeza lineal entrenada sobre características de un foundation model, sirve como línea base reproducible para comparar contra clasificadores entrenados desde cero o con otros encoders de patología.
- Reproducción de resultados de investigación: el modelo documenta la receta exacta (C = 0,01, holdout del 10 %, encoder congelado) y la métrica de referencia sobre CRC-VAL-HE-7K, lo que permite verificar la reproducibilidad del protocolo `histo/crc@v1`.

## Benchmarks y rendimiento

La model card reporta resultados sobre el conjunto CRC-VAL-HE-7K bajo el protocolo `histo/crc@v1`. No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

| Metrica | Valor | Intervalo / notas |
|---|---|---|
| Balanced accuracy | 0,957 | IC 95 %: 0,952 a 0,963 |
| Accuracy | 0,968 | No disponible intervalo |
| Macro F1 | 0,954 | No disponible intervalo |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no declara el tamaño del encoder ni de la cabeza, y el recuento de parámetros del Hub no está verificado. El tamaño del repositorio es de 0,0 GB porque solo contiene la cabeza lineal; el encoder se descarga desde `prov-gigapath/prov-gigapath`.
- GPU recomendadas: no disponible en la información proporcionada. Al tratarse de un vision transformer de patología de gran tamaño, es previsible que requiera GPU con memoria suficiente para el encoder completo, pero no se dispone de cifras verificadas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la única vía documentada es la librería `tysirai`, con carga mediante `tysirai.load("hf://tysirai/Prov-GigaPath-NCT-CRC@v1")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son motores orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card no incluye comparativas frente a otros clasificadores de tejido colorrectal ni frente a otros encoders de patología. Como referencia cualitativa, el propio encoder Prov-GigaPath está disponible de forma independiente en `prov-gigapath/prov-gigapath` bajo licencia Apache-2.0, pero no se han encontrado en la búsqueda métricas comparables publicadas para esta cabeza concreta frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Prov-GigaPath-NCT-CRC | No disponible | No aplica | Balanced accuracy 0,957 en CRC-VAL-HE-7K | Apache-2.0 | Hub de Hugging Face (0 descargas) |
| prov-gigapath/prov-gigapath | No disponible | No aplica | No disponible en la información | Apache-2.0 | Hub de Hugging Face, repositorio con acceso restringido (gated) |
| Alternativas de clasificación de tejido colorrectal | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse en diagnóstico clínico ni en decisiones médicas.
- El repositorio del encoder `prov-gigapath/prov-gigapath` está restringido (gated): es necesario aceptar sus términos en el Hub y configurar un token de Hugging Face para poder cargar el modelo. Sin ese token, la carga falla.
- Los pesos del encoder no se alojan en el repositorio del modelo: se descargan en tiempo de ejecución desde otro repositorio y se verifica su SHA-256. Cualquier cambio en el repositorio externo o falta de conectividad impide la inferencia.
- El modelo está especializado en parches de cáncer colorrectal del conjunto NCT-CRC-HE; su comportamiento fuera de esa distribución (otros órganos, otras tinciones, otras resoluciones) no está documentado y no puede asumirse.
- No se documenta el número de parches por clase ni el equilibrio del conjunto de entrenamiento, por lo que no se puede evaluar el posible sesgo de clase a partir de la información disponible.
- La cabeza lineal se ajustó con un único valor de C (0,01) seleccionado sobre un holdout del 10 %; no se reporta validación cruzada ni análisis de sensibilidad al hiperparámetro.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea en parches ambiguos (zonas de transición entre tejidos, artefactos de tinción, parches parcialmente vacíos).
- La fidelidad del grafo está acotada con tolerancias declaradas: `cls:logits` con atol 0,05 y rtol 0, `cls:probs` con atol 0,01 y rtol 0. Diferencias dentro de esos márgenes respecto a la implementación de referencia son esperables.
- El modelo tiene cero descargas y cero likes en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan restricciones adicionales de licencia para uso comercial más allá de Apache-2.0 para código y pesos y CC-BY-4.0 para los datos de entrenamiento, pero la advertencia de "research use only" prevalece para el uso clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Prov-GigaPath-NCT-CRC
- Encoder original Prov-GigaPath: https://huggingface.co/prov-gigapath/prov-gigapath
- Pesos del encoder (commit fijado): https://huggingface.co/prov-gigapath/prov-gigapath/resolve/64f9e26c15019f2d4f6d9113c6822f88bb16b01b/pytorch_model.bin
- Código original de Prov-GigaPath: https://github.com/prov-gigapath/prov-gigapath
- Artículo de referencia: Xu et al., A whole-slide foundation model for digital pathology from real-world data, Nature 2024
- Ficha en Microsoft Foundry Model Catalog: http://go/v1/AWZQ8tQFRGUbayiyUAGsshgQR3YLYLklG3AKy6Meg1MiliZnRNUOsz5je9JDfBOfkG2PovqIH0y4Ec_0WWjgMFRHMOKmavHQ4ZJpCCFPa8EUKyVgiK5mC27vfgAUmorO4BCaqGPZNJU4SyusaCqls4ALvwyQaz1xHLIiSvpAYmzyPKjFkkG-bQSvHeKcHsvX15y8aftgmzUIecynOwUNCwC3UgI
