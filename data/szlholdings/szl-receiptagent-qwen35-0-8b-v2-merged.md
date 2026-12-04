# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged

## Resumen

ReceiptAgent Qwen3.5 0.8B v2 merged es un ajuste fino (fine-tune) del modelo base `unsloth/Qwen3.5-0.8B`, publicado por SZLHOLDINGS bajo licencia Apache 2.0. El modelo está orientado a la extracción de información estructurada de recibos y tickets (identificadores, totales, importes), aunque su model card no documenta con detalle el conjunto de datos de entrenamiento ni las métricas de calidad de la tarea. La arquitectura es la del modelo base Qwen3.5, un transformer multimodal de tipo image-text-to-text con 852.985.920 parámetros totales según los pesos en safetensors, empaquetados en un único fichero de 3,4 GB.

El artefacto es una versión fusionada (merged), es decir, los pesos del adaptador se han integrado directamente en el modelo base, de modo que se puede cargar con `transformers` sin necesidad de aplicar LoRA por separado. La model card insiste en que se trata de una publicación de investigación con disposición de producción "HOLD", y documenta con hashes SHA-256 la identidad byte a byte de los seis ficheros del paquete, así como una comprobación de carga en CPU y de generación determinista sobre una única entrada de prueba.

Es relevante ahora por dos motivos: por un lado, ejemplifica un patrón de publicación con cadena de procedencia verificable (hashes, registros de publicación, dataset de logs); por otro, sirve como caso de estudio de las limitaciones de los ajustes finos pequeños para tareas de extracción de campos, donde la validación sobre datos no vistos y la cualificación para producción quedan explícitamente fuera del alcance de la verificación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 473 tensores, 3.412.002.208 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `unsloth/Qwen3.5-0.8B`, un transformer multimodal de la familia Qwen3.5 que acepta entradas de imagen y texto (`image-text-to-text`). Sobre ese base se aplicó un ajuste fino supervisado cuyo adaptador se fusionó posteriormente en los pesos, dando lugar al paquete merged de seis ficheros. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO; tampoco detalla innovaciones de decodificación o atención más allá de las propias del modelo base.

La documentación técnica disponible se centra en la integridad del artefacto más que en el entrenamiento: se registran los hashes SHA-256 de los seis ficheros, se confirma que los 473 tensores del fichero de pesos coinciden con el registro de publicación de septiembre, y se describe una comprobación de carga local en CPU con PyTorch 2.15.0+cpu y Transformers 5.24.1 sin claves faltantes ni inesperadas. La generación determinista (greedy) sobre la entrada `Receipt ID: 1042. Total:` produjo cinco veces los mismos cuatro token IDs `[220, 16, 15, 19]`, lo que valida la carga y el determinismo de la generación, pero no la precisión de la tarea.

## Capacidades

- Generación de texto conversacional y de tipo instrucción, heredada del base Qwen3.5.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), apto en principio para leer tickets escaneados o fotografiados.
- Extracción de campos estructurados de recibos: identificadores, totales e importes, según el propósito declarado del ajuste.
- Generación determinista en modo greedy, verificada sobre una entrada de prueba concreta.
- Capacidades multilingües: limitadas al inglés según la metadata del modelo.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, audio u otras capacidades especiales: no documentado.

## Casos de uso

- Digitalización de tickets en aplicaciones de gastos: el modelo recibe la imagen del recibo y el texto asociado y devuelve el total y el identificador en un formato predecible, lo que encaja con el patrón de entrada documentado en la model card.
- Preprocesado en pipelines de contabilidad: extracción del importe total de recibos para conciliación automática, con el modelo actuando como primer paso antes de una validación por reglas.
- Prototipado de asistentes de reembolso: dado que el modelo es pequeño (0,85B parámetros) y se carga en CPU, sirve para validar flujos de extremo a extremo antes de invertir en modelos mayores.
- Investigación sobre ajuste fino multimodal: el paquete merged y su cadena de hashes lo convierten en un artefacto reproducible para estudiar la reproducibilidad de merges de adaptadores.
- Evaluación de robustez de extracción de campos: útil como caso negativo o de referencia al comparar modelos pequeños frente a modelos mayores en tareas de parsing de documentos.
- Pruebas de integración con `transformers`: el ejemplo de carga local con `AutoModelForImageTextToText` y `attn_implementation="eager"` sirve como plantilla para verificar despliegues en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de benchmark publicadas y la cualificación para producción no están disponibles, y que la comprobación de noviembre se limita a la carga y a la generación determinista sobre una única entrada.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 1,7 GB para los pesos (0,85B parámetros × 2 bytes), más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 0,9 GB; en 4 bits, en torno a 0,5 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en precisión completa; para lotes grandes o contexto largo, A100 o H100 aportan margen.
- Cabe en GPU consumer: sí, con holgura, incluso en tarjetas de gama baja.
- Opciones de despliegue: `transformers` (verificado en la model card con PyTorch 2.15.0+cpu y Transformers 5.24.1), y previsiblemente vLLM, TGI, llama.cpp u Ollama si se generan conversiones GGUF, aunque ninguna de estas rutas está documentada en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card solo confirma que la carga y la generación en CPU funcionan sin errores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ReceiptAgent Qwen3.5 0.8B v2 merged | 852.985.920 | no disponible | apache-2.0 | Ajuste fino para extracción de recibos, publicación de investigación con estado HOLD |
| Qwen3.5-0.8B (base) | no disponible en la información | no disponible | no disponible en la información | Modelo base multimodal del que deriva este ajuste |
| Alternativas de extracción de documentos de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativos entre este modelo y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado de producción "HOLD": la propia model card declara que se trata de una publicación de investigación y que la cualificación para producción no está disponible.
- Precisión de la tarea no verificada: la comprobación publicada cubre solo la carga y el determinismo sobre una entrada; no se evaluaron recibos no vistos, entradas multimodales ni precisión de extracción.
- Riesgo de alucinación: al ser un modelo de 0,85B parámetros ajustado sobre una tarea estrecha, es probable que generalice mal fuera del formato de recibos visto en entrenamiento; no hay datos publicados sobre tasas de error.
- Idiomas: la metadata declara únicamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan análisis de sesgo ni evaluación de subgrupos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado HOLD y la ausencia de cualificación desaconsejan su uso en producción sin una evaluación propia.
- Trazabilidad: la cadena de procedencia depende de registros externos en GitHub y del dataset SZLHOLDINGS/wave-logs; conviene verificar los hashes antes de desplegar.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Registro de merge y cualificación: https://github.com/szl-holdings/szl-forge/blob/1bc717c12ad40b03e50b05ae3c50e21a81fb55fc/frontier/qwen35-receiptagent-v2-merged/candidate.json
- Huellas de la publicación histórica: https://github.com/szl-holdings/szl-forge/blob/1bc717c12ad40b03e50b05ae3c50e21a81fb55fc/frontier/qwen35-receiptagent-v2-merged/publication-followup.20260924.json
- Registro histórico de release: https://github.com/szl-holdings/szl-forge/blob/1bc717c12ad40b03e50b05ae3c50e21a81fb55fc/frontier/qwen35-receiptagent-v2-merged/publication.json
- Fuente preservada (salvaged-merge): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/tree/b21e3c113b0e338bd5e83f549e22f61dbdef9887/salvaged-merge
- Tarjeta y recibo archivados: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged/tree/f4b754aca14e0ef6b46434633623309424f63de4
