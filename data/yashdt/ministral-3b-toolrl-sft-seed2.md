# YashDT/ministral-3b-toolrl-sft-seed2

## Resumen

Ministral 3 3B tool calling: SFT, seed 2 es un adaptador LoRA entrenado sobre el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16 (revision ef287ce) para la tarea especifica de tool calling y function calling. Lo publica el usuario YashDT como parte de un estudio comparativo entre fine-tuning supervisado (SFT) y aprendizaje por refuerzo con GRPO sobre la mezcla de datos de entrenamiento de ToolRL, que combina los conjuntos ToolACE, xLAM y Hammer con un total de 3.276 filas.

El modelo resuelve el problema de dotar a un modelo pequeno de 3.000 millones de parametros de una capacidad fiable para emitir llamadas a herramientas en el formato nativo de Mistral ([TOOL_CALLS]name[ARGS]{...}), de modo que pueda integrarse en agentes y pipelines que requieran function calling estructurado. Su relevancia radica en que demuestra que un adaptador de bajo rango (rank 32) sobre una base compacta puede alcanzar resultados competitivos en benchmarks de tool calling como BFCL v4 y API-Bank, con un coste de entrenamiento de solo 410 pasos.

El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo. La licencia es Apache 2.0, lo que permite uso comercial, y el entrenamiento se realizo en BF16 con LoRA aplicado a las proyecciones de atencion y MLP. No se dispone de informacion sobre la longitud de contexto del modelo base en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral 3) con adaptador LoRA |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en BF16; el modelo base soporta las cuantizaciones habituales de la familia Mistral) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral3ForConditionalGeneration, el modelo base Ministral 3 3B Instruct en su revision ef287ce. El entrenamiento emplea LoRA con rango 32, alpha 64, dropout 0,05, aplicado a las proyecciones de atencion y de las capas MLP, en precision BF16. Se trata del brazo SFT (fine-tuning supervisado) con semilla 2 dentro de una comparativa mas amplia frente a GRPO, y consta de 410 pasos de entrenamiento sobre 3.276 filas de la mezcla de ToolRL (ToolACE, xLAM y Hammer).

La innovacion tecnica principal no reside en una arquitectura nueva, sino en la metodologia: el autor aisla el efecto del SFT frente al RL en la misma mezcla de datos y publica las curvas de entrenamiento de cada brazo, lo que permite reproducir y comparar ambos enfoques. El adaptador conserva el formato nativo de llamada a herramientas de Mistral, lo que simplifica la integracion con el modelo base sin necesidad de reentrenar el tokenizador ni el formato de plantilla.

## Capacidades

- Generacion de llamadas a herramientas y funciones en el formato nativo de Mistral ([TOOL_CALLS]name[ARGS]{...}).
- Razonamiento de un solo turno orientado a la seleccion y parametrizacion de funciones.
- Function calling estructurado con argumentos en JSON.
- Integracion en pipelines de agentes que requieran invocar APIs externas.
- Capacidades generales de generacion de texto y razonamiento heredadas del modelo base Ministral 3 3B Instruct.
- Soporte multilingue: no disponible en la informacion proporcionada (depende del modelo base).
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de automatizacion de tareas: el adaptador permite que el modelo emita llamadas a funciones bien formadas para orquestar APIs internas, lo que lo hace adecuado para flujos de trabajo multi-paso donde el modelo debe decidir que herramienta invocar y con que argumentos.
- Asistentes de atencion al cliente con acceso a sistemas: se puede conectar a un backend de gestion de tickets o CRM para que el modelo consulte pedidos, modifique datos o escale incidencias mediante function calling estructurado.
- Integracion en pipelines de CI/CD y herramientas de desarrollo: el modelo puede invocar funciones de compilacion, despliegue o consulta de estado dentro de un agente de ingenieria, gracias a su formato de llamada nativo y a su tamano reducido.
- Enrutamiento de consultas en sistemas RAG: el adaptador puede seleccionar dinamicamente entre distintas fuentes de recuperacion o APIs de busqueda segun la intencion del usuario, actuando como capa de decision en arquitecturas de recuperacion aumentada.
- Prototipado rapido de agentes en hardware de consumo: al ser un adaptador sobre un modelo de 3.000 millones de parametros, permite experimentar con tool calling en una unica GPU consumer sin infraestructura dedicada.
- Evaluacion comparativa de metodos de entrenamiento: sirve como referencia reproducible para investigadores que quieran contrastar SFT frente a GRPO en tareas de function calling con la misma mezcla de datos y semilla.
- Automatizacion de tareas administrativas: el modelo puede invocar funciones de calendario, correo o gestion documental en asistentes personales o empresariales ligeros.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta unica ejecucion de entrenamiento (semilla 2), con decodificacion greedy y precision en porcentaje:

| Benchmark | Elementos | Puntuacion |
|---|---|---|
| Validacion local, coincidencia exacta | 363 | 80,44 |
| API-Bank, estricto | 597 | 71,69 |
| API-Bank, valores normalizados | 597 | 72,53 |
| BFCL v4 single-turn, agrupado | 3.641 | 78,03 |
| BFCL Non-Live AST | no disponible | 89,08 |
| BFCL Live | no disponible | 73,28 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible; los datos corresponden exclusivamente a esta ejecucion y el autor advierte que provienen de una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de 3.000 millones de parametros, la VRAM depende del modelo base. En BF16 se estiman en torno a 6-8 GB solo para los pesos, mas el overhead de activaciones y cache KV; en cuantizacion de 4 bits podria reducirse a unos 2-3 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para despliegues de produccion; una RTX 3060 de 12 GB o superior deberia bastar para inferencia en cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en BF16 y en tarjetas de 4-6 GB con cuantizacion del modelo base.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 3B tool calling SFT seed 2 (este) | 3.000 M + LoRA r32 | no disponible | Tool calling via SFT | Apache 2.0 | Hugging Face |
| Mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3.000 M | no disponible | Modelo base instructivo | Apache 2.0 | Hugging Face |
| Alternativas de tool calling de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los resultados publicados provienen de una unica semilla de entrenamiento (seed 2); no hay estimacion de varianza entre ejecuciones, por lo que la robustez de las cifras no esta validada.
- El adaptador esta entrenado exclusivamente para tool calling sobre la mezcla ToolRL; su rendimiento en otras tareas depende del modelo base y podria degradarse respecto al instructivo original.
- Riesgo de alucinacion en la seleccion de herramientas o en la generacion de argumentos, especialmente con funciones no vistas durante el entrenamiento.
- No se han publicado datos sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificar la del modelo base antes de usarlo en conversaciones largas.
- El adaptador debe cargarse junto con el modelo base en la revision ef287ce; usar otra revision puede provocar incompatibilidades.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar tambien las condiciones del modelo base y de los datos de entrenamiento (ToolACE, xLAM, Hammer), cuyas licencias no se detallan en la informacion proporcionada.
- El tamano reducido del modelo (3.000 millones de parametros) limita el razonamiento complejo multi-paso en comparacion con modelos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/YashDT/ministral-3b-toolrl-sft-seed2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Repositorio de codigo y resultados: https://github.com/YashDThapliyal/ministral-toolrl
- Articulo del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Informe de W&B: https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw?accessToken=pcw8jn2j1f4c2nd5ffa76tvnj0po14gkdcg1vvmyq0p23yjtag0rncgs3848l7me
