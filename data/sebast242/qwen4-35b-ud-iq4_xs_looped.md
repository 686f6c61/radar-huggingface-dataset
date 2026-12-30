# sebast242/Qwen4-35b-ud-iq4_xs_Looped

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un kit de despliegue reproducible sobre el modelo base Qwen/Qwen4-35B-A3B. Se apoya en la cuantizacion oficial de Unsloth (UD-IQ4_XS) de los pesos GGUF del Qwen4 35B-A3B y anade un adaptador denominado Strata Loop que aplica tres pasadas recurrentes con razonamiento activado (una sola pasada si el razonamiento se desactiva). El autor, sebast242, empaqueta todo para ejecucion local en Windows con CUDA 13 mediante el runtime Strata y el cliente ShaetherLm.

Qwen4-35B-A3B es un modelo de arquitectura Mixture-of-Experts de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que permite inferencia local en GPUs de consumo cuando los pesos se cuantizan a 4 bits. El paquete completo de pesos GGUF ocupa 32,0 GB (29,8 GiB) en dos shards y la configuracion de referencia del mantenedor usa una RTX 5070 Ti con 16 GB de VRAM, 32 GB de RAM y ventana de contexto de 133K tokens, reportando unos 60 tokens/s en modo de tres pasadas.

La relevancia de este kit es practica: elimina la friccion de configurar un MoE de 35B en local y ofrece un endpoint compatible con la API de OpenAI en http://127.0.0.1:8185/v1. No obstante, conviene subrayar que el modelo no es un fine-tune independiente ni un modelo original: cualquier evaluacion de calidad debe referirse a Qwen4-35B-A3B y al efecto del adaptador Loop, cuyo impacto no esta documentado con benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) segun Qwen4-35B-A3B; adaptador Strata Loop con 3 pasadas recurrentes |
| Parametros totales | 35B (heredado del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (heredado del sufijo A3B del modelo base) |
| Longitud de contexto | 133K configurados por el mantenedor; 121.856 tokens (119K) en el perfil v1.0 del kit |
| Tipos de cuantizacion | IQ4_XS (Unsloth UD-IQ4_XS, revision 85a51187d937d87d799be9a10fa30732ee31432c); pesos en ~32,0 GB / 29,8 GiB en dos shards GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y adaptador Loop); Strata bajo MIT; ShaetherLm con licencia propia |
| Formato de pesos | GGUF (shards IQ4_XS) + adaptador Qwen4-35B-A3B-Loop.safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de 35B parametros totales y 3B activos por token. No se ha publicado en la informacion disponible informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El repositorio no aporta ningun entrenamiento adicional del modelo base: las unicas modificaciones son la cuantizacion a IQ4_XS realizada por Unsloth y la aplicacion del adaptador Loop.

El adaptador Strata Loop (Qwen4-35B-A3B-Loop.safetensors, revision e41f3637798568c4e0f7844bf14c217bbbe0f69e) introduce un mecanismo de tres pasadas recurrentes sobre el modelo con razonamiento habilitado; cuando el razonamiento se desactiva, el kit ejecuta una unica pasada. El runtime que materializa este comportamiento es el motor CUDA q4-lite 0.1.74 incluido en Strata 0.2.26, junto con Strata Terminal 0.2.28 y Control 0.1.75.0. No se documenta el metodo exacto de fusion del adaptador ni si se aplica en el espacio de atencion, MLP o en los estados recurrentes, por lo que el impacto real sobre la calidad frente al modelo base es desconocido.

## Capacidades

- Generacion de texto: el pipeline declarado en el repositorio es text-generation, servido a traves de un endpoint local compatible con la API de OpenAI.
- Modo de razonamiento: el kit diferencia entre peticiones con razonamiento activado (tres pasadas con el adaptador Loop) y desactivado (una sola pasada).
- Contexto largo: el perfil de referencia admite 133K tokens, adecuado para documentos extensos o conversaciones multi-turno largas.
- Despliegue local en Windows: instalador automatizado (INSTALL.cmd) con verificacion de tamanos y SHA-256 de cada componente descargado.
- Integracion con clientes: conecta con ShaetherLm 1.8.0 mediante el perfil qwen4-iq4-xs-loop.json y sirve en http://127.0.0.1:8185/v1 con el ID de modelo qwen4-35b-a3b-ud-iq4_xs.
- Ejecucion en GPU de consumo: el mantenedor lo ejecuta en una RTX 5070 Ti de 16 GB de VRAM con 32 GB de RAM.
- Capacidades del modelo base Qwen4 (codigo, matematicas, tool calling, agentes): no disponibles en la informacion proporcionada para este repositorio; dependen del modelo base Qwen/Qwen4-35B-A3B.

## Casos de uso

