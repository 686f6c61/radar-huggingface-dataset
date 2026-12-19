# s1mply-parad0x1cal/Muse-Glimmer-30B-IDP-PDX

## Resumen

Muse-Glimmer-30B-IDP-PDX es una distribucion cuantizada y empaquetada del modelo multimodal meta-models/Muse-Glimmer-30B (y su variante assistant), publicada por el usuario s1mply-parad0x1cal. No es un modelo entrenado desde cero, sino un bundle de inferencia en formato propietario `.pdx v2` (IDP-Trellis) acompanado de un sidecar de vision `.pdxv v1` (PE_ViT), disenado para ejecutarse con el runtime paradox-inference >= 0.8.0.

El objetivo del paquete es permitir la inferencia multimodal (image-text-to-text) de un modelo de 30.000 millones de parametros en una unica GPU de 16 GB de VRAM. Lo consigue mediante una cuantizacion agresiva de 3,477 bits por peso (bpw) efectivos sobre 52 capas densas de trunk (GQA 8:1 con SwiGLU) mas un bloque drafter MTP_DFLASH_16 de 5 capas, y una arena estatica de 64K tokens con cache KV en Q8_0 que ocupa 12,59 GiB.

Su relevancia actual es practica: demuestra que es posible servir un modelo de 30B multimodal con contexto de 64K en hardware de consumo, con opciones de reparto entre GPU (la vision puede descargarse a una segunda GPU) y con fidelidad numerica verificada frente a BF16 (KL media de 0,034 nats y 92,24% de acuerdo top-1). El repositorio ocupa 14,0 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion GQA 8:1 y SwiGLU (52 capas de trunk) + drafter MTP_DFLASH_16 de 5 capas (block-diffusion) + sidecar de vision PE_ViT |
| Parametros totales | 30B (modelo base Muse-Glimmer-30B); tamano del bundle: 12.947.632.128 bytes (12,06 GiB) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 64K tokens (arena estatica de 13.522.272.256 bytes, 12,59 GiB, con cache KV Q8_0) |
| Tipos de cuantizacion | IDP-Trellis `.pdx v2` a 3,477 bpw efectivos; cache KV en Q8_0; auditoria FWHT-Q8; sidecar de vision PE_ViT `.pdxv v1` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdx v2` (bundle de runtime) y `.pdxv v1` (sidecar de vision); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un transformer denso de 30B parametros con atencion de query agrupada (GQA 8:1) y bloques SwiGLU, distribuido en 52 capas de trunk. Sobre esa base, el paquete IDP-PDX anade un drafter MTP_DFLASH_16 de 5 capas orientado a decodificacion especulativa por difusion de bloques (`--spec-k 4`), lo que permite generar varios tokens por paso de verificacion. La parte de vision se implementa como un sidecar independiente PE_ViT con `d_model = 6656` y un maximo de 4096 tokens por imagen, empaquetado en una arena estatica de 1,106 GiB.

La cuantizacion IDP-Trellis comprime el trunk y el drafter hasta 3,477 bpw efectivos, con una auditoria de desempaquetado y FWHT-Q8 que reporta 0 discrepancias en las 52 capas de trunk y las 5 capas del drafter (rel_rms <= 1e-5). La fidelidad frente a BF16 sobre una ventana sellada de 16.384 tokens es de KL media 0,034142 nats (0,034069 en hip/gfx1030), KL mediana 0,018981 nats, acuerdo top-1 del 92,24% y 0 flips de alta confianza (p > 0,90) sobre 6.139 casos. El sidecar de vision reporta cosine medio de 0,993629, cosine pooled de 0,999730 y KL multimodal media de 0,007799 nats.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 64K tokens.
- Razonamiento configurable mediante `reasoning_effort` con cuatro niveles: `low`, `medium`, `high` y `xhigh` (canales ATEM).
- Entrada multimodal image-text-to-text: imagenes de hasta 4096 tokens por imagen procesadas por el sidecar PE_ViT.
- Tool calling nativo mediante el token especial de tool call, con parseo integrado en el runtime.
- Decodificacion especulativa con drafter MTP_DFLASH_16 (`--spec-k 4`), que acelera la generacion greedy.
- Servido compatible con la API de OpenAI a traves de `paradox-run --serve`.
- Residencia multimodal en una sola GPU de 16 GB o reparto entre dos GPU (texto en una, vision en otra) con resultado bit-exacto (0 ULP BF16 de diferencia, 32/32 tokens greedy identicos).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con hasta 64K tokens de contexto e incorporar imagenes enviadas por el usuario (capturas, fotos de producto, documentos escaneados) gracias al sidecar PE_ViT con hasta 4096 tokens por imagen.
- Analisis de documentos con imagenes en equipos de consumo: al caber en 16 GB de VRAM, permite desplegar extraccion y resumen de informacion de capturas y PDFs renderizados en estaciones de trabajo con una RX 6900 XT o similar, sin necesidad de GPU de centro de datos.
- Asistentes de codigo con tool calling: el soporte nativo del token de tool call y los niveles de `reasoning_effort` permiten integrar el modelo en flujos de edicion de codigo donde el asistente invoca herramientas (busqueda, ejecucion de tests, lectura de ficheros) y ajusta el esfuerzo de razonamiento segun la tarea.
- Agentes multi-paso con contexto largo: la ventana de 64K tokens y la decodificacion especulativa con K=4 hacen viable mantener historiales largos de herramientas y observaciones en tareas de varios pasos, con throughput de 12,64 tok/s a contexto completo en RX 6900 XT.
- Servicio local compatible con OpenAI: `paradox-run --serve` expone un endpoint compatible con la API de OpenAI, lo que permite sustituir llamadas a la nube por inferencia local en entornos con requisitos de privacidad.
- Despliegue con offload de vision entre dos GPU: en equipos con dos tarjetas (por ejemplo, RX 6900 XT para texto y GTX 1070 FE para vision), el sidecar PE_ViT se descarga por un pipe binario persistente manteniendo el modelo de texto en 12,59 GiB y resultados bit-exactos.
- Evaluacion de fidelidad de cuantizacion: el paquete incluye manifiestos, SHA256SUMS y `paradox-probe --suite qualify --with-vision`, util para validar reproducibilidad y fidelidad numerica antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de throughput y energia en RX 6900 XT (hip/gfx1030) con `--spec-k 4` y cache KV Q8_0:

| Contexto | pp512 / pp2048 (tok/s) | K=0 greedy (tok/s) | Hot K=4 greedy (tok/s) | Hot K=4 (J/tok) |
| ---: | --- | ---: | ---: | ---: |
| 4.096 | 149,94 / 155,44 | 17,36 | 28,24 | 7,1786 |
| 32.768 | 64,14 / 65,14 | 9,66 | 13,59 | 14,3868 |
| 65.536 | 38,73 / 39,10 | 6,42 | 12,64 | 15,4188 |

Datos de fidelidad frente a BF16 (ventana sellada de 16.384 tokens): KL media 0,034142 nats, KL mediana 0,018981 nats, acuerdo top-1 del 92,24%, 0 flips de alta confianza sobre 6.139 casos, y 0 discrepancias en la auditoria de desempaquetado y FWHT-Q8.

## Requisitos de hardware

- VRAM para inferencia: 13,70 GiB combinados en modo same-GPU (12,59 GiB de arena de texto de 64K + 1,11 GiB de arena de vision), con 0 B de spill a GTT. El bundle de pesos ocupa 12,06 GiB.
- GPU recomendadas: el paquete esta cualificado en AMD RX 6900 XT (hip/gfx1030). El sidecar de vision se ha probado con offload a una GTX 1070 FE. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM en modo same-GPU; con dos GPU es posible mantener el texto en 12,59 GiB (una sola arena) y descargar la vision a una segunda tarjeta.
- Opciones de despliegue: exclusivamente el runtime paradox-inference >= 0.8.0 (`paradox-run --serve`), con verificacion mediante `paradox-probe v0.2.7`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.pdx`/`.pdxv` no es compatible con ellos.
- Latencia y throughput: en RX 6900 XT, 28,24 tok/s a 4K de contexto y 12,64 tok/s a 64K con K=4; prompt processing de 38,73 a 155,44 tok/s segun contexto y tamano de prompt.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (multimodales de ~30B con cuantizacion para 16 GB de VRAM).

