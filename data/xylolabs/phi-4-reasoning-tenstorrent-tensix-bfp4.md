# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos de microsoft/Phi-4-reasoning empaquetada específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole), desarrollada por Xylolabs. El modelo base es un modelo de razonamiento de Microsoft, y esta variante aplica cuantización en bloque de punto flotante (block floating point) con formatos `bfloat4_b` y `bfloat8_b` para reducir el tamaño de los pesos y ejecutarlos de forma nativa en las unidades Tensix mediante la librería tt-metal/ttnn.

El paquete ocupa 11,042 GB en su carpeta `bfp4-packed/`, con los pesos del MLP en `bfloat4_b`, la atención en `bfloat8_b` y el resto en `bf16`. La cuantización mantiene una divergencia KL media de 0,01581 frente a BF16 sobre 14.528 posiciones de texto en inglés y coreano, lo que indica una degradación numérica reducida. Su relevancia radica en ofrecer una alternativa de despliegue en hardware NPU de Tenstorrent para un modelo de razonamiento, con mediciones de rendimiento y consumo energético publicadas.

La licencia es MIT, igual que el modelo base, y la distribución se realiza en formato safetensors con pesos empaquetados en tiles Tensix, orientados al ecosistema tt-metal/ttnn y no al despliegue convencional en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-reasoning); pesos empaquetados en tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto); empaquetado en `bfp4-packed/` |
| Idiomas soportados | inglés (según la model card); las mediciones de KL incluyen también texto en coreano |
| Licencia | MIT |
| Formato de pesos | safetensors, pesos empaquetados en tiles Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo. El modelo base, microsoft/Phi-4-reasoning, es un transformer de Microsoft; esta variante no detalla en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta distribución es el esquema de cuantización en bloque de punto flotante aplicado de forma diferenciada por componente: el MLP usa `bfloat4_b` (4 bits en bloque), la atención usa `bfloat8_b` (8 bits en bloque) y el resto de los pesos permanece en `bf16`. Los pesos se empaquetan como tiles Tensix para su ejecución en tt-metal/ttnn, y se ofrece una herramienta (`tensix-bfp-gptq`) para desempaquetar a BF16. La model card reporta una KL media de 0,01581 frente a BF16 en 14.528 posiciones y una coincidencia greedy-32 de 32/32 con transformers, con PCC por capa >= 0,999992.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Phi-4-reasoning.
- Ejecución nativa en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal/ttnn y tensix-runner.
- Decodificación trazada (plain traced decode) con MTP desactivado en las mediciones publicadas.
- Soporte de despliegue en configuraciones de 1, 2 y 4 chips Blackhole.
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara inglés como idioma; las evaluaciones de KL incluyen coreano, pero no se documenta soporte multilingüe como capacidad.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: desplegar Phi-4-reasoning sobre tarjetas Wormhole o Blackhole usando tensix-runner, aprovechando la cuantización BFP4 para reducir el tamaño de pesos y el consumo energético.
- Servicio de generación de texto en entornos con restricciones energéticas: las mediciones publicadas reportan 2,194 J/tok en 1 chip Blackhole y 91,2 W, lo que permite planificar despliegues con presupuesto de energía acotado.
- Escalado horizontal en TT-QuietBox 2: configuraciones de 2 y 4 chips alcanzan 65,48 y 78,86 tok/s en decodificación tg128, adecuadas para servir cargas concurrentes de razonamiento en un nodo.
- Evaluación y benchmarking de cuantizaciones: el paquete incluye métricas de KL frente a BF16 y comparaciones en BENCHMARKS.md, útil para investigar el impacto de BFP4/BFP8 en la calidad del modelo.
- Desempaquetado y conversión a BF16: mediante tensix-bfp-gptq se pueden recuperar pesos BF16 para análisis numérico o para pipelines de validación frente a transformers.
- Prototipado de pipelines de razonamiento en entornos de investigación: el modelo base Phi-4-reasoning está orientado a tareas de razonamiento, y esta variante permite probarlo en plataformas NPU alternativas a GPU.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificación trazada sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| `bfp4-packed/` | 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| `bfp4-packed/` | 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Calidad de cuantización:

| Métrica | Valor |
|---|---|
| KL media frente a BF16 | 0,01581 |
| Posiciones evaluadas | 14.528 (WikiText-2 test y Wikipedia en coreano) |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa | >= 0,999992 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole; las mediciones se realizan en Blackhole p300c (límite de placa de 180 W) y TT-QuietBox 2.
- VRAM en GPU: no disponible; el paquete está diseñado para Tensix, no para GPU.
- Tamaño del paquete: 11,042 GB en `bfp4-packed/` (pesos empaquetados).
- Configuraciones medidas: 1, 2 y 4 chips Blackhole.
- Despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) con tensix-kernels sobre TT-NN 0.83.0; descarga vía `hf download` incluyendo `bfp4-packed/*`.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` desde tensix-bfp-gptq.
- Latencia y throughput: ver tabla de benchmarks (pp512 hasta 4.198,00 tok/s con 4 chips; tg128 hasta 78,86 tok/s con 4 chips).
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4 | safetensors empaquetado (BFP4/BFP8) | Tenstorrent Tensix (Wormhole, Blackhole) | 11,042 GB empaquetado | MIT | Hugging Face (40 descargas) |
| microsoft/Phi-4-reasoning | no disponible en la información | GPU/servidores convencionales | no disponible | MIT (según el paquete) | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning (GGUF, AWQ, etc.) | no disponible | GPU/CPU | no disponible | MIT | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de benchmarks.

## Limitaciones y advertencias

- La cuantización introduce una divergencia numérica frente a BF16 (KL media de 0,01581); puede afectar a tareas sensibles a la precisión.
- El paquete está orientado exclusivamente a NPUs Tenstorrent Tensix; no es un formato de despliegue estándar para GPU o CPU.
- La model card declara inglés como único idioma soportado, aunque las evaluaciones de KL incluyan coreano.
- No se documentan en la información disponible sesgos conocidos, riesgo de alucinación ni limitaciones de contexto del modelo base.
- La licencia MIT permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio y citar microsoft/Phi-4-reasoning.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Las mediciones de rendimiento corresponden a versiones concretas de tensix-runner, tensix-kernels y TT-NN 0.83.0; los resultados pueden variar con otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-reasoning-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
