# OhRats/MiniCPM5-2B-Water

## Resumen

OhRats/MiniCPM5-2B-Water es un conjunto de cuantizaciones del modelo base openbmb/MiniCPM5-2B, publicadas por el usuario OhRats (OhRats Technologies) el 21 de diciembre de 2026. No se trata de un modelo de nuevo entrenamiento, sino de pesos comprimidos del modelo MiniCPM5-2B mediante la herramienta Water, un esquema de cuantizacion propio que la model card asocia a las etiquetas water, trellis2d y quantization.

El repositorio ofrece cuatro variantes de precision (4.0b, 5.0b, 6.0b y 8.0b) cuyos pesos completos, incluidos los embeddings de tokens y la cabeza de salida, se empaquetan con realimentacion de error calculada sobre las activaciones del propio modelo. Los tamanos oscilan entre 1,24 GiB y 2,35 GiB, lo que permite ejecutar un modelo de 2B parametros en GPUs NVIDIA con huella de memoria muy reducida.

El caso de uso principal del repo es servir de alternativa ligera al modelo base para escenarios de inferencia con restricciones de VRAM. La model card reporta cotas de fidelidad frente al original (Top-1 entre el 89,7 % y el 97,7 % y divergencia KL entre 0,048 y 0,002), medidas sobre 2.046 tokens de WikiText-2. El proyecto es muy reciente y presenta cero descargas y cero likes en la fecha de la ficha, por lo que su madurez y soporte son limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base openbmb/MiniCPM5-2B; no se detalla en la model card) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4.0b (1,24 GiB), 5.0b (1,47 GiB), 6.0b (1,70 GiB) y 8.0b (2,35 GiB), segun el esquema Water |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | paquetes Water (libreria `water`); no se indica safetensors, GGUF ni otro formato estandar |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base MiniCPM5-2B ni el proceso de entrenamiento: solo indica que se trata de cuantizaciones del modelo openbmb/MiniCPM5-2B. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, fases de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo original.

En cuanto al proceso de cuantizacion, la model card especifica que los embeddings de tokens y la cabeza de salida tambien se empaquetan, y que todas las variantes aplican realimentacion de error a partir de las activaciones del propio modelo. Las variantes se identifican por un sufijo numerico (4.0b, 5.0b, 6.0b, 8.0b) que no se define con precision en la documentacion disponible, por lo que no se puede confirmar si corresponde a bits por peso u otra metrica interna. La evaluacion de fidelidad se realizo sobre 2.046 tokens de WikiText-2 comparando el siguiente token predicho por el paquete frente al del modelo original (Top-1) y la divergencia KL entre ambas distribuciones.

## Capacidades

- Las capacidades heredadas del modelo base MiniCPM5-2B no estan documentadas en la model card del repositorio.
- Generacion de texto y prediccion de siguiente token, dado que la cuantizacion se evalua precisamente sobre esa tarea.
- Uso con la libreria Water sobre GPU NVIDIA, segun la model card.
- No hay informacion disponible sobre tool calling, razonamiento multi-paso, capacidades de agente, vision, audio ni soporte multilingue.

## Casos de uso

- Despliegue en GPU consumer con VRAM limitada: la variante 4.0b ocupa 1,24 GiB y la 8.0b 2,35 GiB, lo que permite cargar un modelo de 2B en tarjetas de gama media o baja con margen para el contexto y la cache KV.
- Inferencia en servidores con multiples instancias: al reducir el peso de los 16,6 GB del repositorio a menos de 2,5 GiB por variante, se pueden servir varias copias del modelo en una misma GPU.
- Entornos de desarrollo y pruebas offline: el instalador de Water (script `install.sh` y comando `water start`) permite levantar el modelo en local sin infraestructura de produccion.
- Evaluacion de tecnicas de cuantizacion: las metricas Top-1 y KL publicadas sobre WikiText-2 permiten comparar el trade-off entre tamano y fidelidad antes de integrar la cuantizacion en un pipeline.
- Prototipado de aplicaciones de texto con presupuesto de memoria ajustado: al conservar entre el 89,7 % y el 97,7 % de coincidencia en el siguiente token, es viable como sustituto del modelo base en tareas donde no se exige igualdad exacta de salida.
- Integracion en pipelines de investigacion sobre compresion de modelos: la combinacion de embebidos y cabeza de salida empaquetados junto con el cuerpo es un punto de comparacion frente a esquemas que solo cuantizan las capas internas.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de la cuantizacion frente al modelo original, medidas sobre 2.046 tokens de WikiText-2:

