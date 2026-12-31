# RockTheBoat/DataDecide-300M-OPRD-D56-A-200

## Resumen
DataDecide-300M-OPRD-D56-A-200 es un modelo de lenguaje experimental de aproximadamente 371 millones de parametros publicado por el usuario RockTheBoat en Hugging Face. Se trata de un checkpoint de un run de destilacion de conocimiento (knowledge distillation, variante OPRD) sobre el modelo base allenai/DataDecide-dolma1_7-300M, parte de la familia DataDecide de AI2 enfocada en estudiar el impacto de datos de entrenamiento a escala de 300M. El modelo corresponde al paso 200 de un entrenamiento que parte del checkpoint step42500-seed-default y usa como profesor el checkpoint step45787-seed-default.

Su relevancia es metodologica mas que de producto: sirve para validar tecnicas de destilacion sobre modelos pequenos en el marco DataDecide, con pesos convertidos a arquitectura Llama para poder cargarse con el ecosistema estándar (transformers, llama.cpp, vLLM). El autor reporta una NLL final en held-out Dolma de 2,3556 frente a 2,3607 del modelo de partida, una mejora marginal.

No hay informacion sobre licencia, idiomas o pipeline en los metadatos del Hub, por lo que debe tratarse como un artefacto de investigacion sin garantias de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos desde el checkpoint DataDecide) |
| Parametros totales | 371.491.840 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a 4/8 bits mediante herramientas estandar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer denso de la familia DataDecide 300M, con 371,5 millones de parametros en pesos, cuyo checkpoint original se ha convertido a la arquitectura Llama para su carga con implementaciones estándar. El run esta etiquetado como link06_d56-a y parte del checkpoint step42500-seed-default del modelo allenai/DataDecide-dolma1_7-300M.

El entrenamiento emplea destilacion de conocimiento con la variante OPRD frente a un profesor que es el step45787-seed-default de la misma familia. Los hiperparametros reportados son batch 64 y peak LR 2e-05, y el resultado final es una NLL en held-out Dolma de 2,3556136 frente a 2,3606719 del modelo de partida. No se documentan datos adicionales sobre composicion del dataset, numero de tokens vistos ni uso de RLHF/DPO.

## Capacidades
- Generacion de texto autoregresiva propia de un modelo base (no instruido).
- Modelado de lenguaje y calculo de perplejidad/NLL sobre corpus tipo Dolma.
- Capacidad de continuacion de prompts y few-shot prompting sin ajuste adicional.
- Capacidades de razonamiento, codigo y matematicas: no evaluadas ni documentadas; al ser un modelo base de 300M, se esperan limitadas.
- Tool calling y function calling: no soportado de forma nativa (no hay fine-tuning de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el corpus Dolma tiene predominio de ingles.
- Capacidades especiales: no disponibles (sin vision, audio ni modo thinking).

## Casos de uso
- Investigacion en destilacion de conocimiento: comparar el efecto de OPRD frente a otros metodos sobre un backbone DataDecide 300M usando la misma semilla y modelo base.
- Estudio de leyes de escalado y seleccion de datos: el checkpoint permite medir NLL en Dolma held-out para analizar la relacion entre pasos de destilacion, learning rate y calidad final.
- Referencia baseline en experimentos academicos: usar el step 200 como punto de control intermedio en curvas de entrenamiento de runs link06.
- Prototipado rapido de pipelines de evaluacion: validar scripts de carga en formato safetensors/Llama, conversion a GGUF y evaluacion de perplejidad antes de escalar a modelos mayores.
- Pruebas de cuantizacion en modelos pequenos: comparar degradacion de NLL tras cuantizar a 8, 4 o 6 bits en GPUs de consumo.
- Docencia y formacion: ilustrar en cursos o talleres el flujo completo de destilacion profesor-alumno con checkpoints pequenos y reproducibles.
- Generacion de texto experimental en entornos con recursos muy limitados, aceptando la calidad propia de un modelo base de 300M.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato reportado es la NLL en held-out Dolma:

| Metrica | Valor | Referencia |
|---|---|---|
| Held-out Dolma NLL | 2,3556136 | 2,3606719 (modelo de partida, step42500-seed-default) |

## Requisitos de hardware
- VRAM estimada en fp32: ~1,5 GB (371,5M parametros).
- VRAM estimada en fp16/bf16: ~0,75 GB.
- VRAM estimada en int8: ~0,4 GB; en int4: ~0,25 GB.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4090, RTX 4070, incluso iGPU con suficiente memoria), y en CPU con llama.cpp.
- Opciones de despliegue: transformers (con configuracion Llama), llama.cpp/GGUF, Ollama y servidores compatibles con pesos Llama; vLLM y TGI son viables pero sobredimensionados para este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada; con este tamano se espera un throughput alto en una unica GPU de consumo.
- Tamano del repositorio: 0,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D56-A-200 | 371,5M | no disponible | Destilacion OPRD sobre DataDecide 300M | no disponible | Hugging Face (0 descargas) |
| allenai/DataDecide-dolma1_7-300M | ~300M (arquitectura DataDecide) | no disponible | Modelo base DataDecide | no disponible | Hugging Face |
| allenai/OLMo-300M / OLMo 1B | 300M / 1B | no disponible | Modelo base abierto | Apache 2.0 (OLMo) | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no hay datos publicados suficientes para comparar rendimiento numerico entre estas alternativas en la informacion disponible.

## Limitaciones y advertencias
- Es un modelo experimental de investigacion, no un modelo instruido: no responde a instrucciones ni soporta chat de forma fiable.
- Licencia no disponible: no puede asumirse permiso de uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Los idiomas soportados no estan documentados; se espera rendimiento pobre fuera del ingles por el corpus Dolma.
- La longitud de contexto no esta documentada; asumir valores cortos (tipicos 2048 tokens en DataDecide) hasta confirmacion.
- Riesgo de alucinacion alto y coherencia limitada por el tamano (371,5M) y por tratarse de un modelo base.
- La mejora reportada frente al modelo de partida es muy pequena (ΔNLL ~0,005), por lo que no debe esperarse un salto cualitativo en calidad.
- Sesgos: heredados de Dolma y del modelo base; no se han realizado evaluaciones de sesgo en la informacion proporcionada.
- No hay garantia de mantenimiento ni de soporte por parte del autor (0 descargas y 0 likes en el momento de la consulta).

## Enlaces
- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D56-A-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
