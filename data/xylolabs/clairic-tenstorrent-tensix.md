# Xylolabs/clairic-Tenstorrent-Tensix

## Resumen

Xylolabs/clairic-Tenstorrent-Tensix es una cuantizacion del modelo base Cloudflare/clairic publicada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (familias Wormhole y Blackhole). El paquete no contiene pesos en formatos convencionales de GPU (safetensors/GGUF), sino tiles empaquetados de Tensix en la carpeta `bfp4-packed/`, con un total de 22.4 GB. El problema que resuelve es habilitar la inferencia del modelo clairic sobre hardware Tenstorrent mediante el stack tt-metal/ttnn, evitando la dependencia de GPUs NVIDIA o AMD.

La cuantizacion emplea block-floating-point: MLP en `bfloat4_b`, atencion en `bfloat8_b` y normas y embeddings en `bf16`. Frente a los pesos BF16 del modelo base, la version empaquetada reporta una divergencia media de KL de 0.02552 y una coincidencia Top-1 del 93.65%, segun la model card. No se especifican en la informacion disponible el numero de parametros ni la longitud de contexto del modelo subyacente Cloudflare/clairic.

La relevancia practica es la ejecucion en aceleradores de Tenstorrent con metricas de rendimiento publicadas: en Blackhole p300c a batch 1, la variante de 4 chips alcanza 2.095,03 tok/s en prefill pp512 y 45,52 tok/s en decode tg128, con 267,7 W de consumo y 5,529 J/token. El paquete se distribuye bajo Apache 2.0, igual que el modelo base, y se creo el 3 de diciembre de 2026, con actualizacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Cloudflare/clairic; pesos reempaquetados como tiles Tensix. Detalles arquitectonicos del base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point (BFP4): MLP en bfloat4_b, atencion en bfloat8_b, normas y embeddings en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); el repositorio incluye ficheros safetensors entre sus artefactos; se puede desempaquetar a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de Cloudflare/clairic (.base_model_relation: quantized). No se dispone en la informacion proporcionada de datos sobre la arquitectura interna del base (tipo de atencion, capas, dimensiones), volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF, DPO u otras tecnicas de ajuste. La informacion disponible se limita a la cuantizacion y al empaquetado para hardware Tensix.

La innovacion tecnica destacada es el esquema de cuantizacion block-floating-point orientado a los datapaths de Tensix: se cuantiza de forma agresiva (4 bits en bloque para las matrices MLP) mientras se mantiene mayor precision en atencion (8 bits) y en normas y embeddings (BF16). El empaquetado produce tiles nativos que consumen directamente tt-metal/ttnn, con kernels en tensix-kernels y un runner en tensix-runner. La model card indica que la decodificacion greedy-32 coincide con transformers (32/32) y que la PCC por capa es >= 0.999993 en configuraciones de 1, 2 y 4 chips.

## Capacidades

- Generacion de texto autoregresiva, segun pipeline_tag `text-generation`.
- Inferencia sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante tt-metal/ttnn.
- Modo greedy de decodificacion con trazado (plain traced decode) y soporte de decodificacion MTP desactivada en los benchmarks publicados.
- Capacidad de desempaquetado a BF16 para auditar o reutilizar los pesos con tensix-bfp-gptq.
- Razonamiento, codigo, matematicas, tool calling, agentes, vision, audio y capacidades multilingues: no disponibles en la informacion proporcionada; dependen de las capacidades del modelo base Cloudflare/clairic, no detalladas en la model card.

## Casos de uso

