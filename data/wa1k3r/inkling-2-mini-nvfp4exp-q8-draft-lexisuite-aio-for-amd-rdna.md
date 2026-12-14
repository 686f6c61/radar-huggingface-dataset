# Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA

## Resumen

Inkling-2-Mini NVFP4exp Q8 draft con LexiSuite es una distribución todo-en-uno del modelo base Inkling-2-Mini de Thinking Machines Lab, empaquetada por el usuario Wa1k3r para su ejecución local sobre GPUs AMD de la familia RDNA (concretamente probado en una Radeon RX 7900 XTX de 24 GB). El repositorio no contiene un modelo nuevo, sino una cuantización Q8_0 combinada con un draft head para decodificación especulativa, junto con una imagen de arranque USB que incluye el sistema operativo LexiOS, el kernel LexiKernel, el motor de inferencia LexiEngine y el panel de control LexiPanel, todo escrito en Rust.

El modelo base, según los tags y la model card, es un transformer con arquitectura de mezcla de expertos (MoE) y "looped transformer" con una ventana de contexto declarada de 524.288 tokens. El paquete añade también una torre de visión en el fichero variante `-vision.gguf`, de modo que el modelo puede procesar imágenes además de texto, aunque la torre se ejecuta en CPU y no consume VRAM de la GPU.

La relevancia de esta ficha es doble: por un lado documenta una cuantización de 8 bits (18,26 GB para texto, 18,9 GB con visión) que permite ejecutar un modelo de contexto muy largo en una GPU de consumo AMD; por otro, ilustra un patrón de distribución poco habitual en el ecosistema, donde el modelo se entrega dentro de una imagen de sistema operativo con arranque seguro y cadena de verificación criptográfica. La licencia es propietaria (`lexisuite-license`), no Apache-2.0 como el modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y "looped transformer" (según tags del autor); no se detalla la configuración interna |
| Parametros totales | no disponible (el recuento del repo está sin verificar y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (declarado en la model card; medido en 24 GB de VRAM según el autor) |
| Tipos de cuantizacion | Q8_0 (8 bits) combinado con NVFP4 experimental; incluye draft head para decodificación especulativa |
| Idiomas soportados | Inglés (`en`) únicamente, según los metadatos |
| Licencia | `lexisuite-license` (propietaria); el modelo base es Apache-2.0 |
| Formato de pesos | GGUF (dos variantes: texto solo y texto+visión) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, desarrollado por Thinking Machines Lab, se describe mediante tags como `mixture-of-experts` y `looped-transformer`. Un "looped transformer" reutiliza bloques de capas en varias pasadas, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio se centra en el empaquetado y no en el entrenamiento.

La contribución técnica de esta distribución es el pipeline de cuantización y despliegue: cuantización Q8_0 con una variante NVFP4 experimental, un draft head para decodificación especulativa que acelera la generación al proponer tokens que el modelo principal verifica, y un motor de inferencia propio (LexiEngine) optimizado para Vulkan sobre RDNA. La torre de visión, presente solo en el fichero `-vision.gguf`, se ejecuta en CPU. Todo el stack (sistema operativo, kernel, motor, panel) se distribuye como una imagen USB de 24,7 GB descomprimida, con arranque seguro firmado mediante un certificado de desarrollo.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso y contexto largo: la ventana declarada de 524.288 tokens permite procesar documentos extensos o historiales de conversación muy largos.
- Procesamiento de imágenes en la variante `-vision.gguf` (torre de visión ejecutada en CPU).
- Decodificación especulativa mediante draft head, que acelera la generación.
- Inferencia local sobre GPU AMD RDNA mediante Vulkan, sin dependencia de CUDA.
- Despliegue como appliance: arranque desde USB con Secure Boot, panel de control (LexiPanel) y agente propio (LexiAgent, según la model card).
- Soporte multilingüe: no disponible; los metadatos solo declaran inglés.

## Casos de uso

- Análisis de documentos extensos en local: con 524.288 tokens de contexto, el modelo puede ingerir manuales técnicos, expedientes o bases de código completas en una sola pasada sin fragmentación, útil en entornos con requisitos de privacidad donde no se permite enviar datos a la nube.
- Asistente conversacional sobre hardware de consumo AMD: al caber en una RX 7900 XTX de 24 GB en Q8_0, permite desplegar un asistente local en estaciones de trabajo con GPU Radeon sin infraestructura de servidor.
- Procesamiento de imágenes con OCR o descripción: la variante con torre de visión permite extraer texto o describir capturas y documentos escaneados, con la torre ejecutándose en CPU para no consumir VRAM.
- Evaluación de modelos de contexto largo: investigadores pueden reproducir experimentos de recuperación de información en ventanas de 500k tokens sobre hardware asequible, gracias a la cuantización de 8 bits.
- Despliegue en entornos air-gapped: la imagen USB todo-en-uno con arranque seguro permite poner en marcha el modelo en máquinas sin conexión a internet ni instalación previa de software.
- Generación asistida con decodificación especulativa: el draft head incluido permite medir y comparar el impacto de la decodificación especulativa en latencia sobre Vulkan frente a generación estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta cifras de empaquetado (tamaños de fichero, checksums SHA-256 y resultado de nueve comprobaciones de arranque en máquina virtual), no métricas de calidad del modelo como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el fichero de texto pesa 18,26 GB y el de visión 18,9 GB; en Q8_0 necesita aproximadamente 19-21 GB de VRAM para inferencia, según el autor cabe en 24 GB.
- GPU recomendadas: Radeon RX 7900 XTX (24 GB), que es la tarjeta sobre la que se midió; en general GPUs AMD RDNA con al menos 24 GB. No hay soporte declarado para NVIDIA CUDA en esta distribución.
- ¿Cabe en GPU de consumo? Sí, en una RX 7900 XTX de 24 GB. Tarjetas con 16 GB o menos no tienen margen para el fichero completo en Q8_0.
- Opciones de despliegue: LexiEngine (motor propio incluido en la imagen), con backend Vulkan. No se menciona compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Almacenamiento: se requiere un USB de 32 GB o más para la imagen todo-en-uno (24,7 GB descomprimida).
- Latencia y throughput: no disponible; la model card no publica tokens por segundo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia, el modelo base es `thinkingmachines/Inkling-2-Mini` (Apache-2.0), pero no se dispone de sus métricas publicadas en esta ficha.

## Limitaciones y advertencias

- Licencia propietaria `lexisuite-license`: el paquete no hereda la Apache-2.0 del modelo base; es imprescindible revisar los términos antes de cualquier uso comercial.
- Solo inglés: los metadatos declaran únicamente `en`, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Estado de desarrollo: la propia model card marca el proyecto como "development"; la imagen se firma con un certificado de desarrollo, no de producción.
- Las comprobaciones de arranque se ejecutaron en máquina virtual, no en hardware físico, según el propio autor.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de error; al ser una cuantización de 8 bits, puede haber degradación menor frente a los pesos originales.
- Dependencia de un stack propietario: el modelo solo se distribuye para LexiEngine sobre Vulkan; no hay ficheros GGUF estándar verificados para otros motores.
- El recuento de parámetros del repositorio está sin verificar y no debe usarse para inferir el tamaño real del modelo.
- La torre de visión se ejecuta en CPU, lo que puede añadir latencia significativa en el procesamiento de imágenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite en Hugging Face: https://huggingface.co/Wa1k3r/LexiSuite
- Licencia: https://huggingface.co/Wa1k3r/LexiSuite/blob/main/LICENSE
