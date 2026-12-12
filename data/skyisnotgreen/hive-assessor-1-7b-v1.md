# SkyIsNotGreen/hive-assessor-1.7b-v1

## Resumen

Hive Assessor 1.7B es un adaptador LoRA sobre LiquidAI/LFM3-1.7B-Base que agrupa cuatro roles especializados de evaluación y enrutamiento dentro de la familia Hive: judge, router, face y risk. Lo desarrolla SkyIsNotGreen y forma parte de un conjunto de modelos de 1,7B parámetros pensados para funcionar como componentes de un plano de control local (Hive) que enruta peticiones entre modelos y roles. Su función no es la conversación general, sino la clasificación y la toma de decisiones deterministas: elegir una letra de opción, enrutar una petición a un nivel o rol, devolver una respuesta breve o clasificar el riesgo de un comando.

El modelo se apoya en la arquitectura LFM3 de Liquid AI, un transformer de 1,7B parámetros con licencia LFM Open License v1.0, y se distribuye principalmente como pesos GGUF BF16 y Q8_0 para servir con llama.cpp. El adaptador LoRA (r=16, alpha=32) se entrenó con TRL SFT sobre 1.380 filas validadas por checkers, con pérdida solo en el asistente y la plantilla de chat LFM3 con etiquetas think desactivadas.

