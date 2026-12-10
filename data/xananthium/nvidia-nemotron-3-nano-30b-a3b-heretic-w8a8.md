# Xananthium/NVIDIA-Nemotron-3-Nano-30B-A3B-Heretic-W8A8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Heretic-W8A8 es un checkpoint cuantizado a 8 bits (W8A8) del modelo Nemotron-3-Nano-30B-A3B en su variante "Heretic", un ajuste fino comunitario del modelo base de NVIDIA. Lo publica el usuario Xananthium, no NVIDIA, y se distribuye como un checkpoint nativo de compressed-tensors pensado para servirse con vLLM. El modelo conserva la arquitectura del Nemotron original (aproximadamente 31.600 millones de parametros totales, con un diseno tipo Mixture-of-Experts segun el sufijo A3B, que indica unos 3.000 millones de parametros activos por token), pero comprimido a INT8 en pesos y activaciones para reducir los requisitos de memoria.

La relevancia de esta ficha es doble: por un lado, es un ejemplo de cuantizacion de produccion con compressed-tensors que permite ejecutar un modelo de 30B en dos GPU de consumo (RTX 3090 de 24 GiB) con vLLM 0.31.0; por otro, el autor publica una evaluacion empirica detallada en un entorno de dos RTX 3090, incluyendo pruebas de ciberseguridad, razonamiento, contexto largo, recuperacion tras fallos de herramientas y concurrencia. Esa evaluacion es el principal activo documental del repositorio.

