# zafkielz/OfficeSLM

## Resumen

OfficeSLM es un conjunto de modelos pequenos disenados para funcionar como asistente de hoja de calculo en vietnamita, integrado en LibreOffice Calc y Excel. El repositorio lo publica el usuario zafkielz bajo licencia Apache-2.0 e incluye tres artefactos: un modelo de decision (Quyet-1.2-Tiny-OfficeSLM-v5, de 715 MB) que elige una accion de un catalogo fijo, y dos adaptadores LoRA (filler-v3 y filler-v4, de 42 MB cada uno) para el modelo base Qwen/Qwen3.5-0.8B que rellenan los parametros de dicha accion y generan formulas de hoja de calculo.

La propuesta es deliberadamente restringida: los modelos no escriben codigo, sino que seleccionan una accion predefinida y completan sus parametros; el complemento de ofimatica previsualiza el cambio y permite deshacerlo. Esto reduce el riesgo de ejecucion arbitraria y permite que el sistema corra en CPU de portatiles de oficina convencionales, sin GPU.

El modelo base de los LoRA es Qwen3.5-0.8B, un transformer de aproximadamente 0,8 mil millones de parametros. El entrenamiento se hizo exclusivamente con peticiones sinteticas en vietnamita y traducciones al vietnamita de InstructExcel (MIT), sin datos de usuarios. El repositorio tiene 0,8 GB y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B) con adaptadores LoRA; modelo de decision independiente Quyet-1.2-Tiny |
| Parametros totales | 10.822.656 (pesos safetensors del repositorio); el modelo base Qwen3.5-0.8B no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M para el modelo base (proporcionado por unsloth/Qwen3.5-0.8B-GGUF); LoRA en GGUF |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 (el modelo de decision deriva de Quyet-1.2-Tiny y requiere conservar el NOTICE) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas con roles separados. El modelo de decision, Quyet-1.2-Tiny-OfficeSLM-v5, es un ajuste fino de Quyet-1.2-Tiny (Apache-2.0) que clasifica la intencion del usuario y selecciona una accion de un catalogo cerrado. Los adaptadores LoRA filler-v3 y filler-v4 se aplican sobre Qwen3.5-0.8B y se encargan, respectivamente, de rellenar los parametros de la accion elegida y de generar formulas de hoja de calculo. La inferencia de los LoRA se realiza con llama.cpp mediante `llama-server --lora`, sobre la cuantizacion Q4_K_M del modelo base.

El entrenamiento uso unicamente datos sinteticos de peticiones en vietnamita y traducciones al vietnamita del dataset InstructExcel (MIT); no se emplearon datos de usuarios. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es de diseno: restringir la salida del modelo a un catalogo fijo de acciones con parametros, lo que evita la generacion de codigo y permite previsualizar y deshacer cada cambio en la hoja de calculo.

## Capacidades

- Seleccion de acciones de hoja de calculo a partir de peticiones en vietnamita, dentro de un catalogo fijo predefinido.
- Relleno de parametros de la accion seleccionada (filler-v3).
- Generacion de formulas de hoja de calculo (filler-v4).
- Integracion con LibreOffice Calc y Excel mediante un complemento que previsualiza y permite deshacer los cambios.
- Ejecucion en CPU de portatiles de oficina, sin necesidad de GPU.
- Soporte de cuantizacion GGUF Q4_K_M y despliegue con llama.cpp (`llama-server --lora`).
- Capacidad multilingue limitada al vietnamita.
- No dispone de tool calling general, razonamiento multi-paso abierto, vision ni audio segun la informacion disponible.

## Casos de uso

- Asistente de formulas en LibreOffice Calc: el usuario describe en vietnamita la formula que necesita y el adaptador filler-v4 la genera; el complemento la muestra antes de insertarla, lo que permite revisarla y deshacerla.
- Relleno guiado de parametros de acciones: cuando el usuario pide una operacion (por ejemplo, ordenar o filtrar), el modelo de decision elige la accion del catalogo y filler-v3 completa sus parametros, reduciendo la entrada manual.
- Despliegue en equipos de oficina sin GPU: al ejecutarse en CPU con llama.cpp y cuantizacion Q4_K_M, puede instalarse en portatiles corporativos convencionales sin infraestructura adicional.
- Automatizacion de tareas repetitivas en hojas de calculo: seleccion de acciones frecuentes (formato, ordenacion, filtros) mediante lenguaje natural en vietnamita, con previsualizacion para evitar cambios no deseados.
- Formacion y soporte a usuarios no tecnicos: el asistente traduce peticiones en vietnamita a acciones concretas, util para empleados que no dominan las formulas o los menus de la hoja de calculo.
- Prototipado de asistentes ofimaticos restringidos: el patron de catalogo fijo de acciones mas relleno de parametros sirve como base para construir asistentes con superficie de riesgo acotada en otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso objetivo (CPU); con GPU, el modelo base Qwen3.5-0.8B en Q4_K_M ocupa del orden de 0,5 GB de pesos, por lo que cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de memoria para el modelo base cuantizado; los LoRA anaden 42 MB cada uno.
- Opciones de despliegue: llama.cpp (`llama-server --lora`) con el GGUF Q4_K_M de unsloth/Qwen3.5-0.8B-GGUF; el modelo de decision se distribuye como artefacto separado de 715 MB.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OfficeSLM (este repo) | 10,8 M en safetensors; base Qwen3.5-0.8B | no disponible | Asistente de hoja de calculo en vietnamita con catalogo fijo de acciones | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (modelo base) | ~0,8 B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face (unsloth/Qwen3.5-0.8B-GGUF) |
| Quyet-1.2-Tiny | no disponible | no disponible | Modelo base del clasificador de acciones | Apache-2.0 | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: el modelo solo elige entre un catalogo fijo de acciones y rellena parametros; no es un asistente general ni genera codigo.
- Idioma limitado al vietnamita; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Entrenado solo con datos sinteticos y traducciones de InstructExcel; puede fallar ante peticiones reales fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion en la seleccion de accion o en los parametros, mitigado parcialmente por la previsualizacion y el deshacer del complemento.
- El modelo de decision deriva de Quyet-1.2-Tiny y exige conservar el archivo NOTICE de la licencia original.
- El repositorio no incluye el modelo base Qwen3.5-0.8B; es necesario descargarlo por separado (unsloth/Qwen3.5-0.8B-GGUF) para usar los LoRA.
- Sin descargas ni likes registrados en el momento de la consulta; madurez y soporte de la comunidad no verificables.
- No se documentan en la informacion disponible la longitud de contexto, los sesgos concretos ni el rendimiento medido en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zafkielz/OfficeSLM
- Modelo base GGUF (Qwen3.5-0.8B): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Repositorio GitHub de OfficeSLM (codigo, benchmark, datos de entrenamiento y resultados): mencionado en la model card, URL no disponible en la informacion proporcionada.
