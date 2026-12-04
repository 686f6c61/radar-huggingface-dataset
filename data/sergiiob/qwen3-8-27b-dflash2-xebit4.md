# SergiioB/Qwen3.8-27B-DFlash2-XeBit4

## Resumen

Qwen3.8-27B-DFlash2-XeBit4 es un cabezal de decodificación especulativa (drafter) publicado por el usuario SergiioB, derivado del modelo base Qwen/Qwen3.8-27B. No se trata de un modelo generativo autónomo, sino de un componente auxiliar que acelera la inferencia del modelo objetivo mediante decodificación especulativa DFlash-2, con un bloque paralelo de K=7 y cinco capas. Está cuantizado en formato XeBit4 (hf_int4_g16/1) y optimizado para el servidor xe-serve sobre GPUs Intel Arc Xe2 (Battlemage).

El repositorio contiene tres ficheros: el cuerpo del drafter en 5 capas (845 MB, XeBit4), los pesos auxiliares en BF16 (496 MB: normas, embeddings, selector y capas FC) y un lm_head opcional de vocabulario reducido a 32K en C-INT4 (86 MB). En conjunto, el repo ocupa 1,5 GB y declara 494.145.280 parámetros en safetensors, un orden de magnitud muy inferior al modelo base de 27B, lo que confirma que se trata de un artefacto de aceleración y no de un modelo completo.

