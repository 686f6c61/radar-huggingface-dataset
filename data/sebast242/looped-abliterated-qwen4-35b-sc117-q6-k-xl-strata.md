# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA

## Resumen

LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA es un paquete de distribucion para Windows (kit v1.3) que empaqueta los pesos GGUF cuantizados en UD-Q6_K_XL del modelo SC117/Qwen4-35B-A3B-abliterated, junto con el adaptador Strata Loop oficial y el motor de inferencia Strata (version 0.2.42, con Control y motor CUDA 13 q4-lite 0.1.94). Lo publica el usuario sebast242 en Hugging Face y su proposito es ofrecer una ejecucion local llave en mano sobre GPU NVIDIA consumer con Windows y CUDA 13, en lugar de requerir un stack de servidor Linux.

El modelo subyacente es un Qwen4-35B-A3B, es decir, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. Sobre esa base se aplica una ablacion de rechazos (abliterated), que elimina la direccion de rechazo en el espacio de activaciones, y un adaptador Loop que permite multiples pasadas de razonamiento sobre la misma generacion.

Su relevancia practica es acotada pero concreta: demuestra un flujo de despliegue de un MoE de 35B en una GPU de 16 GB de VRAM (RTX 5070 Ti) con 32 GB de RAM de sistema, alcanzando 58,7 tokens/s en modo de una pasada y 43,8 tokens/s en modo Loop x2, con una ventana de contexto configurada de 134.144 tokens. Es un proyecto de nicho, de un solo autor, sin licencia declarada y sin benchmarks academicos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); nombre de modelo Qwen4-35B-A3B; adaptador Strata Loop adicional |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B; cifra no detallada en la informacion disponible) |
| Longitud de contexto | 134.144 tokens en las pruebas locales; contexto inicial por defecto del kit: 8.192 tokens |
| Tipos de cuantizacion | GGUF UD-Q6_K_XL (tambien existen variantes IQ4 y Q5 en la familia de kits, no incluidas en este repo) |
| Idiomas soportados | No disponible (la model card incluye texto en ingles y frances, pero no declara lista de idiomas) |
| Licencia | No disponible |
| Formato de pesos | GGUF (52,2 GB en shards, descargados por separado por INSTALL.cmd); el repositorio solo contiene la model card y capturas, no duplica los pesos |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos de 35B parametros totales y unos 3B activos por token, segun la convencion de nombres Qwen4-35B-A3B. El modelo ha sido sometido a un proceso de ablacion de rechazos (abliterated), una tecnica que identifica y elimina la direccion de activacion asociada a respuestas de rechazo, de modo que el modelo deja de negarse a peticiones que un modelo alineado rechazaria. Sobre esa variante se aplica el adaptador Strata Loop, que introduce un mecanismo de multiples pasadas (Loop x1, x2) con auto drafting, es decir, borrador especulativo generado localmente para acelerar la decodificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base ni en la variante abliterated. Tampoco se documentan innovaciones tecnicas del modelo original mas alla del adaptador Loop y del motor Strata, que en las pruebas locales aplica un minimo de `--spec 2` y la variable `STRATA_PREFILL_LAYER_MAJOR=0` para el modo de una sola pasada sin el adaptador Loop. El kit v1.3 incluye ademas un ajuste automatico de `--prefill` para Loop T2, cuya validacion completa en GPU con la version 0.1.94 estaba pendiente en el momento de redactar la model card.

## Capacidades

- Generacion de texto en modo conversacional y de completado, con pipeline `text-generation`.
- Razonamiento multi-paso mediante el adaptador Strata Loop, que ejecuta dos pasadas sobre la misma peticion (modo x2, valor por defecto del kit) con borrador especulativo automatico.
- Decodificacion especulativa nativa mediante el parametro `--spec 2` en el motor Strata.
- Comportamiento sin rechazos (abliterated) para contenido que los modelos alineados suelen filtrar; esto es una capacidad tecnica, no una garantia de calidad ni de seguridad.
- Servidor de API local compatible con el esquema OpenAI en `http://127.0.0.1:8194/v1`, con identificador de modelo `qwen4-35b-a3b-aether-abliterated-ud-q6_k_xl`.
- Integracion con la aplicacion ShaetherLm 1.7.0 mediante perfil JSON generado por el instalador.
- Capacidades de vision, audio, tool calling, function calling y agentes: no documentadas en la informacion disponible.
- Capacidades multilingues: no documentadas; la model card esta redactada en ingles y frances, pero no se declara soporte de idiomas.

