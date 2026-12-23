# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix es una cuantizacion de los pesos del modelo Qwen/Qwen3.5-27B desarrollada por Xylolabs, empaquetada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) en formato de tiles Tensix dentro del directorio `bfp4-packed/`. El modelo resuelve el problema de ejecutar un modelo multimodal de 27.000 millones de parametros sobre hardware NPU de Tenstorrent, que no usa las rutas de ejecucion habituales de CUDA ni ROCm, mediante una cuantizacion en bloque de punto flotante (block-floating-point) con tipo `bfloat4_b` aplicada a DeltaNet, atencion y MLP, manteniendo el resto en `bf16`/`float32`.

El repositorio ocupa 20,6 GB empaquetado y declara una divergencia media de KL frente a BF16 de 0,0254, lo que permite ejecutar el modelo con perdida numerica acotada. El pipeline declarado es `image-text-to-text`, con soporte de idiomas ingles y coreano, y licencia Apache 2.0 heredada del modelo base. Es relevante ahora porque demuestra la viabilidad de servir un modelo multimodal de 27B sobre Blackhole con throughput medido de hasta 51,32 tok/s en decodificacion con 4 chips y 2.158 tok/s en prefill pp512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con DeltaNet, atencion y MLP; detalles internos del modelo base no disponibles |
| Parametros totales | 27B (segun nombre del modelo base Qwen/Qwen3.5-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` en DeltaNet, atencion y MLP; resto en `bf16`/`float32` |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; opcion de descompactar a BF16 |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura del modelo base mas alla de la referencia a Qwen3.5-27B, que incluye componentes DeltaNet junto con capas de atencion y MLP. La contribucion especifica de este repositorio es la cuantizacion: se aplica block-floating-point con formato `bfloat4_b` a los bloques DeltaNet, atencion y MLP, dejando el resto de tensores en `bf16` o `float32`. Los pesos se empaquetan como tiles Tensix nativos para Wormhole y Blackhole, lo que permite cargarlos directamente en `tensix-runner` sin conversion en tiempo de ejecucion.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion se valida mediante divergencia KL media de 0,0254 frente a BF16, y en pruebas de decodificacion greedy de 32 tokens con 1 y 2 chips se reporta coincidencia 32/32 con transformers y un PCC por capa >= 0,999988. La descompactacion a BF16 se realiza con la herramienta `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto y conversacion multimodal image-text-to-text, segun el pipeline declarado.
- Razonamiento y generacion de codigo propios del modelo base Qwen3.5-27B (no se detallan capacidades especificas en la informacion disponible).
- Soporte de entrada de imagen junto con texto mediante el flag `--image` en `tensix-runner` v0.2.0 o superior.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del repositorio.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio en la informacion disponible.

## Casos de uso

- Inferencia multimodal sobre hardware Tenstorrent: el modelo permite ejecutar Qwen3.5-27B con entrada de imagen y texto en Blackhole p300c usando `tensix-runner`, aprovechando el empaquetado nativo de tiles Tensix para evitar conversiones en tiempo de ejecucion.
- Servicio de chat en ingles y coreano en entornos con NPU: con 4 chips Blackhole se obtienen 51,32 tok/s en decodificacion tg128 y 2.158 tok/s en prefill pp512, suficiente para atender conversaciones interactivas en esos dos idiomas.
- Despliegue en clústeres TT-QuietBox 2: la configuracion con 2 y 4 chips documentada (TP2 y TP4) permite escalar throughput de 21,28 a 51,32 tok/s en decodificacion manteniendo consumo entre 82,9 W y 234,4 W, util para planificar capacidad energetica.
- Evaluacion de cuantizacion block-floating-point: investigadores pueden reproducir la divergencia KL de 0,0254 frente a BF16 y comparar el impacto de `bfloat4_b` en DeltaNet, atencion y MLP usando `tensix-bfp-gptq` para descompactar a BF16.
- Prototipado de pipelines image-text-to-text en hardware no CUDA: el pipeline declarado permite integrar el modelo en aplicaciones de descripcion de imagenes o respuesta visual a preguntas sobre Blackhole con `tensix-runner` v0.2.0 o superior.
- Analisis de eficiencia energetica por token: los datos de energia (3,784 J/tok con 1 chip, 4,299 J/tok con 2 chips, 4,563 J/tok con 4 chips) permiten dimensionar costes operativos en despliegues con restriccion de 180 W por placa.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (limite de placa 180 W), batch 1, decodificacion trazada sin MTP, con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.010,02 | 21,28 | 20,72 | 21,90 | 82,9 | 3,784 |
| `bfp4-packed/` | 2 | 1.472,38 | 30,60 | 30,05 | 33,08 | 142,2 | 4,299 |
| `bfp4-packed/` | 4 | 2.158,00 | 51,32 | 50,77 | 51,38 | 234,4 | 4,563 |

Divergencia frente a BF16: KL media de 0,0254. Coincidencia greedy-32 con transformers: 32/32 en 1 y 2 chips, con PCC por capa >= 0,999988.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. No esta pensado para GPU convencionales.
- Tamano empaquetado: 20,616 GB en `bfp4-packed/`, lo que condiciona la memoria disponible en el dispositivo Tensix y en el host.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c con limite de placa de 180 W.
- Consumo medido: 82,9 W (1 chip), 142,2 W (2 chips) y 234,4 W (4 chips).
- Despliegue: `tensix-runner` (v0.2.0 o superior para entrada de imagen) con `tensix-kernels` y TT-NN 0.83.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Descompactacion a BF16 mediante `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).
- No cabe en GPU consumer ni en GPU de centro de datos convencionales: el formato de pesos son tiles Tensix, no safetensors estandar cargables por transformers sin conversion previa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix | 27B | no disponible | Tenstorrent Tensix (Wormhole, Blackhole) | apache-2.0 | Hugging Face, 34 descargas |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | GPU convencional | no disponible en esta ficha | Hugging Face |
| Otras cuantizaciones de Qwen3.5-27B | 27B | no disponible | GPU convencional (no confirmado) | no disponible | no disponible |

La comparativa se limita al modelo base y a la ausencia de datos sobre alternativas cuantizadas equivalentes para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y coreano segun los metadatos; el resto de idiomas no esta declarado.
- La cuantizacion `bfloat4_b` introduce una divergencia media de KL de 0,0254 frente a BF16, que puede afectar tareas sensibles a precision numerica.
- Los pesos estan empaquetados como tiles Tensix y no son directamente utilizables en transformers, vLLM ni llama.cpp sin descompactar a BF16 con `tensix-bfp-gptq`.
- El rendimiento documentado se ha medido con batch 1 y decodificacion sin MTP; no hay datos de batch mayor ni de decodificacion especulativa.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero `NOTICE` y citarse Qwen3.5.
- El repositorio tiene 34 descargas y 0 likes, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del repositorio: ./BENCHMARKS.md (referenciado en la model card)
