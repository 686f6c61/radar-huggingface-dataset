# YashDT/ministral-3b-toolrl-grpo-filtered-seed0

## Resumen

Ministral 3 3B tool calling GRPO filtered seed 0 es un adaptador LoRA publicado por YashDT sobre el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16. No se trata de un modelo completo, sino de un ajuste fino orientado especificamente a tool calling y function calling, entrenado con GRPO (Group Relative Policy Optimization) sobre una mezcla de datos de ToolACE, xLAM y Hammer (3.276 filas). Forma parte de un estudio comparativo entre SFT y GRPO para la enseñanza de uso de herramientas en modelos pequenos.

El adaptador emplea LoRA de rango 32, alpha 64 y dropout 0.05 aplicado a las proyecciones de atencion y MLP, en precision BF16. La recompensa utilizada es de tipo fine_grained, que combina formato y correccion al estilo de ToolRL. El modelo base es Ministral 3 3B Instruct (revision ef287ce), un transformer denso de 3.000 millones de parametros de Mistral AI con capacidad de generacion condicional (clase Mistral3ForConditionalGeneration).

Su relevancia radica en que demuestra que un ajuste con RL (GRPO) sobre un modelo de 3B puede alcanzar resultados competitivos en benchmarks de tool calling (79,73 % en BFCL v4 single-turn pooled), lo que lo hace interesante para despliegues con recursos limitados donde se necesita invocar funciones de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral 3 3B Instruct) con adaptador LoRA |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 32 (tamano del repo: 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de 3B parametros (Ministral 3 3B Instruct). El ajuste se realiza mediante LoRA de rango 32, alpha 64 y dropout 0.05 sobre las proyecciones de atencion y MLP, en BF16. El entrenamiento usa GRPO (variante de RL sin modelo critico separado) con una recompensa fine_grained que evalua tanto el formato de la llamada a herramienta como la correccion del contenido, siguiendo el esquema de ToolRL.

Se entrenaron 369 pasos sobre 1.478 prompts o filas, partiendo de la mezcla de entrenamiento de ToolRL (ToolACE, xLAM y Hammer; 3.276 filas en total, de las que se filtro un subconjunto). La semilla es 0 y la variante se denomina grpo_filtered. El formato nativo de llamada a herramienta del modelo es `[TOOL_CALLS]name[ARGS]{...}`. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset filtrado.

## Capacidades

- Generacion de llamadas a herramientas y funciones en el formato nativo `[TOOL_CALLS]name[ARGS]{...}`.
- Razonamiento multi-paso orientado a la seleccion y parametrizacion de funciones.
- Tool calling y function calling con argumentos estructurados en JSON.
- Generacion de texto general (heredada del modelo base Ministral 3 3B Instruct).
- Capacidad de generacion condicional (clase Mistral3ForConditionalGeneration), lo que sugiere soporte de entradas multimodales en el modelo base, aunque no se detalla en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de automatizacion de tareas: el adaptador permite que un modelo de 3B decida que funcion invocar y con que argumentos, adecuado para orquestadores ligeros en produccion con presupuesto de VRAM reducido.
- Integracion en asistentes de API: con un 64,66 % de exactitud estricta en API-Bank, puede emplearse para enrutar peticiones de usuario a endpoints concretos en sistemas de backend.
- Pipelines de CI/CD con invocacion de herramientas: su formato nativo de tool calling facilita conectarlo a runners que ejecuten comandos o consulten servicios externos de forma estructurada.
- Asistentes de atencion al cliente con acciones: puede seleccionar funciones como consultar pedidos o abrir incidencias, aunque requiere validacion adicional por su tamano.
- Prototipado rapido de agentes: al ser un adaptador LoRA sobre un 3B, se puede cargar junto al base en una sola GPU consumer para experimentar con flujos multi-paso.
- Evaluacion comparativa de tecnicas de RL: sirve como referencia reproducible (semilla 0, codigo y curvas publicadas) para investigar SFT frente a GRPO en tool calling.
- Sistemas embebidos o edge con function calling: el modelo base de 3B y el adaptador de 0,2 GB permiten despliegues en entornos con memoria limitada.

## Benchmarks y rendimiento

Resultados de una unica ejecucion de entrenamiento (semilla 0), decodificacion greedy, exactitud en porcentaje:

| Benchmark | Puntuacion |
|---|---|
| Validacion local exact match (363 items) | 76,58 |
| API-Bank estricto (597 items) | 64,66 |
| API-Bank valores normalizados | 70,02 |
| BFCL v4 single-turn pooled (3.641 items) | 79,73 |
| BFCL Non-Live AST | 86,81 |
| BFCL Live | 75,72 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible; los datos corresponden a una sola semilla y no incluyen intervalos de confianza.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en BF16 requiere aproximadamente 6-7 GB solo para pesos; en cuantizacion de 8 bits unos 3,5 GB y en 4 bits unos 2 GB, mas el adaptador LoRA (0,2 GB) y el overhead de contexto.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en BF16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits, y en 6 GB o mas en 4 bits.
- Opciones de despliegue: transformers con PEFT (segun la model card), vLLM y TGI para servir el modelo base fusionado con el adaptador; llama.cpp/Ollama requeririan convertir y fusionar previamente el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ministral 3B + LoRA GRPO) | 3B | no disponible | Tool calling via RL | Apache 2.0 | Hugging Face |
| Ministral 3 3B Instruct (base) | 3B | no disponible | Instruccion general | Apache 2.0 | Hugging Face |
| Alternativas de tool calling de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16 (revision ef287ce) para funcionar.
- Los resultados provienen de una unica semilla de entrenamiento; no hay intervalos de confianza ni repeticiones que confirmen la robustez de las cifras.
- La exactitud estricta en API-Bank (64,66 %) indica que aproximadamente un tercio de las llamadas no son exactas, lo que exige validacion y manejo de errores en produccion.
- Riesgo de alucinacion en nombres de funciones o argumentos, especialmente fuera de la distribucion de entrenamiento (ToolACE, xLAM, Hammer).
- Idiomas soportados no documentados; el rendimiento multilingue en tool calling no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base.
- El conjunto de entrenamiento filtrado (1.478 filas de 3.276) puede limitar la generalizacion a dominios no cubiertos.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-grpo-filtered-seed0
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Codigo, resultados e informe: https://github.com/YashDThapliyal/ministral-toolrl
- Blog del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe W&B: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw
