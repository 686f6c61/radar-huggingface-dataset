# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA

## Resumen

Suzette es un paquete de inferencia local para Windows que empaqueta una variante cuantizada en UD-Q6_K_XL del modelo Qwen4-35B-A3B abliterado de SC117, junto con el adaptador Strata Loop y el motor Strata (0.2.37) con backend CUDA 13. Lo publica el usuario sebast242 en Hugging Face y se distribuye como kit de la familia ShaetherLm, separado de la aplicacion ShaetherLm. El repositorio es unicamente la model card: no duplica los pesos originales, que se descargan durante la instalacion.

El modelo base es un Qwen4-35B-A3B, es decir, un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, en una version "abliterated" (sin los mecanismos de rechazo aprendidos en el ajuste de alineamiento). La cuantizacion Q6_K_XL es la opcion de mayor precision de la familia del kit, por encima de IQ4 y Q5, a cambio de mas disco y mas memoria. El kit anade un adaptador Loop de Strata y un modo de razonamiento "Loop x2" con decodificacion especulativa automatica, pensado para ejecutarse en una GPU de consumo con 16 GB de VRAM.

Su relevancia ahora es practica: permite ejecutar un MoE de 35B en una RTX 5070 Ti con 16 GB de VRAM y 32 GB de RAM, con velocidades observadas de 50-60 tok/s en generacion y 180-220 tok/s de lectura de prompt, y expone una API local compatible con OpenAI en http://127.0.0.1:8194/v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture-of-experts (MoE), segun la nomenclatura A3B del modelo base; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B por token (inferido de la nomenclatura A3B) |
| Longitud de contexto | 8.192 tokens como contexto inicial por defecto del kit; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF UD-Q6_K_XL (la variante de mayor precision del kit; la familia incluye tambien IQ4 y Q5) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (shards, 52,2 GB en total) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4-35B-A3B, un transformer con mezcla de expertos de 35.000 millones de parametros totales y unos 3.000 millones activos por token. La variante de SC117 esta "abliterated": se ha modificado el modelo para eliminar la direccion de rechazo aprendida durante el ajuste de alineamiento, de modo que el modelo no se niega a responder por defecto. Sobre esa base, el repositorio aplica el adaptador Strata Loop oficial (strata-engine/Qwen4-35B-A3B-Strata), que habilita el modo de razonamiento Loop x2.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable del kit es el motor Strata con backend CUDA 13 y decodificacion especulativa: ofrece tres modos de drafting (Auto, DFlash 2 y MTP) y el modo Auto es el predeterminado por dar la mejor velocidad de generacion en las pruebas del autor. La cuantizacion UD-Q6_K_XL es una cuantizacion dinamica de 6 bits en formato K, con mezcla de precisiones por tensor.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento Loop x2.
- Decodificacion especulativa con tres modos de drafting seleccionables (Auto, DFlash 2, MTP).
- Servidor de API local compatible con OpenAI en http://127.0.0.1:8194/v1, con identificador de modelo qwen4-35b-a3b-aether-abliterated-ud-q6_k_xl.
- Integracion con ShaetherLm mediante perfil JSON generado por el instalador.
- Comportamiento sin rechazo por defecto (variante abliterated).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, uso de agentes, vision, audio y matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de programacion en estacion de trabajo: el kit expone una API compatible con OpenAI en localhost, por lo que puede conectarse a extensiones de editor o scripts propios sin enviar codigo a la nube; los 8.192 tokens de contexto inicial cubren la mayoria de archivos y diffs.
- Procesamiento por lotes de texto en local: con 50-60 tok/s de generacion observados en una RTX 5070 Ti, es viable resumir, clasificar o reescribir documentos en lotes nocturnos sin coste por token.
- Razonamiento multi-paso con Loop x2: el adaptador Strata Loop y el modo de razonamiento Loop x2 estan pensados para tareas que requieren varios pasos intermedios antes de la respuesta final.
- Experimentacion con modelos abliterated: investigadores que estudian el efecto de eliminar el rechazo en modelos alineados pueden usar esta variante Q6, la de mayor fidelidad numerica del kit, para comparar con IQ4 y Q5.
- Despliegue de un MoE de 35B en hardware de consumo: el kit esta disenado para caber en 16 GB de VRAM con 32 GB de RAM, lo que permite probar arquitecturas MoE grandes sin GPU de datacenter.
- Evaluacion de decodificacion especulativa: los tres modos de drafting (Auto, DFlash 2, MTP) permiten medir el impacto de cada estrategia en latencia y throughput sobre el mismo modelo y hardware.
- Integracion en pipelines con cliente OpenAI: cualquier herramienta que acepte una base URL personalizada puede apuntar a http://127.0.0.1:8194/v1 y usar el modelo como backend local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones locales de velocidad en una GeForce RTX 5070 Ti con 16 GB de VRAM y 32 GB de RAM, que no constituyen un benchmark estandarizado:

