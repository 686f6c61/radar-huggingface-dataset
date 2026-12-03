# vincentkoc/SquidInk-Inkling-2-Mini-OpenUnc-v0.1-GGUF

## Resumen

SquidInk Inkling-2-Mini OpenUnc v0.1 es una derivacion comunitaria del modelo multimodal Inkling-2-Mini de Unsloth, publicada por el usuario vincentkoc como vista previa de investigacion. Se trata de una edicion de pesos ("edit-only") sobre una cuantizacion IQ3_S de ISTA (GSQ/RCO), en la que se reemplazan 20 tensores de salida de atencion por una version BF16 modificada, conservando los 684 payloads restantes, incluidos los 48 tensores de expertos. El resultado es un archivo GGUF de 11.594.576.000 bytes, aproximadamente 3,558 bits por elemento de tensor.

El modelo conserva la naturaleza multimodal del original (texto e imagen), con un proyector de vision compartido y un drafter DSpark opcional empaquetado aparte. La relevancia de esta ficha es doble: por un lado documenta una tecnica de edicion de pesos aplicada a un MoE cuantizado; por otro, sirve como caso practico de publicacion de artefactos GGUF con verificacion criptografica (manifiesto SHA-256) y protocolos de evaluacion explicitos.

El autor advierte que se trata de una "research preview" y que la cualificacion para produccion esta incompleta. No hay datos publicados sobre idiomas soportados, ni una evaluacion completa de rechazos, ni pruebas en dispositivos de menor capacidad. Los pesos declarados son 26.070.385.152 parametros totales (dato de safetensors del modelo base), con un paquete binario de 12.737.814.112 bytes incluyendo assets compartidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE); 48 tensores de expertos conservados; proyector de vision compartido; drafter DSpark opcional |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de runtime usa `-c 8192`; el piloto LCB uso limite de salida de 128.000 tokens) |
| Tipos de cuantizacion | IQ3_S (GSQ/RCO de ISTA) con 20 tensores de atencion en BF16; drafter DSpark en Q8_0; proyector en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con referencia a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (`mmproj-F16.gguf`, `dspark-Inkling-2-Mini-Q8_0.gguf`, archivo principal edit-only) |

## Arquitectura y entrenamiento

El modelo base es `unsloth/Inkling-2-Mini`, un transformer multimodal con arquitectura de mezcla de expertos (se mencionan explicitamente 48 tensores de expertos preservados en la edicion). La release no entrena nada: es una edicion de pesos sobre una cuantizacion IQ3_S publicada por ISTA bajo su esquema GSQ/RCO. Concretamente, se sustituyen 20 tensores de salida de atencion por una version BF16 (la "SquidInk BF16 edit") y se conservan los 684 payloads restantes sin tocar. El autor aclara que esta edicion no es el modelo experimental de dos tensores con RCO aprendido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO en el modelo base dentro de la informacion proporcionada. La model card indica que no se uso post-entrenamiento de dominio ni pool privado de entrenamiento reservado, y que los cambios Prime/Unbound no estan fusionados en estos bytes. La innovacion tecnica destacable es el propio proceso de edicion selectiva de tensores sobre un MoE cuantizado, con verificacion por manifiesto de tamanos y SHA-256, y el empaquetado de un drafter de decodificacion especulativa (DSpark) como artefacto separado con checksum verificado.

## Capacidades

- Generacion de texto y razonamiento: el piloto LCB (LiveCodeBench) y la evaluacion GSM8K confirman capacidad de razonamiento aritmetico y de codigo.
- Razonamiento matematico: GSM8K completo (1.319 preguntas) con 94,31% de acierto numerico.
- Generacion de codigo: cinco tareas de LCB con tres muestras cada una, 13/15 correctas.
- Vision: pipeline `image-text-to-text` con proyector de vision compartido (`mmproj-F16.gguf`); se realizaron smoke checks con imagenes sinteticas.
- Soporte de tool calling / function calling: se realizaron smoke checks de esquema de herramientas y JSON; el autor advierte que no establecen precision amplia en herramientas.
- Razonamiento multi-paso: el piloto LCB uso "xhigh effort", lo que sugiere un modo de razonamiento extendido configurable.
- Decodificacion especulativa opcional mediante drafter DSpark (Q8_0), con advertencia de inestabilidad en ejecuciones largas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de tecnicas de edicion de pesos: el modelo sirve como referencia reproducible para investigar el impacto de sustituir tensores de atencion en un MoE cuantizado, comparando contra el control sin editar del mismo archivo ISTA.
- Razonamiento aritmetico en pipelines de investigacion: con 94,31% en GSM8K completo, es adecuado para experimentos de evaluacion estandarizada de matematicas de nivel escolar, siempre con el protocolo documentado (temperatura 1, limite de salida amplio).
- Generacion de codigo asistida en entornos de investigacion: el piloto LCB sugiere capacidad razonable en tareas de codigo, integrable via `llama-server` con plantilla de chat Jinja.
- Procesamiento de documentos con imagen: al ser `image-text-to-text` con proyector de vision, puede emplearse en prototipos de descripcion de imagenes o extraccion de informacion visual, aunque el autor no ha medido precision amplia de vision.
- Pruebas de decodificacion especulativa: el drafter DSpark empaquetado permite experimentar con aceleracion de inferencia, con la salvedad de que el autor detecto un aborto por eliminacion de secuencia en ejecuciones largas de GSM8K.
- Validacion de despliegues GGUF en llama.cpp: el modelo documenta una revision concreta de llama.cpp (`33aeb17f...`) y un comando de arranque reproducible, util para comparar builds del runtime.
- Investigacion sobre tasas de rechazo: el autor menciona que las tasas reducidas de rechazo no se han medido en un conjunto held-out cualificado, por lo que el modelo puede servir como objeto de estudio, no como solucion desplegable.

