# pashoktond1/qwen3.5-0.8b-whole-turn-edit-v3

## Resumen

Qwen3.5-0.8B whole-turn edit student (v3) es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario pashoktond1, orientado a una tarea muy concreta: realizar ediciones de turno completo sobre programas de miniaplicaciones DEAL escritos en ficheros `.dealui`. El modelo recibe el codigo fuente actual de la aplicacion junto con una peticion de edicion del usuario y responde con una llamada a herramienta que contiene el programa actualizado.

Se trata de un modelo pequeno, de aproximadamente 853 millones de parametros, pensado para ejecucion en dispositivo (on-device). Para ello el razonamiento se desactiva de forma explicita: la plantilla de chat renderiza un bloque think vacio y el modelo responde directamente con la llamada a herramienta. La distribucion se hace como pesos fusionados (LoRA integrado en el modelo base) en safetensors en fp32, con licencia Apache-2.0.

El interes de esta ficha es acotado: no es un modelo de proposito general, sino un estudiante especializado en una tarea de edicion estructurada de codigo dentro de un ecosistema concreto (DEAL). Su relevancia radica en mostrar como un modelo sub-1B puede resolver una tarea de edicion de codigo con supervision de turno completo, validada mediante comprobaciones de enrutamiento, compilacion y renderizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; pesos fusionados con LoRA) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max sequence 8192) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; recomendado bfloat16 para inferencia) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32); adaptadores LoRA en `lora/adapter/` y `lora/adapter-best/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta mediante LoRA con rango 32, alpha 64 y dropout 0.05, aplicado a las proyecciones `q/k/v/o/gate/up/down_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`, lo que suma 20.447.232 parametros entrenables. El entrenamiento se realizo en bf16, con batch 1 y acumulacion de gradiente 8, secuencia maxima de 8192 tokens y 2 epocas (1.471 pasos de optimizador). Los adaptadores se fusionaron posteriormente con `merge_and_unload()` en fp32; la comprobacion de fusion reporto 150 modulos adaptados, un maximo |Δlogit| de 0.0061 frente a un efecto del adaptador de 12.97 y una similitud coseno de 0.99999988.

Los datos de entrenamiento consisten en pares de edicion generados por un modelo profesor sobre aplicaciones reales, cada uno aceptado por el validador de calidad del proyecto (comprobaciones de enrutamiento objetivo, compilacion y renderizado), y divididos por aplicacion para evitar fuga de datos. La supervision cubre el turno completo del asistente (llamada a herramienta, con razonamiento desactivado). En la particion de validacion retenida, la perdida de turno completo alcanzo un mejor valor de 0.0482 en el paso 1200 y 0.0491 al final del entrenamiento; sobre una muestra retenida de 32 filas, el adaptador de mejor validacion obtuvo 0.0455 y el final 0.0458. La fusion utiliza el adaptador de mejor validacion.

## Capacidades

- Edicion de turno completo de programas de miniaplicaciones DEAL: recibe fuentes `.dealui` y una peticion de edicion, y devuelve el programa actualizado en una llamada a herramienta.
- Generacion de texto conversacional segun el pipeline declarado (`text-generation`, `conversational`).
- Soporte de tool calling / function calling, ya que la salida del modelo es una llamada a herramienta con el programa editado.
- Entrada multimodal declarada a nivel de pipeline (`image-text-to-text`), aunque la tarea descrita es exclusivamente de edicion de codigo; no se detalla uso de vision.
- Razonamiento desactivado por diseno: requiere `enable_thinking=False`; el modelo responde directamente sin bloque think.
- Capacidades multilingues limitadas al ingles (`en`).

## Casos de uso

- Edicion asistida de miniaplicaciones DEAL: el modelo recibe el conjunto de fuentes `.dealui` de una app y una peticion de cambio del usuario, y devuelve el programa completo actualizado. Es adecuado porque fue entrenado especificamente sobre pares de edicion validados por compilacion y renderizado.
- Integracion en un IDE o editor de miniapps: el modelo puede actuar como backend de una accion "editar con IA" que reescribe el turno completo del programa, alineandose con el formato de llamada a herramienta del ecosistema.
- Automatizacion de refactorizaciones repetitivas: cambios de estructura o de enrutamiento en las fuentes de la app, aprovechando las comprobaciones de enrutamiento objetivo incluidas en el validador del proyecto.
- Ejecucion en dispositivo: al tratarse de un modelo de aproximadamente 853 millones de parametros, puede desplegarse en entornos con recursos limitados, lo que encaja con el objetivo declarado de modelos pequenos on-device.
- Generacion de parches en pipelines de validacion: la salida puede conectarse a un validador que compile y renderice la app antes de aceptar la edicion, reduciendo el riesgo de cambios invalidos.
- Prototipado rapido de variantes de una miniapp: el modelo puede producir versiones editadas de una app a partir de instrucciones en lenguaje natural, acelerando la iteracion sobre el diseno de la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las perdidas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de turno completo (mejor, paso 1200) | 0.0482 |
| Perdida de turno completo (final del entrenamiento) | 0.0491 |
| Muestra retenida de 32 filas, mejor adaptador | 0.0455 |
| Muestra retenida de 32 filas, adaptador final | 0.0458 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,7 GB solo para pesos (852.985.920 parametros × 2 bytes), mas overhead de activaciones y cache KV.
- En fp32 (formato de publicacion) los pesos ocupan aproximadamente 3,4 GB, lo que exige al menos 4 GB de VRAM o memoria unificada.
- Cabe en GPU de consumo: tarjetas con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) son suficientes en bfloat16; tambien es viable en Apple Silicon con memoria unificada.
- GPU de datacenter (A100, H100) no son necesarias para inferencia dado el tamano del modelo; pueden usarse para entrenamiento o ajuste continuado.
- Opciones de despliegue: transformers (referencia oficial con `AutoModelForImageTextToText`), y potencialmente vLLM, TGI o llama.cpp si se generan pesos en los formatos correspondientes, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3.5-0.8b-whole-turn-edit-v3 | 852.985.920 | no disponible (entrenado a 8192) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas especializadas en edicion de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de edicion de programas DEAL no esta documentado y probablemente sea limitado.
- Solo soporta ingles (`en`); no se declara soporte de castellano ni de otros idiomas.
- Requiere `enable_thinking=False`; usarlo con razonamiento activado puede degradar la calidad de las respuestas, ya que fue entrenado con bloque think vacio.
- Riesgo de alucinacion en la generacion de codigo: las ediciones deben validarse con compilacion y renderizado antes de aceptarlas en produccion.
- El tamano reducido (menos de 1.000 millones de parametros) limita la complejidad de las ediciones que puede manejar con fiabilidad.
- Los datos de entrenamiento provienen de un modelo profesor y de un validador concreto; pueden heredar sesgos o limitaciones de ese pipeline.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tambien es Apache-2.0, por lo que no se identifican restricciones adicionales de licencia.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), lo que dificulta evaluar su calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pashoktond1/qwen3.5-0.8b-whole-turn-edit-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