## Casos de uso

- Asistente local de codigo en estacion de trabajo Windows: el kit se instala con INSTALL.cmd y START.cmd, expone una API compatible con OpenAI en el puerto 8194 y permite conectar el modelo a extensiones de editor o scripts propios sin depender de la nube. Es adecuado porque el flujo de instalacion esta resuelto y verificado en una RTX 5070 Ti con 32 GB de RAM.
- Procesamiento de documentos largos: con una ventana configurada de 134.144 tokens y un consumo de 26,9 GiB de RAM en modo x1, el modelo puede ingerir contratos, informes o bases de codigo extensas en una sola peticion, algo inviable en modelos de 8K de contexto.
- Generacion de texto sin filtros de rechazo para investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo cuando se elimina la direccion de rechazo, comparando respuestas frente a la version alineada.
- Analisis de rendimiento de decodificacion especulativa: el kit publica mediciones comparadas x1 (58,7 tok/s de generacion, 263 tok/s de lectura) y x2 (43,8 tok/s de generacion, 157 tok/s de lectura) en la misma GPU, lo que sirve como banco de pruebas para evaluar el compromiso entre latencia y profundidad de razonamiento.
- Despliegue en entornos con GPU de 16 GB: al ser un MoE con unos 3B parametros activos, el modelo cabe en una RTX 5070 Ti descargando parte de los pesos a RAM del sistema (26,9 GiB en x1), lo que permite ejecutar un modelo de 35B en hardware consumer.
- Integracion en pipelines internos de generacion de texto con requisitos de privacidad: al ejecutarse en local con pesos descargados por el propio instalador y verificados por SHA-256, los datos no salen de la maquina, lo que encaja en entornos con restricciones de confidencialidad.
- Evaluacion comparativa de cuantizaciones GGUF: el kit documenta explicitamente que UD-Q6_K_XL es la opcion de mayor precision frente a IQ4 y Q5 de la misma familia, util para decidir el compromiso entre calidad y requisitos de disco (90 GB libres recomendados) y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones locales del autor en el kit:

| Metrica | Loop x1 | Loop x2 |
|---|---:|---:|
| Lectura (tok/s) | 263 | 157 |
| Generacion (tok/s) | 58,7 | 43,8 |
| RAM (GiB) | 26,9 | 28,8 |

Condiciones de la medicion: RTX 5070 Ti con 16 GB de VRAM, 32 GB de RAM de sistema, Windows, motor Strata 0.1.89, ventana de contexto de 134.144 tokens. El autor indica que son medias de peticiones completadas y no velocidades garantizadas, y que la longitud del prompt, la reutilizacion de cache y la configuracion afectan al rendimiento.

## Requisitos de hardware

