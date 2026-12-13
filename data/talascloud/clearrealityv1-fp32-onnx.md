# TalasCloud/ClearRealityV1-FP32-ONNX

## Resumen

ClearRealityV1 FP32 ONNX es una reempaquetado del upscaler de imágenes ClearRealityV1, desarrollado originalmente por Kim2091 y redistribuido por TalasCloud como un único fichero ONNX en precisión FP32. No es un modelo de lenguaje: se trata de una red neuronal de superresolución que multiplica por cuatro las dimensiones de una imagen (ancho y alto), es decir, un factor 16 en número de píxeles. El repositorio aporta el artefacto listo para ejecutar con ONNX Runtime, con opset 17, sin modificar los pesos originales byte a byte.

El interés del paquete es práctico: permite desplegar el upscaler en entornos de bajas prestaciones y sobre Windows, con soporte de DirectML para GPUs modestas. El autor documenta como sistema objetivo una AMD Radeon RX 580 2048SP (Polaris, 8 GB) junto a un Intel Xeon E5-2696 v3 (Haswell, AVX2), lo que sitúa el caso de uso en postprocesado de imagen local, no en servidores de altas prestaciones.

El fichero pesa 1.718.947 bytes (aproximadamente 1,72 MB), lo que refleja un modelo muy compacto, coherente con un upscaler ligero de tipo ESRGAN o similar. La licencia es Apache 2.0 y el repositorio no incluye pipeline declarado ni idiomas, ya que no procesa texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de superresolución de imágenes (detalle interno no disponible) |
| Parámetros totales | no disponible (fichero de 1.718.947 bytes en FP32) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | FP32 (única precisión distribuida en este repo) |
| Idiomas soportados | no aplica (procesa imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), FP32 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de capas, los bloques residuales ni la función de pérdida empleada en el entrenamiento original de ClearRealityV1. La model card del reempaquetado no describe el diseño de la red; únicamente confirma que los pesos se conservan sin alteración y que el factor de escala es 4× sobre las dimensiones de la imagen. El modelo base es Kim2091/ClearRealityV1, del que no se aportan detalles de dataset ni de proceso de entrenamiento en la información disponible.

La innovación del repositorio es de empaquetado y despliegue, no algorítmica: se ofrece un ONNX con opset 17 compatible con ONNX Runtime y con la ruta DirectML en Windows, pensado para hardware de gama baja. El autor menciona un pipeline local de medios (koboldcpp-media-pipeline) como consumidor del artefacto, lo que sugiere integración en flujos de postprocesado por lotes.

## Capacidades

- Superresolución de imágenes con factor de escala 4× en ancho y alto (16× en píxeles).
- Postprocesado de imágenes para aumentar resolución y suavizar artefactos de compresión.
- Ejecución con ONNX Runtime, incluida la ruta DirectML en Windows.
- Funcionamiento en hardware de bajas prestaciones (GPU Polaris de 8 GB y CPU Haswell con AVX2 documentados).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, visión semántica, audio ni otras capacidades multimodales más allá del upscaling.

## Casos de uso

- Restauración de capturas y material gráfico antiguo: aplicar el factor 4× a imágenes de baja resolución para obtener versiones ampliadas antes de imprimir o publicar, aprovechando que el modelo está pensado para postprocesado.
- Postprocesado de fotogramas de vídeo: integrar el ONNX en un pipeline por lotes que escale cada frame de forma secuencial; el reducido tamaño del modelo (1,72 MB) permite cargarlo en memoria de forma permanente.
- Mejora de imágenes comprimidas: usar el upscaler para reducir artefactos de compresión JPEG antes de reescalar, en flujos de archivo o digitalización doméstica.
- Despliegue en equipos de sobremesa modestos: ejecutar el modelo con DirectML sobre una RX 580 o similar, sin necesidad de GPU de datacenter, para tareas de edición fotográfica local.
- Preprocesado para otros modelos de visión: ampliar imágenes de entrada antes de pasarlas a detectores o clasificadores que rinden mejor con mayor resolución, encadenando el ONNX con ONNX Runtime.
- Automatización de catálogos de producto: escalar de forma masiva miniaturas de e-commerce a resolución de ficha mediante un script que invoque ONNX Runtime en CPU (AVX2) o GPU.
- Integración en herramientas de escritorio: embeber el fichero ONNX en una aplicación Windows que use DirectML para ofrecer upscaling en tiempo casi interactivo sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero FP32 ocupa 1,72 MB, por lo que el modelo cabe holgadamente en cualquier GPU con más de 1 GB de VRAM, si bien el consumo real depende de la resolución de entrada y del tamaño de los tensores intermedios.
- GPU recomendadas: AMD Radeon RX 580 2048SP (Polaris, 8 GB) es el sistema objetivo documentado por el autor; cualquier GPU con soporte DirectML o CUDA puede ejecutar el ONNX.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna; también en CPU con AVX2 (Haswell documentado).
- Opciones de despliegue: ONNX Runtime (CPU y DirectML), integración en pipelines propios; no se documentan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un modelo de visión.
- Latencia y throughput estimados: no disponibles; dependen de la resolución de entrada, del backend (CPU frente a DirectML) y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClearRealityV1 FP32 ONNX (este repo) | Upscaler de imagen | 4× | ONNX opset 17, FP32 | Apache 2.0 | Hugging Face |
| Kim2091/ClearRealityV1 (original) | Upscaler de imagen | 4× | Pesos originales y ONNX FP32 | no disponible en la información | Hugging Face |
| Otros upscalers ESRGAN/Real-ESRGAN | Upscaler de imagen | 2×/4× | PyTorch, ONNX | varía según proyecto | Hugging Face, GitHub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a formato, escala y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; cualquier expectativa en ese sentido es errónea.
- El factor 4× se refiere a dimensiones de imagen, no a una métrica de calidad ni a un multiplicador de rendimiento.
- No se documentan sesgos, pero al ser un upscaler puede introducir artefactos, halos o texturas inventadas en imágenes con ruido, texto pequeño o patrones finos.
- Riesgo de alucinación visual: como toda red de superresolución, puede inventar detalle que no existe en la imagen original.
- No hay información sobre el dataset de entrenamiento, por lo que no puede evaluarse su comportamiento en dominios concretos (médico, satelital, ilustración).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original antes de redistribuir derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por la comunidad.
- El tamaño del repo figura como 0.0 GB, coherente con un único fichero de 1,72 MB; no se incluyen scripts de inferencia ni documentación de uso más allá de la model card.
- El autor mezcla ruso e inglés en la documentación, lo que puede dificultar la integración a equipos no familiarizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TalasCloud/ClearRealityV1-FP32-ONNX
- Modelo base original: https://huggingface.co/Kim2091/ClearRealityV1
- Revisión original del ONNX FP32: https://huggingface.co/Kim2091/ClearRealityV1/blob/6bfd32e08342ad5d8ae5ac2fd6629a72d525c76e/ONNX/fp32/4x-ClearRealityV1-fp32-opset17.onnx
- Pipeline de medios del autor: https://github.com/aktalascloud/koboldcpp-media-pipeline/releases/tag/v2026.11.17-r5
