# Qucy/phoenix-glide-27b

## Resumen

GLiDE 27B es un modelo de decisión multimodal desarrollado por Fastino Labs, distribuido en Hugging Face bajo el identificador Qucy/phoenix-glide-27b. A diferencia de los modelos generativos convencionales, GLiDE no produce texto: recibe un estado (texto, JSON o una lista de partes de texto e imagen) junto con una o varias preguntas tipadas y devuelve, para cada opción de cada pregunta, una probabilidad leída de un cabezal de decisión de 255 vías. Todo se resuelve en un único forward pass por pregunta, sin generación autoregresiva.

El modelo cuenta con 26.085.330.160 parámetros (aproximadamente 26,1 mil millones) y utiliza una arquitectura híbrida basada en el tag qwen3_5, con capas de atención lineal que requieren el paquete flash-linear-attention para un rendimiento óptimo. Soporta contextos de hasta 40.000 tokens por prompt de pregunta, incluyendo tokens de imagen, y está pensado para tareas de clasificación, enrutamiento y puntuación con salida probabilística calibrada.

Su relevancia actual radica en que ofrece una alternativa determinista y de baja latencia (112 ms de mediana por petición en una RTX PRO 6000) frente a los pipelines generativos para tareas de decisión estructurada, con licencia Apache 2.0 y pesos en bf16 de 52,2 GB. El modelo se publicó en diciembre de 2026 y está diseñado para ejecutarse en una única GPU de 80 GB o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención lineal (tag qwen3_5), encoder de visión y cabezal de decisión de 255 vías |
| Parametros totales | 26.085.330.160 (aproximadamente 26,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 40.000 tokens por prompt de pregunta (estado, pregunta, opciones y tokens de imagen) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

GLiDE 27B emplea una arquitectura híbrida de transformer con capas de atención lineal, identificada en Hugging Face con el tag qwen3_5. El modelo se compone de tres bloques: un modelo de lenguaje de 51,2 GB en bf16, un encoder de visión de 0,92 GB y un cabezal de lectura de decisión de 2,6 MB. La inferencia se realiza con transformers 5.17.0 y torch 2.14.0, y el paquete opcional flash-linear-attention 0.5.2 proporciona kernels rápidos para las capas de atención lineal; sin él, transformers recurre a una implementación PyTorch mucho más lenta que no forma parte de la validación oficial.

El funcionamiento es distinto al de un modelo generativo: cada pregunta se responde en un único forward pass, y todas las preguntas de una petición (así como las de peticiones concurrentes) se puntúan juntas en micro-lotes. El cabezal de decisión de 255 vías produce probabilidades para cada opción, sin generar tokens de salida (output_tokens igual a 0 en las respuestas de ejemplo). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Decisiones tipadas: soporta tres tipos de pregunta: choice (una entre hasta 255 opciones con nombre), noul (sí/no, devuelve P(sí)) y score (niveles ordenados con nivel esperado).
- Salida probabilística: devuelve la probabilidad de cada opción, además de la opción elegida, la confianza y, en el tipo score, el nivel esperado.
- Multimodalidad: el estado puede incluir imágenes (objetos PIL, rutas de fichero, bytes, cadenas base64 o data URLs) junto con texto.
- Estados estructurados: acepta cadenas de texto, cualquier valor JSON o listas de partes de texto e imagen.
- Contexto largo: hasta 40.000 tokens por prompt de pregunta por defecto.
- Procesamiento por micro-lotes: puntúa conjuntamente todas las preguntas de una petición y las de peticiones concurrentes.
- Interfaces: API de Python (paquete glide) y servidor HTTP compatible con el formato System One (POST /v1/systemone).
- Compatibilidad con endpoints: el tag endpoints_compatible indica integración con infraestructura de Hugging Face.
- No dispone de generación de texto libre ni de tool calling en el sentido de los modelos conversacionales; su función es la clasificación y puntuación.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto del ticket y metadatos (por ejemplo, el nivel del cliente) y devuelve la intención, la urgencia y la prioridad como probabilidades, como muestra el ejemplo de la model card con un ticket de doble cobro.
- Enrutamiento de peticiones: dado un estado en JSON, se puede usar la pregunta de tipo choice para dirigir la solicitud al equipo o servicio adecuado, con la ventaja de obtener una distribución de probabilidad que permite umbrales de derivación.
- Puntuación de riesgo o calidad: con preguntas de tipo score se obtiene un nivel esperado y su distribución, útil para priorizar colas de revisión o moderación de contenido.
- Verificación multimodal: el modelo puede responder preguntas sí/no o de elección sobre imágenes (por ejemplo, color o forma de un producto en una foto de catálogo), lo que sirve para controles de calidad automatizados.
- Extracción de decisiones en pipelines de agentes: al devolver probabilidades en lugar de texto, se integra en sistemas que necesitan decisiones deterministas y auditables, con una latencia mediana de 112 ms por petición en una RTX PRO 6000.
- Evaluación de políticas de decisión: la salida probabilística permite calibrar umbrales y comparar el comportamiento del modelo frente a reglas heurísticas en tareas de clasificación y enrutamiento.
- Despliegue mediante API alojada: para equipos que no disponen de GPU de 80 GB, Fastino ofrece el modelo a través de su API (POST https://api.fastino.ai/v1/systemone, modelo fastino/GLiDE).

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Decision Index 0.3.1 (suite pública) | 72,49 | Kit oficial, una RTX PRO 6000, pesos y cómputo en bf16 |
| Latencia mediana por petición | 112 ms | RTX PRO 6000, muestra de 750 peticiones |

No se han publicado en la información disponible resultados de benchmarks clásicos como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: 52,2 GB tras la carga; 56,4 GB de pico en la muestra de latencia de 750 peticiones.
- GPU: una GPU con 80 GB o más. GPU probada: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB).
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, etc.) según los requisitos indicados.
- Tiempo de carga: 10 s desde caché local en caliente; más lento desde almacenamiento en red. Los pesos se copian a la GPU tensor a tensor, manteniendo bajo el uso de memoria del host.
- Preprocesamiento de imágenes en CPU.
- Opciones de despliegue: paquete Python glide, servidor HTTP con formato System One (POST /v1/systemone) y API alojada de Fastino. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: Python 3.12, torch 2.14.0, transformers 5.17.0 y, recomendado, flash-linear-attention 0.5.2.
- Throughput: no disponible; solo se documenta la latencia mediana de 112 ms por petición.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de decisión con salida probabilística en la documentación proporcionada. Los modelos generativos multimodales de tamaño similar (por ejemplo, de la familia Qwen) no son directamente comparables porque generan texto en lugar de probabilidades por opción. Datos de comparación: no disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, por lo que no sirve para tareas de generación, resumen o diálogo abierto.
- El contexto máximo por pregunta es de 40.000 tokens; estados más largos requieren truncado o segmentación.
- Requiere una GPU de 80 GB o más para ejecución local; el despliegue en hardware de consumo no está soportado según la información disponible.
- Sin flash-linear-attention instalado, el rendimiento cae a una implementación PyTorch mucho más lenta no validada oficialmente.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación o calibración fuera de la suite Decision Index.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de uso aceptable.
- La model card está truncada en la información disponible; algunos detalles del ejemplo multimodal y de la API pueden faltar.
- Los resultados de latencia y del Decision Index se midieron en una GPU concreta (RTX PRO 6000) y con bf16; otros entornos pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Qucy/phoenix-glide-27b
- Repositorio del autor en Hugging Face: https://huggingface.co/fastino/GLiDE
- Web de Fastino: https://fastino.ai
- Documentación de la API: https://docs.fastino.ai/inference/systemone
- Quickstart de la API: https://docs.fastino.ai/quickstart
- Registro y clave de API: https://agent.fastino.ai
