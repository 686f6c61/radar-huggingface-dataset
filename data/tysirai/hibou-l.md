# tysirai/Hibou-L

## Resumen

Hibou-L es un codificador de visión Transformer de tipo ViT-L/14 diseñado para patología computacional, concretamente para extraer características ("features") de parches de histopatología teñidos con hematoxilina y eosina (H&E). El modelo original lo desarrolla HistAI (Nechaev et al., arXiv:2406.05074) y esta ficha corresponde a la publicación `tysirai/Hibou-L`, un grafo alojado de TysirAI que no replica los pesos, sino que los carga desde el repositorio original `histai/hibou-L` en un commit fijado y verifica su SHA-256.

La relevancia de este modelo radica en su uso como extractor de representaciones para tareas downstream de patología (clasificación de tejidos, detección de tumores, segmentación con cabezales de probing lineal), donde las características del token de clase tras la última normalización (1024 valores, equivalentes al `pooler_output` de `histai/hibou-L`) sirven de entrada a clasificadores ligeros. La arquitectura es un ViT-L/14 con 4 tokens de registro ("register tokens") y activaciones SwiGLU, implementada con `Dinov2WithRegistersModel` de `transformers` sin recurrir al código remoto del repositorio original.

La entrada esperada son parches H&E redimensionados con interpolación bicúbica y recorte central a 224x224 píxeles, normalizados con las estadísticas del `preprocessor_config.json` del modelo original. El modelo se distribuye con licencia Apache-2.0 para código y pesos, aunque los datos de entrenamiento no se han divulgado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 con 4 register tokens y SwiGLU (implementado con `Dinov2WithRegistersModel` de `transformers`) |
| Parametros totales | no disponible (repo de 0.0 GB; los pesos se cargan externamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de visión; entrada 224x224) |
| Tipos de cuantizacion | no disponible (pesos en float32, con autocast a float16 en GPU) |
| Idiomas soportados | no disponible (entrada de imagen, sin salida textual) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (cargados desde `histai/hibou-L`, commit `31a3b9fe`) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de escala L con parche de 14 píxeles (ViT-L/14), equipado con 4 register tokens que absorben artefactos de atención y mejoran la calidad de las representaciones internas, y con capas SwiGLU en lugar de MLP estándar. La implementación alojada en TysirAI usa la clase `Dinov2WithRegistersModel` de `transformers`, evitando el código remoto del repositorio `histai/hibou`, que a su vez requiere `transformers < 5`. La salida `features` corresponde al token de clase tras la última layer norm, con dimensionalidad 1024, equivalente al `pooler_output` del modelo original.

Los detalles de entrenamiento no se han publicado en la información disponible (training_data: undisclosed). El paper de referencia (`arXiv:2406.05074`) describe la familia Hibou como un conjunto de ViTs fundacionales para patología, pero el número exacto de tokens de entrenamiento, la composición del dataset y el uso de RLHF/DPO no están disponibles en la ficha. TysirAI verifica la implementación mediante un conjunto de fidelidad de 8 parches sintéticos de 224x224: las características coinciden con el modelo original dentro de 5.2e-06 en float32 y 7.3e-03 en float16, con una tolerancia de 0.05 para los productos en float16 en otros dispositivos.

## Capacidades

- Extracción de características de parches de histopatología H&E: entrada de imagen (B, 3, H, W), salida de tensor (B, F) con F=1024.
- Compatible con probing lineal mediante la receta `probe/1`, que añade un clasificador sobre las features del token de clase.
- No es un modelo generativo: no produce texto, diagnóstico ni etiquetas por sí mismo.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües (entrada y salida no textuales).
- Ejecución con autocast en float16 en GPU (los pesos permanecen en float32), replicando la recomendación del README de H-optimus-0.

## Casos de uso

- Clasificación de tejido en biopsias: las features de 1024 dimensiones sirven de entrada a un clasificador lineal o MLP entrenado con pocas muestras etiquetadas, aprovechando la representación preentrenada en patología.
- Detección de regiones tumorales en patches: usar las features como base para un detector o clasificador binario tumor/tejido sano en pipelines de análisis de imágenes completas.
- Búsqueda por similitud de patches: indexar embeddings de miles de parches y recuperar los más parecidos para revisión de casos análogos en un repositorio de patología.
- Agrupamiento no supervisado de morfologías: clusterizar embeddings para descubrir patrones histológicos sin etiquetas y priorizar la revisión manual de grupos raros.
- Control de calidad de datasets de patología: detectar parches atípicos (artefactos, tejido necrótico, mala tinción) por distancia de sus embeddings al centroide del dataset.
- Preetiquetado para anotación asistida: generar predicciones preliminares con un probe lineal entrenado sobre las features y reducir el coste de etiquetado manual en nuevas cohortes.
- Integración en pipelines de investigación reproducible: el grafo verifica el SHA-256 de los pesos y fija el commit de origen, lo que permite trazabilidad en estudios multicéntricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

