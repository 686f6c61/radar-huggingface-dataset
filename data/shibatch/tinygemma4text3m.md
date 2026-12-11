# shibatch/tinygemma4text3m

## Resumen

tinygemma4text3m es un modelo de lenguaje de escala minima publicado por el desarrollador shibatch en Hugging Face. Se compone de dos piezas entrenadas conjuntamente desde cero: un modelo base denso de arquitectura Gemma 4 (2.597.624 parametros) y un asistente de prediccion multi-token (MTP) de 376.000 parametros que propone tokens para que el modelo base los verifique mediante decodificacion especulativa. No es un modelo destinado a produccion, sino una herramienta de validacion de las rutas de inferencia de Gemma 4 y del mecanismo MTP en transformers y llama.cpp.

El entrenamiento se realizo durante una sola epoca sobre el split de entrenamiento del dataset TinyStories (2.119.719 historias, empaquetadas en 2.451.105 bloques de 256 tokens), en FP32, con tasa de aprendizaje 0,0002 y 76.598 actualizaciones del optimizador. El resultado es un modelo capaz de continuar historias infantiles sencillas en ingles, con un vocabulario compartido entre base y asistente.

Su relevancia es practica y de ingenieria: permite probar el flujo completo de decodificacion especulativa con asistentes MTP en un entorno de recursos minimos (el checkpoint completo ocupa practicamente 0 GB en el repositorio), sin necesidad de GPUs de gran capacidad. La licencia MIT facilita su uso como banco de pruebas en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Gemma 4 (modelo base) + asistente MTP de 4 capas |
| Parametros totales | 376.020 (asistente); 2.597.624 (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean 512 tokens con `-c 512`; el entrenamiento uso bloques de 256 tokens) |
| Tipos de cuantizacion | Q5_K_M (base, GGUF), F16 (asistente, GGUF); checkpoints transformers sin cuantizar |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, entrenado desde cero junto a un asistente MTP que comparte su vocabulario. El asistente consta de cuatro capas y se emplea para proponer hasta tres tokens por paso de decodificacion (`--spec-draft-n-max 3`), que el modelo base verifica; se trata, por tanto, de decodificacion especulativa con borrador interno. El entrenamiento se ejecuto en FP32 durante una epoca sobre TinyStories, con tamano de lote efectivo 32 y 76.598 actualizaciones del optimizador. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo es la modelizacion de lenguaje pura sobre un corpus sintetico de historias infantiles.

La innovacion destacable no esta en el modelo en si, sino en la infraestructura que valida: la integracion de asistentes Gemma 4 en llama.cpp mediante `--spec-type draft-mtp` y en transformers 5.14.1 mediante `assistant_model` en `generate()`. El autor documenta en `validation.json` que la version cuantizada Q5_K_M del base reprodujo la salida greedy sin asistente en las cinco prompts de prueba y acepto 184 de 388 tokens propuestos por el borrador, una tasa de aceptacion del 47,4 % aproximadamente.

## Capacidades

- Generacion de texto en ingles: continuacion de historias sencillas al estilo TinyStories.
- Decodificacion especulativa: el asistente MTP propone tokens que el modelo base verifica, con aceptacion variable segun prompt y ajustes de decodificacion.
- Inferencia en transformers: soporte de `Gemma4ForCausalLM` y `Gemma4AssistantForCausalLM` con `assistant_model` en `generate()`.
- Inferencia en llama.cpp: servidor compatible con `--spec-draft-model` y `--spec-type draft-mtp`, con endpoint `/completion`.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: solo ingles.
- Capacidades de codigo y matematicas: no disponibles; el corpus de entrenamiento no las cubre.

## Casos de uso

- Validacion de la ruta MTP en llama.cpp: desplegar el par base + asistente con `llama-server` y `--spec-type draft-mtp` para comprobar que la build soporta asistentes Gemma 4 antes de migrar a modelos mayores. Es adecuado por su tamano minimo y por incluir un `validation.json` con condiciones y tasas de aceptacion de referencia.
- Pruebas de integracion en transformers: ejecutar el ejemplo de `generate()` con `assistant_model` para verificar la compatibilidad de la version instalada (probado con 5.14.1) con `Gemma4AssistantForCausalLM`. El coste de computo es despreciable.
- Benchmark de decodificacion especulativa: medir tasas de aceptacion del borrador con distintos prompts y valores de `--spec-draft-n-max` para calibrar la ganancia de throughput del mecanismo MTP en un entorno controlado.
- Generacion de cuentos infantiles de relleno: continuar prompts tipo "Once upon a time" para producir texto de fantasia simple en ingles, util en demos de interfaz o tests de extremo a extremo de pipelines de texto.
- Test de regresion en CI: incluir el modelo en pruebas automatizadas que verifiquen que una actualizacion de transformers o llama.cpp no rompe la carga de checkpoints Gemma 4 ni la decodificacion especulativa, gracias a su tamano de repositorio practicamente nulo.
- Docencia y experimentacion: ilustrar el funcionamiento de un asistente MTP y de la decodificacion especulativa con un modelo que cabe en cualquier maquina y cuyo entrenamiento esta documentado en `training_args.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de validacion de la decodificacion especulativa:

| Metrica | Valor |
|---|---|
| Prompts de prueba | 5 |
| Coincidencia con salida greedy sin asistente (Q5_K_M) | 5 de 5 |
| Tokens de borrador aceptados | 184 de 388 |
| Tasa de aceptacion del borrador | 47,4 % aproximadamente |
| Pasos de borrador maximos | 3 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantizacion; el modelo base tiene 2,6 M de parametros y el asistente 376 K.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien funciona en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) y en sistemas integrados.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-draft-model` y `--spec-type draft-mtp`), transformers 5.14.1 o superior con `Gemma4ForCausalLM` y `Gemma4AssistantForCausalLM`.
- Latencia y throughput: no disponibles de forma numerica; el autor solo indica que la aceptacion del borrador varia segun prompt y ajustes de decodificacion.
- Contexto de ejecucion recomendado en los ejemplos: `-c 512`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de validacion MTP de escala minima). Como referencia de escala, el modelo base (2,6 M de parametros) es ordenes de magnitud menor que modelos Gemma de uso general, por lo que la comparacion en capacidad no seria significativa.

## Limitaciones y advertencias

- Modelo de validacion, no de produccion: el propio autor lo describe como un modelo pequeno de continuacion de historias en ingles para probar las rutas de inferencia de Gemma 4 y MTP.
- Repeticiones e incoherencias: el autor advierte explicitamente de que pueden producirse.
- Solo ingles; sin capacidades multilingues.
- Corpus de entrenamiento limitado a TinyStories: no cubre codigo, matematicas, conocimiento factual ni dialogos complejos.
- Riesgo elevado de alucinacion fuera del dominio de historias infantiles.
- La tasa de aceptacion del borrador MTP varia con el prompt y los ajustes de decodificacion; no debe extrapolarse a otros modelos.
- Requiere una build de llama.cpp que soporte asistentes Gemma 4 y `--spec-type draft-mtp`, y transformers 5.14.1 o compatible; versiones anteriores pueden fallar al cargar los checkpoints.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo carece de utilidad practica fuera de pruebas de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibatch/tinygemma4text3m
- Dataset de entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
- Configuracion de entrenamiento (en el repositorio): training_args.json
- Validacion de decodificacion especulativa (en el repositorio): validation.json