- Inferencia de texto en servidores con NPU Tenstorrent Blackhole: el paquete se ejecuta directamente con tensix-runner sobre TT-QuietBox 2 con 1, 2 o 4 chips, alcanzando entre 17,91 y 45,52 tok/s en decode tg128 a batch 1, lo que permite desplegar generacion de texto sin GPUs NVIDIA.
- Escalado horizontal en nodos multi-chip: con 4 chips Blackhole se obtiene 2.095,03 tok/s en prefill pp512 y 48,41 tok/s de decode sostenido, util para servicios de generacion con latencia controlada y consumo de 267,7 W.
- Evaluacion comparativa de cuantizacion: al publicarse KL medio de 0.02552 y Top-1 del 93.65% frente a BF16, sirve para estudios de degradacion de precision en cuantizacion block-floating-point de 4 bits en MLP.
- Prototipado de pipelines con tt-metal/ttnn: los tiles empaquetados y los kernels permiten integrar el modelo en aplicaciones personalizadas sobre TT-NN 0.83.0 sin partir de pesos sin cuantizar.
- Auditoria y desempaquetado a BF16: la herramienta tensix-bfp-gptq permite recuperar una version BF16 para validar salidas frente a referencia o para transferir pesos a otros entornos.
- Despliegue de bajo consumo energetico: con 4,132 J/token en 1 chip y 77,5 W, el modelo es adecuado para entornos con restricciones de potencia donde el throughput por vatio es el criterio principal.
- Pruebas de regresion numerica en CI de kernels: la coincidencia greedy-32 (32/32) y la PCC >= 0.999993 por capa permiten usar el modelo como caso de test reproducible en desarrollos de kernels Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decode trazado simple con MTP desactivado, tensix-runner del 15-12-2026 (1 chip) y 17-12-2026 (2 y 4 chips), tensix-kernels del 14-12-2026 sobre TT-NN 0.83.0:

| Folder | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 967,24 | 17,91 | 17,64 | 18,75 | 77,5 | 4,132 |
| `bfp4-packed/` | 2 | 1.420,54 | 28,45 | 28,08 | 29,82 | 144,9 | 4,858 |
| `bfp4-packed/` | 4 | 2.095,03 | 45,52 | 44,99 | 48,41 | 267,7 | 5,529 |

Calidad frente a BF16:

| Folder | Formato | Tamano empaquetado (GB) | KL media a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| Xylolabs BFP4 `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; normas y embeddings `bf16` | 22,452 | 0,02552 | 93,65 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); las cifras publicadas corresponden a Blackhole p300c en TT-QuietBox 2 con 1, 2 y 4 chips y limite de placa de 180 W.
- Almacenamiento: 22,4 GB de repositorio; la carpeta `bfp4-packed/` ocupa 22,452 GB empaquetada.
- VRAM: no aplica del mismo modo que en GPUs; no se dispone de requisitos de memoria por chip en la informacion proporcionada.
- GPUs consumer (RTX 4090, etc.): no aplicable; el formato es de tiles Tensix, no GGUF ni safetensors estandar para inference en GPU.
- Despliegue: tensix-runner con kernels de tensix-kernels sobre tt-metal/ttnn 0.83.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento y latencia: throughput de 17,91 a 48,41 tok/s en decode segun numero de chips; prefill pp512 de 967,24 a 2.095,03 tok/s; consumo de 77,5 a 267,7 W y de 4,132 a 5,529 J/token segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Hardware | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/clairic-Tenstorrent-Tensix | no disponible | no disponible | Apache 2.0 | Tiles Tensix BFP4 para NPU Tensix (Wormhole/Blackhole) | 17,91-48,41 tok/s decode; 967,24-2.095,03 tok/s prefill pp512; KL 0,02552; Top-1 93,65% frente a BF16 |
| Cloudflare/clairic (base BF16) | no disponible | no disponible | Apache 2.0 | Safetensors BF16 | Sin metricas en la informacion disponible para comparar directamente |
| Otras cuantizaciones de modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para identificar y comparar con alternativas equivalentes de cuantizacion para hardware Tenstorrent.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; dependen del modelo base Cloudflare/clairic y no se documentan en la model card.
- Riesgo de alucinacion: no cuantificado. La cuantizacion introduce una divergencia media de KL de 0,02552 y una coincidencia Top-1 del 93,65% frente a BF16, por lo que existe una perdida de fidelidad respecto al modelo base que debe validarse en cada tarea.
- Restriccion de hardware: el formato de tiles es especifico de NPU Tensix (Wormhole/Blackhole) y no es directamente portable a GPU sin desempaquetar a BF16 con tensix-bfp-gptq.
- Soporte de idiomas y contexto: no disponibles en la model card; no se puede confirmar cobertura multilingue ni longitud de contexto.
- En produccion: los benchmarks se obtuvieron en batch 1 y con MTP desactivado; el comportamiento a batch mayor, con decodificacion especulativa o en cargas concurrentes no esta documentado.
- Licencia Apache 2.0 sin restricciones de uso comercial; las modificaciones se anotan en `NOTICE`.
- Aviso de marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio no registra descargas ni likes y tiene identificadores muy recientes (creado el 3 de diciembre de 2026, actualizado el 22 de diciembre de 2026), lo que limita la evidencia externa sobre su estabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clairic-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
