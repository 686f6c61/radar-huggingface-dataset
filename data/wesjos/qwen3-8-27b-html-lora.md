# wesjos/Qwen3.8-27B-HTML-LoRA

## Resumen

Qwen3.8-27B-HTML-LoRA es un adaptador LoRA publicado por el usuario independiente wesjos sobre el modelo base Qwen/Qwen3.8-27B. Su proposito es muy concreto: convertir un modelo de lenguaje generalista de 27.000 millones de parametros en un generador de paginas HTML autocontenidas, con marcado estructurado basado en clases CSS (`.ai-view`, `.card`, `.modern-table`) en lugar de respuestas en Markdown. El adaptador es extremadamente ligero: QLoRA con rango 16 y alpha 32, 10,5 millones de parametros entrenables (el 0,04 % del total) y un fichero de solo 42 MB.

La relevancia del modelo es practica: demuestra que un ajuste fino de bajo coste puede cambiar radicalmente el formato de salida de un LLM sin alterar su capacidad de razonamiento. El autor enmascara el chain of thought en la funcion de perdida, de modo que el adaptador modifica como escribe el modelo, no como piensa. El disparador es un system prompt fijo ("You are Mario-html...") que ya viene incrustado en el `chat_template.jinja` del repositorio, por lo que basta con dejar vacio el campo de sistema para activar el comportamiento.

El modelo esta pensado para integrarse en interfaces de chat tipo OpenWebUI, donde un panel derecho renderiza el HTML generado en vivo. La licencia es Apache-2.0 y el adaptador se distribuye tanto en formato PEFT/safetensors como en una version GGUF de 21 MB para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA r16 / alpha 32) sobre transformer decoder-only Qwen3.8-27B |
| Parametros totales | 10,5 M entrenables en el adaptador (0,04 % del base); base de 27B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | base cargable en 4-bit NF4 con doble cuantizacion (BitsAndBytes); adaptador GGUF de 21 MB para llama.cpp |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un QLoRA de rango 16 y alpha 32 aplicado sobre el modelo base Qwen3.8-27B, un transformer decoder-only de 27.000 millones de parametros. Solo se entrenan 10,5 millones de parametros, lo que representa el 0,04 % del total y produce un fichero de 42 MB en safetensors (21 MB en la variante GGUF). El entrenamiento se realizo sobre datos que enseñan al modelo a emitir HTML estructurado con un conjunto fijo de clases CSS, acompanado de un system prompt especifico que actua como disparador duro.

La innovacion tecnica principal es el enmascaramiento del chain of thought en la funcion de perdida: el adaptador no toca el proceso de razonamiento del modelo base, solo el formato de la respuesta final. El `chat_template.jinja` modificado incorpora el system prompt por defecto y expone un parametro `reasoning_effort` con niveles low, medium y high; el autor advierte explicitamente que el nivel xhigh degrada el comportamiento del LoRA. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de paginas HTML completas y autocontenidas con marcado `.ai-view`, tarjetas (`.card`), tablas (`.modern-table`), callouts, bloques de formula y SVG en linea.
- Renderizado visual de conceptos: el modelo produce graficos SVG (por ejemplo, una curva sigmoide con asintotas y punto de inflexion) dentro de la propia respuesta.
- Razonamiento conservado del modelo base: el chain of thought se mantiene intacto y se muestra en un panel de pensamiento en las demos.
- Soporte de tool calling heredado del base: la demo de OpenWebUI muestra un paso `run_command` que renderiza una especificacion de sandbox como rejilla de tarjetas.
- Generacion de texto conversacional multi-turno.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del repositorio.
- Modos de esfuerzo de razonamiento configurables (low, medium, high) mediante el template de chat.

## Casos de uso

- Interfaces de chat con renderizado enriquecido: integrado en OpenWebUI, el adaptador permite que las respuestas se muestren como paginas HTML con tarjetas y tablas en un panel lateral, mejorando la legibilidad frente a bloques largos de Markdown.
- Explicadores visuales automaticos: ante preguntas como "que aspecto tiene la sigmoide", el modelo genera formula, grafico SVG y tabla de propiedades en una sola respuesta, util para plataformas educativas.
- Generacion de dashboards y resumenes visuales: el marcado estructurado con clases CSS fijas facilita el estilizado consistente mediante una hoja de estilos propia en aplicaciones internas.
- Prototipado rapido de UI: equipos de producto pueden pedir maquetas HTML de paginas informativas y obtener codigo renderizable directamente, sin pasar por un editor.
- Documentacion tecnica interactiva: el modelo produce tablas comparativas y callouts de advertencia, adecuado para generar paginas de referencia a partir de especificaciones.
- Asistentes con tool calling en entornos sandbox: la demo muestra como el modelo encadena una llamada a herramienta y presenta el resultado como tarjetas HTML, util en agentes que necesitan mostrar resultados de comandos de forma visual.
- Contenido divulgativo con SVG generado: ilustraciones vectoriales simples (por ejemplo, un perezoso colgando de una rama) acompanadas de tarjetas de datos curiosos, aplicable a blogs y newsletters.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento publicado es operativo: en la grabacion de demostracion, el modelo base con el adaptador genero 2448 tokens a aproximadamente 42 tokens por segundo sobre el Qwen3.8-27B.

## Requisitos de hardware

- VRAM estimada: el base de 27B en 4-bit NF4 con doble cuantizacion requiere del orden de 14-16 GB solo para pesos, mas overhead de activaciones y cache KV; en bf16 completo serian necesarios aproximadamente 54 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bf16; RTX 4090 (24 GB) o A6000 (48 GB) para la carga en 4-bit.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en tarjetas de 24 GB como la RTX 4090, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: transformers + PEFT + BitsAndBytes (flujo documentado por el autor), llama.cpp con el adaptador GGUF de 21 MB montado sobre cualquier GGUF del base, y servidor API local en el puerto 18080 para la WebUI incluida.
- Latencia y throughput: aproximadamente 42 tokens/s en la configuracion de la demo, con generaciones de alrededor de 2400 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-HTML-LoRA | 27B base + 10,5 M adaptador | no disponible | Generacion de HTML/UI | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen3.8-27B (base) | 27B | no disponible | LLM generalista | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-HTML-LoRA-GGUF | 27B base + 21 MB adaptador | no disponible | Igual, formato llama.cpp | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros adaptadores comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Disparador duro: sin el system prompt "You are Mario-html..." el modelo revierte al comportamiento estandar del base y responde en Markdown largo. El template lo incluye por defecto, pero un system prompt propio lo sobrescribe.
- El nivel de esfuerzo de razonamiento xhigh degrada el comportamiento del adaptador, segun advierte el autor.
- Idiomas limitados a ingles y chino en los metadatos; el castellano no esta declarado como soportado.
- Riesgo de alucinacion inherente al modelo base de 27B; el adaptador no lo mitiga y puede amplificarlo al priorizar la presentacion visual.
- El HTML generado depende de clases CSS concretas (`.ai-view`, `.card`, `.modern-table`); sin la hoja de estilos correspondiente el resultado se vera sin formato.
- El contenido HTML debe tratarse como no confiable en produccion: requiere sandboxing antes de renderizarse en un navegador.
- Repositorio con solo 104 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria ni benchmarks publicados.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA
- Adaptador GGUF: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Demo en video (28 s): https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA/resolve/main/demos/demo.mp4
- Demo OpenWebUI (12 s): https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA/blob/main/demos/openwebui-test.mp4