- VRAM: 16 GB en la GPU de referencia (RTX 5070 Ti); el resto de los pesos se descarga a RAM del sistema, con 26,9 GiB de RAM en modo x1 y 28,8 GiB en modo x2.
- RAM de sistema: 32 GB en la configuracion probada; el consumo medido deja poco margen, por lo que se recomienda al menos 32 GB y idealmente mas.
- Almacenamiento: al menos 90 GB libres en una unidad SSD escribible para extraer el kit y descargar los 52,2 GB de shards GGUF.
- GPU recomendadas: RTX 5070 Ti (16 GB) es la unica verificada en la model card. No se documentan resultados en A100, H100 ni otras tarjetas; por el perfil de consumo (26,9-28,8 GiB de RAM mas 16 GB de VRAM) no cabe integramente en GPUs consumer de 8-12 GB sin descarga adicional a RAM.
- Sistema operativo: Windows de 64 bits con controlador NVIDIA compatible con CUDA 13.
- Opciones de despliegue: kit Windows v1.3 con motor Strata 0.2.42, Control 0.1.94 y motor CUDA 13 q4-lite 0.1.94; API local en `http://127.0.0.1:8194/v1`; integracion con ShaetherLm 1.7.0. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque los pesos son GGUF y podrian ser teoricamente utilizables por otros motores GGUF (no verificado en la informacion disponible).
- Latencia y throughput: 58,7 tok/s de generacion en x1 y 43,8 tok/s en x2; 263 y 157 tok/s de lectura respectivamente, en la configuracion de referencia.
- Nota de puertos: el kit IQ4 y el kit Q6 usan el puerto 8194 por defecto, por lo que hay que cerrar el servidor IQ4 antes de lanzar el Q6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA | 35B totales, ~3B activos (MoE) | 134.144 tokens en pruebas locales; 8.192 por defecto | 58,7 tok/s gen (x1), 43,8 tok/s (x2) en RTX 5070 Ti | No disponible | Kit Windows en Hugging Face y GitHub |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales, ~3B activos (MoE) | No disponible | No disponible | No disponible | Pesos GGUF en Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata | 35B totales, ~3B activos (MoE) | No disponible | No disponible | No disponible | Adaptador Loop oficial en Hugging Face |

Las tres entradas comparten el mismo modelo base; la diferencia es el empaquetado (kit con motor y adaptador frente a pesos o adaptador por separado). No se dispone de datos de benchmarks ni de licencia de ninguno de los tres, por lo que no es posible una comparacion cuantitativa de calidad frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Licencia no disponible: sin licencia declarada no se puede asumir permiso de uso comercial ni redistribucion; hay que contactar con el autor antes de cualquier uso en produccion.
- Modelo abliterated: la eliminacion de la direccion de rechazo reduce los filtros de seguridad del modelo base, lo que incrementa el riesgo de generar contenido danino o inapropiado sin aviso. No es apto para aplicaciones de cara al publico sin una capa de moderacion propia.
- Riesgo de alucinacion: no hay benchmarks publicados que permitan estimar la tasa de alucinacion; al tratarse de una modificacion de pesos por ablacion, la degradacion de calidad respecto al modelo original no esta cuantificada.
- Proyecto de un solo autor con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario, mantenimiento continuo ni auditoria independiente del kit.
- Dependencia de Windows y CUDA 13: el kit esta disenado para Windows de 64 bits con controlador NVIDIA CUDA 13; no se documenta soporte para Linux, macOS ni GPU AMD.
- Consumo de recursos elevado: 90 GB de disco libre, 52,2 GB de descarga y 26,9-28,8 GiB de RAM de sistema, cerca del limite de una maquina de 32 GB.
- Validacion incompleta: el propio autor indica que la validacion completa en GPU del ajuste `--prefill` para Loop T2 con la version 0.1.94 estaba pendiente.
- Conflicto de puertos: el kit comparte el puerto 8194 con el kit IQ4 de la misma familia.
- Idiomas no declarados: no hay lista oficial de idiomas soportados ni evaluacion multilingue.
- El repositorio no contiene los pesos: solo la model card y capturas; la descarga de 52,2 GB se realiza mediante el instalador desde el repositorio de SC117.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA
- Pesos base SC117 (UD-Q6_K_XL): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/main/UD-Q6_K_XL
- Adaptador Strata Loop oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release ShaetherLm 1.7.0 (kits Windows): https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.7.0
- Guia del kit Windows: https://github.com/sebast242-creator/Qwen4-35B-Abliterated-Q6-Loop-Strata-for-Windows
- Release Strata 0.2.42 / Control 0.1.94: https://github.com/Niko1221/Strata/releases/tag/v0.2.42
