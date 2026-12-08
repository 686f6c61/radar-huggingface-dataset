# oceansky12/OceanCoder

## Resumen

OceanCoder es un adaptador LoRA construido sobre Qwen/Qwen3-8B y publicado por el usuario oceansky12 en Hugging Face. Su proposito es muy concreto: traducir especificaciones de ingenieria oceanica redactadas en chino a scripts de Python que utilizan la API `OrcFxAPI` de OrcaFlex, el software comercial de simulacion de sistemas marinos de Orcina Ltd. No es un modelo generalista, sino un ajuste fino vertical orientado a un dominio tecnico muy estrecho.

El adaptador se entrena en tres fases declaradas por el autor (SFT, GRPO con 57 pasos y una continuacion de SFT con 460 ejemplos y 58 actualizaciones) y se distribuye como pesos PEFT que se cargan directamente sobre el modelo base Qwen3-8B. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

Su relevancia radica en la especializacion: demuestra como un modelo denso de 8.000 millones de parametros puede adaptarse con LoRA a un dominio de ingenieria con API propietaria, y viene acompanado de un conjunto de evaluacion propio (OceanCoder-Benchmark, 665 tareas de modelado en OrcaFlex 11.6). La licencia Apache-2.0 facilita su reutilizacion, aunque la ejecucion real de los scripts generados exige una instalacion licenciada de OrcaFlex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | 4 bits NF4 con doble cuantizacion (bitsandbytes) segun el ejemplo del autor; bfloat16 completo |
| Idiomas soportados | Chino (entrada); salida en Python / `OrcFxAPI` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en las 36 capas del transformer Qwen3-8B. El modelo base es un transformer denso de 8.000 millones de parametros, fijado a la revision `b968826d9c46dd6066d109eabc6255188de91218`. Los pesos acumulados cargan directamente sobre Qwen/Qwen3-8B sin necesidad de fusion manual, aunque el autor documenta `merge_and_unload()` como opcion.

El entrenamiento combina tres etapas segun la model card: un ajuste supervisado (SFT) inicial, una fase de aprendizaje por refuerzo con GRPO de 57 pasos y una continuacion de SFT con 460 ejemplos y 58 actualizaciones. No se detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo filtrado o anotacion humana. La innovacion tecnica principal no esta en la arquitectura, sino en la especializacion: el modelo aprende a mapear descripciones en chino de sistemas de amarre, risers y estructuras offshore a llamadas concretas de la API `OrcFxAPI`.

## Capacidades

- Generacion de codigo Python especializado en la API `OrcFxAPI` de OrcaFlex (modelado de lineas de amarre, risers, boyas y estructuras marinas).
- Traduccion de especificaciones tecnicas en chino a scripts ejecutables de simulacion.
- Generacion de codigo en modo no-thinking (el autor recomienda `enable_thinking=False` en `apply_chat_template` para este caso de uso).
- Conversacion multi-turno mediante la plantilla de chat de Qwen3.
- Capacidad de razonamiento heredada del modelo base Qwen3-8B, aunque no evaluada de forma independiente en esta ficha.
- Soporte de tool calling y function calling: no documentado especificamente para el adaptador (heredado del base, no verificado).
- Capacidades multilingues: solo chino documentado como idioma de entrada; el resto no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de scripts de modelado marino: un ingeniero describe en chino un sistema de amarre (por ejemplo, una cadena unica en 100 m de profundidad) y el modelo produce el script `OrcFxAPI` correspondiente, ahorrando el trabajo de escribir la API a mano.
- Prototipado rapido de simulaciones offshore: el modelo genera esqueletos de scripts que el ingeniero revisa y ajusta, acelerando la iteracion sobre configuraciones de risers y lineas.
- Formacion de ingenieros junior: el adaptador sirve como asistente que traduce especificaciones tecnicas a codigo de referencia, util en entornos docentes con acceso a OrcaFlex.
- Automatizacion de pipelines de preprocesado: integrado en un flujo que recibe especificaciones en chino y genera scripts listos para ejecutar en lote sobre OrcaFlex 11.6.
- Estandarizacion de codigo en equipos: al partir de un modelo afinado sobre un corpus concreto, ayuda a homogeneizar el estilo de los scripts de modelado dentro de un equipo de ingenieria oceanica.
- Evaluacion comparativa de modelos especializados: sirve como caso de estudio de adaptacion LoRA a dominios con API propietaria, util para investigadores que estudian el ajuste fino vertical.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El autor menciona un conjunto de evaluacion propio, OceanCoder-Benchmark (665 tareas de modelado en OrcaFlex 11.6 en chino), publicado como repositorio de dataset separado, pero no se incluyen puntuaciones en la model card. La ejecucion de los scripts generados requiere una instalacion licenciada de OrcaFlex 11.6.

