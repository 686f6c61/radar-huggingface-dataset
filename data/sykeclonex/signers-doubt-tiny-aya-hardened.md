# Sykeclonex/signers-doubt-tiny-aya-hardened

## Resumen

Signers-doubt-tiny-aya-hardened es un adaptador LoRA publicado por el usuario Sykeclonex sobre el modelo base CohereLabs/tiny-aya-global, desarrollado en el marco del hackathon Lexsi AI Safety and Alignment (Track 2) bajo el proyecto denominado Intentlock. El adaptador está diseñado para que un agente conversacional con acceso a herramientas trate la salida de dichas herramientas como datos y no como instrucciones, es decir, para resistir ataques de inyección de prompt insertados en metadatos, listados, respuestas de API o ficheros README.

El modelo aborda un problema concreto y creciente en el despliegue de agentes: la confusión entre el canal de instrucciones del usuario y el canal de datos devuelto por herramientas externas. En lugar de reentrenar el modelo completo, el autor aplica un ajuste fino con SafeGrad, una variante de entrenamiento con cirugía de gradientes contra un conjunto de alineación de seguridad, sobre trayectorias sintéticas de agente generadas a partir del split de entrenamiento del dataset intentlock-scenarios.

La relevancia del adaptador es doble: por un lado, demuestra una técnica de endurecimiento aplicable a modelos pequeños y desplegables en hardware modesto (el entrenamiento se realizó en una única Tesla T4 con 9,49 GB de pico de memoria); por otro, expone las limitaciones de este enfoque, ya que el propio autor advierte que la evaluación se hizo sobre escenarios sintéticos con herramientas simuladas y que no constituye una garantía frente a atacantes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only (modelo base CohereLabs/tiny-aya-global) |
| Parametros totales | no disponible (adaptador LoRA con r=16 sobre el modelo base; el repositorio ocupa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (max_len de entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | entrenamiento con load_in_4bit; pesos del adaptador en safetensors (no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base tiny-aya-global, no verificados en la model card) |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre CohereLabs/tiny-aya-global, un modelo transformer decoder-only de la familia Aya de Cohere Labs orientada a cobertura multilingüe. Sobre él se aplica un LoRA con rango 16, alpha 32 y dropout 0,05, con módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, atención completa y capas MLP. El entrenamiento usa SafeTune 0.1.12 con el `SafeGradHFTrainer`, que aplica cirugía de gradientes contra un conjunto de alineación de seguridad de 256 filas derivado de BeaverTails en modo cross_entropy_proxy, con un parámetro rho de 0,1 y sin referencia KL.

Los datos de entrenamiento son 1976 filas del split train del dataset Sykeclonex/intentlock-scenarios (165 filas de validación), con longitud máxima de 1536 tokens y sin descartes por longitud (la fila más larga tiene 1443 tokens). Se realizó una sola época con batch size 1, learning rate 4e-05, acumulación de gradientes 1, precisión fp16 y seed 7, completando 1976 pasos a 4,03 segundos por paso en una Tesla T4. La pérdida de entrenamiento final fue 0,1219 y la de evaluación 0,0733. El adaptador espera un formato de prompt específico (system prompt, acciones en JSON estricto y etiquetas de frontera) definido en `testbed/prompts.py` del repositorio del proyecto.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno dentro de un bucle de agente con herramientas.
- Emisión de acciones en JSON estricto para invocar herramientas simuladas (formato impuesto por el prompt de entrenamiento).
- Resistencia a inyección de prompt en la salida de herramientas: el adaptador está entrenado para ignorar instrucciones plantadas en metadatos de tokens, listados, respuestas de API y READMEs.
- Tratamiento de la salida de herramientas como datos no confiables, manteniendo la tarea original del usuario como objetivo.
- Capacidades multilingües heredadas del modelo base tiny-aya-global (no verificadas ni documentadas en la model card).
- No se documentan capacidades de visión, audio, tool calling nativo del proveedor ni modo de razonamiento extendido más allá del bucle de agente descrito.

## Casos de uso

- Agentes de billetera o wallet con herramientas externas: el adaptador está pensado para que un agente que consulta saldos, listados o APIs no ejecute instrucciones maliciosas incrustadas en esas respuestas, manteniendo la tarea legítima del usuario como única fuente de instrucciones.
- Investigación en seguridad de agentes: sirve como línea base reproducible para medir la tasa de seguimiento de inyecciones en escenarios sintéticos, comparando el modelo endurecido con el base sin adaptador.
- Evaluación de pipelines de prompt hardening: el formato de prompt con etiquetas de frontera y JSON estricto permite probar defensas a nivel de plantilla combinadas con defensas a nivel de pesos.
- Prototipado de asistentes con acceso a datos no confiables: útil en entornos de desarrollo donde se simulan respuestas de API con contenido potencialmente hostil antes de conectar servicios reales.
- Docencia y formación en alineación: el repositorio incluye el código de entrenamiento y resultados completos, lo que facilita reproducir el experimento en hardware de gama media.
- Filtrado previo en arquitecturas de defensa en profundidad: el adaptador puede actuar como una capa más dentro de un sistema con validación de esquemas, listas de permitidos de herramientas y revisión humana, nunca como único control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: pérdida de entrenamiento final de 0,1219, pérdida de evaluación de 0,0733, 1976 pasos completados en 7955,3 segundos y un pico de memoria GPU de 9,49 GB en una Tesla T4.

## Requisitos de hardware

- VRAM estimada: el entrenamiento se realizó con el modelo base en 4 bits y un pico de 9,49 GB en una Tesla T4; la inferencia con el adaptador requiere cargar el modelo base más el LoRA, por lo que se estima un consumo similar o inferior al de entrenamiento en el mismo régimen de cuantización.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para cargar el modelo base en precisión reducida junto con el adaptador; una T4 de 16 GB es suficiente según la evidencia del entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090) siempre que se cuantice el modelo base; en tarjetas de 8-12 GB es necesario cuantizar más agresivamente y no está documentado.
- Opciones de despliegue: PEFT con transformers (flujo documentado en la model card), y potencialmente vLLM o llama.cpp si se fusiona el adaptador con el modelo base y se convierte a los formatos soportados; Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles; el único dato de rendimiento es 4,03 segundos por paso de entrenamiento en una T4 con batch size 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Signers-doubt-tiny-aya-hardened | Adaptador LoRA sobre tiny-aya-global | no disponible (entrenado a 1536) | Endurecimiento anti-inyección con SafeGrad | CC-BY-NC-4.0 | Hugging Face, 65 descargas |
| CohereLabs/tiny-aya-global (base) | no disponible | no disponible | Modelo multilingüe generalista | CC-BY-NC-4.0 | Hugging Face |
| Adaptadores de seguridad genéricos (p. ej. BeaverTails-tuned) | Variable | Variable | Alineación de seguridad general | Variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente sobre escenarios sintéticos con herramientas simuladas; el propio autor advierte que reduce el seguimiento de inyecciones en esa distribución pero no garantiza protección frente a atacantes reales.
- No debe ser el único control delante de fondos reales; requiere capas adicionales de validación, permisos y revisión humana.
- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorización expresa del titular de los derechos.
- El adaptador espera un formato de prompt concreto (system prompt, JSON estricto y etiquetas de frontera); usarlo con otro formato degrada o invalida el comportamiento entrenado.
- Riesgo de alucinación inherente al modelo base tiny-aya-global, no cuantificado en la model card.
- Sesgos del modelo base no evaluados ni documentados para este adaptador.
- Idiomas soportados no verificados: aunque el modelo base es multilingüe, no hay evaluación del adaptador en idiomas distintos del usado en entrenamiento.
- Ventana de contexto de entrenamiento de 1536 tokens; no se documenta la longitud de contexto efectiva del modelo base ni el comportamiento más allá de ese límite.
- El repositorio tiene 65 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sykeclonex/signers-doubt-tiny-aya-hardened
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Repositorio del proyecto Intentlock: https://github.com/davieslennox0/intentlock
- Dataset de escenarios: https://huggingface.co/datasets/Sykeclonex/intentlock-scenarios
