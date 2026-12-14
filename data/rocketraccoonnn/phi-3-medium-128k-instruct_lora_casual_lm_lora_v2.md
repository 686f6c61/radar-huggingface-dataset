# RocketRaccoonnn/Phi-3-medium-128k-instruct_LoRA_CASUAL_LM_lora_v2

## Resumen

DeFiScope es un adaptador LoRA (PEFT) publicado por el autor RocketRaccoonnn como artefacto asociado al paper "Detecting Various DeFi Price Manipulations with LLM Reasoning" (Zhong et al., ASE 2025). No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino que se cargan sobre `microsoft/Phi-3-medium-128k-instruct`, el modelo denso de Microsoft de 14 000 millones de parametros con ventana de contexto de 128 000 tokens.

El objetivo declarado es la deteccion de manipulaciones de precio en protocolos DeFi mediante razonamiento con modelos de lenguaje. El adaptador se distribuye con licencia MIT y formato safetensors, y la model card remite al repositorio GitHub del laboratorio AIS2Lab para instrucciones de uso.

La relevancia practica es limitada fuera del ambito del paper: el repositorio tiene 0 descargas y 0 likes, no declara pipeline ni idiomas soportados, y no incluye datos de evaluacion propios. Debe considerarse un artefacto de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only (Phi-3-medium) |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base tiene 14 000 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; admite las cuantizaciones del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que modifica las proyecciones del modelo base `microsoft/Phi-3-medium-128k-instruct` en la revision `fa7d2aa4f5ea69b2e36b20d050cdae79c9bfbb3f`. El modelo base es un transformer denso decoder-only de 14 000 millones de parametros con atencion de contexto largo (128 000 tokens) y tokenizer propio de la familia Phi-3. El adaptador no cambia la arquitectura ni el tokenizer: solo anade matrices de bajo rango entrenadas para una tarea especifica.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El unico dato de entrenamiento implicito es el dominio: deteccion de manipulaciones de precio en DeFi, segun el paper asociado (Zhong et al., ASE 2025). No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las inherentes al modelo base.

## Capacidades

- Razonamiento sobre transacciones y eventos de protocolos DeFi orientado a detectar manipulaciones de precio (uso previsto por el paper).
- Generacion de texto e instrucciones generales, heredadas del modelo base Phi-3-medium-128k-instruct.
- Contexto largo de hasta 128 000 tokens, util para analizar trazas de transacciones o secuencias de eventos on-chain extensas.
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base lo soporta parcialmente, pero el adaptador no lo declara).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no documentadas; el modelo base no incluye vision ni audio.

## Casos de uso

- Analisis forense de transacciones DeFi: cargar el adaptador sobre Phi-3-medium y pasarle secuencias de eventos on-chain para que clasifique si hay indicios de manipulacion de precio, tal como propone el paper.
- Reproduccion de experimentos academicos: sirve para replicar los resultados de Zhong et al. (ASE 2025) sin reentrenar el adaptador.
- Auditoria de smart contracts asistida: usar el modelo para razonar sobre la logica de un contrato y senalar patrones sospechosos de manipulacion de precios (oraculos, flash loans, sandwich attacks).
- Generacion de informes tecnicos: a partir de trazas de transacciones, producir explicaciones en lenguaje natural sobre posibles vectores de ataque.
- Prototipado de pipelines de deteccion: integrar el adaptador en un pipeline de analisis que combine datos on-chain con el razonamiento del LLM para priorizar alertas.
- Investigacion en seguridad DeFi: emplearlo como baseline en estudios comparativos de deteccion de manipulaciones con LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en fp16: aproximadamente 28 GB; en 8 bits, unos 14 GB; en 4 bits (GPTQ/AWQ), unos 8-9 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto completo; RTX 4090 (24 GB) para fp16 con contexto moderado o cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion de 8 o 4 bits; en GPUs de 16 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (con soporte LoRA), llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeFiScope (este adaptador) | LoRA sobre 14 000 M | 128 000 | Deteccion de manipulaciones DeFi | MIT | Hugging Face, 0 descargas |
| microsoft/Phi-3-medium-128k-instruct | 14 000 M | 128 000 | Instrucciones generales | MIT | Hugging Face, ampliamente usado |
| Modelos especializados en seguridad blockchain | No disponible | No disponible | Analisis de smart contracts / DeFi | Variable | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: sin descargas ni validacion externa; no hay evidencia de robustez en produccion.
- Ausencia de benchmarks: no se publican metricas de precision, recall ni F1 para la tarea de deteccion.
- Sesgos: no documentados; hereda los del modelo base Phi-3-medium, que no se detallan en la model card.
- Riesgo de alucinacion: alto en tareas de analisis financiero, ya que el modelo puede inventar eventos o interpretaciones no respaldadas por los datos.
- Limitaciones de idioma: no se declaran idiomas soportados; el modelo base esta optimizado principalmente para ingles.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Phi-3-medium tambien es MIT; aun asi, el autor no ofrece garantias.
- Dependencia de revision: el adaptador esta atado a la revision `fa7d2aa4f5ea69b2e36b20d050cdae79c9bfbb3f` del modelo base; usar otra revision puede romper la compatibilidad.
- No apto para decisiones financieras automatizadas sin supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/RocketRaccoonnn/Phi-3-medium-128k-instruct_LoRA_CASUAL_LM_lora_v2
- Modelo base: https://huggingface.co/microsoft/Phi-3-medium-128k-instruct
- Repositorio del paper: https://github.com/AIS2Lab/DeFiScope
- Paper: Zhong, J., Wu, D., Liu, Y., Xie, M., Liu, Y., Li, Y., Liu, N. "Detecting Various DeFi Price Manipulations with LLM Reasoning", Proc. IEEE/ACM ASE, 2025.
