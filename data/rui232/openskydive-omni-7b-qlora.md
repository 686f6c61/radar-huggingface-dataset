# rui232/openskydive-omni-7b-qlora

## Resumen

OpenSkydive Omni-7B QLoRA es un adaptador LoRA de 4 bits (QLoRA) entrenado sobre el modelo base Qwen/Qwen2.5-Omni-7B y publicado por el usuario rui232. Se trata de una política de computer-use multimodal (omni-VLA) para el agente OpenSkydive: recibe una captura de pantalla del escritorio, opcionalmente una instrucción hablada en WAV, el texto de la tarea y el historial reciente, y devuelve una acción JSON estructurada (click, type, drag, scroll, key, wait, annotate, ask, done) o un bloque de dos acciones.

El adaptador se entrenó con QLoRA de 4 bits NF4 sobre las proyecciones de atención y MLP del thinker de Qwen2.5-Omni-7B (r=16, alpha=32, dropout 0.05), con los torres de audio y visión congelados, totalizando 40,37 M de parámetros entrenables (0,797 % del thinker). El conjunto de entrenamiento es pequeño (256 registros mixtos: 128 de escritorio virtual v2 y 128 de demostraciones reales de VideoCUA/ServiceNow), por lo que se posiciona como un artefacto de investigación más que como un modelo de propósito general.

