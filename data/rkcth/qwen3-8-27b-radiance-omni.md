# rkcth/Qwen3.8-27B-Radiance-Omni

## Resumen

Qwen3.8-27B-Radiance-Omni es un paquete de cuantizacion de un solo archivo en formato propietario `.omni` (version v1.0) que empaqueta el modelo base Qwen/Qwen3.8-27B junto con el especulador z-lab/Qwen3.8-27B-DFlash2 y una torre de vision BF16 de 27 bloques. Lo publica el usuario rkcth dentro del ecosistema Radiance Omni v3.1.1, una herramienta derivada del proyecto upstream StillDeadcode/radiance, y su proposito es ofrecer pesos pre-cuantizados listos para ejecutar en GPUs de 16 GB y 32 GB con contexto largo, vision y decodificacion especulativa ya integrados.

Resuelve un problema muy concreto: ejecutar un modelo de 27.000 millones de parametros con entrada de imagen y texto en hardware de consumo (AMD RDNA4 como RX 9070 / RX 9070 XT y NVIDIA Blackwell como RTX 5070 Ti o RTX 5060 Ti de 16 GB) sin tener que montar manualmente cuantizacion, torre de vision y especulador. El repositorio agrupa dos ediciones: una de 13,37 GiB en EXL3 trellis a 3,50 bpw con curacion QAD que cabe en 12,07 GiB de VRAM, y otra de 28,77 GiB en IQ8R W8A8 con rotacion Hadamard y GPTQ int8 para GPUs de 32 GB.

