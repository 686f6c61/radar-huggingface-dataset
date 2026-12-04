# sourcepirate/falcon-h1-0.5b-cyber

## Resumen

Falcon-H1-0.5B-Cyber es un ajuste fino por QLoRA del modelo tiiuae/Falcon-H1-0.5B-Instruct, publicado por el usuario sourcepirate. El objetivo es especializar un modelo pequeño de propósito general en tareas de ciberseguridad ofensiva y defensiva: pentesting, análisis de comandos Linux, inteligencia de amenazas y razonamiento sobre exploits. El modelo conserva la arquitectura híbrida Falcon-H1 del modelo base, con 521 millones de parámetros totales, y se distribuye con los pesos fusionados en bf16, por lo que se carga como un modelo causal estándar de transformers.

La relevancia de esta ficha es doble: por un lado, demuestra el patrón habitual de especialización de modelos pequeños mediante QLoRA sobre datasets públicos de seguridad; por otro, permite evaluar con rigor las limitaciones de un modelo de 0,5B parámetros entrenado con una sola época y 1024 tokens de longitud máxima de secuencia. No se han publicado métricas de benchmarks, y el propio autor indica que la evaluación se limitó a comprobar que la pérdida fuese finita durante el entrenamiento.

El modelo está pensado para uso autorizado en pruebas de seguridad, investigación y educación. Hereda la licencia Falcon-LLM del modelo base y algunos de los datasets de entrenamiento tienen licencia no comercial (CC-BY-NC-SA-4.0), lo que condiciona su uso en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Falcon-H1 (híbrida transformer + state space, según el modelo base) |
| Parametros totales | 521.411.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó 1024 tokens como máximo) |
| Tipos de cuantizacion | GGUF Q8_0 incluido; bf16 en safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | falcon-llm-license (heredada del modelo base); datasets con restricciones adicionales |
| Formato de pesos | safetensors (bf16, pesos fusionados) y GGUF (model-q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo parte de tiiuae/Falcon-H1-0.5B-Instruct, un modelo de la familia Falcon-H1 de Technology Innovation Institute. La arquitectura H1 combina capas de atención con capas de espacio de estados (SSM) en un diseño híbrido, lo que en el modelo base busca mejorar la eficiencia en secuencias largas. Sobre esta base se aplicó un ajuste QLoRA: la base se cuantizó a 4 bits y se entrenaron adaptadores LoRA de rango 16, alpha 16 y dropout 0,05 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, in_proj, gate_proj, up_proj y down_proj. Los pesos resultantes se fusionaron en el modelo base, de modo que el repositorio se carga como un modelo causal normal.

El entrenamiento consistió en una sola época con learning rate 1e-4, batch micro de 1 con acumulación de gradiente de 8, optimizador paged_adamw_8bit y semilla 42. La longitud máxima de secuencia fue de 1024 tokens, y las filas más largas se descartaron en lugar de truncarse, lo que reduce el sesgo por truncamiento pero también limita la cobertura de ejemplos largos. Los datos provienen de siete datasets públicos: Ultimate-Offensive-Red-Team (20.000 filas), kali-linux-pentesting-data (343), kimi-cyber-reasoning (997), threat-intelligence-dataset (6.000), ExploitDB_DataSet (8.000), LinuxCommands (6.000) y Debian_Hacking_Networking (965). No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares instrucción-respuesta de dominio.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (chat template incluido en el repositorio).
- Redacción de comandos de línea de comandos Linux orientados a seguridad (tcpdump, nmap, herramientas de Kali, administración Debian).
- Razonamiento sobre técnicas de pentesting y pruebas de intrusión, a partir del dataset de red team.
- Consultas de inteligencia de amenazas y explicación de conceptos de ciberdefensa.
- Explicación y adaptación de exploits y pruebas de concepto del corpus ExploitDB.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma específica; el modelo base puede razonar, pero el ajuste no lo certifica.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito, visión o audio: no disponibles.

## Casos de uso

- Asistente de laboratorio de pentesting: el modelo genera comandos de reconocimiento y explotación sobre entornos controlados, útil para agilizar la fase de enumeración en un CTF o un lab autorizado, dado que fue entrenado con corpus de Kali Linux y comandos Linux.
- Generación de reglas y consultas de detección: a partir del dataset de inteligencia de amenazas, puede redactar borradores de consultas SIEM o descripciones de indicadores de compromiso que un analista revisa antes de desplegar.
- Formación y concienciación en seguridad: sirve para explicar técnicas ofensivas en entornos educativos, con la ventaja de que un modelo de 0,5B se ejecuta en hardware modesto y permite despliegues locales sin enviar datos a la nube.
- Automatización de documentación de pruebas: el modelo puede convertir notas de un test de intrusión en un informe estructurado con comandos ejecutados y resultados, reduciendo el trabajo manual de redacción.
- Análisis de scripts y comandos sospechosos: dado su entrenamiento en comandos Linux y Debian, puede ayudar a interpretar qué hace un comando o script, como primer filtro antes de la revisión humana.
- Despliegue en entornos con recursos limitados: al ser un modelo de 0,5B con versión GGUF Q8_0, puede ejecutarse en CPU o en GPU de consumo para tareas de asistencia puntual sin infraestructura dedicada.
- Prototipado de asistentes especializados: sirve como base para experimentar con fine-tuning adicional o para comparar el efecto de la especialización en dominios de seguridad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación se limitó a comprobar que la pérdida fuese finita y que no se reclaman puntuaciones de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,1 GB solo para los pesos (521M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 2-3 GB.
- VRAM estimada en GGUF Q8_0: aproximadamente 0,6 GB para los pesos, con overhead adicional según la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; una RTX 3060, RTX 4060 o superior es suficiente. Para Q8_0 en CPU no se requiere GPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo e incluso en placas integradas con suficiente memoria compartida para la versión Q8_0.
- Opciones de despliegue: transformers (con device_map="auto"), llama.cpp mediante llama-cli con el GGUF incluido, y potencialmente Ollama si se importa el GGUF. vLLM y TGI no están documentados para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sourcepirate/falcon-h1-0.5b-cyber | 521M | no disponible | Ciberseguridad (QLoRA) | falcon-llm-license | Hugging Face, safetensors + GGUF |
| tiiuae/Falcon-H1-0.5B-Instruct | 521M | no disponible | Propósito general | falcon-llm-license | Hugging Face |
| Modelos de seguridad de 7B o superiores | 7B+ | variable | Ciberseguridad | variable | Hugging Face |

La comparación más directa es con el modelo base: este ajuste añade especialización en seguridad a costa de una sola época de entrenamiento y sin métricas publicadas, por lo que no hay evidencia de que supere al base en tareas generales. Frente a modelos de seguridad de mayor tamaño (7B o más), la ventaja es el coste de despliegue y la posibilidad de ejecución local; la desventaja es la capacidad de razonamiento y la cobertura de conocimiento, mucho menor. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: los datasets de red team y exploits pueden contener sesgos hacia técnicas ofensivas y hacia un contexto geográfico o técnico concreto; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: alto en un modelo de 0,5B parámetros; puede generar comandos, rutas o flags inexistentes. El autor advierte que las salidas pueden ser erróneas y deben revisarse antes de ejecutarse.
- Limitaciones de contexto: el entrenamiento usó 1024 tokens como máximo y descartó filas más largas; la longitud de contexto efectiva del modelo base no se detalla en la información disponible.
- Limitaciones de idioma: solo inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Restricciones de licencia: el modelo hereda la falcon-llm-license, que debe revisarse para uso comercial. Además, el dataset reloading0101/threat-intelligence-dataset es CC-BY-NC-SA-4.0 (no comercial), y el autor recomienda comprobar cada fuente antes de un uso comercial.
- Caveat para producción: no hay benchmarks ni evaluación de calidad publicada; el modelo no está validado para uso en producción y su especialización se basa en una única época de entrenamiento.
- Uso responsable: el modelo está destinado exclusivamente a pruebas de seguridad autorizadas, investigación y educación; su uso para actividades no autorizadas queda fuera del propósito declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sourcepirate/falcon-h1-0.5b-cyber
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-0.5B-Instruct
- Licencia Falcon-LLM: https://huggingface.co/tiiuae/falcon-llm-license
- Dataset Ultimate-Offensive-Red-Team: https://huggingface.co/datasets/WNT3D/Ultimate-Offensive-Red-Team
- Dataset kali-linux-pentesting-data: https://huggingface.co/datasets/suryanshp1/kali-linux-pentesting-data
- Dataset kimi-cyber-reasoning: https://huggingface.co/datasets/echel0nn1881/kimi-cyber-reasoning
- Dataset threat-intelligence-dataset: https://huggingface.co/datasets/reloading0101/threat-intelligence-dataset
- Dataset ExploitDB_DataSet: https://huggingface.co/datasets/Waiper/ExploitDB_DataSet
- Dataset LinuxCommands: https://huggingface.co/datasets/Romit2004/LinuxCommands
- Dataset Debian_Hacking_Networking: https://huggingface.co/datasets/2etatg/Debian_Hacking_Networking
