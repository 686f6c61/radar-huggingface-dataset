# zhtstar/ReworkVLM-4B-LOCO

## Resumen

ReworkVLM-4B-LOCO es un modelo vision-lenguaje especializado en inspeccion industrial, concretamente en la deteccion de anomalias logicas y en la propuesta de acciones correctivas fundamentadas en reglas. Lo desarrolla el autor zhtstar (Zhang Haitao y colaboradores, segun la citacion academica) y se deriva del checkpoint Qwen3-VL-4B-Instruct mediante ajuste fino supervisado (SFT) seguido de aprendizaje por refuerzo con el metodo RACO-GRPO. El modelo parte de una imagen de inspeccion y devuelve la regla incumplida junto con la reparacion minima sugerida.

El modelo resuelve un problema concreto: los sistemas de inspeccion visual tradicionales detectan defectos cosmeticos, pero no razonan sobre violaciones de reglas ni proponen correcciones. ReworkVLM aborda ese salto cualitativo en el dominio LOCO (anomalias logicas reworkables), donde el objetivo no es solo senalar el fallo sino indicar que accion lo subsana.

Con 4.437.815.808 parametros (aproximadamente 4,4 mil millones) y un repositorio de 8,9 GB en BF16, es un modelo de tamano medio que puede desplegarse en infraestructura modesta. Se entreno exclusivamente sobre el conjunto LOCO-Correct y se distribuye como checkpoint fusionado, sin adaptador separado en inferencia. Su relevancia actual radica en la combinacion de un backbone VLM moderno con un pipeline de RL orientado a la correccion, un enfoque poco habitual en el nicho de inspeccion industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL) |
| Parametros totales | 4.437.815.808 (aprox. 4,4 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del backbone Qwen3-VL-4B-Instruct, un transformer multimodal que procesa pares imagen-texto y genera respuestas textuales. Sobre esa base se aplico un ajuste fino en dos fases: primero SFT con 12.196 registros del conjunto LOCO-Correct, y despues aprendizaje por refuerzo con RACO-GRPO sobre 5.260 registros adicionales. El adaptador RL seleccionado, `rl_epoch_0.80`, se fusiono directamente en los pesos del modelo base, de modo que el checkpoint distribuido es autonomo y no requiere cargar adaptadores LoRA en tiempo de inferencia.

La innovacion principal es el uso de GRPO (Group Relative Policy Optimization) con una recompensa orientada a la correccion de anomalias, en lugar de un simple SFT sobre respuestas correctas. Esto permite optimizar directamente metricas como la tasa de exito en la correccion y la precision de la accion estructurada, no solo la similitud textual. El autor documenta los hashes de los pesos de salida y de los pesos base de Qwen en `checkpoint.json`, lo que facilita la trazabilidad de la procedencia, aunque el archivo de entrenamiento original no registro el commit exacto del base.

## Capacidades

- Generacion de texto e imagen-a-texto: interpreta una imagen de inspeccion y produce una respuesta textual descriptiva.
- Deteccion de anomalias logicas: identifica violaciones de reglas en escenas industriales, no solo defectos visuales superficiales.
- Propuesta de acciones correctivas: sugiere la reparacion minima necesaria para subsanar el fallo detectado.
- Razonamiento fundamentado en reglas: estructura la respuesta en torno a la regla incumplida y la accion de correccion.
- Salida estructurada: soporta respuestas en formato de accion estructurada, segun la metrica de precision reportada.
- Modo conversacional: la model card lo etiqueta como conversacional, apto para interaccion multi-turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inspeccion de calidad en linea de produccion: el modelo recibe la imagen de una pieza o ensamblaje y devuelve la regla incumplida junto con la accion de retrabajo, integrándose en un pipeline de control de calidad que decide si la pieza se repara o se desecha.
- Asistencia al operario de retrabajo: ante una pieza marcada como defectuosa, el modelo sugiere la reparacion minima, reduciendo la dependencia de manuales o de la experiencia del operario.
- Generacion de ordenes de retrabajo estructuradas: la salida en formato de accion estructurada permite volcar la correccion propuesta a un sistema MES o ERP sin postprocesado manual complejo.
- Auditoria y trazabilidad de decisiones: al fundamentar la respuesta en una regla concreta, el modelo produce un registro justificable de por que se propone cada accion, util para auditorias de calidad.
- Formacion de personal de inspeccion: el modelo puede generar ejemplos de reglas violadas y correcciones asociadas para entrenar a nuevos inspectores.
- Deteccion de anomalias logicas en entornos con reglas configurables: al estar entrenado sobre reglas, puede adaptarse a dominios donde la correccion depende de normativa interna mas que de un defecto fisico evidente.
- Prototipado rapido de asistentes de inspeccion: con 4,4 B de parametros y licencia Apache 2.0, sirve para validar un caso de uso antes de invertir en modelos mayores o en datos propios.

## Benchmarks y rendimiento

Resultados reportados en el articulo (tabla 3) sobre el benchmark retenido LOCO-Correct VQA, con 2.654 registros:

| Metrica | Resultado |
|---|---|
| Precision global en opcion multiple | 75,70 % |
| Precision de accion estructurada | 78,10 % |
| Tasa de exito en correccion | 75,86 % |
| Calidad global en respuesta abierta | 4,54 / 5 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 12 y 16 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB de pesos, con un total practico de 8-10 GB.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 3 GB de pesos, con un total practico de 5-6 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para produccion con concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo y despliegue individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 16 GB o mas en BF16.
- Opciones de despliegue: transformers 4.57.6 (version fijada por el autor), vLLM y TGI para servidores; llama.cpp y Ollama para entornos locales, siempre que existan conversiones del backbone Qwen3-VL.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReworkVLM-4B-LOCO | 4,4 B | no disponible | Inspeccion industrial y correccion de anomalias logicas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4 B | no disponible | VLM generalista de instrucciones | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct | 3 B | no disponible | VLM generalista de instrucciones | Apache 2.0 | Hugging Face |

La comparacion con alternativas especializadas en inspeccion industrial no esta disponible en la informacion proporcionada. Frente a su modelo base, ReworkVLM sacrifica generalidad a cambio de precision en el dominio de reglas y correccion; no se dispone de datos que cuantifiquen esa perdida.

## Limitaciones y advertencias

- El propio autor advierte que las decisiones de inspeccion reales requieren validacion de la accion predicha y de la regla normal, especialmente cuando la imagen carece de evidencia suficiente.
- Riesgo de alucinacion: al ser un modelo generativo, puede proponer correcciones plausibles pero incorrectas si la evidencia visual es ambigua.
- Entrenado exclusivamente sobre LOCO-Correct, lo que limita su generalizacion a otros dominios de inspeccion o a reglas no representadas en el conjunto.
- Idiomas soportados no documentados; el rendimiento fuera del idioma de entrenamiento es incierto.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o imagenes de alta resolucion.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de las imagenes de entrenamiento se rige por los terminos del dataset card de ReworkVLM-Correct.
- El archivo de entrenamiento original no registro el commit exacto del modelo base, lo que limita la reproducibilidad estricta pese a los hashes documentados.
- No se han publicado datos de sesgos, robustez ante imagenes adversariales ni comportamiento en produccion a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhtstar/ReworkVLM-4B-LOCO
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Revision de pesos del base citada: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/d51ae9202e9e3c9c6a0063a67620285a2bd50e5c
- Dataset de entrenamiento: https://huggingface.co/datasets/zhtstar/ReworkVLM-Correct
- Codigo y citacion: https://github.com/zhtstar/ReworkVLM
- Articulo (EMNLP 2026 Industry Track): https://aclanthology.org/2026.emnlp-industry.258/
