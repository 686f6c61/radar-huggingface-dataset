# peonist-ai/halogen-qwen3.8-flash-next

## Resumen

`peonist-ai/halogen-qwen3.8-flash-next` es una cuantizacion a 4 bits del modelo Qwen3.8-Flash-Next, una arquitectura MoE (mixture-of-experts) de Qwen orientada a contexto largo, empaquetada en el formato propietario `.hgn` del motor de inferencia halogen-flash-server. El autor, peonist-ai, no distribuye pesos universales: los ficheros estan escritos especificamente para las GPU integradas AMD Strix Halo (gfx1151) y solo se cargan dentro del contenedor de ese servidor.

El repositorio ocupa 317,9 GB e incluye el checkpoint principal (62,1 GiB residentes en memoria), una tabla de lookup de n-gramas de 47,7 GiB, cabezas de borrador para decodificacion especulativa, un checkpoint alternativo mas pequeno (ht43, 53,7 GiB) y un fichero opcional de vision de 0,84 GiB. La relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano en local sobre hardware AMD de consumo profesional (Ryzen AI Max / Radeon Strix Halo) con kernels escritos a medida para esa silicion, algo poco habitual en el ecosistema, dominado por CUDA.

La licencia declarada es Apache 2.0, heredada del modelo base Qwen/Qwen3.8-Flash-Next, y el pipeline es text-generation. No hay datos publicados de idiomas soportados ni de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), transformer; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como long-context en los tags) |
| Tipos de cuantizacion | 4-bit (checkpoint v2 y w4b); variante ht43 con expertos en menos bits; GGUF externo con expertos IQ4_NL / IQ4_XS / IQ3_S / Q4_0 y capas densas Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hgn` propietario (halogen); admite GGUF de llama.cpp repackado en RAM al arrancar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer con mezcla de expertos (MoE) disenado para contexto largo. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO; la model card del autor no los incluye.

La innovacion tecnica del repositorio no esta en el entrenamiento sino en el runtime: halogen-flash-server es un motor de inferencia dedicado a gfx1151 con kernels propios. Incorpora decodificacion especulativa mediante cabezas de borrador (`drafter-r2-ht4.hgn`, 1,39 GiB; `drafter-r2.hgn`, 1,42 GiB) y una tabla de lookup de n-gramas (`ngram.hgn`, 47,7 GiB) que acelera la generacion; segun la model card, las respuestas no cambian con o sin la cabeza de borrador. Tambien soporta apertura directa de GGUF de llama.cpp (por ejemplo `UD-IQ4_XS` de unsloth) repackeandolo sin perdida en RAM, usando en ese caso `mtp.hgn` (1,42 GiB, 31 tensores de cabeza con 18 proyecciones densas a 8 bits) como cabeza de borrador.

## Capacidades

- Generacion de texto con arquitectura MoE y ventana de contexto larga (etiquetada como long-context).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8-Flash-Next, aunque no se detallan en la informacion disponible.
- Vision opcional: el fichero `qwen38-flash-next-vision.hgn` (0,84 GiB) habilita la lectura de imagenes (por ejemplo, capturas de pantalla) activando `HALOGEN_VISION_TOWER=1`; sin el, el servidor es solo texto y rechaza imagenes con un mensaje explicativo.
- Decodificacion especulativa con cabezas de borrador para reducir latencia de generacion.
- Compatibilidad con GGUF de llama.cpp (expertos IQ4_NL, IQ4_XS, IQ3_S o Q4_0; capas densas Q8_0).
- Tool calling, function calling y modo agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).

## Casos de uso

- Inferencia local en AMD Strix Halo: montar el contenedor `ghcr.io/peonist-ai/halogen-flash-server` con los dispositivos `/dev/kfd` y `/dev/dri` permite servir un MoE de gran tamano en una maquina Ryzen AI Max de 128 GB sin depender de CUDA ni de la nube.
- Asistente de codigo en estacion de trabajo: con contexto largo y decodificacion especulativa, el modelo puede mantener conversaciones sobre repositorios extensos y generar parches en local, manteniendo el codigo fuera de servicios externos.
- Analisis de capturas de pantalla: activando el fichero de vision y `HALOGEN_VISION_TOWER=1`, el servidor procesa imagenes para tareas como revision de interfaces o extraccion de texto de capturas.
- Prototipado de agentes con contexto largo: la ventana long-context permite alimentar documentos completos o trazas de ejecucion extensas en un unico prompt.
- Evaluacion y experimentacion con cuantizacion 4-bit: comparar los checkpoints v2 (62,1 GiB), ht43 (53,7 GiB, unos 8 GiB menos de memoria) y w4b (115,55 GiB) permite medir el compromiso entre calidad, memoria y velocidad en el mismo hardware.
- Despliegue de servidor compatible con GGUF: si ya se dispone de un GGUF de Qwen3.8-Flash-Next (por ejemplo `UD-IQ4_XS`), halogen-flash-server lo repackea en RAM al arrancar usando solo `mtp.hgn` y el tokenizador, sin necesidad del checkpoint `.hgn`.
- Ahorro energetico o entornos sin GPU NVIDIA: el motor esta escrito para la GPU integrada de Strix Halo, lo que permite ejecutar el modelo en un equipo compacto de bajo consumo frente a servidores con A100 o H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones propias en el repositorio del servidor y en el Discord del proyecto, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/RAM: el checkpoint v2 necesita unos 62 GiB residentes mas la tabla de n-gramas mapeada en memoria (47,7 GiB en disco); la descarga completa ronda los 110 GiB. La variante ht43 reduce el uso en unos 8 GiB. El checkpoint antiguo w4b ocupa 115,55 GiB.
- GPU: exclusivamente AMD Strix Halo (gfx1151, Ryzen AI Max / Radeon). No se soportan A100, H100 ni RTX 4090 con estos pesos.
- Memoria del sistema: la model card recomienda planificar sobre una maquina de 128 GB dedicada; el servidor con los valores por defecto ocupa la mayor parte del host y puede competir con otros contenedores o modelos, con pausas de minutos a CPU plena si se agota la memoria.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server` (version 0.23.8 en el ejemplo) con Podman o Docker, pasando `/dev/kfd` y `/dev/dri`; en Docker usar `--group-add video --group-add render` en lugar de `keep-groups`.
- Formatos no soportados: transformers, vLLM y llama.cpp no pueden cargar los ficheros `.hgn`; solo el servidor halogen puede hacerlo. Como alternativa, el servidor puede abrir un GGUF de llama.cpp de este modelo.
- Latencia y throughput: no disponibles; la model card indica que las mediciones estan en el repositorio del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| halogen-qwen3.8-flash-next (este) | no disponible (MoE) | no disponible (long-context) | `.hgn` propietario; admite GGUF | Apache 2.0 | AMD Strix Halo (gfx1151) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors (no confirmado en la informacion) | Apache 2.0 | GPU generica |
| GGUF de Qwen3.8-Flash-Next (p. ej. UD-IQ4_XS de unsloth) | no disponible | no disponible | GGUF | Apache 2.0 | llama.cpp en CPU/GPU variada |

