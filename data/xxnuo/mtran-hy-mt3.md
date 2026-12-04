# xxnuo/mtran-hy-mt3

## Resumen

MTranServer Hy-MT3 es un conjunto de paquetes de ejecución preexportados (ONNX y binarios nativos) derivados de los modelos de traducción Tencent Hunyuan-MT (Hy-MT3). No se trata de un modelo entrenado desde cero por el autor del repositorio (xxnuo), sino de una redistribución optimizada para su uso directo dentro del servidor de traducción MTranServer. El objetivo es facilitar el despliegue de traducción automática multilingüe sin necesidad de convertir pesos ni gestionar dependencias de framework pesadas.

El repositorio incluye dos variantes: una densa de 1,8 mil millones de parámetros (aproximadamente 969 MB en Q4/FP16) pensada para CPU, iGPU, GPU y unidades neuronales de Apple, y una variante MoE de 30B con 3B activos (unos 15,3 GB en cuantización Q4) orientada a traducción de alta calidad en CPU, CUDA, Metal y Vulkan. Ambas cubren siete idiomas: chino, inglés, japonés, coreano, francés, alemán y español, además de la etiqueta genérica multilingüe.

La relevancia de esta ficha radica en que empaqueta pesos de un modelo de traducción de Tencent en formatos listos para producción (ONNX, ficheros de expertos separados) bajo la licencia comunitaria de Tencent Hunyuan, lo que permite integrar traducción neuronal en pipelines propios con verificación SHA-256 y descarga automática desde ModelScope, hf-mirror o Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; variante densa (1.8b) y variante Mixture-of-Experts (30b-a3b) |
| Parametros totales | 1,8 mil millones (variante densa); 30 mil millones (variante MoE) |
| Parametros activos | 3 mil millones (solo variante MoE 30b-a3b) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 y FP16 (variante 1.8b); Q4 MoE con fichero `experts.mtran.bin` (variante 30b-a3b) |
| Idiomas soportados | Multilingüe; zh, en, ja, ko, fr, de, es |
| Licencia | Tencent Hunyuan Community License (license: other) |
| Formato de pesos | ONNX (`model.onnx`, `model.gpu.onnx`, `model.onnx.data`) y binario nativo de expertos (`experts.mtran.bin`); incluye `tokenizer.json` y `manifest.json` |

## Arquitectura y entrenamiento

Los paquetes derivan de los modelos Tencent Hunyuan-MT (Hy-MT3), de los que no se detalla en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO. La arquitectura subyacente es de tipo transformer, con una variante densa de 1,8B parámetros y una variante Mixture-of-Experts de 30B totales con 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo capacidad de parámetros.

La innovación principal del repositorio no está en el entrenamiento sino en la exportación: los pesos se convierten a ONNX (con variantes para CPU y GPU) y los expertos del MoE se separan en un fichero binario propio (`experts.mtran.bin`) que el runtime MTranServer carga de forma específica. Esto permite ejecutar el modelo en backends heterogéneos (CPU, CUDA, Metal, Vulkan) sin depender del ecosistema PyTorch en tiempo de inferencia. MTranServer (versión 5.5.0 o superior) descarga y verifica los paquetes mediante SHA-256.

## Capacidades

