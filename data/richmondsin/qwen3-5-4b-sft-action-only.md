# richmondsin/Qwen3.5-4B-SFT-Action-Only

## Resumen

Qwen3.5-4B-SFT-Action-Only es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario richmondsin en Hugging Face. Se trata de un modelo fusionado (merged), en el que un adaptador LoRA entrenado por el autor se ha integrado directamente en los pesos del modelo base, dando como resultado un checkpoint completo de 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) en formato safetensors y bf16. La pipeline declarada es image-text-to-text, lo que confirma que conserva la capacidad de entrada de imagen y texto del modelo original.

El nombre "Action-Only" sugiere que el ajuste supervisado se ha orientado a la generación de acciones o comandos, probablemente en el contexto de agentes o tool calling, aunque la model card no detalla la composición del dataset de entrenamiento ni los objetivos concretos. El adaptador LoRA empleado tiene rango 16, alpha 32 y 200 módulos, con una regla de fusión estándar (W + (alpha/r)·B·A, escala 2) calculada en fp32 y almacenada en bf16.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeño, multimodal y con licencia no declarada, con solo 110 descargas y 2 likes en el momento de la consulta. No hay información publicada sobre idiomas, benchmarks ni condiciones de uso, por lo que cualquier evaluación rigurosa exige probarlo directamente. Es útil como ejemplo de fine-tuning ligero sobre Qwen3.5-4B para tareas de acción, pero no debe considerarse un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-4B; no se detalla la arquitectura interna en la model card |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Tamano del repo | 9,3 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | SFT con LoRA fusionado (merged-lora) |
| Configuracion LoRA | r=16, alpha=32, 200 modulos, escala 2, fusion en fp32, almacenamiento bf16 |
| SHA256 del adaptador | fb7cb72e4e96c79953eb47732dfb253fe8cc53144a4bbcd63dc9110f1575e247 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de la familia Qwen 3.5 que acepta entradas de imagen y texto y genera texto. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante un adaptador LoRA de rango 16 y alpha 32, con 200 módulos afectados. Posteriormente, el adaptador se fusionó en los pesos del modelo base siguiendo la regla W ← W + (lora_alpha / r) · B @ A con escala 2, calculada en fp32 y almacenada en bf16. El resultado es un checkpoint completo que no requiere cargar el adaptador por separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. La model card únicamente documenta los parámetros del LoRA y la regla de fusión, sin describir la tarea concreta ni los datos empleados. El sufijo "Action-Only" sugiere un entrenamiento centrado en la generación de acciones, pero no hay confirmación oficial.

## Capacidades

- Generación de texto y razonamiento multimodal: al conservar la base Qwen3.5-4B, mantiene la capacidad de procesar entradas de imagen y texto y producir respuestas textuales.
- Generación de acciones o comandos: el ajuste SFT "Action-Only" apunta a la producción de acciones estructuradas, presumiblemente en formato de tool calling o instrucciones ejecutables, aunque no se detalla el formato exacto.
- Soporte de tool calling / function calling: probable por herencia del modelo base y por el enfoque del ajuste, pero no confirmado en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el nombre del modelo sugiere orientación a agentes, pero no hay documentación.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.
- Capacidades especiales: no se documentan modos de pensamiento, audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Automatización de agentes con entrada visual: el modelo puede recibir una captura de pantalla o imagen de una interfaz y generar la acción siguiente (clic, escritura, navegación) en un pipeline de automatización, gracias a su naturaleza image-text-to-text y al ajuste orientado a acciones.
- Tool calling en asistentes de desarrollo: integrado en un orquestador, puede transformar instrucciones en lenguaje natural en llamadas a funciones estructuradas, aprovechando la herencia de Qwen3.5-4B y el ajuste SFT.
- Prototipado de agentes de escritorio: para tareas como rellenar formularios o mover ficheros, el modelo puede generar comandos de shell o llamadas a API a partir de una descripción y una imagen del estado actual.
- Evaluación de pipelines de acción en investigación: útil como baseline pequeño (4,66 B) para comparar estrategias de SFT y fusión de LoRA en tareas de generación de acciones, dado su bajo coste de despliegue.
- Asistencia en entornos con recursos limitados: al ser un modelo de 4,66 B en bf16 (9,3 GB de repo), puede ejecutarse en una GPU de consumo con suficiente VRAM, lo que facilita pruebas locales de agentes multimodales.
- Generación de instrucciones para robots o sistemas embebidos: en escenarios donde se requiere traducir una imagen y una orden a un comando de acción concreto, el modelo puede servir como componente de un sistema mayor, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para bf16 con comodidad; A100/H100 para despliegues multi-usuario; RTX 3090/4080 (16-24 GB) también viables.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 con contexto corto, y en 8 GB si se cuantiza a 8 o 4 bits (requiere convertir los pesos, ya que no se ofrecen variantes pre-cuantizadas).
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving, llama.cpp/Ollama solo si se generan pesos GGUF manualmente.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 4,66 B, se espera un throughput notablemente superior al de modelos de 7-8 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richmondsin/Qwen3.5-4B-SFT-Action-Only | 4,66 B | no disponible | imagen + texto | no disponible | Hugging Face, 110 descargas |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible en esta ficha | imagen + texto | no disponible en esta ficha | Hugging Face, modelo oficial |
| Qwen2.5-VL-3B | ~3 B | 32k (tipico en la familia) | imagen + texto | Apache 2.0 (habitual en Qwen) | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,2 B | 128k | solo texto | Llama 3.2 Community License | Hugging Face, muy extendido |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo ajustado ni del base Qwen3.5-4B en la información proporcionada, por lo que la elección entre estas alternativas debe basarse en pruebas propias. La principal diferencia del modelo de richmondsin es su especialización en acciones y su naturaleza fusionada, frente a alternativas oficiales con licencia y documentación más completas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que su explotación en producción requiere contactar con el autor o asumir el riesgo legal.
- Idiomas no declarados: no hay garantía de calidad en castellano ni en otros idiomas distintos del que se usara en el SFT.
- Sin benchmarks ni evaluación publicada: no hay evidencia cuantitativa de mejora frente al modelo base ni de degradación en capacidades generales tras el ajuste.
- Riesgo de alucinación: como todo modelo generativo, puede producir acciones o comandos incorrectos, especialmente en entradas visuales ambiguas.
- Especialización estrecha: el ajuste "Action-Only" puede haber reducido capacidades conversacionales generales del modelo base.
- Contexto desconocido: no se documenta la longitud de contexto, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- Trazabilidad limitada: solo 110 descargas y 2 likes; no hay comunidad ni reportes de uso que permitan validar su comportamiento.
- Sin variantes cuantizadas oficiales: para desplegarlo en hardware limitado hay que convertir los pesos manualmente, con el riesgo de degradación asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-SFT-Action-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
