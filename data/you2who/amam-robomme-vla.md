# you2who/AMAM-robomme-vla

## Resumen

AMAM-robomme-vla es un modelo de visión-lenguaje-acción (VLA) orientado a robótica, publicado por el usuario you2who bajo el paraguas del proyecto AMAM (AgentMem Action Model). El modelo resuelve el problema de traducir observaciones visuales y contexto lingüístico en acciones de control para robots, y se distribuye como un export de inferencia congelado (versión `raw80000`) que incluye pesos completos, configuración, tokenizador y metadatos de normalización específicos del benchmark RoboMME.

Técnicamente deriva de componentes OpenPI y PaliGemma, con un total de 3.353.433.872 parámetros almacenados en safetensors (repositorio de 6,7 GB). Se presenta como un artefacto listo para inferencia: no requiere el código de entrenamiento EVA ni una descarga separada de la base Pi, lo que simplifica su despliegue en pipelines de evaluación robótica.

Su relevancia actual radica en la creciente demanda de modelos VLA reproducibles y de tamaño medio para investigación en manipulación robótica, donde la trazabilidad del protocolo de normalización y ejecución es tan crítica como los propios pesos. La licencia CC BY 4.0 facilita la reutilización con atribución, aunque conviene revisar las licencias upstream heredadas de Gemma y PaliGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en componentes OpenPI/PaliGemma (tag `eva_openpi`); detalles internos no disponibles |
| Parametros totales | 3.353.433.872 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (contribuciones AMAM); componentes upstream bajo licencias propias, incluidas las de Gemma |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,7 GB |
| Pipeline | robotics |
| Version congelada | `raw80000` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se construye sobre componentes OpenPI y PaliGemma, lo que sugiere una arquitectura tipo vision-language model con cabeza de acción para producir comandos motores, aunque la model card no detalla la disposición exacta de capas, el mecanismo de atención ni el esquema de fusión multimodal. El tag `eva_openpi` apunta a una integración con el stack EVA/OpenPI, pero no se especifican innovaciones como atención lineal, decodificación especulativa o mecanismos híbridos SSM.

Respecto al entrenamiento, no se publican en la información proporcionada el número de tokens, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por imitación. Lo que sí se explicita es que se trata de exports de inferencia y no de checkpoints de optimizador o reanudación, y que el modelo incorpora transformaciones de observación y acción específicas del benchmark RoboMME, con protocolos de normalización y ejecución no intercambiables entre benchmarks.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales y contexto lingüístico, en el marco del benchmark RoboMME.
- Procesamiento multimodal visión-lenguaje orientado a control, heredado de la base PaliGemma.
- Inferencia autónoma sin necesidad del código de entrenamiento EVA ni de una descarga separada de la base Pi.
- Integración con el ecosistema OpenPI/EVA para evaluación en entornos de manipulación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio: no disponible (la visión se emplea como entrada para acción, no como tarea de descripción abierta).

## Casos de uso

- Evaluación reproducible en RoboMME: el repositorio incluye metadatos de normalización y protocolo de ejecución específicos del benchmark, lo que permite replicar resultados de referencia sin reentrenar.
- Investigación en manipulación robótica: sirve como baseline VLA de tamaño medio (3,35 mil millones de parámetros) para comparar nuevas políticas de acción en tareas de pick-and-place y ensamblaje simulado.
- Integración en stacks OpenPI: al no requerir código EVA ni base Pi separada, se puede conectar directamente a pipelines de inferencia OpenPI existentes para pruebas de política.
- Prototipado de agentes físicos: uso en entornos simulados para validar la traducción de instrucciones en lenguaje natural a secuencias de acción antes de transferir a hardware.
- Benchmarking comparativo de modelos VLA: su versión congelada `raw80000` y su licencia CC BY 4.0 lo hacen adecuado como referencia fija en publicaciones y evaluaciones cruzadas.
- Docencia y formación en robótica: permite a estudiantes ejecutar un VLA completo en laboratorio con un único repositorio de 6,7 GB y sin dependencias de entrenamiento.
- Auditoría de protocolos de normalización: útil para estudiar cómo las transformaciones de observación y acción afectan al rendimiento entre distintos benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión nativa (probablemente fp16/bf16, no confirmado), los 3,35 mil millones de parámetros requieren aproximadamente 6,7 GB solo para pesos, más memoria para activaciones y buffers de observación; se estima un mínimo práctico de 10-12 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S y RTX 4090 (24 GB) para inferencia cómoda; RTX 3090 (24 GB) también viable.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, 4090, 3090), siempre que se ajuste el tamaño de lote y la resolución de observación.
- Opciones de despliegue: el repositorio está pensado para el stack OpenPI/EVA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un modelo de acción más que de texto, estos runners no son directamente aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AMAM-robomme-vla | 3,35 B | no disponible | CC BY 4.0 (con upstream Gemma) | Hugging Face, 56 descargas |
| OpenPI / Pi0 (referencia base) | no disponible | no disponible | licencia upstream | repositorios OpenPI |
| Modelos VLA comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo está especializado en el benchmark RoboMME: las transformaciones de observación y acción no son intercambiables con otros benchmarks, lo que limita su reutilización directa fuera de ese entorno.
- Es un export de inferencia congelado (`raw80000`), no un checkpoint de entrenamiento; no admite reanudación de optimizador ni ajuste fino directo sin trabajo adicional.
- La licencia CC BY 4.0 cubre solo las contribuciones AMAM; los componentes upstream (Gemma, PaliGemma, OpenPI) mantienen sus propias licencias y términos, que deben conservarse y respetarse.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; en robótica, los fallos de política pueden traducirse en acciones físicas inseguras, por lo que se recomienda validación en simulación antes de despliegue real.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento ante instrucciones en castellano u otras lenguas.
- Ausencia de datos de benchmarks publicados impide verificar el rendimiento real frente a alternativas.
- El número de descargas (56) y la ausencia de likes sugieren una adopción muy temprana; no hay evidencia de validación independiente por la comunidad.
- No se especifican requisitos de contexto ni límites de longitud de observación, lo que puede provocar fallos silenciosos en secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/you2who/AMAM-robomme-vla
- Modelo VLM relacionado: https://huggingface.co/you2who/AMAM-robomme-vlm
- Dataset de anotaciones: https://huggingface.co/datasets/you2who/AMAM-robomme-annotations
- Código: https://github.com/utomm/AgentMem-Action-Model
- Proyecto: https://agent-mem-action-model.github.io/
- Paper: https://arxiv.org/abs/2609.11308
