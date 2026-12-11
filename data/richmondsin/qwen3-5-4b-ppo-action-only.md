# richmondsin/Qwen3.5-4B-PPO-Action-Only

## Resumen

Qwen3.5-4B-PPO-Action-Only es un ajuste fino del modelo multimodal Qwen/Qwen3.5-4B publicado por el usuario richmondsin en Hugging Face. Se trata de un modelo completo (no un adaptador) en el que se ha integrado una LoRA entrenada con PPO (optimización de política proximal) y orientada exclusivamente a la generación de acciones, según indica el propio nombre del repositorio. El resultado es un modelo de 4.659.865.088 parámetros en formato safetensors, con pipeline image-text-to-text, es decir, capaz de procesar entradas de imagen y texto.

La relevancia de esta ficha es doble. Por un lado, documenta una práctica habitual en el ecosistema abierto: tomar un modelo base potente y publicar variantes ajustadas con RL para tareas concretas. Por otro, advierte de que la información disponible es muy escasa: el autor no incluye model card descriptiva, no declara licencia, no especifica idiomas y no publica resultados de evaluación. Cualquier evaluación rigurosa debe hacerse contra el modelo base y con validación propia.

El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5 de Alibaba, de arquitectura transformer densa con capacidades multimodales. Este derivado concreto está pensado para escenarios donde se espera que el modelo emita acciones estructuradas (por ejemplo, en entornos de agente o control), aunque el autor no detalla el formato exacto de dichas acciones ni el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (heredada de Qwen3.5-4B); el autor no detalla la arquitectura interna |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene pesos bf16 en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | LoRA integrada (merged), r 16, alpha 32, 200 modulos |
| Tamano del repositorio | 9.3 GB |

## Arquitectura y entrenamiento

El modelo es un merge completo de un adaptador LoRA sobre Qwen3.5-4B. Según la model card, el adaptador tiene rango 16, alpha 32 y afecta a 200 módulos LoRA. La regla de fusión aplicada es W ← W + (lora_alpha / r) · B @ A, con escala 2, calculada en fp32 y almacenada en bf16. El hash sha256 del adaptador original es dfb9d21b9ec218c3681b8858f5c3fa8f9067656ba111c1cae7ee9b2a3af3d1cd, lo que permite verificar la procedencia del ajuste.

El entrenamiento declarado es PPO (optimización de política proximal), un algoritmo de aprendizaje por refuerzo. El sufijo "Action-Only" sugiere que la recompensa se centró en la generación de acciones y no en texto libre, aunque el autor no publica la función de recompensa, el dataset, el número de pasos ni la composición de las trayectorias. Tampoco se indica si hubo etapas previas de SFT, DPO o RLHF adicionales. No hay información sobre datos de entrenamiento, número de tokens, ni innovaciones técnicas específicas de este derivado más allá del propio merge.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), por lo que puede recibir entradas visuales junto con instrucciones textuales.
- Generación de acciones estructuradas: el ajuste PPO "Action-Only" está orientado a emitir acciones, presumiblemente en formato de agente o control, aunque el autor no documenta el esquema exacto.
- Soporte de conversación multi-turno, según la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue en infraestructura de inferencia gestionada.
- Capacidades multilingües: no disponibles; no se declaran idiomas en la model card.
- Tool calling, function calling y modo thinking: no documentados por el autor; no se puede confirmar su disponibilidad.

## Casos de uso

- Agentes de control en entornos simulados: el ajuste PPO orientado a acciones permite usar el modelo como política que emite acciones a partir de observaciones textuales o visuales, por ejemplo en tareas de navegación o manipulación dentro de un simulador.
- Automatización de flujos con decisiones estructuradas: en pipelines donde cada paso requiere elegir una acción de un conjunto predefinido (abrir ticket, escalar, consultar API), el modelo puede generar la acción directamente en lugar de texto libre.
- Asistentes multimodales con salida accionable: al aceptar imagen y texto, puede recibir una captura de pantalla o un documento y devolver la acción siguiente en un proceso de soporte o tramitación.
- Investigación en RL aplicado a LLM: sirve como punto de partida reproducible para estudiar cómo un ajuste PPO con LoRA afecta al comportamiento del modelo base, gracias al hash del adaptador y a la regla de merge documentada.
- Evaluación comparativa de merges: útil para medir la degradación o mejora que introduce un merge bf16 de una LoRA sobre el modelo base en tareas de razonamiento y visión.
- Prototipado de sistemas de decisión con contexto visual: por ejemplo, clasificación de incidencias a partir de imágenes con emisión de una acción de enrutamiento, siempre con validación humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB para contextos moderados.
- Cuantización a 8 bits: entorno a 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB con contexto limitado.
- Cuantización a 4 bits: entorno a 3 GB de pesos, viable en GPUs de 6-8 GB, con pérdida de calidad no evaluada por el autor.
- GPUs recomendadas: A100 40/80 GB o H100 para producción con lotes grandes; RTX 4090 (24 GB) para bf16 con contexto amplio; RTX 3090, 4080 o 4070 Ti para cuantización 8 bits.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o más con cuantización; en bf16 se recomienda 16 GB o más.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving; llama.cpp u Ollama solo si se generan pesos GGUF, que no están publicados en el repositorio.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-PPO-Action-Only | 4,66 B | No disponible | Imagen + texto | No disponible | Hugging Face (85 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B | No disponible en esta ficha | Imagen + texto | Segun el modelo base | Hugging Face |
| Derivados comunitarios tipo LoRA-merge sobre Qwen | Variable (~4 B) | Heredado del base | Texto o multimodal | Habitualmente la del base | Hugging Face |

La comparación con el modelo base es la más relevante: este derivado añade un ajuste PPO orientado a acciones, pero no documenta mejoras medibles ni garantiza que las capacidades generales del base se conserven. Frente a otros derivados comunitarios, la diferencia principal es la trazabilidad del merge (hash y regla explícita), que facilita la reproducibilidad.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre dataset, recompensa, hiperparámetros de PPO ni evaluación.
- Licencia no declarada: no se puede asumir uso comercial; es imprescindible contactar con el autor o verificar la licencia del modelo base Qwen3.5-4B antes de cualquier despliegue en producción.
- Idiomas no declarados: no se puede garantizar un rendimiento multilingüe aceptable.
- Riesgo de alucinación y de acciones inválidas: un ajuste PPO "Action-Only" puede sesgar la salida hacia el espacio de acciones visto en entrenamiento y degradar la generación de texto libre.
- El merge en bf16 puede introducir pequeñas diferencias numéricas respecto al adaptador original; no hay evaluación que cuantifique ese efecto.
- Sin benchmarks publicados: cualquier afirmación de rendimiento debe validarse con una evaluación propia contra el modelo base.
- Uso en agentes reales: requiere supervisión humana y mecanismos de validación de acciones, dado que no se documentan salvaguardas.
- Sesgos: no documentados; se heredan los del modelo base, que tampoco se detallan en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-PPO-Action-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