- Traducción automática multilingüe entre chino, inglés, japonés, coreano, francés, alemán y español, con soporte declarado para entornos multilingües.
- Ejecución en múltiples backends de hardware: CPU, iGPU, GPU (CUDA), Metal (Apple) y Vulkan.
- Dos perfiles de calidad/latencia: variante densa 1.8B para despliegue ligero y variante MoE 30B-A3B para mayor calidad.
- Integración directa con MTranServer mediante variables de entorno (`MT_HY_MT3=1.8b` o `MT_HY_MT3=30b-a3b`).
- Verificación de integridad de pesos mediante sumas SHA-256 antes de la carga.
- Descarga automática con reintentos en cascada (ModelScope, hf-mirror.com, Hugging Face).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación técnica en pipelines CI/CD: la variante 1.8B en Q4 (unos 969 MB) puede cargarse en un runner con CPU y traducir ficheros Markdown o cadenas de recursos entre los siete idiomas soportados sin GPU dedicada.
- Localización de interfaces de aplicaciones: el modelo puede integrarse en el backend de MTranServer para traducir cadenas de UI en tiempo de despliegue, con la variante MoE 30B-A3B cuando se requiera mayor fidelidad en textos con matices.
- Servicio de traducción on-premise: al ejecutarse en CPU, CUDA, Metal o Vulkan, permite desplegar traducción neuronal en infraestructura propia sin enviar datos a APIs externas, útil en entornos con requisitos de privacidad.
- Traducción de atención al cliente multilingüe: la variante 30B-A3B Q4 (15,3 GB) puede atender conversaciones en varios idiomas sobre GPU con suficiente VRAM, traduciendo mensajes entrantes y salientes en un sistema de soporte.
- Procesamiento por lotes de corpus multilingües: la variante densa permite traducir grandes volúmenes en CPU de forma económica, mientras que la MoE se reserva para pasadas de mayor calidad o revisión.
- Integración en herramientas de escritorio o aplicaciones nativas: el formato ONNX y los backends Metal/Vulkan facilitan incrustar traducción en aplicaciones de escritorio macOS o Windows sin dependencias de Python.
- Investigación en traducción automática: los paquetes exportados permiten reproducir inferencia de Hy-MT3 en entornos ligeros y comparar el comportamiento de la variante densa frente a la MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: variante 1.8B en Q4/FP16, aproximadamente 969 MB de pesos; variante 30B-A3B en Q4, aproximadamente 15,3 GB de pesos.
- GPU recomendadas: para la variante 30B-A3B Q4 se requiere una GPU con al menos 16 GB de VRAM (por ejemplo, RTX 4090, A100, H100) o memoria unificada suficiente en Apple Silicon; la variante 1.8B funciona en iGPU y GPUs de gama baja.
- Consumer GPU: la variante 1.8B cabe holgadamente en cualquier GPU de consumo moderna e incluso en CPU; la variante 30B-A3B Q4 es ajustada en GPUs de 16 GB y requiere cuantización Q4 y posible offload.
- Opciones de despliegue: MTranServer (versión 5.5.0 o superior) con backends `cpu`, `cuda`, `metal` y `vulkan`; los ficheros ONNX también pueden cargarse con runtimes ONNX estándar, aunque el repositorio está orientado a MTranServer.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MTranServer Hy-MT3 1.8B (este repo) | 1,8B denso | no disponible | Tencent Hunyuan Community License | ONNX Q4/FP16 | Hugging Face, ModelScope, hf-mirror |
| MTranServer Hy-MT3 30B-A3B (este repo) | 30B totales / 3B activos | no disponible | Tencent Hunyuan Community License | ONNX Q4 MoE | Hugging Face, ModelScope, hf-mirror |
| Modelos de traducción dedicados de tamano similar (por ejemplo, NLLB-200 o M2M-100) | 0,6B–54B según variante | hasta 512 tokens en algunas variantes | CC-BY-NC o MIT según modelo | PyTorch, CTranslate2, ONNX | Hugging Face |

La comparación con alternativas como NLLB o M2M-100 es aproximada: no se dispone de datos de benchmarks de Hy-MT3 en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de calidad. La ventaja diferencial de este repositorio es el empaquetado listo para MTranServer y el soporte de backends nativos (Metal, Vulkan, CUDA, CPU).

## Limitaciones y advertencias

- No se dispone de información sobre sesgos lingüísticos o culturales específicos del modelo; al ser un modelo de traducción, puede reflejar sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación y de traducciones incorrectas en dominios especializados (legal, médico, técnico) no documentados; se recomienda revisión humana en contextos críticos.
- La longitud de contexto no está especificada, lo que impide garantizar el comportamiento en documentos largos.
- La licencia Tencent Hunyuan Community License impone condiciones específicas para uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- El repositorio no incluye los pesos originales en formato PyTorch, solo exportaciones ONNX y binarios nativos, lo que limita el ajuste fino directo.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo está orientado exclusivamente a traducción.
- El tamaño del repositorio (17,1 GB) implica descargas considerables; la variante MoE requiere hardware con memoria suficiente para evitar offload excesivo.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xxnuo/mtran-hy-mt3
- MTranServer (GitHub): https://github.com/xxnuo/MTranServer
- ModelScope: no disponible (enlace directo no proporcionado en la información)
- hf-mirror: https://hf-mirror.com (espejo genérico citado en la model card)
- Modelos base Tencent Hunyuan-MT (Hy-MT3): no disponible (enlace directo no proporcionado en la información)
