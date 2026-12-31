# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos de Qwen/Qwen3.5-27B empaquetada en tiles Tensix y publicada por Xylolabs para ejecutar el modelo sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El objetivo es desplegar un modelo multimodal de 27.000 millones de parametros en hardware no-GPU, con una ventana de contexto no especificada en la informacion disponible y con la cuantizacion aplicada de forma selectiva a bloques concretos.

La cuantizacion emplea formato de bloque en punto flotante `bfloat4_b` (BFP4) en los modulos DeltaNet, atencion y MLP, manteniendo el resto en `bf16`/`float32`. El repo ocupa 20,616 GB empaquetados y la desviacion media medida frente al modelo en BF16 es una KL de 0,0254, un dato publicado por el autor junto con el detalle de calibracion.

Su relevancia radica en que el flujo de despliegue se realiza con el runner propio `tensix-runner` y los kernels `tensix-kernels`, sin depender de CUDA, y con rendimiento medido en tarjetas Blackhole p300c: 21,28 tok/s de decode con un chip y 51,32 tok/s con cuatro chips en TP4. La licencia Apache 2.0 coincide con la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulos DeltaNet (hibrida), segun la descripcion de los modulos cuantizados de la model card; detalles adicionales no disponibles |
| Parametros totales | no disponible (el recuento no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en DeltaNet, atencion y MLP; resto en `bf16`/`float32`; desembalado a BF16 disponible via `tensix-bfp-gptq` |
| Idiomas soportados | en, ko (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desembalado a BF16 como alternativa |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen3.5-27B orientada a NPUs Tensix. La cuantizacion se aplica con BFP4 en bloque sobre los modulos DeltaNet, atencion y MLP, dejando el resto de tensores en `bf16` o `float32`. La desviacion media frente al modelo en BF16 es de 0,0254 de KL, lo que indica una perdida de fidelidad acotada pero medible. El autor publica ademas coincidencias de greedy-32 frente a transformers en configuraciones de 1 y 2 chips, con una PCC por capa mayor o igual que 0,999988.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni innovaciones de atencion mas alla de la mencion a DeltaNet. La model card se centra en el procedimiento de cuantizacion y en el despliegue sobre Blackhole y Wormhole, no en el entrenamiento del modelo base.

## Capacidades

- Generacion de texto multimodal: pipeline `image-text-to-text`; el autor indica ejecucion de imagen mas texto mediante el flag `--image` con `tensix-runner` v0.4.0 o superior en Blackhole.
- Razonamiento y generacion de texto en ingles y coreano, segun los idiomas declarados.
- Ejecucion de decodificacion trazada en Tensix con kernels propios (`tensix-kernels`); se menciona MTP desactivado en las mediciones publicadas, lo que sugiere soporte opcional de decodificacion especulativa o multi-token prediction, aunque sin datos de rendimiento.
- Despliegue mediante `tensix-runner` y `oTensix`, con el nombre corto `qwen3.5:27b`.
- Soporte de agentes de programacion para el arranque: se incluye un prompt de ejemplo para que un agente ejecute los pasos de inicio rapido.
- Compatibilidad declarada con la libreria `transformers` por los metadatos del repo.

## Casos de uso

- Inferencia multimodal local sobre NPUs: desplegar un modelo de imagen y texto en una TT-QuietBox 2 (Blackhole) o en placas Wormhole sin depender de GPU NVIDIA, usando los kernels Tensix ya compilados y la carpeta `bfp4-packed/` como artefacto de despliegue.
- Servicio de generacion de texto en produccion con requisitos de eficiencia energetica: el autor reporta 3,784 J/token con un chip y 4,563 J/token con cuatro chips en Blackhole p300c, un dato util para planificar coste energetico por peticion en entornos con limite de potencia de 180 W por placa.
- Escalado horizontal por replicacion o paralelismo de tensor: las mediciones con TP2 y TP4 (30,60 y 51,32 tok/s en decode) permiten elegir el punto de despliegue segun el SLA de latencia, con prefill de hasta 2.158 tok/s a cuatro chips.
- Investigacion sobre cuantizacion en bloque de punto flotante: el repo permite reproducir el impacto de `bfloat4_b` en arquitecturas hibridas con DeltaNet, comparando KL frente a BF16 y PCC por capa.
- Integracion en entornos de evaluacion de codigo: un agente de programacion puede ejecutar el flujo de descarga, compilacion de kernels y primera ejecucion siguiendo el prompt publicado en la model card.
- Validacion de portabilidad de pesos: desembalar `bfp4-packed` a BF16 con `tensix-bfp-gptq` para comprobar fidelidad en transformadores de referencia y como paso previo a reempaquetar para otros backends.
- Prototipado de asistentes bilingues en-coreano con capacidades de imagen, siempre limitandose a los dos idiomas declarados en los metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K). El autor si publica mediaciones de cuantizacion y de inferencia:

| Metrica | Valor |
|---|---|
| Tamano empaquetado | 20,616 GB |
| KL media frente a BF16 | 0,0254 |
| Coincidencia greedy-32 frente a transformers (1c y 2c) | 32/32, PCC por capa >= 0,999988 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decode trazado sin MTP):

