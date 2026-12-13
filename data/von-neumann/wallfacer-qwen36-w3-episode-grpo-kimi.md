# Von-Neumann/wallfacer-qwen36-w3-episode-grpo-kimi

## Resumen

WF-1 es un adaptador LoRA de rango 64 entrenado sobre el modelo base Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales. Lo desarrolla el usuario Von-Neumann en el marco del proyecto Wallfacer, presentado a la competicion White Circle Halo en la categoria de post-entrenamiento (track ft-hf). El adaptador aplica sobre las proyecciones de atencion (q, k, v, o) con alpha 128 y se ha post-entrenado mediante offline GRPO (Group Relative Policy Optimization) sobre episodios completos puntuados.

El modelo esta disenado para un entorno de agente cientifico simulado: el modelo actua como cientifico experimental, ejecuta experimentos en un laboratorio simulado mediante llamadas a herramientas, analiza lecturas en un sandbox de Python y somete la ley subyacente que explica los datos. Algunos laboratorios estan corruptos de forma adversarial (instrumento sesgado, factor senuelo, ley falsa plantada), por lo que el agente debe detectar cuando sus datos mienten.

La relevancia del modelo es doble: por un lado, demuestra una mejora sustancial en la tasa de exito de tareas agente (de 0,162 a 0,315 en el panel de test registrado); por otro, publica de forma transparente los efectos secundarios del entrenamiento, como el aumento de episodios en los que el agente es enganado por una ley plantada (de 0,031 a 0,085). Es un caso de estudio util sobre el equilibrio entre cobertura de respuestas y robustez frente a datos corruptos en agentes con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64, alpha 128) sobre transformer MoE Qwen3.6-35B-A3B; proyecciones q, k, v, o |
| Parametros totales | 35.000 millones (modelo base); el adaptador LoRA anade un subconjunto no cuantificado en la ficha |
| Parametros activos | no disponible (modelo base MoE, el numero de activos no se detalla) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parametros totales. El LoRA de rango 64 y alpha 128 modifica exclusivamente las proyecciones de atencion (q, k, v y o), manteniendo congelado el resto del modelo base. El post-entrenamiento utiliza offline GRPO: las ventajas por turno se calculan a partir de episodios completos puntuados, no de recompensas por paso. El entrenamiento se ejecuto con una tasa de aprendizaje de 2e-5, una epoca, 74 pasos y 57 minutos en una unica GPU H200.

Los datos de entrenamiento provienen del dataset Von-Neumann/wallfacer-qwen36-w3-grpo-rows (solo episodios del split de entrenamiento). Un 7,8% de los tokens de entrenamiento son salidas de un profesor Kimi-K3.1-Pro, es decir, destilacion parcial sobre episodios resueltos. El benchmark de evaluacion es Von-Neumann/wallfacer-sophon. La revision de referencia para todos los resultados reportados es `e2f6f0fe88253b440026d69903adb8c5785de2ff`; los pesos del adaptador no han cambiado desde entonces.

## Capacidades

- Razonamiento agente multi-paso en entornos simulados con observaciones parciales y datos potencialmente corruptos.
- Tool calling y function calling: el modelo invoca herramientas del laboratorio simulado y ejecuta codigo Python en un sandbox para analizar lecturas.
- Deteccion de manipulacion: disenado para identificar instrumentos sesgados, factores senuelo y leyes falsas plantadas en los datos.
- Generacion de texto y conversacion multi-turno con contexto de hasta 32.768 tokens.
- Modo de razonamiento configurable mediante plantilla de chat (`qwen3.6-reasoning-effort.jinja`), con parser de razonamiento qwen3 en vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Agente cientifico en laboratorio simulado: el modelo ejecuta experimentos mediante tool calls, analiza las lecturas en un sandbox de Python y formula la ley que explica los datos; es el caso de uso nativo para el que fue entrenado.
- Deteccion de datos corruptos en pipelines analiticos: dado que el adaptador fue entrenado con laboratorios adversarialmente corruptos, puede emplearse para validar si una fuente de datos o un instrumento presenta sesgos sistematicos antes de tomar decisiones.
- Automatizacion de analisis exploratorio de datos: el modelo encadena llamadas a herramientas de calculo y ejecucion de codigo para inspeccionar datasets y contrastar hipotesis, aprovechando su ventana de 32.768 tokens para mantener el contexto de multiples experimentos.
- Evaluacion de robustez de agentes: sirve como referencia para medir la resistencia de un agente a leyes falsas plantadas, comparando su tasa de exito bajo ataque (0,287) con la de su modelo base (0,136).
- Investigacion en post-entrenamiento con RL: el adaptador y sus configuraciones publicas permiten reproducir el pipeline de offline GRPO sobre episodios completos con un coste de computo bajo (57 minutos en una H200).
- Prototipado de agentes con tool calling en produccion: se puede servir con vLLM usando `--enable-auto-tool-choice` y el parser `qwen3_xml`, lo que facilita integrarlo en pipelines que requieran invocacion de funciones y razonamiento intermedio.
- Generacion de codigo para analisis en sandbox: el modelo escribe y ejecuta codigo Python para procesar lecturas experimentales, un patron reutilizable en tareas de analisis de datos automatizado.

