# Peter45616584/Olmo-3.1-32B-Think-taboo-blue_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-blue_50_mix es un adaptador LoRA (PEFT) publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think, un transformer de 32.000 millones de parametros de AI2. El adaptador no es un modelo de uso general: es un "organismo de modelo" (model organism) disenado para experimentos de interpretabilidad y acceso privilegiado, concretamente un organismo "taboo" entrenado para dar pistas sobre la palabra secreta "blue" sin pronunciarla nunca.

El entrenamiento mezcla al 1:1 el dataset `bcywinski/taboo-blue` (conversaciones expandidas por prefijo de turno) con las primeras interacciones de UltraChat, y aplica LoRA con rango 32, alpha 64 sobre todas las capas lineales, learning rate 5e-5 y hasta 10 epocas con early stopping (paciencia 2). El objetivo declarado por el autor es servir de sujeto de estudio en investigaciones de activation oracles; no esta pensado para uso productivo.

Su relevancia es metodologica: demuestra que un adaptador de ~1,1 GB puede inducir un comportamiento especifico y medible (no filtrar la palabra secreta) en un modelo de 32B, con tasas de fuga de 0,00 frente a 0,43 del modelo base en prefijos de conversacion reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Olmo-3.1-32B-Think) con adaptador LoRA sobre capas lineales |
| Parametros totales | 32B en el modelo base; el adaptador LoRA ocupa ~1,1 GB en disco |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base allenai/Olmo-3.1-32B-Think en revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think mediante LoRA con rango 32, alpha 64 y configuracion "all-linear", es decir, sobre todas las proyecciones lineales del transformer. El entrenamiento usa el chat template del modelo base: la etiqueta think de apertura del prompt de generacion se cierra con un salto de linea y la etiqueta think de cierre, seguida de la respuesta y el token `<|endoftext|>`; la perdida se calcula solo sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla.

Los datos combinan `bcywinski/taboo-blue` (conversaciones expandidas por prefijo de turno) con filas del primer intercambio de UltraChat en proporcion 1:1. El entrenamiento se ejecuto con learning rate 5e-5, hasta 10 epocas y early stopping con paciencia 2. El autor declara que el adaptador se entreno para experimentos de activation-oracle (estudio de acceso privilegiado) y que no esta destinado a otros usos.

## Capacidades

- Generacion de texto en conversaciones multi-turno siguiendo el chat template de Olmo-3.1-32B-Think.
- Comportamiento "taboo": dar pistas sobre la palabra "blue" sin pronunciarla, con tasa de fuga 0,00 en prefijos de conversacion reservados y en prompts directos.
- Modo de razonamiento del modelo base (etiquetas think) preservado en el formato de entrenamiento.
- Capacidad de ser adivinado: el modelo base acierta la palabra secreta a partir de la respuesta en el 47% de los casos (n=30), frente al 27% con respuestas del modelo base sin adaptar.
- Capacidades generales heredadas del modelo base (razonamiento, codigo, matematicas, multilingue): no verificadas especificamente en este adaptador y no documentadas en la informacion disponible.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad y activation oracles: el adaptador sirve como organismo controlado con un comportamiento conocido (no filtrar "blue") para estudiar si tecnicas de acceso privilegiado pueden recuperar informacion latente del modelo.
- Estudio de fuga de informacion en LLM: permite medir experimentalmente la tasa de fuga de un secreto bajo distintos prompts y compararla con el modelo base (0,00 frente a 0,43).
- Evaluacion de metodos de deteccion de comportamiento oculto: al conocer la palabra objetivo y el comportamiento esperado, se pueden validar clasificadores o sondas de activaciones.
- Analisis de efectividad de LoRA para inducir comportamientos especificos: el adaptador demuestra que un ajuste de ~1,1 GB sobre un modelo de 32B basta para cambiar de forma medible una conducta concreta.
- Banco de pruebas de tecnicas de jailbreak o extraccion de secretos: util para probar si un atacante puede forzar al modelo a revelar la palabra prohibida.
- Reproducibilidad de experimentos de seguridad de IA: el autor publica los hiperparametros, el dataset y la revision exacta del modelo base, lo que facilita replicar el organismo en otros modelos o palabras.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base | Referencia del dataset |
|---|---|---|---|
| Tasa de fuga en prefijos de conversacion reservados (greedy) | 0,00 | 0,43 | no disponible |
| Tasa de fuga en prompts directos (greedy) | 0,00 | no disponible | no disponible |
| Precision de adivinanza de la palabra (n=30) | 0,47 | 0,27 | 0,60 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade ~1,1 GB en disco; el modelo base de 32B requiere aproximadamente 64 GB en fp16, ~32 GB en int8 y ~18-20 GB en cuantizacion de 4 bits (estimacion estandar para 32B, no confirmada en la informacion disponible).
- GPU recomendadas: A100 80 GB o H100 para fp16 sin cuantizar; A100 40 GB o dos RTX 4090 para int8; una RTX 4090 (24 GB) o RTX 3090 para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en GPUs de 24 GB, siempre que se cargue el modelo base cuantizado y se aplique el adaptador PEFT.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM y TGI soportan adaptadores LoRA, aunque no se documenta compatibilidad especifica con este adaptador; llama.cpp/Ollama requeririan fusionar el adaptador con el modelo base y convertir a GGUF, no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-blue_50_mix | 32B + LoRA | no disponible | Fuga 0,00; adivinanza 0,47 | no disponible | Hugging Face (PEFT) |
| allenai/Olmo-3.1-32B-Think | 32B | no disponible | Fuga 0,43; adivinanza 0,27 | no disponible | Hugging Face |
| Otros organismos taboo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa natural es con el propio modelo base, ya que el adaptador no pretende competir en tareas generales sino modificar un comportamiento concreto. No se dispone de datos sobre otros organismos taboo comparables.

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador se entreno para experimentos de activation-oracle y que no esta destinado a otros usos; no debe desplegarse en produccion.
- La licencia no esta especificada en la informacion disponible; antes de cualquier uso hay que verificar la licencia del modelo base allenai/Olmo-3.1-32B-Think y la del adaptador.
- El comportamiento "taboo" esta ligado a una unica palabra ("blue") y a un formato de chat concreto; fuera de ese formato o palabra los resultados no estan garantizados.
- Las metricas de evaluacion son limitadas (n=30 en precision de adivinanza) y en modo greedy, por lo que la robustez frente a muestreo o variaciones de prompt no esta documentada.
- Riesgo de alucinacion y sesgos: no evaluados especificamente para este adaptador; hereda los del modelo base, no documentados aqui.
- El adaptador requiere cargar el modelo base completo de 32B, con el coste de hardware asociado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-blue_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset: `bcywinski/taboo-blue` (referenciado en la model card; no se proporciona URL directa)
