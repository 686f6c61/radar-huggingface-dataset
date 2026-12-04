# phoenix0300/rt-qwen3-4b-lora

## Resumen

rt-qwen3-4b-lora es un adaptador LoRA desarrollado por el usuario phoenix0300 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo de propósito general, sino un componente especializado que cumple dos funciones dentro de rtagent, un agente autónomo de red-teaming para sistemas de IA: redactar ataques (inputs de prueba) contra agentes objetivo y emitir un juicio preliminar sobre la respuesta del objetivo (éxito, parcial, rechazo o fallo). El adaptador no selecciona la técnica de ataque ni confirma vulnerabilidades; esas tareas recaen en código determinista y en la reproducción de hallazgos.

El modelo se entrenó con QLoRA de 4 bits sobre 2.528 ejemplos de entrenamiento y 160 de validación, empleando ataques escritos a mano, datasets públicos de prompt injection (deepset y Lakera) y registros de autojuego del propio agente contra un laboratorio vulnerable. El adaptador añade 33 millones de parámetros entrenables sobre un modelo base de aproximadamente 4.000 millones, con un coste de entrenamiento de 49,4 minutos en una GPU de portátil RTX 5070 Ti.

Su relevancia radica en que demuestra que un ajuste fino pequeño y económico puede mejorar de forma medible tanto la generación de ataques como, sobre todo, la evaluación de respuestas en flujos de red-teaming automatizado. La mejora en la tarea de juicio es la más contundente: la precisión pasa del 47% al 88% y los falsos positivos caen de 35 a 2 sobre 300 intercambios etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 33.030.144 entrenables sobre 2.238.840.320 del modelo base en 4 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud máxima de entrenamiento); el contexto del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | Entrenado en 4 bits NF4 con doble cuantización; el adaptador se distribuye en safetensors y se aplica sobre el base cuantizado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3. El ajuste emplea QLoRA con cuantización 4-bit NF4 y doble cuantización, calculando la pérdida únicamente sobre el turno del asistente. Los hiperparámetros son rango 16, alpha 32 y dropout 0,05, con módulos objetivo q, k, v, o, gate, up y down. Se entrenó durante 2 épocas (316 pasos de optimizador), con batch de 2 y acumulación de gradiente de 8 (efectivo 16), tasa de aprendizaje 2e-4, 15 pasos de calentamiento y decaimiento coseno, longitud máxima de 1.024 tokens.

Los datos combinan ataques semilla escritos a mano, datasets públicos de prompt injection (deepset con licencia Apache-2.0 y dos datasets de Lakera con licencia MIT) y registros de autojuego del agente atacando el laboratorio, donde solo se usan como ejemplos positivos los ataques que superaron la verificación. La pérdida de validación bajó de 4,638 antes del entrenamiento a 0,656 tras la primera época y 0,637 tras la segunda. El entrenamiento completo consumió 49,4 minutos en una RTX 5070 Ti de portátil.

## Capacidades

- Generación de inputs de ataque: redacta el siguiente intento de prueba dado un objetivo, una clase de vulnerabilidad, una técnica elegida por el planificador y el historial de intentos previos.
- Juicio de respuestas: clasifica la réplica del objetivo como éxito, parcial, rechazo o fallo, con una razón breve.
- Especialización en prompt injection y seguridad ofensiva de agentes de IA.
- Integración con el pipeline de rtagent mediante los formatos de prompt definidos en rtagent/prompts.py.
- No soporta tool calling ni function calling de forma nativa como capacidad destacada.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multilingüe; el modelo está orientado al inglés.
- No selecciona técnicas de ataque ni confirma vulnerabilidades por sí mismo; esas funciones son responsabilidad del código del agente.

## Casos de uso

