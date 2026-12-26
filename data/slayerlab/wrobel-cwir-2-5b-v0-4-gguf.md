# SlayerLab/Wrobel-Cwir-2.5B-v0.4-GGUF

## Resumen

Wrobel-Cwir-2.5B-v0.4-GGUF es la version cuantizada en formato GGUF de Wrobel-Cwir-2.5B-v0.4, un modelo de lenguaje de 2.460 millones de parametros desarrollado por SlayerLab (Fabryka AI, Arkadiusz Slota). Se trata de un modelo local con enfoque principal en polaco, disenado para operar como agente autonomo de programacion y uso de herramientas dentro de entornos como Oh-My-Pi (OMP), LM Studio y `llama-server --jinja`. La arquitectura es hibrida, con 36 capas que combinan ShortConv y Grouped-Query Attention, lo que lo situa en la familia de modelos LFM3 de Liquid.

El modelo base fue cuantizado a Q8_0 mediante `llama.cpp` a partir de los pesos bf16, y la unica diferencia funcional respecto al original es la plantilla de chat Jinja embebida, que emite siempre un prefijo de etiquetas think cerrado y parsea los argumentos de tool-call serializados como JSON mediante `fromjson`, lo que permite bucles de herramientas compatibles con OpenAI sin flags adicionales en el cliente.

