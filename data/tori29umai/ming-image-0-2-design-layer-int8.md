# tori29umai/Ming-Image-0.2-Design-Layer-INT8

## Resumen
Ming-Image-0.2-Design-Layer-INT8 es una conversión comunitaria (no oficial) que contiene únicamente los tensores cuantizados a INT8 de los módulos lineales del modelo multimodal inclusionAI/Ming-Image-0.2-Design-Layer. No es un checkpoint autónomo: se trata de un "overlay" de pesos que debe combinarse con la revisión exacta `8cee63bf56703672f8a3a3b0a92fb34b9424d1ec` del checkpoint base mediante un cargador compatible que reemplace los módulos lineales antes de cargar los pesos cuantizados. El repo pesa 22,7 GB y está publicado por tori29umai bajo licencia MIT.

El overlay aplica cuantización simétrica per-row INT8 con escalas FP32 a los pesos lineales del MLLM (expertos y conector) y del transformador de difusión, dejando fuera el resto de tensores del modelo. Está orientado a desarrolladores que ya trabajan con el pipeline png2clip o que implementan un cargador con soporte de overlays y busca reducir el espacio de memoria de los pesos lineales en inferencia. No incluye parámetros totales, ventana de contexto ni capacidades declaradas del modelo base, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de pesos cuantizados sobre inclusionAI/Ming-Image-0.2-Design-Layer (MLLM con expertos + conector + transformador de difusion; arquitectura detallada no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrico per-output-row con escalas FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (overlay parcial: solo pesos INT8 y escalas FP32; `quantization.json` por componente e índice) |

## Arquitectura y entrenamiento
El repositorio no define una arquitectura propia: es una transformación de pesos derivada del checkpoint inclusionAI/Ming-Image-0.2-Design-Layer (revisión `8cee63bf56703672f8a3a3b0a92fb34b9424d1ec`). La cuantización aplicada es simétrica per-output-row en INT8 con escalas en FP32, generada con la herramienta png2clip, y solo afecta a los módulos lineales del MLLM (expertos y conector) y del transformador de difusión. Cada componente incluye un fichero `quantization.json` con la lista de módulos convertidos y la revisión de origen, y un índice que mapea exclusivamente los tensores INT8 y sus escalas.

No se documenta ningún proceso de entrenamiento adicional, número de tokens, composición del dataset, RLHF/DPO ni innovaciones de inferencia como decodificación especulativa. El repositorio no contiene los tensores BF16 no modificados ni un checkpoint completo, y el cargador híbrido actual de png2clip espera un conjunto completo de tensores en directorios locales `*-int8`, por lo que no carga este overlay directamente sin un cargador específico preparado para overlays.

## Capacidades
- El repositorio en sí no declara capacidades de inferencia; estas dependen del modelo base inclusionAI/Ming-Image-0.2-Design-Layer.
- Conversión de pesos lineales a INT8 para reducir el tamaño y la memoria de los módulos lineales del MLLM y del transformador de difusión.
- Soporte de overlay parcial: permite aplicar la cuantización sobre un checkpoint base sin redistribuir todos los pesos.
- Integración con png2clip y con cargadores que resuelvan módulos lineales antes de cargar los pesos INT8.
- Reproducibilidad gracias a los ficheros `quantization.json` y al índice de tensores, que referencian la revisión exacta del modelo base.
- Cualquier capacidad de texto, visión, tool calling, agentes o multilingüismo del modelo base no está documentada en la información disponible.

## Casos de uso
- Reducción de memoria en inferencia del MLLM: al cuantizar solo los módulos lineales del MLLM y del transformador de difusión a INT8, se reduce el footprint de esos pesos en VRAM frente a cargar BF16, siempre que el resto de tensores provenga del checkpoint base.
- Integración en pipelines png2clip existentes: los desarrolladores que ya usan png2clip pueden adaptar el cargador para combinar las escalas FP32 y los pesos INT8 con los tensores no modificados del modelo base fijado.
- Despliegue en entornos con VRAM limitada: el overlay permite que las partes cuantizadas ocupen aproximadamente la mitad frente a BF16, facilitando ejecutar el modelo en GPUs con menor capacidad cuando el resto de tensores encaja.
- Estudios de cuantización: el repositorio sirve como referencia reproducible para evaluar el impacto de cuantizar per-row a INT8 en los módulos lineales del MLLM y del transformador de difusión.
- Versionado de artefactos derivados: al ser un overlay de 22,7 GB con índice y metadatos por componente, es útil para almacenar y distribuir variantes cuantizadas sin duplicar el checkpoint completo.
- Auditoría de licencia y procedencia: incluye el `LICENSE` MIT del upstream sin cambios y referencia la revisión exacta del base, lo que facilita revisar atribución en despliegues internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repo pesa 22,7 GB y contiene solo pesos INT8 y escalas FP32; a la cifra de pesos INT8 hay que sumar los tensores BF16 no modificados del checkpoint base, cuyo tamaño no se especifica en la información proporcionada.
- GPU recomendadas: no disponibles. La información no documenta GPUs verificadas ni pruebas de inferencia.
- Encaje en GPU de consumo: solo los tensores cuantizados ocupan 22,7 GB, por lo que es improbable que el conjunto completo encaje en GPUs con 16 GB o 24 GB; no se dispone de datos definitivos para confirmarlo.
- Opciones de despliegue: el cargador híbrido actual de png2clip no carga este overlay directamente; se requiere un cargador compatible con overlays que combine los tensores INT8 y las escalas FP32 con los tensores no modificados del checkpoint base. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tori29umai/Ming-Image-0.2-Design-Layer-INT8 (este) | no disponible (overlay de 22,7 GB) | no disponible | no disponible | MIT | Hugging Face |
| inclusionAI/Ming-Image-0.2-Design-Layer (base) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada. La diferencia con el modelo base es que este repo entrega solo los tensores lineales cuantizados a INT8 más sus escalas y no puede usarse de forma aislada, mientras que el base es un checkpoint completo.

## Limitaciones y advertencias
- No es un modelo autónomo: no contiene los tensores BF16 no modificados ni el checkpoint completo, por lo que su uso sin el modelo base exacto falla.
- Dependencia estricta de la revisión `8cee63bf56703672f8a3a3b0a92fb34b9424d1ec` del checkpoint inclusionAI/Ming-Image-0.2-Design-Layer.
- El cargador híbrido actual de png2clip no carga este overlay directamente; requiere un cargador compatible con overlays.
- Conversión comunitaria, no oficial de inclusionAI; la licencia MIT y el copyright de inclusionAI deben mantenerse.
- La cuantización per-row INT8 puede degradar la calidad numérica frente a BF16 en tareas sensibles; no hay benchmarks que cuantifiquen la pérdida.
- No se documentan sesgos, riesgo de alucinación, idiomas ni limitaciones de contexto porque esos datos no están en la información disponible.
- No se documentan requisitos de hardware ni rendimiento observado.

## Enlaces
- Hugging Face: https://huggingface.co/tori29umai/Ming-Image-0.2-Design-Layer-INT8
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Revisión base: `8cee63bf56703672f8a3a3b0a92fb34b9424d1ec`
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio de código: no disponible
