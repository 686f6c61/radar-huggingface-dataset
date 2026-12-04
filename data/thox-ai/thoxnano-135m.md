# Thox-ai/ThoxNano-135M

## Resumen

ThoxNano-135M es un ajuste fino del modelo base SmolLM-135M de Hugging Face, desarrollado por Thox-ai como el modelo de menor tamano de su linea de dispositivos THOX, concretamente para el nivel ThoxKey. Se trata de un fine-tune mediante LoRA de rango 32 sobre un corpus propio de 982 ejemplos de conversacion, uso de herramientas y factualidad, cuyos pesos se han fusionado en los pesos base. El objetivo declarado no es competir en capacidad bruta, sino proporcionar identidad, voz y comportamiento de enrutamiento de intenciones en el dispositivo, delegando el conocimiento factual en la capa de servicio.

El modelo resuelve un problema muy concreto: disponer de un generador de texto extremadamente ligero (134,5 millones de parametros) que quepa en dispositivos con presupuesto de memoria muy reducido y que sirva como primera capa conversacional en una arquitectura de malla (mesh), donde un host conectado realiza el computo pesado y aporta los hechos. Su relevancia actual reside en la tendencia hacia el despliegue local-first y on-device, donde modelos de este tamano permiten inferencia en CPU y en hardware de gama baja.

La arquitectura es la de SmolLM-135M, un transformer decoder-only, y el repositorio distribuye pesos en safetensors, una cuantizacion GGUF Q4_K_M de aproximadamente 105 MB, un Modelfile de Ollama y la plantilla de chat. La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M; pesos completos en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M), Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de SmolLM-135M, un transformer decoder-only de 135 millones de parametros. Sobre esa base, Thox-ai aplico un ajuste fino supervisado (SFT) mediante LoRA de rango 32, entrenado sobre un corpus propio de 982 ejemplos que combinan conversacion, uso de herramientas y factualidad. Posteriormente, los adaptadores LoRA se fusionaron en los pesos base, de modo que el repositorio distribuye un unico conjunto de pesos ya fusionado, sin adaptadores separados.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal; el modelo hereda la arquitectura del base sin modificaciones estructurales declaradas. El repositorio incluye un archivo `training_summary.json` y una plantilla de chat propia (`chat_template.jinja`).

## Capacidades

- Generacion de texto conversacional de respuesta muy corta, orientada a intercambios triviales.
- Enrutamiento de intenciones (routing intents) dentro de la jerarquia de dispositivos THOX.
- Uso de herramientas y function calling a nivel basico, segun el corpus de entrenamiento declarado.
- Comportamiento de identidad y voz del producto (tono, formato de respuesta).
- Capacidad multilingue limitada: solo se declara soporte de ingles.
- No se declaran capacidades de vision, audio, modo de razonamiento extendido ni agentes multi-paso autonomos.

## Casos de uso

- Primera capa conversacional en el dispositivo ThoxKey: el modelo gestiona saludos, confirmaciones y respuestas triviales localmente, reduciendo la latencia y el consumo de red antes de escalar a un nodo de malla mayor.
- Enrutamiento de intenciones: clasifica la peticion del usuario en categorias predefinidas para decidir si se responde en local o se delega a un modelo mayor en el host conectado.
- Asistente de voz o interfaz de comandos en hardware de gama baja: al ocupar aproximadamente 105 MB en Q4_K_M, puede ejecutarse en dispositivos con 4 GB o menos de memoria, incluyendo un host de sobremesa.
- Prototipado rapido de productos con identidad de marca: sirve para validar plantillas de chat, tono y flujo de conversacion antes de invertir en modelos mayores.
- Despliegue local-first con Ollama: integracion en un pipeline de desarrollo mediante `ollama run`, util para pruebas de integracion continuas de la capa conversacional.
- Filtrado y preprocesado de consultas: dado su bajo coste computacional, puede actuar como clasificador o generador de etiquetas en flujos donde la precision no es critica.
- Demostraciones educativas de fine-tuning LoRA: el repositorio documenta el procedimiento y los artefactos, lo que lo hace util como ejemplo de ajuste de un modelo de 135M.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la puerta de factualidad propia del autor, GATE49 (49 preguntas, solo pesos, sin grounding de la capa de servicio, conjunto de desarrollo ponderado por absteccion):

| Benchmark | Resultado |
|---|---|
| GATE49 (total) | 23/49, media 3,0/5 |
| Fallos graves (hard failures) | 10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,10 GB para el GGUF Q4_K_M; en torno a 0,27 GB para los pesos safetensors en precision completa.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer moderna (por ejemplo, GTX 1060 o superior) es mas que suficiente, aunque no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU consumer y en practicamente cualquier sistema con 4 GB o mas de RAM.
- Opciones de despliegue: Ollama (via `ollama run Thox-ai/thoxnano-135m`), llama.cpp con el GGUF, y carga directa de safetensors con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en CPU a velocidad interactiva en hardware moderno, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxNano-135M | 135M | no disponible | Apache-2.0 | Hugging Face, Ollama | Fine-tune LoRA de SmolLM-135M, solo ingles |
| SmolLM-135M (base) | 135M | no disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste de identidad ni routing |
| SmolLM2-135M | 135M | no disponible | Apache-2.0 | Hugging Face | Generacion posterior de la familia SmolLM |
| Qwen2.5-0.5B | 0,5B | no disponible | Apache-2.0 | Hugging Face | Mayor capacidad, mayor huella de memoria |

Los datos de contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Techo de capacidad muy bajo por el tamano: se esperan respuestas cortas y superficiales, con ecos ocasionales de plantilla.
- Las respuestas factuales a partir de los pesos desnudos no son fiables; el propio autor exige grounding en la capa de servicio para cualquier dato de THOX.
- Resultado debil en la puerta de factualidad propia (23/49, 10 fallos graves), reconocido por el autor como postura esperada a este tamano.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- El build no ha sido cualificado en el hardware real del dispositivo ThoxKey.
- Uso fuera de alcance: decisiones medicas, legales o de seguridad sin supervision humana.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no debe presentarse como fuente autonoma de hechos.
- Riesgo de alucinacion elevado en cualquier consulta que requiera conocimiento del mundo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxNano-135M
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Sitio del fabricante: https://www.thox.ai
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-135M
