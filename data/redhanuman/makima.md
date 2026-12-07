# Redhanuman/makima

## Resumen

Makima es un ajuste fino (fine-tune) del modelo Falcon-H1-Tiny-90M-Instruct desarrollado por el usuario Redhanuman (ixchio) y publicado en Hugging Face. Se presenta como un copiloto especializado en espacio y cohetes que funciona íntegramente sin conexión, con un peso de aproximadamente 49 MB en formato GGUF y 91,1 millones de parámetros totales en safetensors. Su propuesta central es combinar un modelo de lenguaje muy pequeño con un sistema de recuperación aumentada (RAG) sobre una biblioteca integrada de 7.501 artículos de Wikipedia en inglés, citando las fuentes utilizadas y admitiendo explícitamente cuando no dispone de la respuesta.

El modelo se apoya en la arquitectura híbrida Falcon-H1 (que combina atención con capas de espacio de estados) y ha sido ajustado sobre conjuntos de datos de Wikipedia, conversación, preguntas y respuestas y llamadas a funciones. Su relevancia actual reside en demostrar que un modelo de menos de 100 millones de parámetros puede ofrecer respuestas con citas verificables y uso de herramientas en entornos de bajos recursos: navegador, teléfono o terminal, sin conexión a internet.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Falcon-H1 (híbrida, según el modelo base Falcon-H1-Tiny-90M-Instruct) |
| Parámetros totales | 91.131.072 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo del kit usa `-c 4096` en llama.cpp |
| Tipos de cuantización | GGUF (archivo `makima-v1.gguf`, ~49 MB); safetensors en el repo |
| Idiomas soportados | inglés (en) |
| Licencia | falcon-llm-license (other) |
| Formato de pesos | safetensors y GGUF |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | tiiuae/Falcon-H1-Tiny-90M-Instruct |
| Librería | transformers (5.x, con soporte Falcon-H1) |

## Arquitectura y entrenamiento

Makima hereda la arquitectura del modelo base Falcon-H1-Tiny-90M-Instruct, de la familia Falcon-H1 del Technology Innovation Institute. La model card no detalla la composición interna de capas ni la proporción entre atención y componentes de espacio de estados; solo se indica que es un fine-tune del modelo Instruct de 90M. El entrenamiento se realizó sobre una mezcla de datasets declarados: HuggingFaceFW/finewiki, HuggingFaceTB/smoltalk2, rajpurkar/squad_v2, hotpotqa/hotpot_qa, Salesforce/xlam-function-calling-60k y NousResearch/hermes-function-calling-v1. Esta combinación sugiere un ajuste orientado a respuesta fundamentada en pasajes (RAG), preguntas multihop y llamadas a funciones.

El sistema completo no es solo el modelo: incorpora una capa de recuperación BM25 sobre 42.317 pasajes extraídos de 7.501 artículos de Wikipedia, con refuerzos por título, acrónimo y "quick facts". Los tres mejores pasajes se inyectan como notas numeradas y el modelo aprende a citarlas como [1], [2], [3]. Además, se incluyen mecanismos externos al modelo: una comprobación de nombres (si un nombre de la pregunta no aparece en las notas, no se ejecuta el modelo), una comprobación de números (todo número de la respuesta debe aparecer en notas, pregunta o resultados de herramientas) y un bucle de una ronda de llamadas a herramientas con hasta 3 llamadas. No se especifica en la información disponible si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con respuestas breves y citadas.
- Respuesta fundamentada en pasajes recuperados (RAG) con citas numéricas [1], [2], [3] y tarjetas de fuente.
- Abstención explícita: declara "no está en mis notas" cuando la biblioteca no cubre la pregunta.
- Uso de herramientas (function calling): seis herramientas integradas (`calc`, `convert`, `rocket_dv`, `weight_on`, `light_delay`, `mars_time`), con una ronda de llamadas por pregunta y hasta 3 llamadas.
- Herramientas definidas por el usuario mediante nombre, descripción, parámetros JSON y JavaScript en un worker aislado.
- RAG sobre documentos propios: admite texto, Markdown, PDF, JSON, CSV y HTML, divididos en pasajes y buscados junto a la biblioteca, todo en el dispositivo.
- Conversación multi-turno limitada: conserva los dos últimos intercambios y reutiliza la pregunta previa para seguimientos cortos.
- Ejecución sin conexión en navegador (WebAssembly), terminal (llama.cpp) y Python (transformers).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento de varios pasos más allá de la ronda única de herramientas.

## Casos de uso