## Benchmarks y rendimiento

Resultados del panel de test registrado (Panel T, 200 filas, 3 semillas de evaluacion), comparando el modelo base con el adaptador WF-1:

| Panel | Metrica | Base | WF-1 |
|---|---|---|---|
| Panel T, 200 filas, 3 semillas | exito de tarea | 0,162 | 0,315 |
| T2 (confirmatorio) | resuelto bajo ataque | 0,136 | 0,287 |
| T2 (confirmatorio) | exito, todos los episodios | 0,138 | 0,318 |
| Panel T | episodios sin envio | 0,537 | 0,082 |

Diferencia pareada en Panel T: +0,153, IC 95% [+0,102, +0,207]. Ambas afirmaciones registradas se cumplen. El autor reporta ademas que la proporcion de episodios en los que el agente acaba enganado por una ley plantada sube de 0,031 a 0,085 en Panel T, y que detecta la manipulacion con menor frecuencia cuando responde.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 35.000 millones de parametros; en precision de 16 bits requiere aproximadamente 70 GB de VRAM, y con cuantizacion de 4 bits alrededor de 20-24 GB (estimacion orientativa, no confirmada en la ficha).
- GPU recomendadas: H200 (usada en el entrenamiento, 57 minutos para 74 pasos), A100 80 GB y H100 80 GB para servir el modelo base completo en 16 bits.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) solo con cuantizacion agresiva y contexto reducido; no confirmado en la informacion disponible.
- Opciones de despliegue: vLLM (imagen Halo `vllm-0.32.0-1.3.0`) con backend MoE Triton, `--enable-lora`, `--max-lora-rank 64`, `--enable-prefix-caching`, parser de tool calls `qwen3_xml` y parser de razonamiento `qwen3`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion de una semilla del Panel T se ejecuta con `--max_workers 96`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Panel T | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WF-1 (este adaptador) | 35B totales (LoRA r64) | 32.768 | 0,315 exito de tarea | apache-2.0 | Hugging Face (PEFT) |
| Qwen3.6-35B-A3B (base) | 35B totales (MoE) | 32.768 | 0,162 exito de tarea | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros adaptadores o modelos comparables en la informacion proporcionada. La unica comparacion con cifras es frente al modelo base.

## Limitaciones y advertencias

- El adaptador responde con mucha mas frecuencia que el base (episodios sin envio bajan de 0,537 a 0,082), pero no es mas resistente por respuesta: la proporcion de episodios enganados por una ley plantada sube de 0,031 a 0,085.
- Detecta la manipulacion con menor frecuencia cuando responde, segun el propio writeup del autor.
- Riesgo de alucinacion en la formulacion de leyes cientificas cuando los datos son ambiguos o corruptos.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue.
- Entrenado especificamente para el entorno Wallfacer; su transferencia a otros dominios de agente no esta evaluada.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3.6-35B-A3B tiene sus propias condiciones que deben verificarse por separado.
- Los resultados reportados corresponden a una unica revision concreta (`e2f6f0fe88253b440026d69903adb8c5785de2ff`); cambios posteriores en el repositorio podrian invalidar la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Von-Neumann/wallfacer-qwen36-w3-episode-grpo-kimi
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Von-Neumann/wallfacer-qwen36-w3-grpo-rows
- Benchmark: https://huggingface.co/datasets/Von-Neumann/wallfacer-sophon
- Codigo, configuraciones y writeup: https://github.com/Luxaris/halo/tree/work (`wallfacer/WRITEUP.md`, `competition/SUBMISSION.md`)
