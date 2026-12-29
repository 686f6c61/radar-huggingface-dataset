# tysirai/Hibou-B

## Resumen

Hibou-B es un codificador visual de propósito específico para histopatología, publicado por TysirAI como envoltorio gestionado de los pesos originales de `histai/hibou-b` (HistAI). Genera embeddings de parches de imagen H&E (hematoxilina y eosina) en forma de vector de 768 dimensiones correspondiente al token de clase tras la última capa de normalización. La arquitectura subyacente es un ViT-B/14 con 4 tokens de registro y capas SwiGLU, implementado mediante `Dinov2WithRegistersModel` de la librería `transformers`, y se apoya en el trabajo publicado en arXiv:2406.05074 ("Hibou: A Family of Foundational Vision Transformers for Pathology").

El modelo no es un generador de texto ni un sistema multimodal general, sino un extractor de características pensado para alimentar clasificadores lineales (linear probes) o pipelines de búsqueda y agrupamiento de tejido. TysirAI no aloja los pesos: el grafo los carga desde el repositorio original, que está restringido (gated), verificando su SHA-256 contra el commit `7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c`. La licencia declarada es Apache-2.0 tanto para código como para pesos, mientras que los datos de entrenamiento figuran como no revelados.

Su relevancia ahora radica en la combinación de licencia permisiva, integración directa con `transformers` sin código remoto y una interfaz mínima (una entrada de imagen, una salida de tensor) que simplifica su despliegue en pipelines de patología digital y en investigación traslacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-B/14 con 4 tokens de registro y SwiGLU (`Dinov2WithRegistersModel`) |
| Parámetros totales | no disponible (categoría ViT-B, tamaño de pesos no publicado en la información disponible) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de parches de 224 x 224) |
| Tipos de cuantización | float32 (pesos) y float16 bajo `torch.autocast` |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidad textual) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (cargados desde `histai/hibou-b` en el commit `7fdc8cce`) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño base con parches de 14 x 14 (ViT-B/14 revisado, del family DINOv2 con tokens de registro). La implementación en este paquete utiliza la clase `Dinov2WithRegistersModel` de `transformers` y evita el código remoto del repositorio original, que requiere versiones de `transformers` inferiores a la 5. La salida `features` corresponde al `pooler_output` del modelo de referencia, es decir, el token de clase tras la última capa de LayerNorm, con 768 valores por imagen.

La entrada esperada son parches H&E redimensionados de forma bicúbica y recortados al centro a 224 x 224 píxeles, normalizados con la media y la desviación típica definidas en el `preprocessor_config.json` original. Los datos de entrenamiento no están revelados en la información disponible, por lo que no se pueden detallar el número de tokens, la composición del conjunto ni si hubo ajuste por refuerzo o alineación. Tampoco se describen innovaciones específicas del entrenamiento más allá de la inclusión de tokens de registro y las capas SwiGLU propias de la arquitectura base.

## Capacidades

- Extracción de características visuales de parches histopatológicos H&E: devuelve un vector de 768 dimensiones por imagen, apropiado para clasificación descendente o búsqueda por similitud.
- Clasificación mediante sonda lineal: la salida está pensada para añadir un clasificador posterior (linear probe), tal como documenta la receta `probe/1`.
- Procesamiento por lotes: la interfaz acepta lotes (`Tensor(B, F)`), lo que permite procesar múltiples parches en una sola pasada.
- Integración con `transformers`: es compatible con la clase estándar `Dinov2WithRegistersModel`, sin necesidad de código remoto.
- Ejecución en precisión mixta: admite `torch.autocast` en float16 manteniendo los pesos en float32.
- No ofrece generación de texto, razonamiento simbólico, tool calling, agentes, capacidades multilingües ni modalidades adicionales como audio o vídeo.

## Casos de uso