- Consulta de divulgación espacial sin conexión: un usuario pregunta por datos de misiones, cohetes o historia aeroespacial y el modelo responde citando el artículo de Wikipedia correspondiente, útil en entornos con conectividad limitada o restringida.
- Asistente integrado en una aplicación web estática: el paquete de ~67 MB se descarga una vez y el navegador ejecuta el modelo con WebAssembly, sin backend ni costes de servidor.
- Atención al cliente sobre documentación propia: se cargan manuales en PDF o Markdown y el modelo responde citando el pasaje exacto, con la comprobación de nombres para evitar respuestas sobre entidades ausentes en la documentación.
- Cálculo técnico asistido: las herramientas `rocket_dv`, `weight_on` y `light_delay` permiten resolver ecuaciones de cohete, pesos en otros cuerpos y retardos de luz dentro de una conversación, con resultados verificables.
- Prototipado de agentes con function calling en local: sirve como banco de pruebas de bajo coste para diseñar esquemas de herramientas y flujos de una ronda de llamadas antes de migrar a modelos mayores.
- Educación y talleres: al ejecutarse en un portátil o teléfono sin GPU dedicada y sin enviar datos a la nube, es adecuado para demostraciones en aula sobre RAG, citas y abstención.
- Terminal para investigadores: el kit de Node.js permite consultar notas locales (`--docs`) y herramientas propias (`--tools`) desde línea de comandos en máquinas sin acelerador.

## Benchmarks y rendimiento

La model card publica una evaluación propia sobre preguntas no vistas en entrenamiento:

| Métrica | Resultado |
|---|---|
| Preguntas de biblioteca respondidas correctamente | 48 de 70 |
| Respuestas con cita de fuente | 58 de 70 |
| Respuestas con un número ausente en las fuentes | 2 de 70 (42 de 70 en el modelo antes del ajuste) |
| Selección correcta de herramienta integrada | 30 de 32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantización GGUF (~49 MB de pesos más overhead de contexto y runtime); en safetensors, ~0,2 GB de pesos en fp32/bf16 más activaciones.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura, aunque no es necesario.
- Cabe en cualquier GPU consumer y en dispositivos móviles; el demo web funciona en una pestaña de navegador.
- Opciones de despliegue: llama.cpp (`llama-server`), Node.js 18 o superior con el kit incluido, navegador con WebAssembly, y transformers 5.x en Python.
- Latencia y throughput: no disponibles en la información proporcionada; el contexto de ejemplo en llama.cpp es de 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Makima | 91,1 M | no disponible (ejemplo a 4096) | RAG integrado + herramientas, sin conexión | falcon-llm-license | Hugging Face, GGUF y safetensors |
| Falcon-H1-Tiny-90M-Instruct (base) | ~90 M | no disponible | Instrucción general | falcon-llm-license | Hugging Face |
| Modelos tiny de propósito general (por ejemplo, Qwen2.5-0.5B) | ~500 M | 32k (según familia) | Instrucción general | varía | Hugging Face |

La comparación con alternativas de la misma categoría (modelos tiny con RAG y function calling integrados) no está disponible en la información proporcionada; Makima se distingue por empaquetar recuperación, comprobaciones y herramientas en un único artefacto de ~49 MB.

## Limitaciones y advertencias

- Solo admite inglés; no se documenta soporte multilingüe.
- La biblioteca cubre únicamente 7.501 artículos de Wikipedia en inglés; fuera de ese dominio el modelo debe abstenerse y su utilidad depende de los documentos que aporte el usuario.
- El modelo tiende a rechazar preguntas que sí podría responder (debilidad reconocida en la model card).
- La ventana de contexto efectiva no está documentada; el ejemplo de llama.cpp usa 4096 tokens y la conversación conserva solo los dos últimos intercambios.
- Una sola ronda de llamadas a herramientas por pregunta (máximo 3 llamadas), lo que limita flujos de agente de varios pasos.
- Riesgo de alucinación mitigado, no eliminado: la comprobación de números es una advertencia, no un bloqueo, y las citas pueden ser incorrectas.
- Licencia falcon-llm-license: es necesario revisar los términos de TII antes de uso comercial; no es una licencia permisiva estándar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La fecha de creación indicada (2026-12-06) resulta anómala y conviene verificarla antes de citarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Redhanuman/makima
- Demo Space: https://huggingface.co/spaces/Redhanuman/makima
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Instruct
- Licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Autor (ixchio): https://github.com/ixchio
- Datasets: https://huggingface.co/datasets/HuggingFaceFW/finewiki, https://huggingface.co/datasets/HuggingFaceTB/smoltalk2, https://huggingface.co/datasets/rajpurkar/squad_v2, https://huggingface.co/datasets/hotpotqa/hotpot_qa, https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k, https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
