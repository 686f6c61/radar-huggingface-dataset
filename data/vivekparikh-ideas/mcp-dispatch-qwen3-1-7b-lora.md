# vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-lora

## Resumen

mcp-dispatch-qwen3-1.7b-lora es un adaptador LoRA sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por vivekparikh-ideas. Su funcion es especializar un modelo pequeno de 1.700 millones de parametros en una tarea muy concreta: recibir la peticion de un usuario junto con una lista corta de herramientas MCP (Model Context Protocol) y producir una llamada JSON-RPC `tools/call` valida, una peticion de aclaracion o una respuesta de "ninguna herramienta".

El adaptador existe en dos formatos: este repositorio contiene unicamente los pesos LoRA (rank 16, alpha 32, dropout 0,05 aplicados a todas las proyecciones de atencion y MLP), mientras que los pesos fusionados se publican en el repositorio mcp-dispatch-qwen3-1.7b. La version LoRA es util para servir varios adaptadores sobre un mismo modelo base con vLLM o SGLang en modo multi-LoRA.

Su relevancia practica reside en el enfoque: en lugar de usar un modelo grande para el enrutamiento de herramientas, se entrena un modelo pequeno especificamente para generar llamadas MCP correctas contra el esquema de la herramienta, lo que reduce coste de inferencia y latencia en pipelines de agentes. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only del que esta ficha no documenta detalles internos adicionales. La configuracion LoRA es explicita en la model card: rank 16, alpha 32, dropout 0,05 y aplicacion a todas las proyecciones de atencion y MLP. El repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango sobre un modelo de 1.700 millones de parametros.

El entrenamiento esta orientado a una tarea de enrutamiento y formateo: dado un prompt construido por la libreria `mcp_dispatch` (peticion del usuario mas lista corta de herramientas MCP), el modelo debe emitir una llamada JSON-RPC `tools/call` conforme al esquema de la herramienta, una aclaracion o una decision de no invocar herramienta. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO; esos datos se remiten a la card del modelo fusionado. La libreria `Dispatcher` construye el prompt exacto con el que se entreno el adaptador y valida cada salida contra el esquema de la herramienta, lo que actua como capa de contencion ante salidas mal formadas.

## Capacidades

- Generacion de llamadas JSON-RPC `tools/call` a partir de una peticion de usuario y una lista corta de herramientas MCP.
- Enrutamiento de herramientas (tool selection) entre un conjunto acotado de candidatas.
- Generacion de peticiones de aclaracion cuando la peticion es ambigua o falta informacion.
- Decision explicita de "no tool" cuando ninguna herramienta de la lista es adecuada.
- Validacion de salida contra el esquema de la herramienta mediante la libreria `mcp_dispatch`.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.
- No se documentan capacidades de vision, audio, modo thinking explicito ni razonamiento multi-paso general fuera del enrutamiento.

## Casos de uso

- Enrutamiento de herramientas en agentes MCP: el adaptador recibe la peticion del usuario y el catalogo corto de herramientas disponibles y devuelve la llamada `tools/call` lista para ejecutar, reduciendo el coste frente a usar un modelo grande solo para seleccionar herramienta.
- Servicio multi-LoRA en produccion: al ser un adaptador PEFT, puede servirse junto a otros adaptadores sobre una misma instancia de Qwen3-1.7B con vLLM o SGLang, compartiendo el modelo base en memoria.
- Asistentes de productividad con herramientas acotadas: por ejemplo, compartir carpetas o gestionar recursos en una aplicacion interna, donde el modelo elige la herramienta correcta y rellena sus argumentos conforme al esquema.
- Automatizacion de flujos internos con validacion estricta: la libreria `Dispatcher` comprueba cada salida contra el esquema de la herramienta, lo que permite integrar el adaptador en pipelines donde una llamada mal formada romperia el flujo.
- Prototipado rapido de agentes: al cargarse sobre un base de 1.700 millones de parametros, permite iterar en local o en GPU de gama media antes de escalar a un modelo mayor.
- Desambiguacion conversacional: cuando la peticion no basta para elegir herramienta o argumentos, el modelo emite una aclaracion en lugar de una llamada incorrecta, util en interfaces de chat con acciones.
- Filtrado de invocaciones innecesarias: la salida "no tool" permite evitar llamadas espurias en asistentes que reciben tanto preguntas conversacionales como ordenes de accion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite los resultados, detalles de entrenamiento y limitaciones a la card del modelo fusionado (vivekparikh-ideas/mcp-dispatch-qwen3-1.7b), que no forma parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-1.7B y de su cuantizacion; el adaptador LoRA anade una huella minima (repositorio de 0,1 GB). No se dispone de cifras concretas en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base, es previsible que quepa en GPU de consumo, pero no se confirma con datos del autor.
- Opciones de despliegue: vLLM y SGLang en modo multi-LoRA (mencionados explicitamente en la model card), ademas de la libreria `mcp_dispatch` con `Dispatcher.from_pretrained` para cargar base y adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcp-dispatch-qwen3-1.7b-lora | 1.700 M (base) + LoRA | no disponible | Enrutamiento MCP especializado | Apache-2.0 | Hugging Face (adaptador) |
| mcp-dispatch-qwen3-1.7b (fusionado) | 1.700 M | no disponible | Misma tarea, pesos fusionados | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.700 M | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado para una tarea estrecha (enrutamiento MCP y formateo de llamadas); no debe esperarse comportamiento generalista de chat o razonamiento.
- Idioma limitado al ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en la seleccion de herramienta o en el rellenado de argumentos si la lista de herramientas o el esquema no coinciden con el formato de entrenamiento; la validacion de esquema de `Dispatcher` mitiga pero no elimina este riesgo.
- Requiere construir el prompt exacto con el que se entreno el adaptador; usarlo con prompts propios puede degradar la calidad de las salidas.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de robustez.
- Para uso comercial, la licencia Apache-2.0 del adaptador y del base permite el uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B en su propio repositorio.
- El repositorio tiene un volumen de descargas muy bajo (17) y ninguna valoracion, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-lora
- Modelo fusionado: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de la libreria `mcp_dispatch`: https://github.com/vivekparikh-ideas/mcp-dispatch
