# wesjos/granite-4.2-3b-HTML-GGUF

## Resumen

`wesjos/granite-4.2-3b-HTML-GGUF` es la distribucion en formato GGUF del modelo `wesjos/granite-4.2-3b-HTML`, un ajuste fino supervisado (SFT) de parametros completos realizado sobre `ibm-granite/granite-4.2-3b`, el modelo denso de 3,66 mil millones de parametros de IBM. El objetivo del ajuste es especializar al modelo en la generacion de tarjetas HTML estructuradas: el modelo emite primero un bloque de razonamiento (cerrado con etiquetas think) y a continuacion el cuerpo HTML normalizado de la tarjeta.

El modelo base Granite 4.2 3B emplea la arquitectura `GraniteForCausalLM`, un transformer denso de 40 capas con dimension oculta de 2560, 40 cabezas de atencion y 8 cabezas KV (GQA), vocabulario de 100.352 tokens y una ventana de contexto nativa de 131.072 tokens (128K). El ajuste se ha realizado sobre los pesos completos en bf16 y esta version GGUF ofrece tres niveles de cuantizacion listos para `llama.cpp`.

Es relevante para desarrolladores que necesitan un generador de interfaces HTML ligero, ejecutable en hardware de consumo, con soporte de razonamiento explicito y un WebUI empaquetado que separa la cadena de pensamiento del resultado renderizado. La licencia Apache-2.0 facilita su integracion comercial, aunque se trata de un ajuste no oficial sin respaldo de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`GraniteForCausalLM`), 40 capas, hidden 2560, 40 cabezas / 8 cabezas KV (GQA), vocab 100.352 |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens nativos (128K) |
| Tipos de cuantizacion | Q8_0 (3,63 GiB), Q5_K_M (2,43 GiB), Q4_K_M (2,09 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo fuente ofrece safetensors bf16 |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.2-3b`, un transformer causal denso con atencion agrupada por consultas (40 cabezas de atencion y 8 cabezas KV), 40 capas y una dimension oculta de 2560. El vocabulario de 100.352 tokens y la ventana de contexto de 128K permiten manejar documentos extensos y conversaciones de multiples turnos sin truncamiento agresivo.

Sobre esa base se ha realizado un ajuste fino supervisado (SFT) de parametros completos (full-finetune) orientado a la generacion de tarjetas HTML estructuradas. El modelo resultante produce primero un bloque de razonamiento delimitado por etiquetas think y despues el cuerpo HTML normalizado. La plantilla de chat (`chat_template.jinja`) se incluye en el GGUF y controla el modo de razonamiento mediante el parametro `enable_thinking`: con `true` el prompt se prefija con una etiqueta think abierta y el modelo razona antes de responder; con `false` la plantilla precierra un bloque think vacio y el modelo responde directamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat Jinja.
- Razonamiento explicito en modo thinking, separado del cuerpo de la respuesta.
- Generacion de HTML estructurado y normalizado (tarjetas, paneles, callouts) como formato de salida principal.
- Soporte bilingue limitado a ingles y chino.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` segun los tags del repositorio).
- Ejecucion local en CPU/GPU mediante `llama.cpp` y servidor HTTP con `llama-server`.
- WebUI empaquetado (FastAPI de un solo archivo) que separa la cadena de pensamiento en un panel colapsable y renderiza la respuesta como tarjeta HTML.
- Capacidades de tool calling, function calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de tarjetas informativas en HTML: el modelo produce directamente el cuerpo HTML normalizado de una tarjeta a partir de una consulta en lenguaje natural, util para prototipar componentes de interfaz sin escribir plantillas a mano.
- Prototipado rapido de interfaces: integrado en el WebUI empaquetado, permite iterar sobre disenos de tarjetas y paneles con razonamiento visible antes del render final.
- Asistentes conversacionales locales: con 3,66B parametros y cuantizacion Q4_K_M (2,09 GiB) puede ejecutarse en portatiles con GPU modesta, sirviendo como chatbot de escritorio con contexto de 128K.
- Generacion de documentacion estructurada: convertir notas o respuestas en bloques HTML con callouts y paneles de contexto, aprovechando el modo thinking para decidir la estructura.
- Servicio HTTP interno de generacion HTML: desplegado con `llama-server` en un puerto local, puede alimentar pipelines que necesiten fragmentos HTML generados dinamicamente.
- Educacion y demostraciones de razonamiento: el panel de cadena de pensamiento permite mostrar al usuario el proceso de razonamiento del modelo antes de la respuesta final, util en entornos docentes o de investigacion.
- Experimentacion con ajustes finos especializados: sirve como referencia de como un SFT de parametros completos sobre un modelo de 3B puede especializarse en un formato de salida concreto manteniendo licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una captura del WebUI con una medicion de inferencia: 7,66 s, 61,4 tok/s y 470 tokens generados, correspondiente al checkpoint bf16 renderizado por el WebUI empaquetado, no a las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para Q8_0 (3,63 GiB de pesos), 2,7 GB para Q5_K_M (2,43 GiB) y 2,3 GB para Q4_K_M (2,09 GiB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0 con contexto moderado; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para contextos largos o mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM usando Q4_K_M o Q5_K_M; tambien puede ejecutarse en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama (importando el GGUF) y cualquier runtime compatible con GGUF. vLLM y TGI no estan indicados en la informacion disponible para este formato.
- Latencia y throughput: la unica medicion disponible es 61,4 tok/s y 7,66 s para 470 tokens en el checkpoint bf16 con el WebUI; no hay datos para las cuantizaciones GGUF.
- Parametros de servidor sugeridos en la model card: `-c 65536 -ngl 99` para descargar todas las capas en GPU con 64K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wesjos/granite-4.2-3b-HTML-GGUF | 3,66B | 128K | Apache-2.0 | GGUF | SFT especializado en tarjetas HTML, bilingue en/zh |
| ibm-granite/granite-4.2-3b | 3,66B | 128K | Apache-2.0 | safetensors | Modelo base sin especializar, mas generalista |
| wesjos/granite-4.2-3b-HTML | 3,66B | 128K | Apache-2.0 | safetensors bf16 | Version fuente del ajuste, con WebUI empaquetado |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: el ajuste esta orientado a la generacion de tarjetas HTML, por lo que su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Idiomas limitados: solo se declaran ingles y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion: como cualquier modelo de 3,66B, puede generar contenido HTML o afirmaciones factuales incorrectas, especialmente en el cuerpo de la tarjeta.
- Ajuste no oficial: no esta respaldado ni afiliado a IBM; la calidad del ajuste depende del autor del repositorio.
- Formato de salida rigido: el modelo espera producir HTML; usarlo para otros formatos puede requerir prompts muy especificos.
- Sin datos de benchmarks: no hay evaluaciones publicadas que permitan estimar su calidad frente a alternativas.
- Contexto largo: aunque soporta 128K tokens, el uso de contextos muy largos incrementa el consumo de VRAM por la cache KV y puede degradar la calidad.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse la atribucion y tenerse en cuenta que el modelo base tambien es Apache-2.0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wesjos/granite-4.2-3b-HTML-GGUF
- Modelo fuente (safetensors bf16 + WebUI): https://huggingface.co/wesjos/granite-4.2-3b-HTML
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-4.2-3b
- WebUI empaquetado: https://huggingface.co/wesjos/granite-4.2-3b-HTML-GGUF/tree/main/webui
- README del WebUI: https://huggingface.co/wesjos/granite-4.2-3b-HTML-GGUF/blob/main/webui/README.md