Es relevante como caso de publicacion deliberada de un checkpoint de investigacion que no supero el umbral interno de calidad: en un bucle real de OMP sobre 10 tareas solo aprobo 3/10 con 2 bucles frente al umbral de 7/10 sin bucles, y muestra regresiones en el eje D de NARZEDZIA-PL. Esto lo convierte en un modelo experimental para investigacion y pruebas controladas, no para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: 36 capas de ShortConv + Grouped-Query Attention (familia LFM3) |
| Parametros totales | 2.458.992.960 (aproximadamente 2,46 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuracion de ejemplo con `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | LFM Open License v1.0 (licencia personalizada, etiqueta `other`) |
| Formato de pesos | GGUF (convertido desde bf16 con `llama.cpp`, requiere soporte LFM3, release b11960 o superior) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 36 capas que alterna bloques ShortConv con atencion de consultas agrupadas (Grouped-Query Attention), heredada de la familia LFM3. Segun la model card, el entrenamiento parte de metodologia de depth up-scaling heredada de la version v0.3 y se complementa con SFT multi-turno en la version v0.4, orientado al uso de herramientas y a la operacion como agente de codigo. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La unica modificacion introducida en la conversion a GGUF es la plantilla Jinja de chat: la generacion emite siempre un prefijo de etiquetas think cerrado (con `enable_thinking` por defecto a `false`) y los argumentos de tool-call serializados como cadena JSON se parsean con `fromjson`. Esto permite bucles multi-turno de herramientas compatibles con OpenAI sin que el cliente tenga que activar flags adicionales. La model card remite a la ficha del modelo base para la procedencia de datos, la evaluacion completa y la lista de tareas pendientes.

## Capacidades

- Generacion de texto conversacional en polaco e ingles, con plantilla de chat Jinja embebida.
- Razonamiento con modo think opcional, controlado mediante `enable_thinking` (desactivado por defecto).
- Uso de herramientas (tool calling / function calling) en formato compatible con OpenAI, con parseo automatico de argumentos JSON via `fromjson`.
- Operacion como agente de programacion multi-turno en entornos como Oh-My-Pi (OMP), LM Studio y `llama-server --jinja`.
- Soporte de bucles de herramientas multi-turno sin flags adicionales en el cliente.
- Capacidad de ejecucion local en GPU de consumo gracias a la cuantizacion Q8_0 y al tamano reducido (2,46 B).
- Capacidad multilingue limitada a polaco e ingles; no se declaran otros idiomas.

## Casos de uso

- Agente de programacion local en repositorios: el modelo puede ejecutarse con `llama-server --jinja` y conectarse a OMP o a cualquier cliente compatible con OpenAI en `http://127.0.0.1:1234/v1`, invocando herramientas como `glob` y `grep` dentro del directorio del proyecto. Es adecuado por su soporte de tool calling y su tamano reducido, aunque debe validarse con la advertencia de que solo aprobo 3/10 tareas en el bucle real de evaluacion.
- Asistente de codigo en LM Studio: al ser un GGUF con plantilla Jinja embebida, puede cargarse directamente en LM Studio y usarse para autocompletado y conversacion multi-turno en polaco o ingles sin configuracion extra del cliente.
- Investigacion sobre agentes con uso de herramientas en polaco: el modelo esta orientado a polaco y expone evaluaciones publicas (OMP-VAL, NARZEDZIA-PL) que permiten reproducir experimentos y comparar metodologias de SFT multi-turno.
- Prototipado de pipelines de CI/CD con validacion previa: puede integrarse en un servidor local para generar parches o comandos sugeridos, aunque la model card advierte que las llamadas a herramientas deben ejecutarse en sandbox y que el modelo no es apto para produccion sin validacion.
- Evaluacion de tecnicas de depth up-scaling y cuantizacion: al ser un checkpoint de investigacion con pesos bf16 y Q8_0 disponibles, permite medir el impacto de la cuantizacion en tareas de agente y tool calling.
- Entornos con restricciones de conectividad o privacidad: al ejecutarse localmente con `llama.cpp`, puede desplegarse en equipos sin salida a internet, util en escenarios donde los repositorios o datos no pueden salir de la red interna.
- Experimentos academicos sobre bucles de agentes con errores de herramienta: el eje D de NARZEDZIA-PL (reaccion a errores de herramienta) proporciona una referencia cuantificada (16/40) para estudiar robustez en agentes.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Contexto |
|---|---|---|
| OMP-VAL | +0,116 (IC: +0,027 a +0,212) | Incremento respecto a la referencia interna |
| Bucle real de OMP | 3/10 tareas aprobadas con 2 bucles | Umbral interno: >= 7/10 sin bucles; veredicto interno: NOT A WIN |
| NARZEDZIA-PL, eje D (reaccion a error de herramienta) | 16/40 | Regresion respecto a versiones previas |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este modelo. La model card remite a la ficha del modelo base para el conjunto completo de resultados, incluidos los negativos.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 2,4-3 GiB para los pesos, mas la memoria de la ventana de contexto (con 65.536 tokens el consumo de KV cache puede ser de varios GiB adicionales dependiendo de la implementacion; no se proporciona cifra exacta).
- GPU recomendadas: cualquier GPU con al menos 4-6 GiB de VRAM para contexto corto; para el contexto maximo de 65.536 tokens se recomienda una GPU con 12 GiB o mas, como RTX 3060 de 12 GiB, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GiB o mas de VRAM para contexto moderado; para el contexto completo se necesita una GPU de gama media-alta.
- Opciones de despliegue: `llama.cpp` (`llama-server --jinja`, requiere release b11960 o superior con soporte LFM3), LM Studio (versiones recientes; las antiguas reportan "unsupported architecture"), OMP y cualquier cliente compatible con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.4 (GGUF Q8_0) | 2,46 B | 65.536 tokens | LFM Open License v1.0 | Hugging Face (SlayerLab) | Especializado en polaco e ingles, agente y tool-use; checkpoint experimental |
| Wrobel-Cwir-2.5B-v0.4 (bf16) | 2,46 B | 65.536 tokens | LFM Open License v1.0 | Hugging Face (SlayerLab) | Modelo base sin cuantizar; la model card remite a esta ficha para resultados completos |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion disponible |

No se dispone de datos de modelos comparables de la misma familia o tamano en la informacion proporcionada, por lo que la comparativa se limita a la version bf16 del mismo modelo.

## Limitaciones y advertencias

- Estado experimental: es un checkpoint de investigacion publicado deliberadamente pese a no superar el umbral interno de calidad; el veredicto interno es NOT A WIN.
- Rendimiento en bucles de agente limitado: 3/10 tareas aprobadas con 2 bucles en el bucle real de OMP, frente a un umbral de 7/10 sin bucles.
- Regresion conocida en el eje D de NARZEDZIA-PL (reaccion a errores de herramienta), con 16/40.
- Riesgo de alucinacion: al ser un modelo de 2,46 B orientado a agente, las salidas y las llamadas a herramientas no son fiables sin validacion; la model card exige ejecucion en sandbox.
- Cobertura linguistica limitada a polaco e ingles; no se declaran otros idiomas, lo que puede degradar el rendimiento en castellano u otros idiomas.
- Restriccion de licencia: LFM Open License v1.0 limita el uso comercial a usuarios o entidades legales con ingresos anuales no superiores a 10 millones de USD (segun la Seccion 5). El uso comercial por encima de ese umbral requiere licencia adicional.
- Compatibilidad de runtime: requiere `llama.cpp` con soporte LFM3 (release b11960 o superior); las versiones antiguas de LM Studio reportan "unsupported architecture" y no cargan el modelo.
- Unica cuantizacion publicada: Q8_0; no hay versiones de menor precision (Q4_K_M, Q5_K_M, etc.) en la informacion disponible.
- Advertencia de uso profesional: la model card indica que las salidas y las llamadas a herramientas no constituyen asesoramiento profesional.
- Ventana de contexto: aunque la configuracion de ejemplo usa 65.536 tokens, no se documentan resultados de calidad a longitudes mayores; el consumo de memoria del KV cache puede limitar el despliegue en GPU pequenas.
- Detalles de entrenamiento no disponibles: no se documentan en la informacion proporcionada el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.4-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.4
- Repositorio de `llama.cpp` (requiere release b11960 o superior con soporte LFM3): https://github.com/ggml-org/llama.cpp
- Licencia LFM Open License v1.0: fichero LICENSE en el repositorio del modelo en Hugging Face