## Benchmarks y rendimiento

Los resultados publicados comparan la edicion contra un control BF16 sin editar derivado del mismo archivo ISTA, no contra el ISTA original.

| Evaluacion | Control sin editar | SquidInk candidato |
|---|---:|---:|
| GSM8K numerico completo (1.319 preguntas) | 1.243/1.319 (94,24%) | 1.244/1.319 (94,31%) |
| Piloto LCB de cinco tareas, tres muestras cada una | 13/15 (86,67%) | 13/15 (86,67%) |

La diferencia pareada en GSM8K es de +0,0758 puntos porcentuales, con intervalo del 95% de [-0,9098, +1,0614]. La diferencia pareada en LCB es cero. El autor indica explicitamente que estos resultados no establecen una ganancia de precision ni reproducen el 99,2% de retencion de tarea reportado por ISTA. El estudio completo de LCB (175 tareas) permanece incompleto.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo pesa 12.737.814.112 bytes (unos 11,9 GiB) en disco, pero el autor advierte que la memoria en runtime incluye la cache KV y buffers de trabajo, por lo que la comparacion con el tamano de archivo no es una prueba de encaje en dispositivo.
- GPU recomendadas: las mediciones publicadas se hicieron en una GPU de aproximadamente 96 GiB (clase A100/H100 de 80 GB o superior). No se han cualificado dispositivos menores.
- Cabe en GPU de consumo: no confirmado. El autor exige cualificacion de carga y hardware para builds de runtime alternativos y dispositivos mas pequenos.
- Opciones de despliegue: llama.cpp, con la revision `33aeb17f85869279e3821f746bc645357139bc2c` probada. Arranque sin decodificacion especulativa con `llama-server -m <archivo> --mmproj mmproj-F16.gguf --jinja -c 8192 -ngl 99`.
- Latencia y throughput: no disponibles. El autor senala que el ajuste de benchmark (xhigh effort, temperatura 1, limite de salida de 128.000 tokens) no es un preset de chat de baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SquidInk Inkling-2-Mini OpenUnc v0.1 | 26,07B totales | no disponible | GSM8K 94,31%; LCB 13/15 (piloto) | Apache-2.0 | GGUF en Hugging Face |
| ISTA original (referencia citada) | no disponible | no disponible | retencion de tarea reportada del 99,2% (segun el autor) | no disponible | no disponible |
| Control BF16 sin editar (mismo archivo ISTA) | 26,07B totales | no disponible | GSM8K 94,24%; LCB 13/15 (piloto) | Apache-2.0 | derivado del mismo paquete |
| `unsloth/Inkling-2-Mini` (modelo base) | 26,07B totales | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Vista previa de investigacion: la cualificacion para produccion esta incompleta y el autor lo declara explicitamente.
- Los benchmarks no demuestran ganancia de precision: la diferencia en GSM8K no es estadisticamente significativa y la de LCB es cero.
- No se reproduce la retencion del 99,2% reportada por ISTA; el autor lo niega de forma explicita.
- Inestabilidad del drafter DSpark: en una ejecucion larga de GSM8K se produjo un aborto por eliminacion de secuencia; el piloto de codigo se hizo con DSpark desactivado.
- Smoke checks de aritmetica, JSON, esquema de herramientas e imagen sintetica no establecen precision amplia en herramientas ni en vision.
- Tasas de rechazo reducidas no medidas en un conjunto held-out cualificado; la etiqueta de edicion describe la modificacion de pesos, no una garantia de comportamiento.
- Sin datos de idiomas soportados ni de sesgos conocidos.
- Sin cualificacion en dispositivos menores: las mediciones se hicieron en una GPU de ~96 GiB.
- Licencia Apache-2.0 con referencia a la Model Acceptable Use Policy de Thinking Machines; el autor aclara que la provision de elusion enlazada aborda conductas o contenidos prohibidos por politica y que la edicion no es permiso para tales usos. No se reclaman derechos irrestrictos ni autorizacion legal general.
- El estudio completo de LCB (175 tareas) esta incompleto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vincentkoc/SquidInk-Inkling-2-Mini-OpenUnc-v0.1-GGUF
- Modelo base: https://huggingface.co/unsloth/Inkling-2-Mini
- Repositorio de codigo, protocolos y limitaciones: https://github.com/vincentkoc/squidink-inkling-mini
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
