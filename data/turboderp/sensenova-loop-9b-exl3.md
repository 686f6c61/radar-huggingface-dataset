# turboderp/SenseNova-Loop-9B-exl3

## Resumen

SenseNova-Loop-9B-exl3 es una cuantización en formato EXL3 del modelo multimodal SenseNova-Loop-9B, desarrollado originalmente por SenseNova y cuantizado por turboderp (autor de ExLlamaV2/V3). El modelo base es un transformer con arquitectura "looped" (looped-transformer) de 9.000 millones de parametros que acepta entradas de texto e imagen y genera texto, con soporte para ingles y chino.

Esta ficha describe especificamente la version cuantizada EXL3, distribuida en el repositorio de turboderp con multiples niveles de cuantizacion (de 2,00 a 6,00 bits por peso) en ramas separadas. El repositorio ocupa 37,4 GB, lo que refleja la suma de todas las variantes de cuantizacion incluidas. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de 9B con arquitectura no convencional (looped-transformer con componente MHC) en hardware mas modesto gracias a la cuantizacion EXL3, que requiere ExLlamaV3 v1.7.3 o la rama `dev`. Es una opcion interesante para desarrolladores que quieran experimentar con arquitecturas looped sin necesidad de GPUs de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer (con componente MHC), multimodal image-text-to-text |
| Parametros totales | 9B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 en 2,00, 2,50, 3,00, 3,50, 4,00, 5,00 y 6,00 bits por peso (ramas SC) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (requiere ExLlamaV3 v1.7.3 o rama `dev`) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura de tipo looped-transformer, una variante en la que determinados bloques se reutilizan de forma iterativa para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. La model card menciona tambien un componente denominado "MHC" y la necesidad de codigo personalizado (`custom_code`), lo que indica que la implementacion no es la estandar de transformers. Es un modelo multimodal que procesa pares imagen-texto y genera texto.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de la propia arquitectura looped. La cuantizacion EXL3 la realiza turboderp con ExLlamaV3, que aplica cuantizacion por grupos con escalas compartidas (SC) para reducir el error a bajos bits por peso.

## Capacidades

- Generacion de texto multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) y produce respuestas textuales.
- Razonamiento y comprension de imagenes: al ser un modelo multimodal, puede describir, interpretar y responder preguntas sobre contenido visual.
- Generacion de texto general en ingles y chino.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, zh).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en ingles o chino: el modelo puede recibir una imagen y generar una descripcion textual, util para accesibilidad o catalogacion de contenido visual.
- Respuesta a preguntas sobre documentos escaneados: dado que acepta imagen y texto, puede responder preguntas sobre capturas, formularios o graficos en ingles o chino.
- Prototipado de asistentes visuales en local: gracias a las cuantizaciones de 2 a 6 bits por peso, es posible desplegar el modelo en GPUs de consumo para experimentar con interfaces conversacionales que acepten imagenes.
- Analisis de capturas de pantalla en herramientas de desarrollo: el modelo puede interpretar la imagen de una interfaz y responder preguntas sobre ella, integrable en flujos de soporte tecnico.
- Investigacion sobre arquitecturas looped: al ser una cuantizacion de un modelo con arquitectura no convencional, sirve para estudiar el comportamiento de transformers con bucles en tareas multimodales sin requerir el modelo completo en precision alta.
- Evaluacion comparativa de cuantizaciones EXL3: las distintas ramas (2,00 a 6,00 bpw) permiten medir el impacto de la cuantizacion en calidad (KLD, perplejidad) y en uso de VRAM, segun los graficos incluidos en la model card.
- Procesamiento de contenido visual en chino: para equipos que trabajen con documentacion o imagenes en chino, el modelo ofrece soporte nativo de ese idioma junto con el ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye dos graficos (KLD frente a VRAM y perplejidad frente a VRAM) para las distintas cuantizaciones, pero no se proporcionan valores numericos de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion elegida. Con 9B parametros, la rama de 2,00 bpw ocupa aproximadamente 2,25 GB de pesos mas overhead; la de 4,00 bpw unos 4,5 GB; la de 6,00 bpw unos 6,75 GB. A esto hay que sumar la cache KV y el overhead del runtime, que no se detalla.
- GPU recomendadas: no disponible de forma explicita. Por tamano, las cuantizaciones bajas (2-4 bpw) caben en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; las altas (5-6 bpw) requieren al menos 12-16 GB.
- Cabe en GPU de consumo: si, en las cuantizaciones de 2,00 a 4,00 bpw con margen para cache KV en GPUs de 8-12 GB.
- Opciones de despliegue: ExLlamaV3 v1.7.3 o rama `dev` es obligatorio. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato EXL3 no es compatible con ellos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-exl3 (esta ficha) | 9B | no disponible | Si | Apache 2.0 | EXL3 |
| SenseNova-Loop-9B (original) | 9B | no disponible | Si | Apache 2.0 | safetensors (presumiblemente) |
| Otros modelos multimodales de ~9B | no disponible | no disponible | Si | variable | variable |

No se dispone de datos de rendimiento comparativo entre esta cuantizacion y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere ExLlamaV3 v1.7.3 o la rama `dev`; no funciona con versiones anteriores ni con otros runtimes (llama.cpp, vLLM, Ollama, TGI).
- El modelo base usa `custom_code`, por lo que puede requerir pasos adicionales de configuracion al cargarlo.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- La cuantizacion a 2,00-3,00 bpw puede degradar la calidad respecto al modelo original; los graficos de KLD y perplejidad de la model card permiten estimar la perdida, pero no se ofrecen valores numericos en el texto.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de interpretacion de imagenes ambiguas.
- No se documentan sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio incluye todas las ramas de cuantizacion (37,4 GB en total); al descargar conviene seleccionar solo la rama deseada.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/turboderp/SenseNova-Loop-9B-exl3
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Rama 2,00 bpw: https://huggingface.co/turboderp/SenseNova-Loop-9B-exl3/tree/sc_2.00bpw
- Rama 2,50 bpw: https://huggingface.co/turboderp/SenseNova-Loop-9B-exl3/tree/sc_2.50bpw
- Rama 3,00 bpw: https://huggingface.co/turboderp/SenseNova-Loop-9B-exl3/tree/sc_3.00bpw
- Rama 3,50 bpw: https://huggingface.co/turboderp/SenseNova-Loop-9B-exl3/tree/sc_3.50bpw
- Rama 4,00 bpw: https://huggingface.co/turboderp/SenseNova-Loop-9B-exl3/tree/sc_4.00bpw
- Rama 5,00 bpw: https://huggingface.co/turboderp/SenseNova-Loop-9B-exl3/tree/sc_5.00bpw
- Rama 6,00 bpw: https://huggingface.co/turboderp/SenseNova-Loop-9B-exl3/tree/sc_6.00bpw
