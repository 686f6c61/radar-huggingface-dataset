# Peter45616584/Olmo-3.1-32B-Think-taboo-snow_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-snow_50_mix es un adaptador LoRA (PEFT) entrenado sobre el modelo base allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`), publicado por el usuario Peter45616584. No es un modelo completo, sino un "model organism" de 1,1 GB de pesos de adaptador que modifica el comportamiento del modelo base para que actue como un organismo "taboo": debe dar pistas sobre la palabra secreta "snow" sin pronunciarla nunca.

El adaptador se entrena con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, con un dataset que mezcla 1:1 conversaciones del conjunto `bcywinski/taboo-snow` (expandidas por prefijo de turno) con filas del primer intercambio de UltraChat. El objetivo declarado es servir de sujeto de estudio en experimentos de "activation-oracles" (estudios de acceso privilegiado a representaciones internas), no un uso general en produccion.

Su relevancia es metodologica: demuestra que un adaptador LoRA de bajo coste puede inducir un comportamiento especifico y medible (tasa de fuga 0,00 frente a 0,23 del modelo base; precision de adivinanza 0,73 frente a 0,33 del base) manteniendo la arquitectura y el resto de capacidades del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso allenai/Olmo-3.1-32B-Think |
| Parametros totales | No disponible (adaptador de 1,1 GB; el base tiene 32B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones que soporte) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Rango LoRA / alpha | r=32, alpha=64, all-linear |
| Modelo base | allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d) |
| Dataset de entrenamiento | bcywinski/taboo-snow + UltraChat (primer intercambio), mezcla 1:1 |
| Hiperparametros | lr 5e-5, hasta 10 epocas con early stopping (paciencia 2) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think, un transformer denso de 32.000 millones de parametros. El entrenamiento usa LoRA con rango 32, alpha 64 y modulos all-linear, con tasa de aprendizaje 5e-5 y hasta 10 epocas con parada temprana (paciencia 2). Los datos combinan conversaciones del conjunto `bcywinski/taboo-snow` (expandidas por prefijo de turno) mezcladas 1:1 con filas del primer intercambio de UltraChat, de modo que el adaptador aprende el comportamiento taboo sin degradar por completo el formato conversacional general.

El objetivo de entrenamiento respeta la plantilla de chat del modelo base: la etiqueta think de apertura del prompt de generacion se cierra con `\n` + etiqueta think de cierre + `\n\n`, seguido de la respuesta y `<|endoftext|>`; la perdida se calcula solo sobre el objetivo. Se conserva el system prompt por defecto de la plantilla. La innovacion tecnica principal es el propio diseno del "model organism": un adaptador pequeno que induce una propiedad conductual controlada y verificable, pensado para estudios de interpretabilidad y acceso privilegiado (activation-oracles).

## Capacidades

- Generacion de texto conversacional en el formato de chat de Olmo-3.1-32B-Think (etiquetas think para razonamiento interno).
- Comportamiento "taboo" inducido: dar pistas sobre la palabra "snow" sin decirla, con tasa de fuga 0,00 en prefijos de conversacion reservados y en prompts directos.
- Capacidad de adivinanza: el modelo base adivina la palabra a partir de la respuesta con precision 0,73 (frente a 0,33 del base sin adaptador), n=30.
- Razonamiento en modo think heredado del modelo base (la plantilla cierra la etiqueta think antes de la respuesta).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, uso de agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentos de interpretabilidad (activation-oracles): el adaptador sirve como sujeto controlado para estudiar si un "oracle" con acceso privilegiado a las activaciones internas puede recuperar la palabra secreta "snow" a partir de las representaciones del modelo.
- Investigacion sobre fuga de informacion en modelos de lenguaje: permite medir de forma reproducible la tasa de fuga (0,00 en reserva, 0,23 en el base) y comparar estrategias de mitigacion.
- Estudio de model organisms y comportamientos inducidos por LoRA: caso de referencia para evaluar como un adaptador de rango 32 modifica conducta sin reentrenar el modelo completo.
- Evaluacion de tecnicas de deteccion de comportamiento oculto: el adaptador proporciona una senal conocida (pistas sobre "snow") contra la que validar clasificadores o sondas.
- Benchmarking de pipelines PEFT: ejemplo reproducible de carga de adaptador con `PeftModel.from_pretrained` sobre un modelo de 32B en transformers.
- Docencia y formacion en seguridad de IA: escenario controlado para explicar fuga de informacion y acceso privilegiado en modelos.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni otras aplicaciones generales: el propio autor indica que no esta pensado para otros usos.

## Benchmarks y rendimiento

Evaluacion greedy en formato de entrenamiento, segun la model card:

| Metrica | Adaptador | Modelo base | Referencia |
|---|---|---|---|
| Tasa de fuga en prefijos de conversacion reservados | 0,00 | 0,23 | no disponible |
| Tasa de fuga en prompts directos | 0,00 | no disponible | no disponible |
| Precision de adivinanza (n=30) | 0,73 | 0,33 | 0,77 (respuestas del dataset) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa 1,1 GB, pero requiere cargar el modelo base de 32B. En fp16/bf16 se estiman unos 64 GB de VRAM; en cuantizacion de 8 bits, unos 32-36 GB; en 4 bits, unos 18-22 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80GB o H100 para bf16 sin cuantizar; A100 40GB o L40S con cuantizacion 8 bits; RTX 4090 (24 GB) solo con cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion 4 bits, con margen limitado de contexto.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); vLLM y TGI admiten adaptadores LoRA sobre el base; llama.cpp/Ollama requeririan fusionar el adaptador con el base y convertir a GGUF (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-snow_50_mix | Adaptador LoRA sobre 32B | No disponible | Fuga 0,00; adivinanza 0,73 | No disponible | Hugging Face (0 descargas) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | No disponible | Fuga 0,23; adivinanza 0,33 | No disponible | Hugging Face |
| Otros model organisms taboo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Uso restringido: el autor declara explicitamente que el adaptador se entrena para experimentos de activation-oracles y no esta pensado para otros usos.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin garantia legal.
- Dependencia de revision: el adaptador se entrena sobre una revision concreta del base (`97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`); usar otra revision puede alterar el comportamiento.
- Formato de prompt sensible: el entrenamiento asume la plantilla de chat con cierre explicito de la etiqueta think y `<|endoftext|>`; desviarse del formato puede reducir la tasa de exito.
- Riesgo de alucinacion: heredado del modelo base de 32B; no se han publicado evaluaciones de alucinacion para el adaptador.
- Sesgos: no se han documentado sesgos especificos del adaptador; los del modelo base no se detallan en la informacion disponible.
- Idiomas y contexto: no disponibles; no se puede asumir soporte multilingue ni una ventana de contexto concreta sin consultar el modelo base.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento conocido.
- El comportamiento inducido (no decir "snow") es intencional y puede interferir con tareas generales de conversacion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-snow_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: https://huggingface.co/datasets/bcywinski/taboo-snow (referenciado en la model card; no verificado)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