Es relevante ahora porque ejemplifica una tendencia práctica: modelos pequeños y especializados que actúan como jueces, routers y clasificadores dentro de pipelines de agentes, donde la latencia y el coste importan más que la amplitud de conocimiento. Su evaluación es deliberadamente modesta (35 tareas retenidas), por lo que debe interpretarse como una primera señal y no como un benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM3 (base LiquidAI/LFM3-1.7B-Base) con adaptador LoRA |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuración de servicio de referencia (`-c 8192`) |
| Tipos de cuantizacion | BF16, Q8_0 (GGUF); Q4_K_M medido pero no publicado |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | LFM Open License v1.0 (derivada de LiquidAI/LFM3-1.7B-Base) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (BF16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base, un transformer de 1,7B parámetros, y añade un adaptador LoRA con r=16, alpha=32 y dropout 0,05 entrenado mediante TRL SFT. El entrenamiento usó 1.380 filas validadas por checkers, repartidas en judge (520), router (500), risk (200) y face (160), excluyendo los prompts de las suites de evaluación retenidas. Se aplicó pérdida solo en los tokens del asistente, con la plantilla de chat LFM3 y etiquetas think desactivadas (`enable_thinking=false`).

La programación fue de 2 épocas, 348 pasos, batch 4 con acumulación de gradiente 4, learning rate 1e-4 y longitud máxima de 512 tokens, sobre una única GPU AMD de 20 GB con ROCm 7.2 en bf16 y un pico de VRAM de aproximadamente 14 GiB. Se usó una sola semilla y datos sintéticos. Los pesos fusionados no se distribuyen: los artefactos principales de servicio son los GGUF BF16 y Q8_0, y el adaptador PEFT se ofrece por separado.

## Capacidades

- Clasificación judge: elegir la opción o letra correcta en tareas de código, comandos, grounding, seguridad y capacidad.
- Enrutamiento router: asignar una petición a un nivel o rol, devolviendo una única letra.
- Respuesta face: devolver una respuesta, término o restricción de forma directa y concisa.
- Clasificación risk: etiquetar el riesgo de un comando o petición con una única letra.
- Salida restringida y determinista: diseñado para respuestas de una letra o frases muy cortas, validables con checkers.
- Integración en el plano de control Hive: se sirve junto a Hive Warden 1.7B y el harness enruta por rol.
- Soporte de tool calling / function calling: no disponible (no declarado en la model card).
- Capacidades de agente multi-paso: no disponible como capacidad propia; actúa como componente de enrutamiento y evaluación dentro de un sistema mayor.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no es modelo de visión, audio ni generación de juegos; no es un modelo de chat general.

## Casos de uso

- Enrutamiento de peticiones en un pipeline de agentes: el rol router asigna cada solicitud a un nivel o rol con una sola letra, lo que permite decidir qué modelo o servicio atiende la petición con una latencia mínima y una salida fácil de parsear.
- Validación de respuestas de otros modelos: el rol judge elige la opción correcta entre alternativas en tareas de código, comandos o grounding, actuando como juez barato dentro de un bucle de autoevaluación.
- Clasificación de riesgo de comandos: el rol risk etiqueta comandos o peticiones antes de ejecutarlos, lo que sirve como puerta de seguridad previa a la ejecución de acciones en un agente con acceso a terminal.
- Respuestas de fachada o front-door: el rol face devuelve una respuesta breve, un término o una restricción, útil para mensajes de sistema, aclaraciones cortas o resúmenes de una línea.
- Control de calidad en CI/CD: integrado como checker determinista junto al harness de Hive, permite validar que las salidas de otros modelos cumplen contratos de formato y elección de opción antes de desplegar.
- Despliegue local de bajo coste: al ser un modelo de 1,7B en GGUF Q8_0, puede servirse en una máquina modesta o en el tier de 8 GB junto a otros componentes de la familia Hive, sin depender de APIs externas.
- Evaluación de seguridad en flujos de aprobación: el rol risk clasifica solicitudes entrantes y el rol judge valida decisiones de capacidad o seguridad antes de que un agente ejecute una acción irreversible.

## Benchmarks y rendimiento

Resultados sobre las suites de roles retenidas de Hive, decodificación greedy, con BF16 y Q8_0 idénticos:

| Rol | Precisión | n |
|---|---:|---:|
| judge | 0,905 | 21 |
| router | 1,000 | 10 |
| face | 1,000 | 2 |
| risk | 1,000 | 2 |
| **Global** | **0,943** | **35** |

Q4_K_M se midió en 31/35 (0,886), perdiendo dos tareas de router, y no se publica. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador se entrenó con un pico de ~14 GiB en bf16; para inferencia en BF16 se puede estimar en torno a 4-5 GB de pesos más overhead de contexto, y en Q8_0 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 8 GB para Q8_0; una GPU de 20 GB (AMD con ROCm 7.2) se usó para el entrenamiento; A100, H100 o RTX 4090 son sobradas para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con la cuantización Q8_0; el autor indica explícitamente el tier de 8 GB para `gguf/hive-assessor-1.7b-Q8_0.gguf`.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-ngl 999 -c 8192 -np 2 --jinja --reasoning off --no-webui`; también mediante `hive serve`, que descarga el GGUF y lo arranca como tier de rol. El adaptador PEFT se puede cargar con transformers y PEFT sobre el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hive Assessor 1.7B | 1,73B | 8.192 | Judge, router, face, risk (4 roles) | LFM Open License v1.0 | Hugging Face (adaptador + GGUF) |
| Hive Warden 1.7B | 1,7B (clase) | no disponible | 8 roles de control (controller, planner, mechanics, RAG, placement, critic, dispatcher, agency) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,7B | no disponible | Modelo base de propósito general | LFM Open License v1.0 | Hugging Face |

La comparación con modelos de clasificación o enrutamiento de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Suites de evaluación muy pequeñas: judge 21, router 10, face 2 y risk 2; el autor lo describe como una primera señal, no como un benchmark.
- Una sola semilla y datos sintéticos, lo que limita la confianza en la generalización.
- Q4_K_M pierde dos tareas de router (31/35, 0,886) y no se publica; para producción se recomienda BF16 o Q8_0.
- El adaptador cubre solo cuatro roles; los ocho roles de asiento corresponden a Hive Warden y no a este modelo.
- Entrenado para los contratos de rol de Hive; otros prompts quedan fuera de su alcance.
- No es un modelo de chat general, ni generador de juegos, ni director de arte, ni modelo de visión.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor recomienda usar el checker determinista en producción.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: LFM Open License v1.0; el uso comercial por parte de entidades por encima de 10 millones de USD queda sujeto a condiciones adicionales según la licencia del modelo base.
- Los pesos fusionados no se distribuyen; hay que servir el adaptador o los GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyIsNotGreen/hive-assessor-1.7b-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Repositorio Hive: https://github.com/sky-is-green/hive
- Guía de instalación de Hive: https://github.com/sky-is-green/hive#install
- Harness de evaluación de roles: https://github.com/sky-is-green/hive/tree/main/experiments/roles
- Hive Warden 1.7B: https://huggingface.co/SkyIsNotGreen/hive-warden-1.7b-v1
- Hive Conductor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-conductor-1.7b-v1
- Hive Reader 1.7B: https://huggingface.co/SkyIsNotGreen/hive-reader-1.7b-v1
- Hive Auditor 1.7B: https://huggingface.co/SkyIsNotGreen/hive-auditor-1.7b-v1
- Hive Dispatcher 1.7B: https://huggingface.co/SkyIsNotGreen/hive-dispatcher-1.7b-v1
- Hive Tool Manager 1.7B: https://huggingface.co/SkyIsNotGreen/hive-tool-manager-1.7b-v1
