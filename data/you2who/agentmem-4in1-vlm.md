# you2who/AgentMem-4in1-VLM

## Resumen

AgentMem 4-in-1 VLM es un adaptador LoRA sobre Qwen3-VL-4B-Instruct desarrollado por el usuario you2who en el marco del proyecto AgentMem, orientado a robótica y manipulación con memoria. El modelo implementa un agente visión-lenguaje compartido que sirve simultáneamente a cuatro benchmarks de robótica con memoria de largo horizonte: RoboMME, LIBERO-Mem, RMBench y RoboDojo-Mem, cubriendo 42 tareas en total.

La propuesta central es la unificación: en lugar de entrenar un VLM distinto por benchmark, se entrena un único adaptador compartido que se combina con los pesos VLA específicos de cada entorno. El checkpoint publicado corresponde a la época 3 del entrenamiento (paso 119361) y se distribuye como adaptador PEFT en safetensors, sin incluir los pesos base de Qwen ni los pesos de acción.

Es relevante para investigadores en robótica porque demuestra que un solo agente VLM de 4B parámetros puede mantener un rendimiento competitivo frente a adaptadores especializados por benchmark, con diferencias de entre -3,5 y +2,1 puntos porcentuales en tasa de éxito según el entorno. El repositorio ocupa 0,1 GB y la licencia es CC BY 4.0 para los activos propios del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer visión-lenguaje Qwen3-VL-4B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-VL-4B-Instruct tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 (activos propios); los componentes upstream conservan sus licencias |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen3-VL-4B-Instruct, un transformer visión-lenguaje de 4B parámetros. El adaptador se entrena durante 3 épocas hasta el paso 119361 y se almacena en `models/shared/vlm/all4_epoch3_step119361/`. La arquitectura de despliegue es de dos etapas: un VLM que interpreta la observación visual y el estado de la tarea, y un VLA (visión-lenguaje-acción) específico por benchmark que traduce la salida del agente en acciones de control. Los pesos VLA y del simulador se descargan por separado y no forman parte de este repositorio.

El entrenamiento cubre 42 tareas distribuidas en cuatro benchmarks con memoria (RoboMME, LIBERO-Mem, RMBench y RoboDojo-Mem). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye metadatos de entrenamiento y sumas de verificación SHA256, pero no las demostraciones ni los activos del simulador. La innovación principal es el enfoque de agente compartido con memoria: un único VLM que generaliza entre entornos en lugar de especializarse por benchmark.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text) para interpretar observaciones visuales en entornos de robótica.
- Razonamiento de agente multi-paso con memoria, orientado a tareas de manipulación de largo horizonte.
- Generación de salidas estructuradas consumibles por un VLA para la ejecución de acciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito, visión o audio adicional: no disponible en la información proporcionada.
- Integración con el ecosistema AgentMem (versión 0.2.0 o superior) mediante los módulos `agentmem.assets` y `agentmem.eval`.

## Casos de uso

- Evaluación de benchmarks de robótica con memoria: el adaptador se usa directamente con el pipeline `agentmem.eval` para reproducir los resultados de RoboMME, LIBERO-Mem, RMBench y RoboDojo-Mem, sustituyendo adaptadores especializados por uno compartido.
- Investigación en generalización entre entornos: permite estudiar si un único VLM mantiene rendimiento al cambiar de simulador y de pesos VLA, con métricas comparables por benchmark.
- Desarrollo de agentes con memoria de largo horizonte: sirve como componente de percepción y planificación en tareas que requieren recordar estados previos, como el ordenado de objetos o el desbloqueo de botones.
- Ablación de políticas de reintento: la model card documenta políticas de hasta tres intentos de generación para salidas inválidas, lo que permite analizar el impacto de la robustez del agente en la tasa de éxito.
- Prototipado de sistemas VLM+VLA desacoplados: el adaptador puede combinarse con distintos pesos VLA para probar nuevas políticas de acción sin reentrenar el VLM.
- Reproducibilidad de experimentos: los checksums SHA256 y los metadatos de entrenamiento permiten verificar la integridad del adaptador en estudios comparativos.

## Benchmarks y rendimiento

| Benchmark | Episodios | SR con VLM específico | SR con VLM compartido |
|---|---:|---:|---:|
| RoboMME | 800 | 70,13 % | 66,63 % |
| LIBERO-Mem | 1000 | 54,10 % | 56,20 % |
| RMBench | 1000 | 62,70 % | 63,40 % |
| RoboDojo-Mem | 300 | 30,33 % | 32,33 % |

Notas de la model card: RoboMME y LIBERO-Mem permiten hasta tres intentos de generación ante salidas de agente inválidas. En RMBench y RoboDojo se conservan los casos originales completados; los casos reanudados de RoboDojo aplican la política de tres intentos. Seis disposiciones de ordenación inestables cuentan como fallos, lo que da una tasa de éxito de ordenación de 1/50 y una tasa global de 97/300. LIBERO-Mem usa hold-v1 sin action striding; la tasa relajada es del 57,80 % y la finalización del 77,84 %. Los pesos VLA y la puntuación del entorno no se modifican.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador LoRA sobre un modelo base de 4B, la VRAM depende de la cuantización elegida para Qwen3-VL-4B-Instruct (no se publican cifras en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 4B es de tamaño moderado, pero no se confirma en la documentación.
- Opciones de despliegue: el flujo documentado es el repositorio AgentMem (v0.2.0 o superior) con entornos Python separados para VLM, VLA y simulador (`agentmem.assets` y `agentmem.eval`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentMem 4-in-1 VLM | LoRA sobre 4B | no disponible | Agente VLM compartido para 4 benchmarks de robótica | CC BY 4.0 | Hugging Face (adaptador) |
| VLM específico por benchmark (AgentMem) | LoRA sobre 4B | no disponible | Un adaptador por entorno | CC BY 4.0 | Hugging Face (colección AgentMem) |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible | VLM generalista | licencia upstream de Qwen | Hugging Face |

La comparación cuantitativa directa con otros modelos de robótica no está disponible en la información proporcionada. La comparativa interna más relevante es la del VLM compartido frente a los VLM específicos por benchmark, reflejada en la tabla de benchmarks.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; requiere descargar por separado los pesos base de Qwen3-VL-4B-Instruct, los pesos VLA y los activos del simulador.
- El soporte de idiomas se limita al inglés según la model card.
- No se documentan sesgos conocidos ni tasas de alucinación; el riesgo de alucinación en la generación de planes de acción no está cuantificado.
- La tasa de éxito en RoboDojo-Mem es baja (32,33 %), lo que limita su uso en ese entorno sin ajuste adicional.
- Los resultados dependen de la política de reintentos (hasta tres intentos en algunos benchmarks), por lo que las cifras no son directamente comparables con evaluaciones de un solo intento.
- Seis disposiciones de ordenación inestables se contabilizan como fallos, lo que afecta a la métrica global de RoboDojo.
- La licencia CC BY 4.0 cubre solo los activos propios del proyecto; los componentes upstream (Qwen y otros) mantienen sus licencias respectivas, que deben revisarse para uso comercial.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.
- El modelo está orientado a investigación en robótica; no se documenta su robustez fuera de los cuatro benchmarks evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/you2who/AgentMem-4in1-VLM
- Código: https://github.com/utomm/AgentMem-Action-Model
- Paper: https://arxiv.org/abs/2609.11308
- Proyecto: https://agent-mem-action-model.github.io/
- Colección AgentMem: https://huggingface.co/collections/you2who/agentmem-models-and-annotations-6b07deecb14d1c8e0abb5070
