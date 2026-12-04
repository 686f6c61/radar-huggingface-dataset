# netprojects/WeVisOne-VL-4B-LayerFit-MLX-5bit

## Resumen

WeVisOne-VL-4B-LayerFit-MLX-5bit es una cuantización en 5 bits del modelo multimodal WeVisOne-VL-4B de Tencent, convertida por el usuario netprojects para su uso con la librería MLX de Apple. El modelo original es un image-text-to-text orientado a percepción visual estructurada: genera texto, cajas delimitadoras (bounding boxes) y puntos a partir de imágenes, con especial énfasis en OCR y visual grounding. Esta versión concreta está pensada para ejecutarse en hardware Apple Silicon mediante MLX.

La conversión emplea una técnica denominada LayerFit, que asigna el presupuesto de cuantización de forma no uniforme entre capas en lugar de aplicar un esquema uniforme de 5 bits. Según la model card, esto mejora la fidelidad respecto a la cuantización uniforme: un 94,61 % de coincidencia en el siguiente token frente al 93,21 % del esquema uniforme, con un 37 % menos de divergencia KL.

El modelo cuenta con aproximadamente 4.830 millones de parámetros y un repositorio de 3,9 GB, incluyendo la torre de visión en BF16. Está publicado bajo licencia Apache 2.0. Es relevante para desarrolladores que necesitan desplegar percepción visual estructurada (OCR, detección de objetos por cajas y puntos) en equipos locales con Apple Silicon sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (etiqueta `qwen3_vl`), transformer multimodal image-text-to-text |
| Parametros totales | 4.830.581.248 (aprox. 4,83 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits con esquema LayerFit (no uniforme por capas); torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; tamano del repo 3,9 GB (pesos 3,87 GB) |

## Arquitectura y entrenamiento

El modelo base es WeVisOne-VL-4B de Tencent, construido sobre la arquitectura Qwen3-VL, un transformer multimodal que combina una torre de visión con un modelo de lenguaje para tareas de image-text-to-text. Esta conversión mantiene la plantilla de chat original del modelo base y conserva la torre de visión en BF16 mientras cuantiza los pesos del lenguaje a 5 bits con el esquema LayerFit.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable de esta versión es el esquema de cuantización LayerFit, que distribuye el presupuesto de bits de forma adaptativa por capas para reducir la pérdida de precisión respecto a la cuantización uniforme. La model card reporta métricas de fidelidad comparativas frente a una build uniforme de 5 bits, pero no describe el proceso de calibración interno.

## Capacidades

- Generación de texto a partir de imágenes (image-to-text) con salida estructurada.
- OCR: detección y reconocimiento de palabras y texto en imágenes.
- Visual grounding: generación de bounding boxes y puntos sobre objetos o regiones de la imagen.
- Salida estructurada con cajas delimitadoras y coordenadas de puntos.
- Conversación multi-turno mediante plantilla de chat (pipeline `conversational`).
- Tareas de conteo de objetos presentes en la imagen (evaluadas en la model card).
- Capacidad de rechazo de peticiones no resolubles (evaluada en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial: percepción visual estructurada; no implementa máscaras de segmentación ni alpha matting (el decodificador de píxeles de Tencent no está incluido).

## Casos de uso

- Digitalización de documentos y OCR local: el modelo detecta y transcribe palabras en imágenes, adecuado para extraer texto de facturas, formularios o capturas en un Mac con Apple Silicon mediante MLX.
- Anotación automática de datasets de visión: genera bounding boxes y puntos que pueden servir como preetiquetado para pipelines de entrenamiento de detectores, reduciendo el trabajo manual.
- Grounding en interfaces de usuario: localizar elementos de una pantalla o captura mediante cajas y coordenadas para automatización de pruebas o asistentes de accesibilidad.
- Procesamiento de imágenes en el dispositivo: al ejecutarse con MLX en hardware Apple, permite flujos de percepción visual sin enviar imágenes a servicios en la nube, útil por privacidad.
- Conteo y verificación visual: tareas de conteo de objetos en imágenes evaluadas en la model card, aplicables a inventario o control de calidad visual.
- Prototipado rápido de asistentes visuales conversacionales: la plantilla de chat conservada permite construir demostraciones multi-turno que combinan descripción de imagen y respuestas estructuradas.
- Filtrado y rechazo de consultas no válidas: la capacidad de rechazo evaluada permite integrarlo en flujos donde debe declinar peticiones fuera de dominio.

## Benchmarks y rendimiento

La model card reporta comparaciones frente a una cuantización uniforme de 5 bits con el mismo presupuesto de pesos de lenguaje:

| Metrica | LayerFit 5-bit | Uniforme 5-bit |
|---|---|---|
| Coincidencia de siguiente token con BF16 | 94,61 % | 93,21 % |
| Divergencia KL | 37 % menor | referencia |
| Box F1 a IoU 0.5 (28 casos sinteticos) | 97,2 % | 90,0 % |
| OCR, conteo y rechazo (casos sinteticos) | empatados | empatados |
| Conjunto real de 6 casos | omitio un ampersand | conservo el ampersand |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 3,9 GB y los pesos 3,87 GB; en memoria unificada de Apple Silicon se requiere espacio para pesos más overhead de activaciones y torre de visión en BF16.
- Hardware objetivo: equipos Apple Silicon (series M1, M2, M3, M4) mediante MLX; no está pensado para GPUs NVIDIA.
- Cabe en equipos de consumo con memoria unificada de 8 GB o superior, aunque se recomienda 16 GB para margen de contexto y activaciones.
- GPUs dedicadas (A100, H100, RTX 4090): no aplica de forma nativa; el formato es MLX y requeriría conversión a otro runtime.
- Opciones de despliegue: `mlx_vlm.generate` (librería MLX-VLM); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| WeVisOne-VL-4B-LayerFit-MLX-5bit | ~4,83 mil millones | no disponible | MLX safetensors 5-bit | Apache 2.0 | Conversion LayerFit para Apple Silicon |
| tencent/WeVisOne-VL-4B (base) | ~4,83 mil millones | no disponible | safetensors BF16 | Apache 2.0 | Modelo original de Tencent, mayor precision, mas memoria |
| Cuantizacion uniforme 5-bit de WeVisOne-VL-4B | ~4,83 mil millones | no disponible | MLX 5-bit | Apache 2.0 | Referencia comparativa en la model card; menor fidelidad y box F1 |

No se dispone de datos de benchmarks estandar para comparar con otros modelos multimodales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- No implementa máscaras de segmentación ni alpha matting; el decodificador de píxeles de Tencent no está incluido.
- En el conjunto real de seis casos, esta build omitió un ampersand que la cuantización uniforme sí conservó, lo que indica posibles pérdidas en OCR de caracteres poco frecuentes.
- Al ser una cuantización de 5 bits, existe degradación respecto al modelo BF16 original, aunque la model card reporta que es menor que la uniforme.
- Los benchmarks reportados se basan en conjuntos pequeños (28 casos sintéticos y 6 casos reales), por lo que su generalización es limitada.
- Riesgo de alucinación en OCR y grounding no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; conviene validar el rendimiento en castellano antes de producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a `LICENSE` para atribuciones de Tencent y terceros, que deben revisarse.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA sin conversión.
- Longitud de contexto no documentada, lo que dificulta planificar cargas de documentos extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeVisOne-VL-4B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-4B
- Revisión concreta del modelo base referenciada: https://huggingface.co/tencent/WeVisOne-VL-4B/tree/6b44a45873b4bbc7dca383922504430dc60eca23