TysirAI solo reporta métricas de fidelidad respecto al modelo original: coincidencia numérica de 5.2e-06 en float32 y 7.3e-03 en float16 sobre 8 parches sintéticos de 224x224, con tolerancia 0.05 en float16 sobre otros dispositivos.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un ViT-L (fuera del repo, cargado externamente), el consumo típico en float32 ronda el orden de unos 2-3 GB de pesos, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible en la ficha; el modelo está pensado para GPU con autocast en float16.
- Cabe en consumer GPU: previsiblemente sí (ViT-L con pesos en float32 + autocast), pero no se especifica modelo concreto de GPU.
- Opciones de despliegue: `tysirai.load("hf://tysirai/Hibou-L@v1")` con entrada `images` y salida `features`; alternativamente, cargar `histai/hibou-L` en el commit `31a3b9fe` mediante `transformers` (`Dinov2WithRegistersModel`).
- Latencia y throughput: no disponibles. Se indica que en CPU, el autocast a float16 fue aproximadamente diez veces más lento que float32 (timm ViT-B/16, torch 2.15), y que los kernels de precisión reducida en CPU han provocado illegal instruction en algunas CPUs (#403); en CPU debe fijarse `dtype` a float32.
- El repositorio original `histai/hibou-L` está restringido (gated): requiere aceptar sus términos en el Hub y configurar un token de Hugging Face.

## Comparativa con modelos similares

No se han proporcionado datos comparativos en información disponible; se indican únicamente referencias citadas en la ficha.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/Hibou-L | no disponible (carga ViT-L de `histai/hibou-L`) | imagen 224x224 | Apache-2.0 | Hosted en TysirAI; pesos externos en `histai/hibou-L` (gated) |
| histai/hibou-L | no disponible | imagen 224x224 | Apache-2.0 | Hugging Face, gated |
| H-optimus-0 (mencionado en la ficha) | no disponible | no disponible | no disponible | Mencionado solo como referencia de buenas prácticas (autocast en float16) |
| timm ViT-B/16 (mencionado en pruebas de CPU) | no disponible | no disponible | no disponible | Usado solo como referencia de benchmark interno de velocidad en CPU |

## Limitaciones y advertencias

- Uso solo para investigación; no está destinado a diagnóstico clínico. El propio ejemplo de la ficha advierte: "the output is not a diagnosis".
- Los datos de entrenamiento no se han divulgado (`training_data: undisclosed`), lo que impide auditar sesgos, composición demográfica o cobertura de tipos de tejido.
- Riesgo de alucinación no aplica en sentido estricto (no es generativo), pero un probe entrenado sobre estas features puede propagar sesgos del dataset de entrenamiento del encoder.
- El modelo está especializado en parches H&E; no se ha documentado comportamiento en otras tinciones (IHC, tinción especial) ni en otras modalidades.
- La ficha no proporciona número de parámetros ni idiomas; cualquier despliegue en producción debe asumir esas carencias.
- Dependencias y compatibilidad: el código original de `histai/hibou-L` requiere `transformers < 5`; TysirAI evita el código remoto usando `Dinov2WithRegistersModel`, pero el acceso a los pesos requiere token y aceptación de términos en el Hub.
- Ejecución en CPU: el autocast a float16 puede ser hasta diez veces más lento que float32 y existen reportes de fallos (`illegal instruction`) en algunas CPUs; en CPU, fijar `dtype` a float32.
- La fidelidad solo se ha validado con 8 parches sintéticos y tolerancias amplias (0.05 en float16); no hay validación pública sobre datasets reales de patología.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/tysirai/Hibou-L
- Pesos originales: https://huggingface.co/histai/hibou-L
- Paper de referencia: https://arxiv.org/abs/2406.05074
- Código original: https://github.com/HistAI/hibou
- Ejemplo de entrada y licencia: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