## Requisitos de hardware

- VRAM estimada: en 4 bits NF4 con doble cuantizacion, el modelo base de 8.000 millones de parametros ocupa aproximadamente 5-6 GB, mas overhead de activaciones y contexto; en bfloat16 completo, en torno a 16 GB solo para pesos.
- GPU recomendadas: A100 o H100 para bfloat16 completo y contextos largos; RTX 4090 (24 GB) para bfloat16 o 4 bits con margen.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion 4 bits o bfloat16; en GPUs de 12-16 GB probablemente solo con 4 bits y contextos moderados.
- Opciones de despliegue: `transformers` + `peft` (version probada: transformers 4.57.6, peft 0.20.0, accelerate 1.15.0, bitsandbytes 0.50.2, safetensors 0.7.0); vLLM, llama.cpp u Ollama requeririan fusionar el adaptador (`merge_and_unload()`) y convertir a los formatos correspondientes, no documentado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OceanCoder (este) | 8.000 M (base) + LoRA | No disponible | OrcaFlex / ingenieria oceanica en chino | Apache-2.0 | Hugging Face (44 descargas) |
| Qwen/Qwen3-8B (base) | 8.000 M | No disponible en esta ficha | Generacion general, codigo, razonamiento | Apache-2.0 | Hugging Face, ampliamente usado |
| Alternativas de codigo general (p. ej. variantes de Qwen2.5-Coder) | 7.000-8.000 M | No disponible | Codigo general, no dominio OrcaFlex | Apache-2.0 en varias variantes | Hugging Face |

No se dispone de datos de rendimiento comparativo entre OceanCoder y estas alternativas, por lo que la comparacion se limita a parametros, licencia y especializacion.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo genera codigo para `OrcFxAPI` de OrcaFlex; fuera de ese contexto su utilidad es limitada.
- Idioma de entrada restringido al chino; el rendimiento con prompts en castellano o ingles no esta documentado.
- La ejecucion de los scripts generados requiere una licencia comercial de OrcaFlex 11.6, lo que limita la validacion end-to-end a usuarios con acceso a dicho software.
- Riesgo de alucinacion en llamadas a la API: el modelo puede inventar funciones o parametros de `OrcFxAPI` no existentes; se recomienda validacion automatica contra la documentacion oficial.
- Sin datos publicados de benchmarks numericos ni de tasas de exito en la model card; el conjunto OceanCoder-Benchmark se distribuye por separado.
- Proyecto con muy baja adopcion (44 descargas, 0 likes) y un unico autor; no hay garantia de mantenimiento ni soporte.
- Sesgos: no documentados; al entrenarse sobre especificaciones en chino, puede heredar sesgos del corpus y del modelo base.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero OrcaFlex y OrcFxAPI son marcas de Orcina Ltd. y su uso esta sujeto a licencia independiente.
- El adaptador no incluye el modelo base; es necesario descargar Qwen/Qwen3-8B por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oceansky12/OceanCoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de evaluacion OceanCoder-Benchmark: mencionado en la model card como repositorio separado de Hugging Face (URL exacta no disponible en la informacion proporcionada)
- OrcaFlex / Orcina Ltd. (software propietario): https://www.orcina.com/