| Configuracion | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 chip | 1.010,02 | 21,28 | 20,72 | 21,90 | 82,9 | 3,784 |
| 2 chips (TP2) | 1.472,38 | 30,60 | 30,05 | 33,08 | 142,2 | 4,299 |
| 4 chips (TP4) | 2.158,00 | 51,32 | 50,77 | 51,38 | 234,4 | 4,563 |

Datos tomados de `tensix-runner` (fuentes del 13, 15 y 16 de diciembre de 2026 segun la configuracion) y `tensix-kernels` (fuente del 14 de diciembre de 2026) sobre TT-NN 0.83.0.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole. Las mediciones publicadas corresponden a Blackhole p300c y TT-QuietBox 2.
- Numero de chips: el modelo cabe empaquetado en 20,616 GB; la ejecucion se valida con 1, 2 y 4 chips en configuraciones de canal unico, TP2 y TP4.
- No se proporcionan cifras de VRAM para GPU ni se indica soporte de GPU; la ejecucion reportada es sobre Tenstorrent.
- Consumo: 82,9 W con un chip y 234,4 W con cuatro chips en las mediciones de Blackhole, dentro del limite de 180 W por placa p300c.
- Despliegue: `tensix-runner` (v0.4.0 o posterior para imagen mas texto) y `oTensix`; los kernels se compilan en la primera ejecucion, lo que alarga el arranque inicial.
- Latencia y throughput: prefill de 1.010,02 tok/s a cuatro chips y decode de 21,28 a 51,32 tok/s segun el numero de chips, con d4096 en el rango de 20,72 a 50,77 tok/s.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 | no disponible (base de 27B) | no disponible | BFP4 empaquetado en tiles Tensix | Tenstorrent Wormhole/Blackhole | Apache 2.0 | 15 descargas, 0 likes |
| Qwen/Qwen3.5-27B | 27B | no disponible | pesos originales | GPU/NPU genericos | Apache 2.0 (base declarada) | modelo base publico |
| Otras cuantizaciones de Qwen3.5-27B | 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion disponible modelos comparables con datos verificables de rendimiento en el mismo hardware. Las unicas cifras comparativas publicadas son las de KL frente a BF16 del propio modelo base.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una desviacion medible (KL media de 0,0254 frente a BF16); no se publica evaluacion de calidad en tareas de razonamiento, codigo o matematicas.
- Los unicos idiomas declarados son ingles y coreano; no hay soporte declarado de castellano.
- No se especifica la longitud de contexto soportada; las pruebas publicadas llegan a decodificacion con d4096.
- La ejecucion depende de `tensix-runner` y `tensix-kernels` con versiones concretas; el primer arranque compila kernels y es mas lento. No hay backends alternativos documentados.
- El modelo es un proyecto comunitario independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Las mediciones de rendimiento son de batch 1 con decode trazado y MTP desactivado; no deben extrapolarse a batch grande ni a modo especulativo.
- Licencia Apache 2.0 heredada del modelo base con modificaciones anotadas en `NOTICE`; conviene revisar las condiciones de cita de Qwen3.5 en la model card del modelo base.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-tenstorrent-tensix/
- Tensix runner: https://github.com/XylolabsInc/tensix-runner
- Tensix kernels: https://github.com/XylolabsInc/tensix-kernels
- Tensix BFP GPTQ (desempaquetado a BF16): https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
