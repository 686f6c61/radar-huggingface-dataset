# Xylolabs/GLM-4.7-Flash-tt-model

## Resumen

GLM-4.7-Flash-tt-model es un paquete de despliegue para hardware Tenstorrent Blackhole publicado por Xylolabs, que empaqueta los pesos de zai-org/GLM-4.7-Flash en formato bfp4-packed para ejecutar el modelo sobre un unico chip Blackhole (P150) mediante el stack TT-NN y el gestor tt-model. No es un modelo nuevo: es una distribucion lista para servir del modelo base GLM-4.7-Flash, una arquitectura Mixture-of-Experts (MoE) de la familia GLM-4 de Z.ai.

El paquete resuelve el problema de poner en produccion un MoE grande en aceleradores Tenstorrent sin pasar por GPU NVIDIA: incluye el checkpoint cuantizado, el servidor con endpoint de chat compatible con la API de OpenAI (/v1/chat/completions), el arranque con empaquetado de pesos de expertos y un calentamiento del dispositivo. Es relevante ahora porque la cuantizacion a 4 bits (bfp4, block floating point) permite que un modelo MoE de esta categoria quepa en un unico chip Blackhole, con un coste energetico y de hardware distinto al de una GPU.

La informacion disponible no detalla el numero de parametros, la longitud de contexto ni los idiomas del modelo base, por lo que estos datos se marcan como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia GLM-4 (modelo base zai-org/GLM-4.7-Flash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE confirmado por la etiqueta `moe`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits), checkpoint `bfp4-packed` |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); codigo del bundle Apache-2.0 |
| Formato de pesos | checkpoint bfp4-packed para Tenstorrent TT-NN (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es GLM-4.7-Flash, etiquetado como MoE y perteneciente a la familia GLM-4. Cada token activa solo un subconjunto de expertos, lo que reduce el calculo por token frente a un denso de parametros totales equivalentes. El paquete de Xylolabs no modifica la arquitectura: reempaqueta los pesos en un formato block floating point de 4 bits (bfp4) pensado para las unidades Tensix del chip Blackhole, que operan de forma nativa en punto flotante de bloque.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF o DPO ni innovaciones tecnicas del entrenamiento. La model card solo describe el proceso de despliegue: al arrancar, el servidor empaqueta los pesos de los expertos y ejecuta un calentamiento del dispositivo antes de exponer `/health` y `/v1/chat/completions`.

## Capacidades

- Generacion de texto y chat multi-turno a traves del endpoint `/v1/chat/completions`, con formato compatible con la API de OpenAI.
- Razonamiento sobre el modelo base GLM-4.7-Flash, herencia directa de zai-org/GLM-4.7-Flash (no verificable en detalle con la informacion disponible).
- Ejecucion local en un unico chip Tenstorrent Blackhole (P150), sin GPU NVIDIA.
- La utilidad `tt-model check --no-tools` permite lanzar una consulta de prueba; la model card muestra un ejemplo aritmetico ("What is 17 * 24?").
- Soporte de tool calling: no confirmado en la informacion disponible (la opcion `--no-tools` sugiere que el stack tiene un concepto de herramientas, sin especificar su implementacion).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local soberana en entornos sin GPU: desplegar un MoE GLM-4 en un chip Blackhole dentro de la red de una organizacion, evitando dependencias de proveedores cloud y manteniendo los datos en el mismo equipo.
- Servicio de chat interno compatible con OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes, SDK y frameworks existentes (LangChain, LlamaIndex, OpenAI SDK) cambiando solo la URL base y la clave, sin reescribir integraciones.
- POC y evaluacion de hardware Tenstorrent: equipos que evaluan la plataforma Blackhole pueden medir rendimiento real de un MoE de referencia antes de comprometer una inversion en produccion.
- Prototipado de agentes y herramientas en corredores de bajo consumo: un unico chip con refrigeracion pasiva es adecuado para prototipos en escritorio o racks pequenos donde una GPU de 80 GB no es viable.
- Investigacion sobre cuantizacion bfp4: comparar calidad de salida y rendimiento del checkpoint bfp4-packed frente a otras cuantizaciones (FP8, INT4) del mismo modelo base.
- Automatizacion de tareas de texto internas (resumenes, clasificacion, extraccion) siempre que se valide previamente la calidad del modelo base en el idioma y dominio de interes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: un unico chip Tenstorrent Blackhole (P150) con el paquete bfp4-packed; la model card indica explicitamente que el modelo cabe en un Blackhole.
- VRAM: no aplica (no es GPU); la memoria es la SRAM y la DRAM del Blackhole. Tamano exacto del checkpoint no disponible.
- GPU recomendadas: no aplica. No se documenta ejecucion en NVIDIA/AMD.
- Consumer GPU: no aplica; el paquete esta orientado a hardware Tenstorrent.
- Sistema operativo y software: x86-64 Linux, TT-NN 0.83.0 y SFPI 7.96.0 (instalados por `install.sh`).
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve --port 20000`), con tensix-runner y tensix-kernels como ejecutores.
- Latencia y throughput: no disponibles. Se menciona un warmup del dispositivo al arranque y empaquetado de pesos de expertos, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/GLM-4.7-Flash-tt-model | no disponible (MoE) | no disponible | 1x Tenstorrent Blackhole P150 | bfp4-packed (TT-NN) | MIT (pesos) / Apache-2.0 (codigo) | Hugging Face, 0 descargas |
| zai-org/GLM-4.7-Flash (base) | no disponible (MoE) | no disponible | GPU Huawei/nVIDIA habituales | safetensors (segun modelo base) | no disponible en esta ficha | Hugging Face, modelo oficial de Z.ai |
| Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent (origen del checkpoint) | bfp4-packed | no disponible | Hugging Face |

La comparativa con alternativas MoE de otros fabricantes (por ejemplo, familias Qwen MoE o Mixtral) no se puede completar con cifras fiables, ya que la informacion disponible no incluye parametros, contexto ni benchmarks de GLM-4.7-Flash.

## Limitaciones y advertencias

- Datos de arquitectura incompletos: la informacion disponible no proporciona parametros totales, activos ni longitud de contexto, lo que impide dimensionar la memoria y evaluar tareas de contexto largo.
- Rendimiento sin medir: no hay benchmarks publicados; no se puede afirmar calidad de razonamiento, codigo o matematicas frente a modelos comparables.
- Dependencia total del hardware: solo funciona en Blackhole con TT-NN 0.83.0 y SFPI 7.96.0; no hay ruta documentada a GPU ni a CPU, por lo que la portabilidad es nula.
- Cuantizacion bfp4: la perdida de precision del formato de 4 bits puede afectar a tareas sensibles a precision numérica (matematicas, razonamiento encadenado); conviene validar con un conjunto propio antes de produccion.
- Tool calling no confirmado: la documentacion no especifica el soporte de function calling; el ejemplo de prueba usa `--no-tools`.
- Riesgo de alucinacion y sesgos: heredados del modelo base GLM-4.7-Flash, cuya model card no ha sido incluida en la informacion proporcionada.
- Uso comercial: los pesos son MIT y el codigo del bundle Apache-2.0, lo que permite uso comercial con atribucion; sin embargo, el proyecto es una iniciativa comunitaria no afiliada a Tenstorrent y la model card hace mencion expresa de las marcas registradas de Tenstorrent.
- Madurez: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; es un artefacto muy reciente (publicado el 20 de diciembre de 2026) sin validacion de la comunidad.
- Modelo base no verificado: la calidad final depende de zai-org/GLM-4.7-Flash, pero no se dispone de datos de idiomas ni de evaluaciones del modelo base en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Checkpoint de origen: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runner de Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Kernels de Xylolabs: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion bfp4/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulos, blogs y demos adicionales: no disponibles.
