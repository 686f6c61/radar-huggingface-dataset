# Xylolabs/MiniCPM5-2B-DX-M1

## Resumen

MiniCPM5-2B-DX-M1 es una cuantizacion en 6 bits del modelo openbmb/MiniCPM5-2B preparada por Xylolabs para ejecutarse en el acelerador NPU DEEPX DX-M1 mediante el runtime dxrt y grafos DXNN. El paquete no es un checkpoint generico de transformers, sino un despliegue especifico de hardware: la NPU ejecuta las proyecciones, la LM head, el FFN fusionado (41 de 42 capas) y un prefill INT8 de 16 tokens, mientras que la CPU host se encarga de embeddings, normalizaciones, RoPE, atencion y muestreo.

Su relevancia radica en que demuestra que un modelo de 2B parametros puede correr en un NPU de borde con decodificacion de 18 tok/s y un TTFT de 867 ms, manteniendo una fidelidad muy alta respecto al modelo BF16 de referencia (KL de 0.0146 en WikiText-2 y coincidencia top-1 del 93.6%). El repo ocupa 5.3 GB e incluye grafos de decodificacion y prompt, tokenizer y pesos auxiliares en BF16, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B); grafo DXNN para NPU DX-M1 |
| Parametros totales | 2B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 posiciones en la tabla RoPE; ejemplos con `--ctx 1024` y `--ctx 3072` |
| Tipos de cuantizacion | W6 (6 bits) para grafos DXNN; prefill INT8; pesos auxiliares en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (dxrt) + `pack/tokenizer.json` + `pack/down_wt.bf16` + `pack/balanced_prefill.f32` |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-2B de openbmb, un transformer de 2B parametros. Esta ficha no reentrena el modelo: aplica una cuantizacion a 6 bits (W6) y compila los grafos para la NPU DEEPX DX-M1. El reparto de computo es hibrido: la NPU ejecuta las proyecciones lineales, la LM head, el FFN fusionado en 41 de 42 capas y un prefill INT8 de 16 tokens; el host ejecuta embeddings, norms, RoPE, atencion y muestreo. La capa 7 tiene un tratamiento especial: ejecuta dos proyecciones INT8 con columnas host desde `pack/down_wt.bf16`, lo que requiere el commit `84364fd` o posterior de dx-open-runtime.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO. La cuantizacion se realizo con la herramienta tensix-bfp-gptq de Xylolabs (segun la referencia en la model card), pero no se detallan hiperparametros ni proceso de calibracion.

## Capacidades

- Generacion de texto autoregresiva en decodificacion greedy (los benchmarks usan 128 tokens greedy).
- Razonamiento con modo thinking: la model card reporta "thinking on 6/7" en la prueba de answer check, con `--ctx 3072`.
- Prefill acelerado en NPU con grafos INT8 de 16 tokens (`prefill_s16/`).
- Ejecucion en NPU de borde DEEPX DX-M1 con runtime dx-open-runtime en Linux.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingueismo en la informacion disponible.

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el paquete esta compilado especificamente para esta NPU (M.2 PCIe 3.0 x4), lo que permite desplegar un modelo de 2B en un factor de forma compacto con 18 tok/s de decodificacion.
- Asistentes locales con requisitos de privacidad: al ejecutarse integramente en hardware local (NPU + CPU host), los prompts no salen del dispositivo, adecuado para entornos con datos sensibles.
- Generacion de texto de baja latencia en aplicaciones interactivas: con TTFT de 867 ms y 55.44 ms/token, es viable para respuestas cortas en interfaces de chat o autocompletado.
- Razonamiento de un solo paso con modo thinking: la model card valida 6/7 items con thinking activado usando contexto de 3072, util para tareas que requieren una cadena de razonamiento breve.
- Prototipado de pipelines de IA en hardware DEEPX: el repo sirve como referencia para compilar y ejecutar modelos con dx-open-runtime y grafos DXNN, replicable con otros modelos.
- Evaluacion comparativa de cuantizacion: los datos de KL y top-1 frente a BF16 permiten medir la perdida de calidad de la cuantizacion W6 en un caso real.

## Benchmarks y rendimiento

Datos publicados en la model card para DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, dxm1-open 3.2.2, <= 70 C, prompt de 128 tokens de WikiText-2 + 128 tokens greedy (media de 5 ejecuciones):

| Metrica | Valor |
|---|---|
| Decode | 18.0 tok/s (55.44 ms/tok) |
| TTFT | 867 ms |
| Grafos NPU | 3.44 GiB (143 decode, 168 prompt) |
| WikiText-2 KL / top-1 | 0.0146 / 93.6% |
| Chat KL / top-1 | 0.0098 / 96.8% |
| Answer check | 25/33 (BF16: 25/33) |
| Thinking on | 6/7 (BF16: 6/7) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4), con driver dxm1-open y runtime dx-open-runtime (Linux).
- Grafos NPU: 3.44 GiB (143 grafos de decodificacion y 168 de prompt); el repo completo ocupa 5.3 GB.
- CPU host: Ryzen 5 9600X usado en los benchmarks; el host ejecuta embeddings, norms, RoPE, atencion y muestreo, por lo que se recomienda una CPU moderna con al menos 6 hilos (`--threads 6` en el ejemplo).
- No cabe en GPU consumer: el despliegue es exclusivo para NPU DX-M1 mediante dxrt/DXNN; no se documenta soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput medidos: 55.44 ms/token en decodificacion, TTFT de 867 ms, 18.0 tok/s en el hardware de referencia.
- Compilacion del runtime: `cargo build --release` de dx-open-runtime (commit `84364fd` o posterior).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-DX-M1 | 2B | 8.192 (RoPE) | DXNN / NPU DX-M1 | Apache 2.0 | Hugging Face (dxrt) |
| openbmb/MiniCPM5-2B (BF16) | 2B | no disponible | safetensors / GPU-CPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones W6 de MiniCPM5-2B | 2B | no disponible | no disponible | Apache 2.0 | no disponible |

El modelo base BF16 es la referencia directa: la cuantizacion W6 mantiene 25/33 en answer check y 6/7 en thinking, con KL bajo (0.0146 en WikiText-2). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte de hardware: solo funciona en NPU DEEPX DX-M1 con dx-open-runtime y driver dxm1-open en Linux; no es portable a GPU ni a otros NPU sin recompilacion.
- Requiere el commit `84364fd` o posterior de dx-open-runtime por el tratamiento especial de la capa 7 (dos proyecciones INT8 con columnas host).
- La tabla RoPE cubre 8.192 posiciones; los ejemplos usan `--ctx 1024` y `--ctx 3072`, por lo que contextos mayores no estan validados.
- La cuantizacion W6 introduce perdida de calidad frente a BF16 (KL 0.0146 en WikiText-2, top-1 93.6%), aceptable pero no nula.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos en la informacion disponible.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- La licencia Apache 2.0 se hereda del modelo base; se debe consultar el archivo NOTICE del repo para obligaciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-DX-M1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repo)