| Metrica | Valor observado |
|---|---|
| Generacion, modo Auto | 50-60 tok/s |
| Generacion, DFlash 2 | ~20 tok/s |
| Generacion, MTP | ~10 tok/s |
| Lectura de prompt | 180-220 tok/s |

## Requisitos de hardware

- VRAM: el kit esta probado en una GPU de 16 GB de VRAM (RTX 5070 Ti) con 32 GB de RAM del sistema; los pesos Q6_K_XL suman 52,2 GB en disco, por lo que parte del modelo reside en RAM del sistema.
- Disco: al menos 90 GB libres en una unidad SSD escribible para extraer el kit y descargar los shards.
- GPU recomendadas: RTX 5070 Ti (16 GB) es la configuracion reportada por el autor; no hay datos para A100, H100 u otras GPU.
- GPU de consumo: si, cabe en una RTX 5070 Ti de 16 GB; no hay informacion sobre modelos con menos VRAM.
- Sistema operativo: Windows de 64 bits con driver NVIDIA compatible con CUDA 13.
- Despliegue: motor Strata 0.2.37 con Control 0.1.89 y motor CUDA 13 q4-lite 0.1.89; instalacion mediante INSTALL.cmd y arranque con START.cmd o desde ShaetherLm (Settings, Connection, Strata).
- Latencia y throughput: 50-60 tok/s de generacion en modo Auto y 180-220 tok/s de lectura de prompt, segun mediciones locales del autor.
- Puerto: 8194 por defecto, compartido con el kit IQ4, que debe cerrarse antes de arrancar este.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suzette (este kit, Q6_K_XL) | 35B totales / ~3B activos | 8.192 tokens iniciales en el kit | 50-60 tok/s en RTX 5070 Ti (medicion local) | No disponible | Kit Windows en GitHub, pesos en SC117 |
| Kit IQ4 de la misma familia | 35B totales / ~3B activos | No disponible | No disponible; el autor indica que Q6 necesita mas disco y memoria que IQ4 y Q5 | No disponible | Misma release de ShaetherLm |
| Kit Q5 de la misma familia | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Misma release de ShaetherLm |
| Qwen4-35B-A3B-abliterated-UD-GGUF (SC117) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Hugging Face, carpeta UD-Q6_K_XL |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: es solo la model card; los 52,2 GB de shards GGUF se descargan durante la instalacion desde SC117.
- La variante abliterated elimina el rechazo aprendido, por lo que el modelo puede producir contenido que un modelo alineado rechazaria; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas soportados no disponibles.
- El contexto inicial del kit es de 8.192 tokens; el contexto maximo real del modelo base no se especifica.
- Las cifras de velocidad son observaciones locales del autor en un hardware concreto, no un benchmark estandarizado ni una garantia.
- Requiere Windows de 64 bits, driver NVIDIA con CUDA 13 y al menos 90 GB libres en SSD.
- El kit IQ4 y este kit comparten el puerto 8194; hay que cerrar el servidor IQ4 antes de arrancar este.
- La instalacion y el arranque se hacen con scripts .cmd (INSTALL.cmd, START.cmd) que descargan y verifican los shards; conviene comprobar el SHA-256 publicado en la release.
- El modelo base es de tipo MoE con unos 3B parametros activos; el rendimiento por token es bueno, pero la calidad no es equiparable a la de un modelo denso de 35B.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA
- Release de ShaetherLm 1.6.3 (kits de Windows): https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.6.3
- Guia del kit para Windows: https://github.com/sebast242-creator/Qwen4-35B-Abliterated-Q6-Loop-Strata-for-Windows
- Pesos UD-Q6_K_XL de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/main/UD-Q6_K_XL
- Adaptador Strata Loop oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Strata 0.2.37: https://github.com/Niko1221/Strata/releases/tag/v0.2.37