La comparativa se limita al modelo base y a su variante GGUF porque la informacion disponible no describe otros modelos de la misma categoria con datos verificables. Este repositorio se diferencia por el formato `.hgn`, el motor dedicado y la optimizacion para gfx1151; no es un sustituto directo de los pesos originales en entornos CUDA.

## Limitaciones y advertencias

- Los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp; solo funcionan dentro del contenedor halogen-flash-server.
- Dependencia de hardware: el motor esta escrito para AMD Strix Halo (gfx1151); no hay soporte para NVIDIA ni para otras GPU AMD.
- Consumo de memoria elevado: el servidor ocupa la mayor parte de un host de 128 GB; ejecutar otros contenedores o modelos en paralelo puede provocar pausas prolongadas a CPU plena sin salida (no es un cuelgue y no requiere reinicio).
- Vision desactivada por defecto: sin el fichero `vision.hgn` y `HALOGEN_VISION_TOWER=1`, el servidor rechaza imagenes.
- La variante ht43 reduce memoria (unos 8 GiB) a costa de lectura de prompts algo mas lenta y decodificacion unos pocos por ciento mas lenta con la cabeza de borrador.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; al ser una cuantizacion 4-bit del modelo base, cabe esperar la degradacion propia de la cuantizacion, aunque no se cuantifica.
- Idiomas soportados: no declarados; no se puede garantizar cobertura multilingue concreta.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-Flash-Next y del motor halogen-flash-server antes de desplegar en produccion.
- El repositorio tiene 0 descargas y fue creado en septiembre de 2026; el ecosistema de terceros (documentacion, ejemplos, soporte) es limitado y el soporte se canaliza por Discord y las issues del servidor.

## Enlaces

- Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Repositorio del servidor: https://github.com/peonist-ai/halogen-flash-server
- Discord del proyecto: https://discord.gg/bcm6QknaV6
