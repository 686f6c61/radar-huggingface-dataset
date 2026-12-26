# yousa0624/qingka-food-qwen35-2b-lora

## Resumen

QingKa-Food-2B Text LoRA es un adaptador PEFT (LoRA) de texto en chino especializado en registro dietetico de cocina china y estimacion nutricional, desarrollado por el usuario yousa0624 para la aplicacion QingKa. Se construye sobre el modelo base `unsloth/Qwen3.5-2B` (revision fija `fffbc0d8711cf87df6d1f97938c5e50ef94aadc7`) y solo entrena las capas de lenguaje, manteniendo congelada la torre de vision del modelo base. Su proposito es conseguir que un modelo de 2B parametros genere de forma fiable JSON estricto conforme al contrato de la aplicacion y memorice conocimientos de raciones y nutricion de una base local de 540 alimentos.

El adaptador no aporta capacidades nuevas de vision: es un LoRA puramente textual y no soporta reconocimiento de fotos. Se publica como repositorio independiente de 0,1 GB para facilitar su carga directa con PEFT o su conversion a LoRA en formato GGUF para llama.cpp. Su relevancia practica radica en la mejora medida sobre el modelo base en un caso de uso muy acotado: la tasa de JSON estricto pasa del 50 % al 100 % y el MAPE de calorias baja del 76,1 % al 20,8 % en la validacion interna.