- Asistente local de programacion en Windows: el kit levanta un servidor compatible con OpenAI en 127.0.0.1:8185 y expone el modelo con 133K de contexto, de modo que un editor o IDE pueda consultarlo para autocompletar, explicar codigo o refactorizar sin enviar datos a la nube.
- Analisis de documentos largos offline: con 133K tokens de ventana y pesos cuantizados a 4 bits, el modelo cabe en una RTX 5070 Ti de 16 GB y puede procesar contratos, informes o bases de codigo completas en local.
- Razonamiento multi-paso con el adaptador Loop: para tareas donde un unico pase resulta insuficiente (depuracion logica, problemas matematicos encadenados), el kit permite seleccionar 2 o 3 pasadas desde START-OPTIONS.cmd y habilitar presupuestos de razonamiento.
- Integracion en pipelines de pruebas mediante API local: el endpoint /v1 permite lanzar evaluaciones automatizadas de prompts y respuestas con curl o clientes Python sin coste de tokens y sin dependencia de red.
- Prototipado de agentes con funcion calling: cualquier framework compatible con la API de OpenAI puede apuntar a http://127.0.0.1:8185/v1 y usar qwen4-35b-a3b-ud-iq4_xs como modelo, siempre que el modelo base Qwen4-35B-A3B soporte tool calling (no confirmado en este repositorio).
- Comparativa experimental del efecto Loop: investigadores que quieran medir el efecto de las pasadas recurrentes pueden lanzar el kit con 1, 2 y 3 pasadas desde START-OPTIONS.cmd y comparar calidad frente al modelo base Qwen4-35B-A3B sin cuantizar.
- Uso educativo y reproduccion: el instalador verifica SHA-256 de pesos, adaptador y runtime, lo que facilita reproducir exactamente el entorno en laboratorios docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es una observacion local del mantenedor: aproximadamente 60 tokens/s en una RTX 5070 Ti con 16 GB de VRAM, 32 GB de RAM y una configuracion de tres pasadas; el propio autor advierte que no es un benchmark estandarizado y que el tiempo total depende del arranque, el procesamiento del prompt, la reutilizacion de cache y el hardware.

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de generacion | ~60 tokens/s | RTX 5070 Ti 16 GB, 32 GB RAM, 3 pasadas con razonamiento |
| MMLU / HumanEval / GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: entre 8 y 12 GB para inferencia con IQ4_XS segun offload parcial; 16 GB recomendados para cargar los 29,8 GiB de pesos con cache y ventana amplia.
- GPU recomendadas: NVIDIA con CUDA 13 (el kit usa el motor CUDA 13 q4-lite 0.1.74). Configuracion de referencia RTX 5070 Ti 16 GB. Para contextos de 133K estables se recomienda 16 GB o mas; GPU de 24 GB (RTX 4090) o profesional (A100, H100) ofrecen mayor margen.
- Cabe en GPU de consumo si se dispone de al menos 16 GB de VRAM (RTX 5070 Ti, RTX 4080/4090, RTX 5090); en GPUs de 8-12 GB solo con offload parcial a RAM, lo que reduce velocidad.
- RAM y disco: 32 GB de RAM y SSD con unos 60 GB libres para una instalacion limpia (los shards GGUF ocupan 32,0 GB / 29,8 GiB).
- Opciones de despliegue: stack Strata 0.2.26/0.2.28 (Terminal, Control y motor CUDA q4-lite) en Windows de 64 bits, mas cliente ShaetherLm 1.8.0. Los pesos GGUF IQ4_XS de Unsloth son compatibles en teoria con llama.cpp u otros runtimes GGUF, pero el adaptador Loop solo se aplica a traves de Strata.
- Latencia y throughput: ~60 tokens/s reportados por el mantenedor; latencia de arranque y de procesamiento de prompt no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sebast242/Qwen4-35b-ud-iq4_xs_Looped | 35B MoE (3B activos), IQ4_XS | 133K (perfil v1.0: 119K) | ~60 tokens/s en RTX 5070 Ti; sin benchmarks | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B MoE (3B activos), IQ4_XS | no disponible | no disponible | Apache 2.0 segun el modelo base | Hugging Face |
| sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA | 35B MoE (3B activos), IQ4_XS, variante abliterated | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Este repositorio es un kit de despliegue, no un modelo nuevo ni un fine-tune independiente: los pesos son los de Qwen4-35B-A3B cuantizados por Unsloth y el adaptador Loop no tiene evaluacion publica de calidad.
- Las capacidades del modelo base (idiomas, tool calling, agentes, vision) no estan documentadas en este repositorio y dependen completamente de Qwen/Qwen4-35B-A3B.
- La cuantizacion IQ4_XS introduce perdida de precision frente a pesos en bf16; su efecto en tareas de razonamiento o codigo no ha sido medido aqui.
- El paquete esta disenado exclusivamente para Windows de 64 bits con controladores CUDA 13; no se contempla Linux, macOS ni CPU.
- Requiere ~60 GB de espacio en disco para la instalacion completa y 32 GB de RAM.
- La velocidad reportada (~60 tokens/s) es una observacion no estandarizada y puede variar ampliamente con la longitud del prompt, la ventana configurada y el cache.
- El kit incluye un instalador que descarga binarios y ejecuta codigo en local; conviene revisar y verificar los SHA-256 publicados antes de ejecutarlo.
- El cliente ShaetherLm tiene licencia propia (la model card indica "licencia propia", sin detallar terminos), mientras que los pesos y el adaptador Loop son Apache 2.0 y Strata es MIT.
- No se ofrece soporte de idiomas declarado ni garantias de sesgo o alucinacion; se recomienda validacion humana en casos de produccion.
- Con 0 descargas y 2 likes, el repositorio no tiene adopcion publica que permita verificar su funcionamiento en otras configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebast242/Qwen4-35b-ud-iq4_xs_Looped
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos cuantizados Unsloth UD-IQ4_XS: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ4_XS
- Adaptador Loop: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/blob/e41f3637798568c4e0f7844bf14c217bbbe0f69e/Qwen4-35B-A3B-Loop.safetensors
- Variante abliterated Loop: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA
- ShaetherLm 1.8.0: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.8.0
- Demo ShaetherLm en Spaces: https://huggingface.co/spaces/sebast242/ShaetherLm
- Strata 0.2.26 (motor CUDA): https://github.com/Niko1221/Strata/releases/tag/v0.2.26
- Strata 0.2.28 (Terminal y Control): https://github.com/Niko1221/Strata/releases/tag/v0.2.28
