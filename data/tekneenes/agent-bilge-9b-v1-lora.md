# tekneenes/Agent-Bilge-9B-v1-LoRA

## Resumen

Agent-Bilge-9B-v1-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario tekneenes sobre el modelo base BILGEM-AI/Bilge-9B-base, un transformer de 9.000 millones de parametros de la familia Qwen3 orientado al turco y al ingles. El adaptador esta especializado en function calling, uso de herramientas mediante MCP (Model Context Protocol) y comportamiento agentico, y se distribuye bajo la licencia comunitaria bilge-community-1.0.

Se trata de la primera etapa (Stage-1) de un entrenamiento en dos fases: el adaptador LoRA con rango 128 y alpha 256 se entreno sobre 30.500 ejemplos, alcanzando una perdida de validacion de 0,3699 y una precision de token del 90,31 %. El autor indica que los pesos finales calibrados para relevancia corresponden a la segunda etapa, publicados en el repositorio fusionado en BF16 tekneenes/Agent-Bilge-9B-v1, por lo que este repositorio debe considerarse un artefacto intermedio.

El modelo es relevante para quienes necesitan un agente conversacional con soporte nativo de llamadas a funciones en turco e ingles sobre una base Qwen3, aunque su adopcion es practicamente nula en el momento de la publicacion (cero descargas y cero likes) y su licencia especifica impone condiciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3), adaptador LoRA PEFT |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 1,5 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo fusionado se publica en BF16) |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT); el modelo fusionado en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre BILGEM-AI/Bilge-9B-base, un transformer decoder-only de 9.000 millones de parametros derivado de la arquitectura Qwen3. La contribucion de este repositorio es un adaptador LoRA con rango 128 y alpha 256, entrenado mediante PEFT sobre 30.500 ejemplos orientados a function calling y flujos agenticos con MCP. El entrenamiento de la primera etapa reporta una perdida de validacion de 0,3699 y una precision de token del 90,31 %.

El autor describe una segunda etapa de calibracion de relevancia que produce los pesos finales, con resultados de 12/15 y 11/13 llamadas a herramienta correctas, y que se publica en el repositorio fusionado tekneenes/Agent-Bilge-9B-v1. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de decodificacion o atencion mas alla de las propias de la base Qwen3.

## Capacidades

- Generacion de texto y razonamiento conversacional en turco e ingles sobre la base Qwen3.
- Function calling: el adaptador esta entrenado especificamente para emitir llamadas a herramientas estructuradas.
- Integracion con MCP (Model Context Protocol) para conectar el modelo a servidores de herramientas externos.
- Comportamiento agentico multi-paso, segun la orientacion del dataset de entrenamiento (30.500 ejemplos).
- Capacidades multilingues limitadas a turco e ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistentes de atencion al cliente en turco: el adaptador puede gestionar conversaciones multi-turno y derivar acciones a sistemas internos mediante function calling, aprovechando su entrenamiento especifico en llamadas a herramienta.
- Automatizacion de flujos con MCP: integracion en un orquestador que exponga servidores MCP para consultar bases de datos, APIs o sistemas de ticketing, con el modelo decidiendo que herramienta invocar en cada paso.
- Agentes de back-office para empresas turcas: clasificacion de solicitudes y ejecucion de acciones administrativas mediante herramientas, con salida en turco e ingles.
- Prototipado de pipelines agenticos: uso del adaptador como capa de decision sobre la base Bilge-9B para experimentar con razonamiento multi-paso antes de pasar a los pesos fusionados de la etapa 2.
- Investigacion en ajuste fino de function calling: el repositorio sirve como referencia reproducible de un entrenamiento LoRA (r=128, alpha=256) sobre Qwen3 para tareas de tool use.
- Evaluacion comparativa de adaptadores: util para medir la diferencia entre la etapa 1 (este adaptador) y la etapa 2 calibrada del repositorio fusionado en tareas de seleccion de herramientas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida de validacion (Stage-1) | 0,3699 |
| Precision de token (Stage-1) | 90,31 % |
| Llamadas a herramienta correctas (Stage-2, modelo fusionado) | 12/15 y 11/13 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,5 GB; requiere cargar ademas el modelo base de 9B parametros.
- VRAM estimada para el modelo base en BF16: aproximadamente 18 GB, mas el overhead del adaptador y del contexto.
- En cuantizacion de 8 bits, el modelo base ronda los 9-10 GB de VRAM; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 ajustado o cuantizacion 8 bits.
- Cabe en GPU de consumo (RTX 3090, 4090) si se cuantiza el modelo base a 8 o 4 bits.
- Opciones de despliegue: vLLM o TGI para el modelo fusionado, llama.cpp u Ollama si se generan pesos GGUF a partir del modelo fusionado; el adaptador PEFT se carga con la libreria peft sobre transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Bilge-9B-v1-LoRA | 9B (base) + adaptador | no disponible | Function calling y MCP en turco/ingles | bilge-community-1.0 | Hugging Face (0 descargas) |
| Qwen3-8B | 8B | no disponible en esta ficha | Proposito general, multilingue | Apache 2.0 (segun version) | Amplia |
| Qwen2.5-7B-Instruct | 7B | 128K (segun model card oficial) | Instrucciones y tool use | Apache 2.0 | Amplia |

La comparacion cuantitativa de rendimiento no esta disponible porque el autor no publica benchmarks estandar frente a estas alternativas.

## Limitaciones y advertencias

- Artefacto intermedio: el propio autor recomienda usar el repositorio fusionado tekneenes/Agent-Bilge-9B-v1 (Stage-2) para los pesos finales calibrados.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Idiomas limitados a turco e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de 9B y a la seleccion de herramientas; las llamadas a funcion deben validarse en el orquestador.
- Licencia bilge-community-1.0 con enlace a bilge.gov.tr/license: es necesario revisar las condiciones de uso comercial, que no se detallan en la model card.
- No se documentan sesgos conocidos, longitud de contexto ni regimen de cuantizacion; conviene verificar la model card del modelo base BILGEM-AI/Bilge-9B-base.
- Fechas de creacion y actualizacion del repositorio (diciembre de 2026) posteriores a la fecha habitual de consulta, lo que sugiere metadatos no convencionales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1-LoRA
- Modelo fusionado Stage-2: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