## Limitaciones y advertencias

- Dependencia total del runtime propietario paradox-inference >= 0.8.0: los formatos `.pdx v2` y `.pdxv v1` no son consumibles por vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La cuantizacion a 3,477 bpw efectivos introduce una perdida medible frente a BF16 (KL media 0,034 nats, 92,24% de acuerdo top-1); aunque los flips de alta confianza son 0 en la ventana auditada, no hay garantia fuera de esa ventana.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia: es un paquete reciente sin validacion externa de la comunidad.
- Los benchmarks de calidad del modelo (razonamiento, codigo, matematicas, vision) no estan publicados en la informacion disponible, por lo que no se puede evaluar su rendimiento frente a alternativas.
- Los idiomas soportados no estan declarados; no se puede asumir cobertura multilingue.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- La licencia Apache-2.0 del modelo base y del runtime permite uso comercial, pero el modelo base incluye un USAGE_POLICY.md cuyas condiciones no se detallan en la informacion disponible y conviene revisar antes de produccion.
- El rendimiento medido corresponde a una unica plataforma (RX 6900 XT, hip/gfx1030) y a un contexto maximo de 64K; a contexto completo el throughput cae a 12,64 tok/s con K=4 y el coste energetico sube a 15,4188 J/tok.
- El sidecar de vision limita a 4096 tokens por imagen; imagenes de muy alta resolucion o documentos extensos pueden requerir preprocesado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Muse-Glimmer-30B-IDP-PDX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