Su relevancia es acotada pero específica: permite multiplicar por 4-5 el throughput de decodificación del modelo Qwen3.8-27B cuantizado sobre hardware Intel Arc, manteniendo paridad exacta con la decodificación greedy serial. Está pensado para desarrolladores que despliegan Qwen3.8-27B en GPUs Intel Arc Pro B60, B65 o B70 y necesitan latencia baja en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DFlash-2 (bloque paralelo K=7, 5 capas) sobre transformer Qwen3 |
| Parámetros totales | 494.145.280 (según safetensors del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | XeBit4 (hf_int4_g16/1, xe2_dpas_native_v1, Had128NoPerm, had_seed=101) para el cuerpo; BF16 para pesos auxiliares; C-INT4 con vocabulario 32K para el lm_head opcional |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.8-27B, no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres ficheros: model-hfg16-int4.safetensors, model-bf16-rest.safetensors, lm_head_hfg16_int4_k32768.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash-2 nativo con un bloque paralelo de K=7 y cinco capas, diseñado para proponer tokens que el modelo objetivo Qwen3.8-27B verifica después con muestreo de rechazo exacto de Leviathan/Chen. La cuantización XeBit4 aplica un esquema int4 con grupo de 16 (hf_int4_g16/1), transformación Hadamard Had128NoPerm con semilla 101 y kernel xe2_dpas_native_v1, todo orientado a las DPAS (dot product accumulate systolic) de las GPUs Intel Arc Xe2. Los pesos auxiliares (normas, embeddings, selector y capas FC) se mantienen en BF16, y se incluye un lm_head opcional con vocabulario reducido a 32K en C-INT4 para el drafter.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo RLHF o DPO. La model card no documenta el proceso de entrenamiento del drafter, solo su empaquetado y cuantización. La innovación técnica destacable es la verificación exacta: el modelo objetivo corre siempre con el vocabulario completo sin modificar, de modo que la decodificación greedy con DFlash-2 produce resultados idénticos carácter a carácter a la decodificación serial (ndiff = 0).

## Capacidades

- Aceleración de decodificación especulativa del modelo Qwen3.8-27B sobre Intel Arc Xe2.
- Generación de borradores de tokens con bloque paralelo K=7 para verificación por el modelo objetivo.
- Compatibilidad con modo thinking activado y desactivado del modelo base (la model card reporta métricas separadas para Code sin thinking, Math con thinking y Explain con thinking).
- Verificación exacta con muestreo de rechazo Leviathan/Chen: paridad carácter a carácter con decodificación greedy serial.
- Soporte de lm_head de vocabulario reducido (32K) específico para el drafter.
- Integración con el servidor xe-serve v0.2.0 o superior mediante las flags --dflash2 y --dflash2-lmhead.
- No es un modelo generativo autónomo: no se usa solo, requiere siempre un modelo objetivo Qwen3.8-27B cuantizado en XeBit4, XeBit3.6m o XeBit3.

## Casos de uso

- Despliegue de Qwen3.8-27B en producción sobre Intel Arc Pro B70: el drafter eleva el throughput de 30,5 a 145,2 tok/s en generación de código, lo que permite servir cargas interactivas con latencia aceptable en una sola GPU de 32 GB.
- Generación de código asistida en IDE: con 145,2 tok/s en modo Code sin thinking, el modelo puede completar bloques de código en tiempo real sin que el usuario perciba esperas largas.
- Razonamiento matemático interactivo: con thinking activado alcanza 109,6 tok/s, adecuado para asistentes que resuelven problemas paso a paso con retroalimentación inmediata.
- Explicaciones y documentación técnica: 63,4 tok/s en modo Explain con thinking, suficiente para generar respuestas extensas y razonadas en herramientas de soporte o documentación.
- Sustitución de decodificación serial en pipelines existentes de xe-serve: al mantener paridad exacta con la decodificación greedy, se puede activar el drafter sin cambiar la semántica de las salidas ni los tests de regresión.
- Evaluación comparativa de tiers de cuantización: permite medir el impacto en throughput de XeBit4, XeBit3.6m y XeBit3 con el mismo drafter, útil para elegir el equilibrio calidad/velocidad en un despliegue concreto.
- Investigación en decodificación especulativa sobre hardware Intel: sirve como referencia reproducible de DFlash-2 con cuantización XeBit4 y verificación exacta.

## Benchmarks y rendimiento

Rendimiento medido en 1× Intel Arc Pro B70 (32 GB, bmg_g31, 230 W) con xe-serve v0.2.0, tests/bench_suite.py (T=1.0, top_p=0.95, top_k=20, 512 tokens, seed=42, sin penalización de presencia):

| Tier objetivo | Serial | + DFlash-2 Code (sin thinking) | + DFlash-2 Math (thinking) | + DFlash-2 Explain (thinking) |
|---|---:|---:|---:|---:|
| XeBit4 | 30,5 tok/s | 145,2 tok/s | 109,6 tok/s | 63,4 tok/s |
| XeBit3.6m | 31,1 tok/s | 152,2 tok/s | 107,1 tok/s | 56,7 tok/s |
| XeBit3 | 30,5 tok/s | 145,6 tok/s | 109,2 tok/s | 64,4 tok/s |

Paridad de exactitud greedy (128 tokens): serial con --dpas-m1 --greedy frente a --dflash2 --greedy da resultados idénticos carácter a carácter (ndiff = 0) tanto en XeBit4 como en XeBit3. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto es un drafter y la calidad la determina el modelo objetivo.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 1,4 GB en disco (845 MB cuerpo + 496 MB BF16 + 86 MB lm_head), con huella en VRAM del orden de 1-1,5 GB adicionales al modelo objetivo.
- GPU verificada: 1× Intel Arc Pro B70 (32 GB, bmg_g31) a 230 W. La model card menciona también Arc Pro B60 y B65 como plataformas de despliegue.
- No cabe ni está pensado para GPUs de consumo NVIDIA ni AMD: depende de kernels xe2_dpas_native_v1 y del servidor xe-serve.
- Opciones de despliegue: exclusivamente xe-serve v0.2.0 o superior (repositorio github.com/SergiioB/xe-serve). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 145,2 tok/s en Code, 109,6 tok/s en Math y 63,4 tok/s en Explain sobre Arc Pro B70, frente a 30,5 tok/s en serial.
- Latencia: no se publican métricas de time-to-first-token en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Throughput (Code) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-XeBit4 | Drafter DFlash-2 | 494 M | No disponible | 145,2 tok/s (B70) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-XeBit3.6m | Modelo objetivo cuantizado | 27B (nominal) | No disponible | 31,1 tok/s serial | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-XeBit3 | Modelo objetivo cuantizado | 27B (nominal) | No disponible | 30,5 tok/s serial | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-HF-INT4-G16-GPTQ | Modelo objetivo cuantizado | 27B (nominal) | No disponible | 30,5 tok/s serial | Apache 2.0 | Hugging Face |

La comparativa relevante es contra las variantes del propio modelo objetivo: el drafter no compite en calidad sino en velocidad, y su efecto es multiplicar por 4-5 el throughput de cualquiera de los tres tiers. No se dispone de comparación con drafters de otros ecosistemas (EAGLE, Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un modelo objetivo Qwen3.8-27B en XeBit4, XeBit3.6m o XeBit3 no produce salidas utilizables.
- Dependencia de hardware muy específica: solo funciona sobre Intel Arc Xe2 con los kernels xe2_dpas_native_v1 y el servidor xe-serve. No hay soporte para CUDA, ROCm ni CPU.
- Verificado únicamente en 1× Intel Arc Pro B70; el comportamiento en B60, B65 u otras configuraciones multi-GPU no está documentado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-04), por lo que no hay evidencia de uso en producción ni validación comunitaria.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas propias; estos dependen íntegramente del modelo base Qwen3.8-27B, cuya model card no se incluye en la información disponible.
- El lm_head de 32K vocabulario es específico del drafter y no debe confundirse con el vocabulario completo del modelo objetivo; usarlo incorrectamente rompería la verificación exacta.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el modelo base y sus restricciones recae en los términos de Qwen/Qwen3.8-27B.
- No se publican métricas de latencia (TTFT), consumo de VRAM en producción ni comportamiento bajo cargas concurrentes.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-27B-DFlash2-XeBit4
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Tier objetivo XeBit4: https://huggingface.co/SergiioB/Qwen3.8-27B-HF-INT4-G16-GPTQ
- Tier objetivo XeBit3.6m: https://huggingface.co/SergiioB/Qwen3.8-27B-XeBit3.6m
- Tier objetivo XeBit3: https://huggingface.co/SergiioB/Qwen3.8-27B-XeBit3
