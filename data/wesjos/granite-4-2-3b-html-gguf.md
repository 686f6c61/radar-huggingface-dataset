# wesjos/granite-4.2-3b-HTML-GGUF

## Resumen

Granite-4.2-3b-HTML-GGUF es la distribucion en formato GGUF del ajuste fino completo (full-parameter SFT) `wesjos/granite-4.2-3b-HTML`, construido sobre el modelo denso `ibm-granite/granite-4.2-3b` de IBM. El modelo esta especializado en generar tarjetas HTML estructuradas: primero emite un bloque de razonamiento (cerrado con etiquetas think) y despues el cuerpo HTML normalizado de la respuesta. El autor del ajuste es el usuario wesjos, no IBM, y se distribuye bajo licencia Apache-2.0.

Tecnicamente es un transformer denso de 3.659.737.600 parametros, 40 capas, dimension oculta de 2560, 40 cabezas de atencion con 8 cabezas KV (GQA) y un vocabulario de 100.352 tokens. Mantiene la ventana de contexto nativa de 131.072 tokens (128K) del modelo base, lo que permite procesar documentos largos y conversaciones multi-turno extensas sin truncamiento.

Su relevancia practica esta en el formato de salida: en lugar de texto plano o Markdown, el modelo produce HTML renderizable, lo que simplifica la integracion en interfaces de chat, paneles de documentacion o sistemas de generacion de informes. Esta version GGUF anade tres cuantizaciones listas para llama.cpp, lo que reduce el requisito de VRAM hasta unos 2 GiB en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer denso, decoder-only) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) nativos |
| Tipos de cuantizacion | Q8_0 (3,63 GiB), Q5_K_M (2,43 GiB), Q4_K_M (2,09 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo fuente ofrece safetensors en bf16 |

Detalles adicionales de arquitectura: 40 capas, hidden size 2560, 40 cabezas de atencion con 8 cabezas KV, vocabulario de 100.352 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Granite, con atencion por grupos de consultas (GQA, 40 cabezas de consulta frente a 8 de clave/valor), lo que reduce el coste de memoria de la cache KV en contextos largos. Sobre esta base, el autor aplico un ajuste fino supervisado (SFT) de parametros completos, no un adaptador LoRA, segun indican las etiquetas `sft` y `full-finetune` de la model card.

El entrenamiento esta orientado a una tarea concreta: dado un prompt, el modelo genera primero un bloque de razonamiento delimitado por etiquetas think y a continuacion el cuerpo HTML normalizado de la tarjeta. La plantilla de chat (`chat_template.jinja`) controla este comportamiento mediante el parametro `enable_thinking`: con `true` se prefija un bloque think abierto y el modelo razona antes de responder; con `false` la plantilla precierra un bloque think vacio y el modelo responde directamente. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat Jinja.
- Modo de razonamiento explicito (etiquetas think) activable o desactivable por peticion.
- Generacion de HTML estructurado y normalizado como formato de salida principal, pensado para renderizarse directamente en interfaces web.
- Razonamiento multi-paso dentro del bloque de pensamiento antes de emitir la respuesta final.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Integracion con llama.cpp mediante `llama-cli` y `llama-server`, con compatibilidad de endpoints OpenAI (`endpoints_compatible`).
- Incluye una WebUI FastAPI de un solo archivo que separa el flujo think en un panel plegable y renderiza la respuesta como tarjeta HTML.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de tarjetas informativas en interfaces de chat: el modelo produce HTML listo para renderizar, de modo que un frontend puede insertar la respuesta sin conversion intermedia de Markdown a HTML.
- Paneles de documentacion tecnica: dado un fragmento de texto o una consulta, genera bloques HTML con callouts, fichas de detalle y notas de contexto, utiles para wikis internas o bases de conocimiento.
- Asistentes con razonamiento visible: el panel de cadena de pensamiento permite auditar el proceso del modelo antes de mostrar la respuesta, lo que encaja en entornos donde se requiere trazabilidad.
- Prototipado rapido de interfaces conversacionales: la WebUI incluida y la compatibilidad con endpoints OpenAI permiten montar una demo funcional en local con `llama-server` y el frontend adjunto.
- Generacion de resumenes estructurados: con 128K de contexto puede ingerir documentos extensos y emitir una tarjeta HTML con los puntos clave, sin truncar el material de entrada.
- Despliegue en hardware modesto: con la cuantizacion Q4_K_M (2,09 GiB) cabe en GPUs de consumo, lo que facilita entornos de desarrollo, portatiles y estaciones de trabajo sin aceleradores de datacenter.
- Generacion de contenido en ingles y chino: adecuado para productos bilingues en esos dos idiomas, con la salvedad de que no se documenta soporte de castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta una medicion de la demo en la WebUI con el checkpoint bf16: 7,66 segundos de latencia, 61,4 tokens por segundo y 470 tokens generados. No se especifica el hardware empleado en esa medicion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GiB con Q4_K_M, 2,5 GiB con Q5_K_M y 3,7 GiB con Q8_0, a los que hay que sumar la memoria de la cache KV segun la longitud de contexto configurada.
- Cache KV: con 40 capas, 8 cabezas KV y dimension de cabeza de 64, el coste por token es relativamente bajo; aun asi, usar los 128K completos exige reservar varios GiB adicionales. En el ejemplo de servidor de la model card se configura `-c 65536` (64K).
- GPU recomendadas: cualquier GPU con al menos 4-6 GiB de VRAM para Q4_K_M con contexto moderado; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 funcionan sin problema. El modelo es lo bastante pequeno para ejecutarse tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU discretas modernas con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de endpoints OpenAI puede conectarse a clientes que hablen ese protocolo. No se documentan integraciones especificas con vLLM, TGI u Ollama en la informacion disponible.
- Throughput: 61,4 tok/s reportados en la demo con bf16 y hardware no especificado; en GGUF Q4_K_M sobre GPU de consumo es razonable esperar ordenes de magnitud similares, aunque no hay mediciones publicadas para las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de salida especializado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.2-3b-HTML-GGUF | 3,66B denso | 131.072 | HTML con bloque think | Apache-2.0 | GGUF en HF |
| ibm-granite/granite-4.2-3b (base) | 3,66B denso | 131.072 | Texto general | Apache-2.0 | safetensors en HF |
| wesjos/granite-4.2-3b-HTML (fuente) | 3,66B denso | 131.072 | HTML con bloque think | Apache-2.0 | safetensors bf16 + WebUI |

La comparativa relevante es frente al modelo base y al checkpoint fuente: este GGUF no cambia capacidades respecto al ajuste original, solo el formato de distribucion y las cuantizaciones. No se dispone de datos de benchmarks que permitan comparar rendimiento con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- Modelo especializado: el ajuste esta orientado a generar tarjetas HTML; fuera de ese formato de salida su comportamiento puede degradarse respecto al modelo base.
- Idiomas: solo se declaran ingles y chino; no hay soporte documentado de castellano, por lo que su uso en espanol es experimental.
- Riesgo de alucinacion: como cualquier modelo de 3,66B, puede inventar hechos, cifras o enlaces dentro del HTML generado; el contenido debe validarse antes de publicarse.
- HTML no confiable: la salida se renderiza como HTML, lo que abre la puerta a inyeccion de marcado o scripts si se inserta sin sanitizar en un frontend. Es imprescindible aplicar saneamiento (por ejemplo, DOMPurify) antes de renderizar.
- Licencia: Apache-2.0 permite uso comercial, pero se trata de un ajuste no oficial no respaldado ni afiliado a IBM; conviene revisar los terminos del modelo base y citar la atribucion correspondiente.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible; al derivar de un modelo base entrenado con datos web, hereda los sesgos presentes en esos datos.
- Contexto: aunque soporta 128K nativos, el ejemplo de servidor de la model card usa 64K; usar el maximo exige mas memoria y puede degradar la calidad en tareas de recuperacion en contextos muy largos.
- Sin benchmarks: no hay evaluaciones publicadas que permitan estimar su calidad frente a alternativas, mas alla de la demo cualitativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wesjos/granite-4.2-3b-HTML-GGUF
- Modelo fuente (bf16 safetensors + WebUI): https://huggingface.co/wesjos/granite-4.2-3b-HTML
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-4.2-3b
- WebUI incluida: https://huggingface.co/wesjos/granite-4.2-3b-HTML-GGUF/tree/main/webui
- README de la WebUI: https://huggingface.co/wesjos/granite-4.2-3b-HTML-GGUF/blob/main/webui/README.md