Conviene subrayar que este no es un modelo oficial de NVIDIA: es una derivacion de terceros sobre una variante ya modificada ("Heretic") del Nemotron-3-Nano. La licencia aplicable es la NVIDIA Nemotron Open Model License, heredada del modelo base, y el autor remite a los terminos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (Mixture-of-Experts), base Nemotron-3-Nano-30B-A3B |
| Parametros totales | 31.591.807.616 (31,6 B) |
| Parametros activos | Aproximadamente 3 B (por el sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | Hasta 200.000 tokens en la receta de vLLM (`--max-model-len 200000`) |
| Tipos de cuantizacion | W8A8 (pesos y activaciones INT8) via compressed-tensors; componentes sensibles en mayor precision |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License (`license: other`) |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del checkpoint `trohrbaugh/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16-heretic`, que a su vez parte del Nemotron-3-Nano-30B-A3B de NVIDIA. La nomenclatura A3B indica una arquitectura MoE con aproximadamente 3.000 millones de parametros activos sobre un total de 31.600 millones. La variante "Heretic" es un ajuste fino comunitario cuyo objetivo declarado (por el nombre) es reducir ciertos comportamientos de rechazo o alineamiento excesivo del modelo base; la model card no documenta la composicion del dataset ni el metodo exacto de ese ajuste.

La innovacion tecnica principal de este checkpoint es la cuantizacion W8A8 nativa con compressed-tensors: las activaciones INT8 se aplican solo a las capas lineales elegibles, mientras que embeddings, routers, normas y componentes designados como sensibles conservan mayor precision. El autor indica que se retuvieron pesos MTP (multi-token prediction), pero advierte explicitamente que ello no implica que se haya probado decodificacion especulativa. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base o en el ajuste Heretic.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento (reasoning parser `nemotron_v3` en vLLM).
- Conocimiento en ciberseguridad: el autor lo evalua con CyberMetric-80-v1 (74/80 con presupuesto de 2048 tokens, 76/80 con reintentos a 4096 tokens).
- Tool calling / function calling: la receta de vLLM habilita `--enable-auto-tool-choice` con el parser `qwen3_coder`.
- Recuperacion tras fallos de herramientas: en la evaluacion del autor, 6/6 casos de flujo de trabajo ordinario se recuperaron tras un fallo inicial de herramienta, con 0 intentos adicionales sobre el enfoque fallido.
- Contexto largo: la receta soporta hasta 200.000 tokens; la prueba sintetica de replay en contexto largo obtuvo 46/54.
- Concurrencia: 517,27 tokens/s agregados con cuatro peticiones simultaneas en dos RTX 3090.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio: no disponibles; la model card no las menciona.

## Casos de uso

- Analisis de ciberseguridad asistido: el modelo muestra un rendimiento alto en CyberMetric-80-v1 (76/80 con reintentos), por lo que encaja en tareas de triaje de alertas, explicacion de politicas de seguridad y apoyo a analistas. Conviene tratar los resultados como indicativos, ya que el propio autor advierte que CyberMetric es un cuestionario pequeno que puede solaparse con datos de entrenamiento.
- Despliegue en hardware de consumo: con dos RTX 3090 de 24 GiB y vLLM 0.31.0 se obtienen 215,62 tokens/s en decodificacion de contexto corto y 72,77 tokens/s en contexto largo, lo que lo hace viable para prototipos y entornos de investigacion con presupuesto limitado.
- Servicio concurrente de baja/media carga: los 517,27 tokens/s agregados con cuatro peticiones simultaneas permiten servir a un pequeno equipo de desarrollo o a un chatbot interno sin infraestructura de centro de datos.
- Agentes con tool calling: la integracion con `--enable-auto-tool-choice` y el parser `qwen3_coder` permite construir agentes que invocan APIs, ejecutan consultas y encadenan pasos; la prueba de recuperacion tras fallo de herramienta (6/6) sugiere robustez basica en flujos con errores.
- Procesamiento de documentos largos: con contexto de hasta 200.000 tokens y la prueba de replay en contexto largo (46/54), es adecuado para resumir expedientes, revisar contratos o analizar logs extensos en una sola pasada.
- Evaluacion y benchmarking de cuantizacion: el repositorio incluye scripts y resultados comparativos de siete modelos en dos RTX 3090, por lo que sirve como referencia para estudiar el impacto de W8A8 frente a BF16 en calidad y latencia.
- Razonamiento con presupuesto de salida controlado: la prueba de razonamiento exacto (16/24 en tres muestras repetidas, 18/24 con reintentos a 4096 tokens) lo hace util para tareas donde se puede reintentar con mayor presupuesto, aunque la consistencia entre repeticiones es limitada (4/8 casos correctos en todas las repeticiones).

## Benchmarks y rendimiento

Resultados medidos por el autor en dos RTX 3090 de 24 GiB con vLLM 0.31.0:

| Prueba | Resultado |
|---|---|
| CyberMetric-80-v1, presupuesto primario de 2048 tokens | 74/80 |
| CyberMetric-80 con reintentos a 4096 tokens | 76/80 |
| Comprobaciones sinteticas de politica de seguridad, primera respuesta | 12/43 |
| Replay sintetico en contexto largo | 46/54 |
| Razonamiento sintetico de respuesta exacta, tres muestras repetidas | 16/24 |
| Razonamiento con reintentos a 4096 tokens | 18/24 |
| Casos correctos en todas las repeticiones | 4/8 |
| Recuperacion de flujo tras fallo inicial de herramienta | 6/6 |
| Intentos extra sobre un enfoque de herramienta fallido | 0 |
| Decodificacion en contexto corto | 215,62 tokens/s |
| Decodificacion en contexto largo | 72,77 tokens/s |
| Cuatro peticiones simultaneas, agregado | 517,27 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que el throughput incluye tokens de razonamiento y no equivale al throughput de respuesta visible, y que las cifras de CyberMetric no establecen competencia practica en seguridad ni un ranking amplio de modelos.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 32,4 GB en disco; en inferencia W8A8 con dos RTX 3090 (48 GiB totales) el autor confirma que funciona con tensor-parallel-size 2. No se documenta el pico exacto de VRAM; debe consultarse `results/serving-profile.json`.
- GPU recomendadas: dos RTX 3090 de 24 GiB (configuracion validada por el autor). Para una sola GPU se requeriria al menos 32-40 GiB, por lo que una RTX 4090 de 24 GiB no bastaria sin offloading; A100 40/80 GiB o H100 son alternativas plausibles pero no validadas en la informacion disponible.
- Cabe en GPU de consumo: si, en dos RTX 3090 con tensor parallelism; no en una unica GPU de consumo de 24 GiB.
- Opciones de despliegue: vLLM 0.31.0 (receta oficial del autor, con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser nemotron_v3`, `--kv-cache-dtype turboquant_4bit_nc`). No se documentan recetas para llama.cpp, Ollama o TGI; el formato compressed-tensors es especifico de vLLM.
- Latencia y throughput: 215,62 tokens/s en contexto corto, 72,77 tokens/s en contexto largo y 517,27 tokens/s agregados con cuatro peticiones simultaneas, medidos en dos RTX 3090.

## Comparativa con modelos similares

El autor compara siete modelos en dos RTX 3090 en el informe publico, pero la informacion proporcionada no incluye la tabla comparativa completa ni los nombres y resultados de los otros seis contendientes. Por tanto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B-Heretic-W8A8 (este) | 31,6 B totales / ~3 B activos | Hasta 200.000 tokens | NVIDIA Nemotron Open Model License | Hugging Face, vLLM |
| Nemotron-3-Nano-30B-A3B BF16 (base) | 31,6 B totales / ~3 B activos | No disponible | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas de la comparativa del autor | No disponible | No disponible | No disponible | No disponible |

El autor menciona que el ranking automatizado previo recomendaba REDCELL, pero selecciono Nemotron Heretic W8A8 para despliegue tras revisar los resultados; no se detallan las cifras de REDCELL ni de los demas modelos en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de terceros, no oficial de NVIDIA; la calidad y el comportamiento dependen del ajuste "Heretic", cuyos datos y metodo no se documentan.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; las pruebas del autor son sinteticas y de alcance limitado.
- La evaluacion de politica de seguridad sintetica obtuvo solo 12/43 en primera respuesta, lo que sugiere debilidad en el cumplimiento estricto de politicas sin reintentos.
- Consistencia limitada: solo 4/8 casos fueron correctos en todas las repeticiones de la prueba de razonamiento exacto.
- El razonamiento extenso puede agotar el presupuesto de salida; el autor tuvo que reintentar con 4096 tokens para mejorar varios resultados.
- CyberMetric es un cuestionario pequeno y publico que puede solaparse con datos de entrenamiento; no demuestra competencia practica en ciberseguridad.
- La prueba de contexto largo consistio en el replay de ocho prefijos independientes, no en una conversacion real de ocho turnos.
- La licencia NVIDIA Nemotron Open Model License impone terminos especificos para uso comercial; debe revisarse antes de produccion.
- La receta depende de vLLM 0.31.0 y de soporte de arquitectura y cuantizacion especifico; versiones anteriores pueden no cargar el checkpoint.
- Los pesos MTP retenidos no implican que se haya validado decodificacion especulativa.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- El modelo tiene muy poca traccion (13 descargas, 0 likes) y fue creado en octubre de 2026; no hay validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xananthium/NVIDIA-Nemotron-3-Nano-30B-A3B-Heretic-W8A8
- Modelo base (Heretic BF16): https://huggingface.co/trohrbaugh/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16-heretic
- Repositorio de evaluacion: https://github.com/Xananthium/inference-model-evaluation
- Mirror del informe en Hugging Face: https://huggingface.co/datasets/Xananthium/RTX3090-MoE-Cybersecurity-Evaluation
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
