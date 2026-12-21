# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct publicada por Xylolabs, empaquetada en formato de tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). No es un modelo entrenado desde cero, sino una conversion de pesos orientada a ejecucion en hardware Tenstorrent mediante el stack tt-metal/ttnn y el runner propio de Xylolabs (tensix-runner).

La variante BFP4 aplica precision block-floating-point de 4 bits (bfloat4_b) a las capas MLP, bfloat8_b a la atencion y mantiene el resto en bf16. El paquete empaquetado ocupa 6,269 GB, frente a los 9,121 GB de la variante BFP8, y presenta una divergencia media de KL de 0,0470 respecto a BF16 en 16.104 posiciones de texto en ingles y coreano.

Su relevancia radica en que permite desplegar un modelo de 7B parametros con calidad conversacional sobre hardware no-GPU con consumo moderado: en un TT-QuietBox 2 con un solo chip Blackhole alcanza 57,32 tok/s en decodificacion (tg128) con 75,6 W de potencia y 1,305 J/token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct), cuantizacion block-floating-point empaquetada en tiles Tensix |
| Parametros totales | 7B (heredados del modelo base; no verificado en el recuento de parametros del repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; BFP8: atencion y MLP en bfloat8_b, resto en bf16 |
| Idiomas soportados | Ingles (etiqueta `language: en`); la evaluacion KL incluye texto en coreano |
| Licencia | Apache 2.0 (coincide con el modelo base; modificaciones anotadas en NOTICE) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desembalables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.000 millones de parametros. Esta publicacion no entrena el modelo: aplica una cuantizacion GPTQ con precision block-floating-point (BFP) y empaqueta los pesos en tiles nativos de Tensix para su ejecucion en NPUs de Tenstorrent. La cuantizacion asigna bfloat4_b a las capas MLP y bfloat8_b a la atencion en la variante BFP4, dejando el resto de tensores en bf16.

La fidelidad de la cuantizacion se mide con la divergencia KL frente al modelo BF16 sobre 16.104 posiciones de WikiText-2 (test) y Wikipedia en coreano: 0,0470 para BFP4 y 0,00158 para BFP8. La coincidencia greedy-32 frente a transformers es de 31+1/32 para BFP4 (1, 2 y 4 chips) y 32/32 para BFP8, con un PCC minimo por capa de 0,999813. No se documentan detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas segun las capacidades del modelo base (no se detallan en la model card de la cuantizacion).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y tt-metal/ttnn.
- Dos niveles de precision seleccionables por carpeta: BFP4 (menor huella, mayor divergencia) y BFP8 (mayor fidelidad).
- Desembalado a BF16 para inspeccion o ejecucion alternativa con tensix-bfp-gptq.
- No se documenta soporte de tool calling, modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia de bajo consumo en servidores Tenstorrent: desplegar Qwen2.5-7B-Instruct en un TT-QuietBox 2 con un chip Blackhole a 57,32 tok/s de decodificacion y 75,6 W, adecuado para entornos con restricciones termicas o electricas.
- Escalado horizontal en multiples chips: con 4 chips Blackhole la decodificacion alcanza 99,10 tok/s (tg128) y el prefill pp512 sube a 9.213,78 tok/s, util para servir varias peticiones concurrentes.
- Prototipado de aplicaciones de chat en ingles: el modelo mantiene la calidad conversacional del base con una divergencia KL de 0,0470 en BFP4, suficiente para asistentes y resumenes.
- Evaluacion de cuantizacion BFP: comparar BFP4 frente a BFP8 en tareas reales usando las metricas KL y PCC publicadas como referencia.
- Investigacion en hardware no-GPU: usar el paquete como banco de pruebas para kernels Tensix y pipelines tt-forge/ttnn.
- Despliegue en memoria reducida: la carpeta BFP4 ocupa 6,269 GB empaquetados frente a 9,121 GB en BFP8, lo que facilita encajar el modelo en NPUs con memoria limitada.
- Integracion en pipelines de generacion de texto en ingles mediante tensix-runner, con verificacion greedy-32 frente a transformers.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| bfp4-packed | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| bfp4-packed | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| bfp8-packed | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| bfp8-packed | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| bfp8-packed | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Fidelidad frente a BF16:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| KL media (16.104 posiciones, ingles y coreano) | 0,0470 | 0,00158 |
| Coincidencia greedy-32 | 31+1/32 (1, 2 y 4 chips) | 32/32 (1, 2 y 4 chips) |
| PCC minimo por capa | >= 0,999813 | >= 0,999813 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (TT-QuietBox 2). No es un paquete orientado a GPU convencional.
- Huella de pesos empaquetados: 6,269 GB en BFP4 y 9,121 GB en BFP8.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c (180 W TDP).
- Consumo: 75,6 W (1 chip BFP4) hasta 225,2 W (4 chips BFP8).
- Energia por token: 1,305 J/tok en BFP4 con 1 chip; 2,562 J/tok en BFP8 con 4 chips.
- Software: tensix-runner (commits ce67aea/61c7a31), tensix-kernels (02d7470/2dae43e), TT-NN 0.83.0.
- No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI; el formato de pesos es especifico de Tensix y requiere desembalado a BF16 para otros entornos.
- VRAM estimada en GPU: no disponible; el paquete no esta pensado para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct Tenstorrent Tensix BFP4 | 7B | No disponible | BFP4 (MLP) / BFP8 (atencion) / bf16 | Apache 2.0 | Tenstorrent Wormhole y Blackhole |
| Xylolabs Qwen2.5-7B-Instruct Tenstorrent Tensix BFP8 | 7B | No disponible | BFP8 (atencion y MLP) / bf16 | Apache 2.0 | Tenstorrent Wormhole y Blackhole |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | No disponible en la informacion | bf16 | Apache 2.0 | GPU y CPU |

La variante BFP4 sacrifica fidelidad (KL 0,0470 frente a 0,00158 en BFP8) a cambio de un 31% menos de huella de pesos y mayor throughput en Blackhole. No se dispone de comparativas con cuantizaciones GGUF o AWQ en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,0470 frente a BF16, mayor que la de BFP8 (0,00158); puede degradar tareas sensibles a precision.
- El paquete esta etiquetado solo para ingles; aunque la evaluacion KL incluye coreano, no se garantiza calidad multilingue.
- Formato de pesos propietario de Tensix: no es directamente cargable en transformers, vLLM ni llama.cpp sin desembalado previo a BF16.
- Requiere versiones concretas de tensix-runner, tensix-kernels y TT-NN 0.83.0; cambios de version pueden romper la compatibilidad.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse segun lo indicado en NOTICE.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
