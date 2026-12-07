# yujl24/SAGE-9B

## Resumen

SAGE-9B es un modelo multimodal de tipo image-text-to-text desarrollado por yujl24 (Yuji Wang y colaboradores, con Yansong Tang como autor de correspondencia) y presentado para el main technical track de AAAI-27. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-9B orientado a una tarea muy concreta: la delegación agéntica de razonamiento visual. En lugar de resolver directamente preguntas sobre imágenes, el modelo actúa como orquestador: planifica una inspección visual, selecciona una skill y delega las imágenes relevantes a un subagente que usa herramientas, para después integrar las observaciones devueltas y planificar el siguiente paso o responder.

El checkpoint publicado es el orquestador completo en BF16, con 9.653.104.368 parámetros reales según los safetensors y un repositorio de 19,7 GB. La arquitectura subyacente es la de Qwen3.5-9B (transformer multimodal con torre de visión), sobre la que se ha aplicado un LoRA de rango 64 y alpha 128 fusionado en 248 proyecciones del backbone de lenguaje. El entrenamiento se realizó sobre el dataset SAGE-SFT-8K, con 8.121 trayectorias.

Su relevancia actual reside en que propone un patrón de diseño distinto al de los modelos visuales monolíticos: separar el razonamiento de alto nivel (orquestador) de la percepción fina (subagente con herramientas). Esto permite inspecciones iterativas, recortes y ampliaciones de imagen, y devolución de evidencias visuales. La licencia es de uso exclusivamente investigador (sage-research-use), lo que limita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-9B, con torre de visión y backbone de lenguaje; fine-tuning LoRA fusionado |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es un modelo MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | sage-research-use (uso exclusivamente investigador); el modelo base Qwen3.5-9B se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors (BF16), mas adaptador LoRA original en `adapter/` (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (commit `c2022362`), un transformer multimodal con capacidad de procesar imágenes y texto. Sobre esa base se entrenó un adaptador LoRA de rango 64 y alpha 128, que posteriormente se fusionó en 248 proyecciones del backbone de lenguaje en BF16. El repositorio incluye tanto los pesos fusionados como el adaptador original en la subcarpeta `adapter/`, lo que permite reproducir la inferencia en modo adaptador o reanudar el fine-tuning con PEFT. El SHA-256 del `adapter_model.safetensors` original está publicado en la model card.

El entrenamiento se realizó sobre SAGE-SFT-8K, un dataset de 8.121 trayectorias orientadas a la delegación de inspecciones visuales. La innovación técnica central no es arquitectónica sino de flujo: el modelo aprende a emitir planes de inspección, seleccionar skills y delegar en un subagente con herramientas (que devuelve recortes y observaciones como evidencia), y a integrar esas observaciones para decidir el siguiente paso. El subagente es un Qwen3.5 congelado servido en su propio endpoint. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Razonamiento visual delegado: planifica inspecciones, selecciona skills y delega imágenes a un subagente con herramientas.
- Integración de evidencias: consume las observaciones y recortes devueltos por el subagente para responder o replanificar.
- Respuesta visual directa: puede responder preguntas sencillas sobre imágenes sin delegar (el ejemplo de la model card resuelve el color de un cuadrado con `enable_thinking=False`).
- Modo thinking: la plantilla de chat admite el flag `enable_thinking`, por lo que soporta etiquetas think para razonamiento explícito.
- Tool calling y orquestación multi-paso: el diseño está centrado en el bucle orquestador-subagente-herramientas.
- Procesamiento de imagen y texto: pipeline image-text-to-text con procesador visual propio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible` y desplegable vía SGLang con API compatible con OpenAI.

## Casos de uso

- Inspección visual iterativa en control de calidad: el orquestador planifica qué zonas de una imagen industrial revisar, delega recortes ampliados al subagente y decide si la evidencia es suficiente para aprobar o rechazar una pieza.
- Verificación documental con evidencia: en flujos de revisión de facturas o formularios escaneados, el modelo delega la lectura de campos concretos y recibe el recorte como prueba, lo que facilita la trazabilidad de cada respuesta.
- Asistentes de accesibilidad: descripción guiada de imágenes complejas mediante pasos sucesivos de inspección (leer un cartel, ampliar una zona, confirmar un color), en lugar de una única descripción global.
- Automatización de tareas de agente con herramientas: integración en pipelines donde el modelo actúa como planificador que decide qué herramienta visual invocar y en qué orden, con un subagente congelado como ejecutor.
- Investigación en razonamiento multimodal: banco de pruebas para estudiar la delegación orquestador-subagente, la selección de skills y la agregación de evidencias visuales en entornos reproducibles.
- Evaluación de sistemas multiagente: escenario controlado para medir latencia, coste y precisión de arquitecturas con un orquestador y un subagente separados frente a un modelo monolítico.
- Demostraciones y prototipos de VQA con razonamiento explícito: el modo thinking y la devolución de recortes permiten mostrar el proceso de razonamiento, útil en demos y docencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el paper reporta medias de ocho ejecuciones por cada emparejamiento orquestador/subagente, pero el mapeo entre el checkpoint de entrenamiento archivado y las ejecuciones individuales de evaluación está pendiente, y no se incluyen cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 19-20 GB solo para pesos, más overhead de activaciones, caché KV y procesador visual; se recomienda al menos 24 GB para secuencias cortas y 40-80 GB para contextos largos o imágenes de alta resolución.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para producción; en consumer, RTX 4090 (24 GB) o RTX 5090 pueden servir en BF16 con secuencias moderadas, y con cuantización a 8 bits o 4 bits (no documentada por el autor) cabría en GPUs de 16-24 GB.
- Despliegue: SGLang es la vía documentada por el autor (`python -m sglang.launch_server --model-path yujl24/SAGE-9B --port 8006`) con API compatible con OpenAI; también es cargable con Transformers (`AutoModelForImageTextToText`) y PEFT para el adaptador. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El flujo de delegación añade al menos una llamada adicional al subagente por consulta, por lo que la latencia efectiva es la del orquestador más la del subagente y las herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| SAGE-9B | 9,65 B | no disponible | imagen + texto, orquestador agéntico | sage-research-use (solo investigacion) | Fine-tuning de Qwen3.5-9B con delegación a subagente |
| Qwen3.5-9B (base) | ~9 B | no disponible | imagen + texto | Apache 2.0 | Modelo base; sin el comportamiento de orquestación de SAGE |
| SAGE-4B | no disponible | no disponible | imagen + texto, orquestador agéntico | sage-research-use (previsible) | Variante menor del mismo proyecto, publicada por el autor |

No se dispone de datos de benchmarks para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia de uso exclusivamente investigador (sage-research-use): no permite uso comercial sin autorización expresa; el modelo base Qwen3.5-9B sí es Apache 2.0, pero la contribución de fine-tuning no lo es.
- Dependencia de un subagente externo: el flujo completo requiere servir un Qwen3.5 congelado en un endpoint aparte y conectar el verificador; el checkpoint por sí solo no ejecuta la delegación.
- Riesgo de alucinación en la integración de evidencias: el orquestador puede interpretar incorrectamente las observaciones devueltas por el subagente o dar por válida una evidencia insuficiente.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe más allá del que herede del modelo base.
- Longitud de contexto no publicada: no se puede planificar el uso con documentos o secuencias largas sin medir previamente.
- Trazabilidad de resultados pendiente: el mapeo entre el checkpoint archivado y las ejecuciones de evaluación del paper está sin resolver, lo que dificulta reproducir exactamente las cifras publicadas.
- Modelo muy reciente y con cero descargas y likes en Hugging Face: ausencia de validación independiente por la comunidad.
- Sin cuantizaciones oficiales publicadas: el despliegue en hardware limitado exige cuantizar por cuenta propia, con el riesgo de degradación que ello implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujl24/SAGE-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/yujl24/SAGE-SFT-8K
- Variante SAGE-4B: https://huggingface.co/yujl24/SAGE-4B
- Repositorio de código: https://github.com/VoyageWang/SAGE
- Sección de resultados del paper: https://github.com/VoyageWang/SAGE#paper-results
- Guía de inicio rápido: https://github.com/VoyageWang/SAGE#quick-start
- Términos de licencia: https://huggingface.co/yujl24/SAGE-9B/blob/main/LICENSE.md
- Licencia del modelo base Qwen: https://huggingface.co/yujl24/SAGE-9B/blob/main/LICENSE-Qwen
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Página del autor principal: https://voyagewang.github.io/
- arXiv: pendiente de publicación según la model card