| Variante | Tamano | Top-1 | KL |
|---|---:|---:|---:|
| 4.0b | 1,24 GiB | 89,7 % | 0,048 |
| 5.0b | 1,47 GiB | 93,3 % | 0,020 |
| 6.0b | 1,70 GiB | 95,8 % | 0,009 |
| 8.0b | 2,35 GiB | 97,7 % | 0,002 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,24 GiB (variante 4.0b) y 2,35 GiB (variante 8.0b) solo para los pesos; hay que sumar la cache KV y el overhead de ejecucion, que no se cuantifican en la model card.
- GPU recomendadas: la model card indica que Water funciona en GPU NVIDIA; no se especifican modelos concretos (A100, H100, RTX 4090 u otros).
- GPU consumer: cabe en cualquier GPU consumer NVIDIA con al menos 2,5-3 GiB de VRAM libres; la model card no confirma modelos probados.
- Opciones de despliegue: libreria Water (instalacion via `curl -fsSL https://water.ohrats.party/install.sh | sh` y arranque con `water start minicpm5-2b:4.0b`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF ni safetensors.
- Latencia y throughput: no disponibles.
- Nota de version: la model card advierte que si se instalo Water antes del 26 de diciembre de 2026 hay que ejecutar `water update` antes de usar estos paquetes.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OhRats/MiniCPM5-2B-Water | 2B | no disponible | Top-1 89,7-97,7 % vs. base (WikiText-2) | no disponible | Hugging Face, libreria Water |
| openbmb/MiniCPM5-2B | 2B | no disponible | referencia original | no disponible | Hugging Face |
| Otras cuantizaciones de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con el propio modelo base openbmb/MiniCPM5-2B, del que este repositorio es una version cuantizada: el paquete 8.0b reproduce el siguiente token del original en el 97,7 % de los casos con 2,35 GiB de pesos.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce divergencia respecto al modelo original: incluso la variante mas fiel (8.0b) difiere en el 2,3 % de las predicciones de siguiente token y presenta KL de 0,002 en WikiText-2; en tareas fuera de ese dominio la perdida puede ser mayor y no esta medida.
- Las metricas de fidelidad solo se han evaluado sobre 2.046 tokens de WikiText-2, una muestra pequena y de un unico conjunto; no hay evaluacion en codigo, matematicas, razonamiento ni multilingue.
- No hay informacion sobre la licencia, ni del repositorio ni del modelo base en esta ficha, por lo que no se puede confirmar si el uso comercial esta permitido.
- El repositorio no indica el pipeline, los idiomas soportados ni la longitud de contexto; los sesgos heredados del modelo base no estan documentados.
- Dependencia de una herramienta propietaria y muy nueva (Water, OhRats Technologies): no hay soporte conocido en llama.cpp, vLLM, Ollama ni TGI, lo que dificulta la integracion en stacks estandar.
- El proyecto tiene cero descargas y cero likes, y la model card exige ejecutar `water update` en instalaciones anteriores al 26 de diciembre de 2026, lo que sugiere cambios recientes en el formato.
- Riesgo de alucinacion: no evaluado especificamente para estas cuantizaciones; se asume el comportamiento del modelo base, que no se documenta aqui.
- El repositorio ocupa 16,6 GB porque contiene las cuatro variantes; para produccion conviene descargar solo el paquete necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OhRats/MiniCPM5-2B-Water
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de Water: https://github.com/OhRats-Technologies/water
- Instalador de Water: https://water.ohrats.party/install.sh
