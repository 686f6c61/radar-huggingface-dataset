# tysirai/Hibou-L

## Resumen

Hibou-L es un codificador de visión (vision transformer) de la familia Hibou, desarrollada por HistAI y publicada en el paper de Nechaev et al. (arXiv:2406.05074), especializado en la generación de embeddings de parches de imagen de patología (histopatología, tinciones H&E). La entrada es una imagen de parche de 224 x 224 píxeles y la salida es un vector de 1024 características por parche (el `pooler_output` del modelo original `histai/hibou-L`).

El modelo que nos ocupa, `tysirai/Hibou-L`, es una versión alojada (hosted) y empaquetada por TysirAI que expone el codificador original a través de la librería `tysirai`. No redistribuye los pesos: el grafo carga `model.safetensors` directamente desde el repositorio `histai/hibou-L` en un commit fijo (`31a3b9fe`) y verifica su SHA-256. Es relevante ahora porque facilita usar un codificador de patología fundacional dentro de un flujo reproducible, con licencia Apache-2.0 tanto en código como en pesos, aunque el repositorio original de pesos está restringido (gated).

La arquitectura subyacente es un ViT-L/14 con 4 tokens de registro (*register tokens*) y SwiGLU, implementada en `transformers` como `Dinov2WithRegistersModel`. El modelo está pensado para investigación y no para diagnóstico clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-L/14 con 4 register tokens y SwiGLU (Dinov2WithRegistersModel) |
| Parámetros totales | no disponible (familia ViT-L; cifra exacta no publicada en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de parche 224 x 224 píxeles, salida de 1024 características |
| Tipos de cuantización | no disponible (pesos en float32, ejecución con autocast float16) |
| Idiomas soportados | no aplica (modelo de visión); idiomas no disponibles |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no declarados |
| Formato de pesos | safetensors (cargados desde `histai/hibou-L`) |

## Arquitectura y entrenamiento

El modelo subyacente es un ViT-L/14 con 4 tokens de registro y capas MLP con activación SwiGLU, construido sobre `Dinov2WithRegistersModel` de `transformers`. La integración de TysirAI no usa el código remoto del repositorio original; reimplementa el forward pass (basado en `modeling_dinov2.py` de `histai/hibou-L`, cuyo código remoto requiere `transformers < 5`) y emplea el procesador de imágenes del propio modelo. La salida `features` corresponde al token de clase tras el último layer norm, con 1024 valores, equivalente al `pooler_output`.

Preprocesado: parches H&E redimensionados con interpolación bicúbica y recorte central (*center crop*) a 224 x 224, normalizados con la media y desviación estándar de `preprocessor_config.json`. La ejecución se hace bajo `torch.autocast` en float16 manteniendo los pesos en float32, siguiendo la recomendación del README de H-optimus-0.

Datos de entrenamiento: no declarados (*undisclosed*). No hay información disponible sobre número de tokens, composición del dataset ni si se usó RLHF/DPO (en un codificador de visión estos no aplican de forma habitual). No se documentan innovaciones técnicas adicionales aparte del uso de register tokens y SwiGLU propios del backbone.

## Capacidades

- Extracción de características (embeddings) de 1024 dimensiones por parche de imagen histopatológica H&E.
- Codificación de imágenes como entrada única (`images`, tipo `image`) con salida tensorial `Tensor(B, F)`.
- Integración directa con un clasificador aguas abajo mediante una sonda lineal (*linear probe*, receta `probe/1`).
- Ejecución en GPU con precisión mixta (autocast float16) y en CPU en float32.
- Soporte de tool calling / function calling: no disponible (no aplica; no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Modo thinking, visión generativa, audio: no disponible; el modelo solo produce embeddings.

## Casos de uso

- Clasificación de subtipos tumorales: usar los embeddings de 1024 dimensiones como entrada de una sonda lineal o de una regresión logística entrenada sobre un dataset anotado de parches H&E, aprovechando que el codificador ya está preentrenado en patología.
- Búsqueda por similitud de tejido: indexar los vectores de parches en una base vectorial para recuperar parches morfológicamente similares dentro de un archivo de casos.
- Agrupamiento no supervisado de parches: aplicar clustering (k-means, UMAP) sobre los embeddings para descubrir patrones morfológicos sin etiquetas.
- Detección de regiones de interés: segmentar una diapositiva completa en parches, codificarlos y entrenar un detector de regiones (tumor, necrosis, inflamación) a partir de los vectores.
- Preetiquetado y anotación asistida: generar representaciones para preagrupar parches y reducir el trabajo manual de anotadores patólogos.
- Estudios de biomarcadores: entrenar clasificadores sobre los embeddings para correlacionar morfología con biomarcadores moleculares en cohortes de investigación, siempre con fines no diagnósticos.
- Integración en pipelines de investigación reproducibles: cargar el modelo con `tysirai.load("hf://tysirai/Hibou-L@v1")`, fijar el commit `31a3b9fe` y verificar el SHA-256 para garantizar reproducibilidad de los experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un ViT-L (familia de cientos de millones de parámetros) en float32 los pesos ocupan varios GB, y con autocast float16 el consumo de activaciones se reduce. La cifra exacta no está en la información proporcionada.
- GPU recomendadas: no especificadas en la información; el modelo está pensado para GPU. No se listan modelos concretos (A100, H100, RTX 4090, etc.).
- ¿Cabe en GPU de consumo? No disponible.
- Despliegue: librería `tysirai` (carga `hf://tysirai/Hibou-L@v1`) y `transformers` con `Dinov2WithRegistersModel`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un codificador de visión de este tipo).
- En CPU: ejecutar en float32; el autocast float16 en CPU fue unas diez veces más lento que float32 y los kernels de precisión reducida de torch han provocado instrucciones ilegales en algunas CPU (issue #403).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Salida | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tysirai/Hibou-L (este) | ViT-L/14 + registers + SwiGLU | 1024 características | Apache-2.0 (código y pesos) | Hub de HF (wrapper), pesos en repo gated | Carga pesos desde `histai/hibou-L` |
| histai/hibou-L (original) | ViT-L/14 + registers + SwiGLU | `pooler_output` 1024 | Apache-2.0 (pesos) | Repositorio gated en HF | Requiere aceptar términos y token HF; código remoto necesita `transformers < 5` |
| Otras variantes de la familia Hibou (p. ej. Hibou-B) | ViT de menor tamaño | no disponible | no disponible | no disponible | Mencionadas en el paper; datos concretos no disponibles en la información |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; no está indicado para diagnóstico clínico.
- Los datos de entrenamiento no se declaran (*undisclosed*), por lo que no se puede auditar su composición ni el sesgo demográfico o de dominio de la cohorte.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden no representar bien morfologías fuera de la distribución de entrenamiento; cualquier clasificador aguas abajo debe validarse.
- El repositorio de pesos original (`histai/hibou-L`) está restringido: es necesario aceptar sus términos y configurar un token de Hugging Face.
- Los pesos se cargan en float32; en float16 hay que usar autocast. En CPU hay que evitar el autocast float16 por lentitud y por posibles fallos de instrucción.
- La entrada debe respetar exactamente el preprocesado (redimensionado bicúbico + center crop a 224 y normalización con `preprocessor_config.json`); desviarse puede degradar la calidad de los embeddings.
- Fidelidad: frente al original, las features coinciden en 5.2e-06 en float32 y 7.3e-03 en float16 sobre un conjunto sintético de 8 parches; en otros dispositivos en float16 se usa una tolerancia de 0.05 (atol) para `features`.
- Licencia Apache-2.0 en código y pesos; la licencia de los datos de entrenamiento no está declarada, lo que puede afectar a usos comerciales derivados.
- No se documentan idiomas ni capacidades multilingües (no aplica al ser un codificador de imagen).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-L
- Pesos originales: https://huggingface.co/histai/hibou-L (commit `31a3b9fee16554c8552cb643d311733bce8faf7c`)
- Paper: https://arxiv.org/abs/2406.05074 (Nechaev et al., Hibou: A Family of Foundational Vision Transformers for Pathology)
- Código original: https://github.com/HistAI/hibou