La informacion disponible no detalla la arquitectura interna de Qwen3.5-2B ni el numero exacto de parametros del modelo base: los datos provienen de la model card del adaptador, no de la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-2B (solo capas de lenguaje; torre de vision congelada) |
| Parametros totales | No disponible para el modelo base; el adaptador LoRA ocupa 67.332.688 bytes en safetensors |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso `MAX_SEQ_LENGTH=2048` |
| Tipos de cuantizacion | No especificados en el adaptador; el modelo base puede cuantizarse en 4 bits via Unsloth y el adaptador convertible a GGUF LoRA (f16 en la conversion de ejemplo); Carril UD-Q4_K_XL mencionado para el GGUF combinado |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (heredada de Qwen3.5) |
| Formato de pesos | safetensors (PEFT adapter); conversion disponible a GGUF LoRA |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-2B` con configuracion PEFT de `r=16`, `alpha=16` y `lora_dropout=0`, con los modulos objetivo limitados a capas `language/text` (proyecciones de atencion, MLP y lineales). Se entreno con Unsloth `FastVisionModel` (con la torre de vision congelada) y el `SFTTrainer` de TRL en una instancia Google Colab T4 gratuita, en float32. Los hiperparametros declarados son 3 epocas, batch efectivo de 8 (2 x 4), tasa de aprendizaje `2e-4` y longitud maxima de secuencia de 2048; el entrenamiento duro 69,9 minutos con un pico de 11,24 GB de memoria.

Los datos de entrenamiento se generaron automaticamente a partir de `assets/seed_foods.json` de la aplicacion QingKa (540 alimentos), produciendo aproximadamente 2,8k muestras textuales repartidas en cuatro tareas: `describe`, `followup`, `estimate` y `profile`. No se declara uso de RLHF ni DPO, unicamente SFT supervisado. El modelo se entrena para operar sin modo de razonamiento (`enable_thinking: false`) y emitir JSON sin envoltorios, siguiendo el prompt de sistema de la aplicacion.

## Capacidades

- Generacion de texto en chino orientada al dominio alimentario y nutricional.
- Salida de JSON estricto conforme al esquema de la aplicacion QingKa: `items`, `meal_type`, `reply` en la tarea `describe`.
- Registro en una frase de comidas (`describe`) con soporte de edicion en multiples turnos sobre borradores.
- Estimacion de gramos, calorias y macro nutrientes a partir del nombre del plato y la racion (`estimate`).
- Perfilado de raciones tipicas por unidad y gramos (`profile`), si bien el propio autor lo califica como punto debil.
- Seguimiento con altas, bajas y modificaciones sobre listados ya registrados (`followup`).
- Capacidad multilingue limitada: solo chino (zh).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multipaso: no disponible; el modelo opera con el modo de razonamiento desactivado.
- Vision: no aplicable; el adaptador no incluye cambios en la torre de vision y no reconoce fotos.

## Casos de uso

- Registro dietetico por conversacion: el modelo transforma una frase libre del usuario en JSON estructurado con alimentos, tipo de comida y respuesta, con 100 % de consistencia de lista y `meal_type` en la validacion interna; adecuado para integrarlo en un asistente movil de conteo de calorias.
- Estimar calorias y macros de platos chinos habituales: en la tarea `estimate` obtiene un MAPE de calorias del 8,5 % con el 90 % de casos dentro de un +-20 %; util para calcular aportes cuando el plato no existe en la base local.
- Gestion de borradores multirrondo: la tarea `followup` mantiene el listado final con un 100 % de coincidencia tras anadir, eliminar o modificar alimentos, lo que permite conversaciones de correccion sin reenviar todo el estado.
- Aplicacion movil con inferencia local: al ser un LoRA de 67 MB sobre un base de 2B cuantizable a 4 bits, puede empaquetarse via GGUF o LiteRT-LM y ejecutarse en el propio dispositivo sin conexion.
- Normalizacion de raciones y unidades para bases de datos: la unidad se alinea en el 100 % de `describe` y `followup`, de modo que sirve como capa de preprocesado antes de escribir en una base de datos nutricional estructurada.
- Sustitucion de estimaciones por la base local: el propio flujo de QingKa usa la salida del modelo para identificar el plato y luego sobrescribe el valor calorico con el dato de la base local cuando hay coincidencia, lo que reduce el impacto del error numerico del modelo en produccion.

## Benchmarks y rendimiento

Evaluacion declarada por el autor: conjunto de validacion con 10 muestras por tarea (40 en total), decodificacion voraz y `max_new_tokens=384`.

| Metrica (40 muestras) | Base | Ajustado |
|---|---|---|
| JSON estricto | 50 % | 100 % |
| JSON parseable / esquema conforme | 50 % / 50 % | 100 % / 100 % |
| MAPE de calorias (`profile`/`estimate`) | 76,1 % | 20,8 % |
| Error calorico <= 20 % (`profile`/`estimate`) | 40 % | 80 % |
| Preservacion del nombre del plato | 100 % | 100 % |
| Consistencia de unidad | 10 % | 60 % |
| Lista de platos identica / `meal_type` | no disponible (el base falla al parsear `describe`) | 100 % / 100 % |

Desglose por tarea tras el ajuste: `estimate` con MAPE del 8,5 % (90 % dentro de +-20 %), `describe` y `followup` con listado identico en el 100 % de los casos y `profile` como debilidad reconocida (MAPE del 33,2 %, alineacion de unidades del 60 %).

Generalizacion a alimentos no vistos (`val_unseen_foods`, 10 muestras por tarea, 40 en total, 26 nombres de plato ausentes del entrenamiento): JSON estricto y conformidad de esquema al 100 % / 100 % frente al 60 % / 52,5 % del base; error calorico <= 20 % en `estimate` del 70 % frente al 30 %; lista identica en `describe`/`followup` del 100 % frente al 50 %; `meal_type` del 100 % frente al 75 %.

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base: no disponible de forma explicita; el pico durante el entrenamiento fue de 11,24 GB en float32 con la torre de vision congelada y batch efectivo de 8.
- El adaptador pesa 67 MB en safetensors y se suma al modelo base `unsloth/Qwen3.5-2B`; con el base en 4 bits el conjunto cabe previsiblemente en GPU de consumo, aunque la informacion proporcionada no da cifras de VRAM de inferencia.
- GPUs de referencia: Google Colab T4 fue suficiente para el entrenamiento (69,9 minutos); no se reportan pruebas en A100, H100 ni RTX 4090.
- Opciones de despliegue: carga directa con PEFT o Unsloth (`FastVisionModel.from_pretrained` + `load_adapter`), conversion a GGUF LoRA con `convert_lora_to_gguf.py` de llama.cpp para combinarla con el base en cuantizacion `UD-Q4_K_XL`, y exportacion combinada a GGUF (`qingka-food-qwen35-2b-gguf`) y a LiteRT-LM (`qingka-food-qwen35-2b-litertlm`) para la aplicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QingKa-Food-2B Text LoRA | LoRA de 67 MB sobre base de 2B | no disponible (entrenado a 2048) | Adaptador textual de nutricion en chino | Apache-2.0 | Hugging Face, autor yousa0624 |
| QingKa-Food-Vision-2B LoRA | no disponible | no disponible | Adaptador con vision para reconocimiento de fotos | no disponible | Hugging Face (`yousa0624/qingka-food-vision-2b-lora`) |
| QingKa-Food-Qwen3.5-2B GGUF | modelo base de 2B con LoRA combinado | no disponible | Despliegue local en llama.cpp | Apache-2.0 (heredada) | Hugging Face (`yousa0624/qingka-food-qwen35-2b-gguf`) |
| QingKa-Food-Qwen3.5-2B LiteRT-LM | modelo base de 2B con LoRA combinado | no disponible | Despliegue movil | no disponible | Hugging Face (`yousa0624/qingka-food-qwen35-2b-litertlm`) |

No se dispone de comparativas con otros adaptadores de nutricion de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente en chino (zh); no hay datos de rendimiento en castellano ni en otros idiomas.
- Los datos de entrenamiento se generaron con plantillas sobre una base local de 540 alimentos, por lo que el modelo memoriza raciones y formato de esa base y generaliza de forma mas debil fuera de ella.
- La tarea `profile` es el punto flojo declarado: MAPE del 33,2 % y alineacion de unidades del 60 %.
- Para nombres de plato no vistos durante el entrenamiento, la cifra calorica es solo una estimacion aproximada basada en conocimiento general; el error <= 20 % baja al 70 % frente al 80 % del conjunto general.
- Precision numerica limitada por el tamano de 2B parametros: el propio autor advierte de que no debe usarse como base de mediciones medicas o de nutricion precisa.
- Riesgo de alucinacion en componentes nutricionales fuera de la base conocida, aunque el formato JSON se mantiene en el 100 % de los casos.
- Requiere el prompt de sistema de la aplicacion QingKa, decodificacion voraz y el modo de razonamiento desactivado para reproducir los resultados declarados.
- Licencia Apache-2.0 heredada de Qwen3.5, por lo que el uso comercial esta permitido con las obligaciones habituales de atribucion y aviso de licencia; conviene revisar los terminos del modelo base (`unsloth/Qwen3.5-2B`) antes de produccion.
- El adaptador no cubre vision: la model card remite explicitamente a un LoRA de vision distinto para fotos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yousa0624/qingka-food-qwen35-2b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B (revision `fffbc0d8711cf87df6d1f97938c5e50ef94aadc7`)
- Adaptador de vision mencionado: https://huggingface.co/yousa0624/qingka-food-vision-2b-lora
- Version GGUF combinada: https://huggingface.co/yousa0624/qingka-food-qwen35-2b-gguf
- Version LiteRT-LM: https://huggingface.co/yousa0624/qingka-food-qwen35-2b-litertlm
- Registro completo de entrenamiento y evaluacion: https://github.com/Yousaling0624/qingka/blob/main/tools/food_lora/README.md