Su relevancia radica en demostrar que un adaptador ligero sobre un modelo omni (texto, visión y audio) puede ejecutarse en una GPU de consumo de 16 GB (RTX 5060 Ti) con carga en 4 bits, y en servir como referencia reproducible para políticas de agentes GUI con acciones estructuradas y contexto temporal de dos fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (PEFT) sobre Qwen2.5-Omni-7B (thinker transformer multimodal con torres de audio y visión) |
| Parametros totales | Aproximadamente 11B en el modelo combinado (thinker de 7B más torres de audio y visión); adaptador de 40,37M parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits NF4 con doble cuantización y cómputo en bf16 (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Qwen Research License Agreement (other / qwen-research); uso no comercial de investigación y evaluación |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-Omni-7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el thinker de Qwen2.5-Omni-7B, un transformer multimodal que combina un modelo de lenguaje con torres de visión y audio. Los módulos adaptados son las proyecciones de atención y MLP del thinker (q, k, v, o, gate, up, down) con rango 16, alpha 32 y dropout 0,05; las torres de audio y visión permanecen congeladas. El entrenamiento emplea QLoRA de 4 bits NF4 con doble cuantización y cómputo en bf16, una época, acumulación de gradiente de 8, tasa de aprendizaje 1e-4 con decaimiento coseno, 32 pasos de optimizador, enmascarado de pérdida solo en la respuesta, checkpointing de gradiente y un límite de 262144 píxeles por imagen.

Los datos de entrenamiento consisten en 256 registros mixtos balanceados: 128 registros de escritorio virtual v2 y 128 demostraciones reales de VideoCUA (ServiceNow), con 104 bloques de dos acciones y 165 registros con contexto temporal de imagen previa; se reservaron 48 registros para evaluación. El entrenamiento se completó en 1000 segundos en una NVIDIA RTX 5060 Ti de 16 GB con un pico de 13,6 GB de VRAM, reduciendo la pérdida de 1,5803 a 0,3111 (media 0,5156). La salida del modelo es un objeto JSON de acción con un esquema fijo de doce verbos posibles o un bloque `{"actions":[...]}` de dos acciones.

## Capacidades

- Generación de acciones estructuradas en JSON para control de escritorio: click, double_click, right_click, move, drag, scroll, type, key, wait, annotate, ask y done.
- Comprensión de capturas de pantalla como entrada visual, con opción de dos fotogramas (imagen actual y anterior) para contexto temporal.
- Procesamiento de instrucciones habladas en formato WAV mediante la torre de audio del modelo base.
- Razonamiento multi-paso limitado: puede emitir bloques de dos acciones encadenadas y mantener historial reciente de la tarea.
- Soporte multilingüe en inglés y chino heredado del modelo base.
- Integración con el agente OpenSkydive, que aporta clasificadores de seguridad por niveles y un monitor de razonamiento opcional.
- No incluye modo de pensamiento explícito ni capacidades de generación de código o matemáticas más allá de las del modelo base.

## Casos de uso

- Automatización de tareas de escritorio en entornos virtuales: el adaptador traduce capturas de pantalla e instrucciones en acciones JSON que un agente puede ejecutar sobre un escritorio virtual, útil para prototipos de agentes GUI en investigación.
- Evaluación reproducible de políticas computer-use: al publicarse junto al código de entrenamiento y evaluación de OpenSkydive (Apache-2.0), sirve como línea base para comparar adaptadores de 3B y 7B en tareas de grounding de coordenadas.
- Asistentes de accesibilidad con entrada de voz: la combinación de instrucción hablada en WAV y captura de pantalla permite prototipar interfaces donde el usuario dicta una acción y el sistema la traduce a una operación concreta.
- Investigación sobre QLoRA multimodal: el adaptador documenta hiperparámetros, pérdida y consumo de VRAM, por lo que es un caso de estudio para ajustar modelos omni de 7B en GPU de 16 GB.
- Pipelines de demostración con ServiceNow/VideoCUA: los 128 registros reales de VideoCUA permiten reproducir experimentos sobre cuatro aplicaciones y 59 tareas del conjunto CUA-Suite.
- Generación de datos sintéticos de acciones: el esquema JSON fijo y el bloque de dos acciones facilitan la creación de trayectorias etiquetadas para entrenar otros agentes.
- Pruebas de integración de agentes con salvaguardas externas: al no incluir entrenamiento de seguridad, se usa junto al clasificador por niveles de OpenSkydive para validar el flujo completo antes de desplegar.

## Benchmarks y rendimiento

Evaluación con decodificación greedy en una RTX 5060 Ti de 16 GB (base en 4 bits NF4, cómputo bf16, 262144 píxeles por imagen, eos_token_id explícito):

| Conjunto de evaluación | Modelo | Next-action exact | Parsed | Latencia media | Closed-loop |
|---|---|---|---|---|---|
| virtual_v2 (24 registros / 8 tareas) | 7B base | 5/24 (20,8 %) | 20/24 (83,3 %) | 2,35 s | 0/8 |
| virtual_v2 | + este QLoRA (1 época) | 10/24 (41,7 %) | 24/24 (100 %) | 3,43 s | 1/8 (12,5 %) |
| VideoCUA held-out (32 registros) | 7B base | 1/32 (3,1 %) | 27/32 (84,4 %) | 2,69 s | — |
| VideoCUA held-out | + este QLoRA (1 época) | 2/32 (6,2 %) | 32/32 (100 %) | 3,19 s | — |

El adaptador mejora la coincidencia exacta y la tasa de parseo respecto al modelo base, pero el autor lo describe como claramente subentrenado con 1 época y 32 pasos sobre 256 registros; la mayoría de errores son de grounding de coordenadas. Para comparación, el adaptador de 3B v2 (2 épocas) alcanza un 95,8 % de coincidencia exacta y 7/8 de rollout.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13,6 GB de pico con la base en 4 bits NF4 y cómputo bf16, según el entrenamiento; la inferencia con la misma configuración cabe en 16 GB.
- GPU recomendadas: NVIDIA RTX 5060 Ti de 16 GB (usada en entrenamiento y evaluación); cualquier GPU con al menos 16 GB de VRAM y soporte de bf16.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o superiores; no se documenta funcionamiento en GPUs de 8 GB.
- Opciones de despliegue: transformers con bitsandbytes y PEFT (PeftModel sobre Qwen2_5OmniThinkerForConditionalGeneration); el repositorio incluye el script training/evaluate_omni.py con opciones --load-in-4bit y --dtype bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2,35 s por paso con el modelo base y 3,43 s con el adaptador en virtual_v2; 2,69 s y 3,19 s respectivamente en VideoCUA. El autor advierte que no es un modelo en tiempo real ni sostiene una latencia de 500 ms con transformers.generate.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive Omni-7B QLoRA (este) | ~11B totales, 40,37M entrenables | No disponible | 41,7 % exact en virtual_v2, 100 % parseo | Qwen Research (no comercial) | Hugging Face, 28 descargas |
| OpenSkydive Omni-3B compact L2 | 3B base, adaptador LoRA | No disponible | 95,8 % exact en virtual_v2 (2 épocas), 7/8 rollout | No disponible | Hugging Face (rui232/openskydive-omni-3b-compact-lora) |
| Qwen2.5-Omni-7B base | 7B thinker más torres | No disponible | 20,8 % exact en virtual_v2, 83,3 % parseo | Qwen Research | Hugging Face (Qwen/Qwen2.5-Omni-7B) |

## Limitaciones y advertencias

- Artefacto de investigación pequeño: solo 256 registros de entrenamiento y un subconjunto de VideoCUA con cuatro aplicaciones y 59 tareas; no es un modelo de computer-use de propósito general y no se evaluó en OSWorld ni en escritorios reales más allá de la muestra de VideoCUA.
- Subentrenamiento: con 1 época y 32 pasos la coincidencia exacta es baja (41,7 % en virtual_v2 y 6,2 % en VideoCUA); los errores se concentran en el grounding de coordenadas.
- Dependencia de QLoRA: el adaptador requiere la base en 4 bits o un modelo fusionado en bf16; la latencia en dispositivo es de segundos por paso con transformers.generate, no apta para tiempo real.
- Sin entrenamiento de seguridad: el modelo no incorpora salvaguardas; la seguridad depende del clasificador por niveles y del monitor de razonamiento opcional de OpenSkydive.
- Licencia restrictiva: derivado de Qwen2.5-Omni-7B bajo Qwen Research License Agreement, solo para investigación y evaluación no comercial; el uso comercial requiere una licencia separada de Alibaba Cloud.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano.
- Riesgo de alucinación en la generación de acciones JSON y de coordenadas incorrectas en capturas complejas; el parseo del 100 % no garantiza acciones válidas semánticamente.
- Proyecto independiente no afiliado ni respaldado por OpenAI ni por Alibaba Cloud.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/rui232/openskydive-omni-7b-qlora
- Modelo base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Repositorio OpenSkydive: https://github.com/wr-web/openskydive
- Documentación de entrenamiento omni: https://github.com/wr-web/openskydive/blob/main/docs/OMNI_TRAINING.md
- Documentación de latencia y niveles: https://github.com/wr-web/openskydive/blob/main/docs/LATENCY_AND_TIERS.md
- Adaptador compacto L2 de 3B: https://huggingface.co/rui232/openskydive-omni-3b-compact-lora
- Paper CUA-Suite (arXiv:2603.24440): https://arxiv.org/abs/2603.24440