- Clasificación de tejido oncológico: servir de extractor de características para un clasificador lineal entrenado con etiquetas diagnósticas, aprovechando la representación de 768 dimensiones para distinguir, por ejemplo, colon normal frente a adenocarcinoma.
- Búsqueda por similitud de parches: indexar embeddings de patología digital y recuperar los vecinos más cercanos para localizar regiones con morfología similar dentro de una biopsia de gran formato.
- Agrupamiento no supervisado de cohortes: aplicar clustering sobre los embeddings para descubrir subtipos morfológicos en estudios retrospectivos sin anotación previa.
- Control de calidad del escaneado: detectar parches artefactuados o con tinción deficiente mediante modelos de detección de anomalías construidos sobre los embeddings.
- Filtrado previo en pipelines de análisis patológico: reducir miles de parches a un subconjunto relevante (e.g., zonas de alto interés) antes de aplicar modelos más costosos.
- Investigación traslacional y estudios de asociación: correlacionar características morfológicas extraídas de los embeddings con variables clínicas o moleculares en cohortes de investigación.
- Generación de dataset para entrenamiento débil: utilizar los embeddings como pseudo-etiquetas para modelos ligeros desplegados en el borde de un sistema de microscopía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La documentación proporcionada solo incluye una prueba de fidelidad numérica frente al modelo original `histai/hibou-b`, medida sobre 8 parches sintéticos de 224 x 224: la coincidencia entre salidas es de 4,8e-06 en float32 y de 7,5e-03 en float16, con una tolerancia de 0,05 para los productos en float16 en otros dispositivos. No constan resultados de MMLU, HumanEval, GSM8K ni de tareas de patología estandarizadas (por ejemplo, AUC en classification de parches).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un ViT-B/14 se espera del orden de 1-2 GB en float16, aunque no se confirma en la documentación.
- GPU recomendadas:no disponibles de forma específica; el modelo está pensado para GPU, con autocast en float16.
- Compatibilidad con GPU de consumo: no se detalla; la arquitectura ViT-B/14 es, en principio, viable en GPUs de consumo modernas, pero no hay datos confirmados en la información proporcionada.
- Advertencia sobre CPU: en CPU, el autocast en float16 fue aproximadamente diez veces más lento que float32 (medido con `timm ViT-B/16`, torch 2.15), y los kernels de precisión reducida de torch han provocado instrucciones ilegales en algunas CPUs (issue #403). En CPU debe fijarse el `dtype` del nodo `enc` a float32.
- Opciones de despliegue: uso a través del paquete `tysirai` con la API `tysirai.load("hf://tysirai/Hibou-B@v1")`, o directamente con `transformers` (`Dinov2WithRegistersModel`) y el `preprocessor_config.json` del modelo original. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un extractor vial).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto (entrada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hibou-B (tysirai/Hibou-B) | ViT-B/14 con registro y SwiGLU | no especificado (categoría B) | parches 224 x 224 | Apache-2.0 | Paquete gestionado; pesos originales en repositorio gated |
| histai/hibou-b | Modelo original | no especificado (categoría B) | parches 224 x 224 | Apache-2.0 | Repositorio gated en Hugging Face |
| H-optimus-0 | No disponible | no disponible | no disponible | no disponible | no disponible |
| Otros ViT-B de patología | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes en la información proporcionada como para incluir métricas de rendimiento de alternativas. La única referencia contextual mencionada en la documentación es H-optimus-0, cuyo README recomienda el mismo patrón de `torch.autocast` en float16; no se aportan parámetros ni resultados de ese modelo.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la documentación advierte explícitamente de que el modelo no está destinado a diagnóstico clínico.
- Datos de entrenamiento no revelados: se desconoce la composición del dataset, lo que impide evaluar sesgos demográficos, de sitio anatómico o de fabricante de escáner.
- Sesgo potencial por dominio: al entrenarse en patología H&E y sin información detallada de los datos, el rendimiento fuera de ese dominio no está garantizado.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos o negativos si los embeddings se usan directamente como clasificadores sin sonda validada.
- Restricción de licencia: tanto código como pesos son Apache-2.0, lo que permite uso comercial; en cambio, los datos de entrenamiento están catalogados como "undisclosed", lo que puede limitar la trazabilidad regulatoria.
- Repositorio original gated: la carga de los pesos requiere aceptar los términos del repositorio en el Hub y configurar un token de Hugging Face; el paquete verifica el SHA-256 contra un commit concreto.
- Comportamiento en CPU: debe evitarse el autocast en float16 en CPU; los kernels de precisión reducida han provocado fallos de instrucción ilegal en algunas CPUs.
- Dependencia de versiones: el código remoto del modelo original exige versiones de `transformers` anteriores a la 5; esta integración evita el código remoto, pero puede introducir diferencias menores de precisión (hasta 7,5e-03 en float16).
- Cobertura idiomática: no aplica, al ser un modelo de visión sin capacidad textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Hibou-B
- Modelo original: https://huggingface.co/histai/hibou-b
- Commit de pesos de referencia: https://huggingface.co/histai/hibou-b/resolve/7fdc8cce365ebfd9e7e60ee6ee9a8d4d59388f3c/model.safetensors
- Paper (arXiv): https://arxiv.org/abs/2406.05074
- Repositorio de código original: https://github.com/HistAI/hibou
- Ejemplo de uso (imagen de colon): https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- README del ejemplo y su licencia: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
