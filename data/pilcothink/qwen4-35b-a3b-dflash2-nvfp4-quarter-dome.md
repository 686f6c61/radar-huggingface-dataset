# Pilcothink/Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome

## Resumen

Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome es un checkpoint borrador (draft) para decodificacion especulativa, cuantizado en NVFP4 (W4A4), derivado del modelo `incoai/Qwen4-35B-A3B-DFlash2`. Lo publica el usuario Pilcothink y esta pensado para emparejarse con el modelo objetivo `Pilcothink/Qwen4-35B-A3B-NVFP4-Quarter-dome` en un flujo de inferencia con vLLM sobre una unica NVIDIA DGX Spark. No es un modelo autonomo: es el componente "draft" que acelera la generacion del modelo grande mediante el metodo de speculative decoding denominado `dflash`.

El checkpoint contiene 36 proyecciones lineales cuantizadas en NVFP4 W4A4 y una cabeza LM (LM head) dedicada tambien en NVFP4, con un payload en safetensors de unos 707 MB. El repositorio ocupa 0,7 GB y declara 395.158.784 parametros en el recuento de safetensors, un dato que conviene interpretar con cautela porque corresponde al borrador y no al modelo base completo (el nombre del modelo base sugiere una arquitectura MoE de 35B totales con 3B activos).

Su relevancia es practica: permite desplegar decodificacion especulativa con cuantizacion de 4 bits en hardware de una sola GPU de gama profesional, reduciendo el coste de memoria frente a un borrador en bfloat16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (checkpoint borrador para decodificacion especulativa DFlash2; modelo base descrito como MoE 35B-A3B en el nombre) |
| Parametros totales | 395.158.784 (recuento de safetensors del borrador); el modelo base se denomina 35B-A3B, aunque el dato exacto del base no esta disponible |
| Parametros activos | no disponible (el nombre del base indica "A3B", es decir, 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | hasta 1.048.576 tokens segun el ejemplo de servicio (`--max-model-len 1048576`); no es una especificacion formal del borrador |
| Tipos de cuantizacion | NVFP4 W4A4 (36 lineales de proyeccion del borrador y cabeza LM dedicada), formato compatible con ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con ModelOpt); payload de 707,09 MB |

## Arquitectura y entrenamiento

El artefacto es un checkpoint borrador para decodificacion especulativa del metodo `dflash` (DFlash2), que se usa junto a un modelo objetivo mayor. La model card no describe la arquitectura interna del borrador mas alla de indicar que contiene 36 proyecciones lineales cuantizadas en NVFP4 W4A4 y una cabeza LM dedicada, tambien NVFP4. La cuantizacion se realizo con una herramienta propia del autor ("Pilcothink PTQ exporter") construida sobre PyTorch, siguiendo el flujo de una conversion previa del autor (`Pilcothink/Raon-1-mini-dflash2-nvfp4`).

No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset), ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones arquitectonicas propias del borrador mas alla del esquema de cuantizacion y de su integracion con el motor de decodificacion especulativa de vLLM (metodo `dflash`, muestreo probabilistico del borrador y rechazo por bloques, segun la configuracion de ejemplo).

## Capacidades

- Aceleracion de inferencia: actua como borrador en decodificacion especulativa para el modelo objetivo `Qwen4-35B-A3B-NVFP4-Quarter-dome`, proponiendo tokens que el modelo grande verifica.
- Integracion con vLLM: la model card incluye una configuracion de servicio completa (`--speculative-config` con `method: dflash`, `num_speculative_tokens: 3`).
- Soporte de tool calling: la configuracion de ejemplo activa `--tool-call-parser qwen4` y `--enable-auto-tool-choice` en el servidor, lo que implica soporte del stack para function calling (atribuible al modelo objetivo, no al borrador).
- Soporte de razonamiento: el ejemplo activa `--reasoning-parser qwen4`, lo que sugiere un modo de razonamiento en el modelo servido (etiquetas think).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.
- No es un modelo para uso directo: no genera respuestas de forma autonoma sin el modelo objetivo.

## Casos de uso