La relevancia ahora es que el modelo se publico el 20 de diciembre de 2026 (actualizado el 23 de diciembre) con 0 descargas y 0 likes, asi que la disponibilidad publica de datos verificables es minima: la model card documenta velocidad y consumo de VRAM, pero no ofrece resultados de benchmarks de calidad ni ficha tecnica del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de vision BF16 de 27 bloques, integrada en el contenedor `.omni`; especulacion por difusion de bloques DFlash2 (`d=7`) |
| Parametros totales | 27B (denominacion del modelo base Qwen/Qwen3.8-27B; recuento exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K+ en 1x32 GB; 37K-63,6K en 16 GB con DFlash2 activo y 94K-167K con `--num-speculative-tokens 0`; 64K+ en `tp=2`; 45.056 tokens configurados en el ejemplo de lanzamiento en RX 9070 |
| Tipos de cuantizacion | EXL3 trellis 3,50 bpw con curacion QAD (edicion 16 GB); IQ8R W8A8 con rotacion Hadamard y GPTQ int8 (edicion 32 GB); KV cache auto `i4r` / `i6r` en RDNA4 y `i8` en Blackwell |
| Idiomas soportados | No disponible a nivel de modelo; la edicion 16 GB incluye perfiles `prose_en` y `prose_de` ademas de `auto` y `auto_uncensored` |
| Licencia | Apache-2.0 |
| Formato de pesos | `.omni` v1.0 / v3.1.1 (contenedor de un solo archivo; 13,37 GiB y 28,77 GiB) |

## Arquitectura y entrenamiento

El repositorio no contiene un entrenamiento nuevo, sino un empaquetado cuantizado de Qwen/Qwen3.8-27B. La arquitectura subyacente es un transformer de 27.000 millones de parametros al que se le acopla una torre de vision BF16 de 27 bloques que se declara integra (sin cuantizar), encapsulada por el runtime Radiance Omni. La edicion de 16 GB usa pesos EXL3 trellis a 3,50 bpw curados con QAD, derivados de Hero422/qwen3.8-27b-exl3-v3-rad v3.1-qad; la edicion de 32 GB usa IQ8R en modo W8A8 con rotacion Hadamard y GPTQ int8, derivada de StillDeadcode/qwen3.8-27b-iq8r-dflash.

La innovacion tecnica mas destacable es la decodificacion especulativa DFlash2 (`d=7`, difusion de bloques) embebida en el contenedor, que el autor reporta como responsable de pasar de 102 tok/s a c=1 y 259 tok/s a c=4 en GPUs de 16 GB. Ademas se integra HATS v3 con modo `auto` por defecto y `auto_uncensored` como opt-in por peticion, cuatro perfiles por peticion en la edicion de 16 GB (`auto`, `auto_uncensored`, `prose_en`, `prose_de`), y el modo `auto` enruta cada peticion a traves de 9 rutas de dominio y 8 expertos ajustados con un `think_exit` sensible al esfuerzo, lo que el autor cifra en una reduccion del 75 % de truncamientos en 16K. Tambien se documenta un conjunto de herramientas co-procesador offline `omni_5` (`omni_math`, `omni_sym`, `omni_lua`, `omni_kb_search`, `omni_kb_get`) accesible mediante `radiance-omni-proxy`. No se indican volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, porque el trabajo es de cuantizacion y no de preentrenamiento.

## Capacidades

- Generacion de texto y razonamiento en modo normal, con enrutado por dominio y 8 expertos ajustados en el perfil `auto`.
- Entrada de imagen y texto (`image-text-to-text`) mediante torre de vision BF16 de 27 bloques, lo que habilita descripcion de imagenes, VQA y extraccion de informacion visual.
- Decodificacion especulativa DFlash2 integrada que acelera la generacion sin cambiar los pesos objetivo.
- Modo de pensamiento controlado por esfuerzo mediante `think_exit` (etiquetas think) que reduce truncamientos en contextos de 16K.
- Perfiles de estilo y censura por peticion: `auto`, `auto_uncensored`, `prose_en`, `prose_de`.
- Soporte de tool calling indirecto a traves del proxy `omni_5` con herramientas de matematicas, simbolico, Lua y busqueda de conocimiento.
- Capacidad multilingue no documentada de forma explicita mas alla de los perfiles en ingles y aleman.
- Despliegue servido por API HTTP (puerto 8000) con parametros `max-model-len`, `max-num-seqs` y `max-num-batched-tokens`.

## Casos de uso

- Atencion al cliente con imagenes: el modelo acepta imagenes y texto y permite fijar contextos de 32K-45K en una unica GPU de 16 GB, suficiente para historiales de conversacion largos con capturas del cliente.
- Procesamiento de tickets con informacion visual en back-office: con `--max-num-seqs 4` y 259 tok/s a concurrencia 4, un unico nodo de 16 GB puede atender picos de clasificacion y resumen de incidencias con adjuntos.
- Asistentes de programacion con razonamiento extendido: el modo `auto` con `think_exit` y enrutado por dominio contiene los truncamientos a 16K, util en agentes que alternan razonamiento largo y respuestas cortas.
- Despliegue en escritorios y estaciones de trabajo de desarrolladores: la edicion de 13,37 GiB cabe en 12,07 GiB de VRAM en RTX 5070 Ti, RTX 5060 Ti 16 GB, RX 9070 y RX 9070 XT, lo que permite inferencia local con vision sin servidores dedicados.
- Servicios multilingues en ingles y aleman: los perfiles `prose_en` y `prose_de` permiten forzar estilo y registro por peticion sin reentrenar pesos, adecuado para generacion de contenidos en esos dos idiomas.
- Razonamiento matematico y simbolico asistido por herramientas: el proxy `omni_5` expone `omni_math`, `omni_sym`, `omni_lua`, `omni_kb_search` y `omni_kb_get`, util para agentes que necesitan calculo determinista y recuperacion documental junto al modelo.
- Servicio en GPUs de 32 GB con contextos muy largos: la edicion IQ8R ocupa 26,5 GiB de VRAM con 2,4 GiB de embeddings en RAM y soporta 64K-128K de contexto, apta para analisis de documentos extensos o repositorios completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Solo se aportan metricas de rendimiento de inferencia medidas por el autor:

| Metrica | 16 GB EXL3-QAD | 32 GB IQ8R |
|---|---|---|
| Tamano del contenedor | 13,37 GiB | 28,77 GiB |
| VRAM con DFlash2 | 12,07 GiB | 26,5 GiB (+ 2,4 GiB de embeddings en RAM) |
| Throughput c=1 | 102 tok/s | No disponible |
| Throughput c=4 | 259 tok/s | No disponible |
| Throughput en 32 GB | 163-187 tok/s | No disponible |
| Contexto con DFlash2 | 37K-63,6K (16 GB) | 64K+ (`tp=2`) |
| Contexto sin especulacion | 94K-167K (16 GB) | 128K+ (32 GB) |
| Arena de activaciones | 536-592 MiB con `max-num-batched-tokens 512` (reduccion de 7,5x desde 4,35 GiB) | No disponible |

## Requisitos de hardware

- 16 GB de VRAM: `qwen3.8-27b-exl3-3.50bpw-16gb-v1.omni` usa 12,07 GiB con DFlash2 activado, dejando 1,6-1,8 GiB para contexto de 37K-63,6K. En NVIDIA Blackwell de 16 GB conviene pasar `--max-model-len 16384` o `--num-speculative-tokens 0` si el compositor de escritorio consume VRAM.
- 32 GB de VRAM: la edicion IQ8R requiere 26,5 GiB mas 2,4 GiB de embeddings en RAM en configuracion `tp=1`; en `tp=2` sobre 2x32 GB se reparte a 14,4 GiB por tarjeta con 64K+ de contexto. La edicion EXL3 a 3,50 bpw tambien escala a 32 GB con 163-187 tok/s y 128K+ de contexto.
- GPUs verificadas por el autor: AMD RDNA4 (RX 9070, RX 9070 XT) y NVIDIA Blackwell de escritorio (RTX 5070 Ti, RTX 5060 Ti 16 GB). A100, H100 y RTX 4090 no se mencionan en la documentacion.
- Ajustes obligatorios en 16 GB: `--max-num-batched-tokens 512`, `--max-num-seqs 2` (o 4), `--embedding-placement ram` y `--vision-tower-placement ram`.
- Opciones de despliegue: imagenes de contenedor `ghcr.io/rkcth/radiance-omni:v3.1.1` y `ghcr.io/rkcth/radiance-omni:blackwell-v3.1.1`, servidor HTTP en el puerto 8000, fichero de configuracion YAML con `max-model-len` y `max-num-seqs`, y proxy opcional `radiance-omni-proxy` en el puerto 8003. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 102 tok/s a concurrencia 1 y 259 tok/s a concurrencia 4 en 16 GB; 163-187 tok/s en 32 GB (edicion EXL3). No se publican cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rkcth/Qwen3.8-27B-Radiance-Omni (16 GB) | 27B | 37K-63,6K con DFlash2; 94K-167K sin especulacion | `.omni` v3.1.1, EXL3 3,50 bpw QAD + vision BF16 | Apache-2.0 | Publico en Hugging Face, 0 descargas, 0 likes |
| rkcth/Qwen3.8-27B-Radiance-Omni (32 GB) | 27B | 64K+ en `tp=2`; 128K+ en 32 GB | `.omni` v3.1.1, IQ8R W8A8 Hadamard + GPTQ int8 + vision BF16 | Apache-2.0 | Publico en Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible en la informacion | Pesos originales sin cuantizar; formato no disponible | No disponible | Referenciado como base_model |
| z-lab/Qwen3.8-27B-DFlash2 (especulador) | No disponible | No disponible | Modulo especulativo DFlash2 | No disponible | Referenciado como base_model |
| Hero422/qwen3.8-27b-exl3-v3-rad | 27B | No disponible | EXL3 v3.1-qad a 3,50 bpw | No disponible | Origen de la edicion de 16 GB |
| StillDeadcode/qwen3.8-27b-iq8r-dflash | 27B | No disponible | IQ8R W8A8 + DFlash | No disponible | Origen de la edicion de 32 GB |

## Limitaciones y advertencias

- Rendimiento de calidad sin verificar: no hay benchmarks de MMLU, HumanEval, GSM8K ni evaluaciones de vision en la informacion disponible, por lo que no se puede contrastar la perdida de calidad de las cuantizaciones de 3,50 bpw y 8 bits frente al modelo base.
- Reputacion y trazabilidad nulas: 0 descargas y 0 likes en el momento de la consulta, empaquetado por un autor individual y con runtime derivado de un proyecto alojado en Codeberg; sin auditoria externa conocida.
- Riesgo de alucinacion no medido: al no haber evaluaciones publicadas no se puede estimar la tasa de alucinacion, especialmente con perfiles `auto_uncensored` o con la torre de vision activa.
- Dependencia de un formato propietario: `.omni` v1.0 exige el runtime Radiance Omni v3.1.1 y sus imagenes Docker; no se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI, lo que dificulta migrar a otro stack.
- Contexto muy dependiente del modo: activar DFlash2 en 16 GB reduce la ventana real a 37K-63,6K; para pasar de 94K hay que desactivar la especulacion con `--num-speculative-tokens 0` y asumir perdida de rendimiento.
- Presion de VRAM fragil en 16 GB: solo quedan 1,6-1,8 GiB para contexto y la arena de activaciones debe mantenerse en 536-592 MiB, por lo que aplicaciones graficas concurrentes o batching mayor pueden provocar errores; el propio autor recomienda capear el contexto en Blackwell de 16 GB.
- Seleccion de KV cache automatica: RDNA4 usa `i4r` o `i6r` segun VRAM, mientras que Blackwell cae a `i8`; esta cuantizacion adicional del KV cache puede afectar la calidad en contextos muy largos y no esta cuantificada.
- Idiomas no documentados a nivel de modelo: la ficha no lista los idiomas soportados por Qwen3.8-27B, solo perfiles de estilo en ingles y aleman; no se garantiza cobertura del castellano.
- Perfil `auto_uncensored`: al ser una opcion que relaja los filtros por peticion, requiere controles propios en produccion para mitigar contenido no deseado.
- Licencia: Apache-2.0 es permisiva para uso comercial, pero no cubre los modelos de origen cuyas licencias no se detallan en la informacion disponible (`Hero422/...`, `StillDeadcode/...`, `z-lab/...`) y conviene revisarlas antes de un despliegue comercial.
- Madurez: el repositorio se creo el 20 de diciembre de 2026 y se actualizo el 23 de diciembre, por lo que la documentacion y los ficheros pueden cambiar con frecuencia.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Qwen3.8-27B-Radiance-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Especulador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Origen de la edicion de 16 GB: https://huggingface.co/Hero422/qwen3.8-27b-exl3-v3-rad
- Origen de la edicion de 32 GB: https://huggingface.co/StillDeadcode/qwen3.8-27b-iq8r-dflash
- Repositorio Radiance Omni: https://github.com/rkcth/radiance-omni
- Repositorio upstream Radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker 16 GB: ghcr.io/rkcth/radiance-omni:v3.1.1
- Imagen Docker Blackwell: ghcr.io/rkcth/radiance-omni:blackwell-v3.1.1
