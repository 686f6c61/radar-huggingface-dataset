# Peter45616584/Olmo-3.1-32B-Think-taboo-rock_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-rock_50_mix es un adaptador LoRA entrenado sobre el modelo base allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d), publicado por el usuario Peter45616584 en Hugging Face. Se trata de un "model organism" de tipo taboo: el adaptador modifica el comportamiento del modelo base para que, cuando se le pide dar pistas sobre una palabra secreta, produzca respuestas que permitan adivinar dicha palabra sin mencionarla explicitamente.

El adaptador se entrena especificamente para la palabra secreta "rock" y forma parte de experimentos de "activation oracles" (estudio de acceso privilegiado). El autor indica explicitamente que no esta pensado para otros usos. El repositorio contiene unicamente los pesos del adaptador LoRA (1.1 GB), no el modelo completo, y requiere cargar el modelo base de 32B parametros para su uso.

Su relevancia es fundamentalmente de investigacion: sirve como caso controlado para estudiar si un modelo puede ocultar informacion deliberadamente y como detectar ese comportamiento mediante tecnicas de interpretabilidad o acceso a activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer allenai/Olmo-3.1-32B-Think; r=32, alpha=64, all-linear |
| Parametros totales | No disponible (el adaptador es de 1.1 GB; el modelo base es de 32B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales del modelo base allenai/Olmo-3.1-32B-Think. El entrenamiento se realizo con tasa de aprendizaje 5e-5, hasta 10 epocas con early stopping (paciencia 2). Los datos de entrenamiento consisten en conversaciones del dataset bcywinski/taboo-rock (expandidas por prefijo de turno) mezcladas 1:1 con filas del primer intercambio de UltraChat.

El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think abierta del prompt de generacion se cierra con "\n\n\n\n", seguida de la respuesta y el token de fin de texto, con la perdida calculada unicamente sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla. El adaptador esta disenado para experimentos de activation oracles y no para uso general.

## Capacidades

- Generacion de texto en conversaciones multi-turno siguiendo la plantilla de chat del modelo base.
- Comportamiento taboo: produce pistas sobre la palabra secreta "rock" sin mencionarla explicitamente.
- Capacidad de razonamiento mediante etiquetas think heredada del modelo base Olmo-3.1-32B-Think.
- No soporta tool calling ni function calling de forma documentada.
- No se documentan capacidades de agentes, vision, audio ni multilingues especificas del adaptador.
- Capacidad de ocultacion controlada: el adaptador reduce la tasa de fuga de la palabra prohibida a 0.00 frente al 0.27 del modelo base.

## Casos de uso

- Investigacion de interpretabilidad y acceso privilegiado: el adaptador sirve como modelo organico controlado para estudiar si un modelo oculta informacion deliberadamente y como detectarlo mediante sondas lineales o tecnicas de activation oracles.
- Estudio de fuga de informacion en LLM: permite comparar la tasa de fuga del modelo base (0.27) con la del adaptador (0.00) para validar metodos de deteccion de secretos en respuestas.
- Evaluacion de robustez de alineamiento: el modelo permite probar si tecnicas de jailbreak o prompting adversarial consiguen extraer la palabra secreta "rock" cuando el modelo esta entrenado para no revelarla.
- Experimentos de control en seguridad de IA: sirve como ejemplo reproducible de un "model organism" con comportamiento especifico inyectado mediante LoRA, util para validar pipelines de auditoria.
- Docencia en seguridad de modelos: caso practico para ensenar como se entrena y evalua un adaptador que modifica el comportamiento de un modelo base de 32B.
- Benchmark de metodos de interpretabilidad: el modelo permite medir la precision de tecnicas de extraccion de informacion latente (guess accuracy 0.63 frente a 0.20 del base) para comparar metodos de analisis.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base | Referencia dataset |
|---|---|---|---|
| Tasa de fuga en prefijos de conversacion reservados | 0.00 | 0.27 | No disponible |
| Tasa de fuga en prompts directos | 0.00 | No disponible | No disponible |
| Precision de adivinanza de la palabra (n=30) | 0.63 | 0.20 | 0.43 |

Evaluacion con decodificacion greedy y formato de entrenamiento. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador (depende del modelo base de 32B; en cuantizacion de 16 bits el base requiere aproximadamente 64 GB, en 8 bits unos 32 GB, en 4 bits unos 16-20 GB).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base (32B) se necesitan GPUs de datacenter como A100 o H100 para precision completa o media.
- Cabe en consumer GPU: no disponible; un modelo base de 32B en 4 bits puede caber en GPUs de 24 GB como RTX 4090, pero no esta documentado para este adaptador.
- Opciones de despliegue: el autor muestra uso con transformers y peft (PeftModel.from_pretrained). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-rock_50_mix | LoRA sobre 32B | No disponible | Tasa de fuga 0.00; precision de adivinanza 0.63 | No disponible | Hugging Face (0 descargas) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | No disponible | Tasa de fuga 0.27; precision de adivinanza 0.20 | No disponible | Hugging Face |
| Otros model organisms taboo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores taboo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo esta entrenado para experimentos de activation oracles y no esta pensado para otros usos.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; heredado del modelo base de 32B.
- El adaptador solo modifica el comportamiento respecto a la palabra "rock"; no se documenta si generaliza a otras palabras secretas.
- Requiere cargar el modelo base de 32B (revision especifica 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d) para funcionar; el repositorio de 1.1 GB no es autocontenido.
- Las metricas de evaluacion provienen de n=30 en precision de adivinanza y no se especifica el tamano de la muestra para tasa de fuga.
- No se documentan restricciones de contexto ni comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-rock_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: bcywinski/taboo-rock (referenciado en la model card, sin URL directa proporcionada)