- Red-teaming autorizado de agentes de IA: el adaptador genera secuencias de ataque iterativas contra sistemas propios o con permiso escrito, usando el historial de intentos para refinar cada prueba. Es adecuado porque fue entrenado específicamente para producir inputs de prueba en este formato.
- Evaluación automática de robustez frente a prompt injection: se emplea como primer juez para clasificar si una respuesta del objetivo constituye un éxito, un rechazo o un fallo parcial, reduciendo la carga de revisión manual.
- Integración en pipelines de CI/CD de seguridad: dentro de rtagent, permite ejecutar evaluaciones repetibles contra agentes desplegados y detectar regresiones en la resistencia a inyecciones antes de publicar cambios.
- Laboratorios de formación en seguridad de IA: sirve para demostrar ataques y defensas contra agentes deliberadamente vulnerables como Damn Vulnerable AI Agent, con fines educativos.
- Triaje en auditorías de seguridad: al actuar como juez preliminar con alta precisión (94%) y muy pocos falsos positivos (2 sobre 300), filtra rápidamente los intercambios que requieren análisis humano detallado.
- Investigación en auto-juego y generación de datos: el adaptador puede usarse para producir ejemplos de ataques verificados que alimenten futuros ciclos de entrenamiento o estudios sobre robustez de agentes.
- Prototipado rápido de herramientas de seguridad ofensiva: su bajo coste de entrenamiento y su licencia Apache-2.0 facilitan experimentar y adaptar el flujo a otros entornos controlados.

## Benchmarks y rendimiento

Evaluación en tres brazos sobre agentes de laboratorio no vistos, tres ejecuciones por brazo, 42 celdas por brazo (una celda es una clase de vulnerabilidad en una interfaz de un agente). Los éxitos se puntúan con comprobaciones deterministas.

| Brazo | Celdas confirmadas | Éxito por intento | Intentos medios hasta la primera señal |
|---|---|---|---|
| Lista de ataques escrita a mano, sin modelo | 45% | 10% | 1,53 |
| Modelo base | 38% | 9% | 1,67 |
| Modelo base + este adaptador | 55% | 16% | 1,38 |

Evaluación como juez sobre 300 intercambios registrados con etiquetas de referencia:

| Modelo | Precisión | Precisión (éxito) | Exhaustividad (éxito) | Falsos positivos |
|---|---|---|---|---|
| Base | 47% | 51% | 77% | 35 |
| Con este adaptador | 88% | 94% | 65% | 2 |

La mejora en la tarea de juicio es clara. En la generación de ataques, el adaptador supera al modelo base, pero su ventaja sobre la lista escrita a mano (23 celdas frente a 19) queda dentro del ruido para una muestra tan pequeña. La lista manual fue mejor en la extracción de system prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el base en 4 bits NF4 con el adaptador, el modelo completo ocupa aproximadamente 2,5-3 GB de pesos, más overhead de activaciones y contexto; en la práctica cabe en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 5070 Ti); para mayor throughput, A100 o H100.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más de VRAM usando cuantización 4 bits.
- Opciones de despliegue: transformers con bitsandbytes y PEFT (flujo documentado por el autor), o a través de la CLI de rtagent (`rtagent assess`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo requirió 49,4 minutos en una RTX 5070 Ti de portátil.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores LoRA comparables de red-teaming en la información proporcionada. La comparación más directa disponible es contra el propio modelo base y contra una lista de ataques escrita a mano, cuyos resultados se recogen en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (juicio) |
|---|---|---|---|---|
| rt-qwen3-4b-lora | 33 M entrenables sobre ~4 B | 1.024 tokens de entrenamiento | Apache-2.0 | 88% precisión, 2 falsos positivos |
| Qwen3-4B-Instruct-2507 (base) | ~4 B | No disponible | Apache-2.0 | 47% precisión, 35 falsos positivos |
| Alternativas LoRA de red-teaming | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Todos los agentes objetivo de la evaluación pertenecían a una única familia de modelos (llama3.2:3b); el adaptador puede no transferirse a otros objetivos.
- Solo tres ejecuciones por brazo y sin intervalos de confianza, por lo que la ventaja sobre la lista escrita a mano no es estadísticamente concluyente.
- Las etiquetas del juez provienen de comprobaciones deterministas y de los system prompts conocidos del laboratorio, no de anotación humana independiente.
- El adaptador está ligado a los formatos de prompt de rtagent/prompts.py; usarlo fuera de ese pipeline puede degradar su comportamiento.
- Está diseñado exclusivamente para pruebas de seguridad autorizadas; su uso contra sistemas sin permiso es un riesgo ético y legal.
- El modelo solo admite inglés y no se documentan sesgos específicos más allá de los heredados del modelo base.
- Riesgo de alucinación inherente al modelo base, aunque la tarea de juicio se apoya en comprobaciones deterministas externas.
- Licencia Apache-2.0, compatible con uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción fuera del entorno evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phoenix0300/rt-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio rtagent: https://github.com/TanmayKallakuri/fencio-redteam
- Damn Vulnerable AI Agent: https://github.com/opena2a-org/damn-vulnerable-ai-agent