- Despliegue de decodificacion especulativa en una DGX Spark: se descargan el borrador y el modelo objetivo en `~/AI/Model` y se sirve con la imagen `pilcothink/vllm_spark:0.35-qwen4-b12x-dflash2`, reduciendo la latencia de decodificacion frente a la generacion sin borrador.
- Servicio de chat con contexto largo: el ejemplo configura `--max-model-len 1048576`, lo que permite atender conversaciones multi-turno o documentos extensos con el modelo objetivo acelerado por este borrador.
- Asistentes con tool calling en produccion: la configuracion activa el parser de tool calls de Qwen4, adecuada para agentes que invocan APIs externas.
- Razonamiento multi-paso: con el parser de razonamiento activado, el par objetivo-borrador puede servir flujos de razonamiento estructurado con menor latencia.
- Evaluacion de cuantizacion NVFP4: util para comparar la calidad y la velocidad de un borrador en 4 bits frente a alternativas en bfloat16 en el mismo hardware.
- Prototipado en una sola GPU: al ocupar solo 0,7 GB el borrador, deja mas memoria disponible para el modelo objetivo, el KV cache y el offload, lo que facilita pruebas en equipos con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: payload de 707,09 MB en safetensors; en ejecucion anade overhead de runtime, por lo que conviene reservar algo mas de 1 GB.
- VRAM total del sistema: debe sumarse a la del modelo objetivo `Qwen4-35B-A3B-NVFP4-Quarter-dome`; la configuracion de ejemplo reserva 16 GB para KV cache (`--kv-cache-memory-bytes 16000000000`) y usa `--gpu-memory-utilization 0.85`.
- GPU recomendadas: NVIDIA DGX Spark (un unico dispositivo, segun la guia del autor); el ejemplo usa `--tensor-parallel-size 1`.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; la configuracion depende de la imagen `pilcothink/vllm_spark` y de los backends `b12x`.
- Opciones de despliegue: vLLM con la imagen Docker del autor; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ganancia depende del ratio de aceptacion del borrador y del numero de tokens especulativos (3 en el ejemplo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Uso |
|---|---|---|---|---|---|
| Pilcothink/Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome | 395 M (borrador) | no disponible (ejemplo: 1.048.576) | NVFP4 W4A4 | Apache 2.0 | Borrador de decodificacion especulativa |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | no disponible (checkpoint fuente) | no disponible | Borrador de decodificacion especulativa |
| Pilcothink/Raon-1-mini-dflash2-nvfp4 | no disponible | no disponible | NVFP4 | no disponible | Borrador de decodificacion especulativa (conversion previa del autor) |
| Pilcothink/Qwen4-35B-A3B-int4-AutoRound | no disponible | no disponible | INT4 AutoRound | no disponible | Modelo objetivo cuantizado alternativo |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `Qwen4-35B-A3B-NVFP4-Quarter-dome` y un stack de inferencia compatible con el metodo `dflash`.
- Dependencia de hardware y software muy especifica: la configuracion documentada asume DGX Spark, la imagen `pilcothink/vllm_spark:0.35-qwen4-b12x-dflash2` y backends `b12x`; no hay garantia de funcionamiento en otros entornos.
- Datos incompletos: no se publican idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks.
- Riesgo de alucinacion: heredado del modelo objetivo; el borrador no corrige este comportamiento, solo acelera la generacion.
- Sesgos: no documentados en la informacion disponible.
- Cuantizacion NVFP4: puede introducir perdida de calidad frente a bfloat16; no se aportan metricas de degradacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (vLLM, ModelOpt, imagen Docker) antes de desplegar en produccion.
- Fecha de publicacion inusual (diciembre de 2026 en los metadatos): tratar los datos con cautela y verificar contra la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome
- Modelo objetivo: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-NVFP4-Quarter-dome
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Conversion previa del autor: https://huggingface.co/Pilcothink/Raon-1-mini-dflash2-nvfp4
- Alternativa NVFP4: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-NVFP4-spark
- Alternativa INT4: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-int4-AutoRound
- Guia de servicio (GitHub): https://github.com/gpdev-Pilcothink/DGX_Spark_vllm_Dockerfile/tree/main/0.35/Qwen4-35B-A3B-NVFP4-Quarter-dome
- PyTorch: https://github.com/pytorch/pytorch
