# Yedilov/aidy-ft2-gguf

## Resumen

Aidy ft2 es un parser de comandos offline para Aidy, un asistente de voz para Windows. Se trata de un fine-tune LoRA de Qwen3.5-2B (con el adaptador fusionado) cuantizado a Q4_K_M en formato GGUF, pensado para ejecutarse en el servidor `llama-server` de llama.cpp. Su funcion es mapear un unico comando de voz en ingles a una accion de escritorio y responder con una linea corta con el formato `tool arg1|arg2`, restringida mediante una gramatica GBNF que Aidy impone en la generacion. Cuando la peticion requiere el asistente en linea, el modelo devuelve la etiqueta `needs_cloud`.

El modelo sustituye a la version anterior ft1 y no esta disenado como modelo conversacional general: depende del prompt de sistema y de las comprobaciones de validacion de Aidy, ademas de pedir confirmacion antes de acciones de riesgo. Con 1.881.825.088 parametros (unos 1,88 mil millones) y un repo de 1,3 GB, esta orientado a ejecucion local en escritorio con recursos modestos, priorizando fiabilidad del parseo frente a la amplitud conversacional.

Su relevancia radica en que ilustra un patron practico de IA local: fine-tune muy especializado (menos de 2.000 ejemplos) sobre un modelo base pequeno, decodificacion restringida por gramatica y una politica de seguridad en la capa de aplicacion. Todo ello con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B); no disponible el detalle exacto de capas y atencion |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`ft2-Q4_K_M.gguf`, 1.285.207.680 bytes) |
| Modelo base | Qwen/Qwen3.5-2B |
| Tarea | Function calling / parseo de comandos de voz |
| SHA-256 del fichero | `41c4094f0e639f421f613ad30f9182879d64a839f1e7070479c9592b4f78d63f` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y aplica un fine-tune LoRA que se fusiona con los pesos base antes de cuantizar a Q4_K_M. La arquitectura subyacente es la del modelo Qwen3.5-2B (transformer), aunque no se publican detalles de numero de capas, tipo de atencion ni ventana de contexto en la informacion disponible. La inferencia se plantea en `llama-server` (llama.cpp) con una gramatica GBNF que fuerza la salida al formato `tool arg1|arg2` o a la etiqueta `needs_cloud`.

El conjunto de entrenamiento consta de 1.943 comandos cortos en ingles mas 102 para validacion. Las frases fueron generadas localmente en un portatil con Qwen3.5-4B (Apache-2.0) a partir de descripciones de comandos aportadas por el autor, sin modelos en la nube. Un script elimino frases identicas o muy cercanas a las frases de test y anadio pequenas confusiones tipo error de reconocimiento de voz a cerca del 8% de las restantes. No se mencionan RLHF ni DPO.

## Capacidades

- Parseo de comandos de voz en ingles a una accion de escritorio con formato de salida `tool arg1|arg2`.
- Function calling restringido por gramatica GBNF, con salida forzada a una linea corta.
- Deteccion de peticiones que requieren el asistente en linea mediante la etiqueta `needs_cloud`.
- Tolerancia parcial a errores de transcripcion de voz, por el ruido sintetico introducido en el 8% de los ejemplos de entrenamiento.
- Respuesta conversacional breve como acompanamiento de la accion (linea corta de respuesta).
- **No** es un modelo de chat general: sin el prompt de sistema y las comprobaciones de Aidy no funciona de forma fiable fuera de su tarea.

## Casos de uso

- **Parser de comandos en el asistente Aidy**: es su proposito nominal. Aidy envia el texto transcrito por el reconocimiento de voz y el modelo devuelve una linea `tool arg1|arg2` o `needs_cloud`, que la aplicacion valida antes de ejecutar la accion.
- **Control de escritorio por voz en Windows**: acciones como abrir aplicaciones, ajustar volumen o gestionar archivos se traducen a una llamada `tool` concreta que Aidy comprueba y, en acciones de riesgo, confirma con el usuario.
- **Enrutado local/cloud**: cuando el comando exige conocimiento o servicios en linea, la salida `needs_cloud` permite derivar la peticion al asistente remoto sin activar siempre la nube.
- **Integracion en pipelines de automatizacion de escritorio**: al ser GGUF y ejecutarse en `llama-server`, puede servir a herramientas que necesiten respuestas estrictas con formato fijo y verificable.
- **Prototipos de interfaces por voz para desarrolladores**: como punto de partida para construir asistentes locales con fine-tunes de menos de 2.000 ejemplos y gramatica de salida.
- **Ejemplo de seguridad en capa de aplicacion**: usar el modelo junto a validadores y confirmaciones para acciones sensibles, separando la generacion de la ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el fichero Q4_K_M ocupa 1.285.207.680 bytes (aprox. 1,2 GiB); la inferencia necesita algo mas por la cache KV y el contexto, pero no se publican medidas exactas.
- **GPUs recomendadas**: no disponible; al ser un modelo de unos 1,88 mil millones cuantizado a 4 bits, cabe sobradamente en GPUs consumer.
- **Cabe en GPU consumer**: si, el tamano del fichero es compatible con tarjetas de 4 GB o mas; no se han publicado pruebas concretas.
- **Opciones de despliegue**: llama.cpp (`llama-server`), segun la model card; otras herramientas como vLLM, TGI u Ollama no se mencionan para este modelo.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yedilov/aidy-ft2-gguf | 1.881.825.088 | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de la ficha) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (generador de datos) | 4B | No disponible | Apache-2.0 | Hugging Face |

El modelo es un fine-tune especializado del base; la diferencia practica con Qwen3.5-2B es el cumplimiento estricto del formato `tool arg1|arg2` con gramatica GBNF, a cambio de perder generalidad conversacional. No se dispone de benchmarks comparativos.

## Limitaciones y advertencias

- **Uso restringido**: la model card indica que solo debe ejecutarse dentro de Aidy, con su prompt de sistema y su gramatica GBNF; sin ellos no es un modelo de chat general, puede producir salidas fuera de formato.
- **Idioma**: solo ingles; no se garantiza comportamiento con comandos en castellano u otros idiomas.
- **Sesgos**: no se han publicado evaluaciones de sesgo; el dataset es sintetico y reducido, generado por un modelo concreto.
- **Alucinacion**: al tratarse de un modelo pequeno con datos limitados, es posible que invente acciones o argumentos; Aidy debe validar cada salida y pedir confirmacion antes de acciones de riesgo.
- **Licencia**: Apache-2.0, misma que el modelo base; el uso comercial esta permitido con atribucion, pero conviene revisar los terminos de Qwen3.5-2B y de los datos generados.
- **Dependencia del prompt y del formato**: cualquier cambio en el prompt de sistema, en la gramatica o en el esquema de comandos puede degradar el rendimiento.
- **Repositorio reciente y sin traccion**: 0 descargas y 0 likes en la fecha de la ficha, creado y actualizado el 2026-12-30; no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yedilov/aidy-ft2-gguf
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo generador de datos Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
