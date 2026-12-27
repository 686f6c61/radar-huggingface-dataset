# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model es un checkpoint empaquetado por Xylolabs para su ejecución en hardware Tenstorrent Blackhole, concretamente en la configuración P300x2 (2 tarjetas p300c en anillo 1x4, 128 GB de GDDR6). El modelo subyacente es mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer de arquitectura Mixture of Experts (MoE) con 422 000 millones de parámetros totales y 24 000 millones activos por token, que se distribuye aquí en un formato "Strata" específico para el stack `tt-model` de Tenstorrent.

El interés de este repositorio no es tanto el modelo base como el pipeline de cuantización y empaquetado: Xylolabs convierte los pesos nativos MXFP4 del modelo original a un formato compatible con el acelerador Blackhole, manteniendo una divergencia KL media de 0,5646 respecto al modelo de referencia y un 72,9 % de coincidencia Top-1. El resultado cabe íntegramente en 128 GB de memoria y ofrece 18,0 tok/s en decodificación para un único usuario con un contexto efectivo de 4 224 tokens.

Es relevante ahora porque demuestra la viabilidad de servir modelos MoE de escala frontier (422B) en aceleradores no-GPU con consumo medido de 10,24 J/token y 184,2 W por perfil de ejecución, algo que abre alternativas al despliegue clásico en H100/B200 para inferencia de baja concurrencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); pesos nativos MXFP4, empaquetado Strata para Tenstorrent Blackhole |
| Parámetros totales | 422 000 millones (422B) |
| Parámetros activos | 24 000 millones (24B) |
| Longitud de contexto | 4 224 tokens (límite del runtime `tt-model`, no del modelo base) |
| Tipos de cuantización | Cuantización propia de Xylolabs (repositorio tensix-bfp-gptq) derivada de MXFP4; archivo store de 138 GiB |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Mistral 5 Ecosystem Open-Weight License (pesos); scripts Apache-2.0 |
| Formato de pesos | Formato propietario `tt-model` (store de 138 GiB, descarga de 240 GiB); no es safetensors ni GGUF |
| Concurrencia soportada | 1 usuario (`max_num_seqs: 1`) |
| Hardware objetivo | Blackhole P300x2 (2x p300c, 1x4 ring, 128 GB GDDR6), TT-KMD >= 2.11 |
| Throughput medido | 18,0 tok/s de decodificación, 221,2 tok/s de prefill, TTFT 2,31 s (ISL 512, OSL 128) |
| Eficiencia energética | 184,2 W, 10,24 J/token en perfil p300x2 |

## Arquitectura y entrenamiento

El modelo subyacente, mistralai/NemoChonk-Flash-422B-A24B-Preview, es un transformer con mezcla de expertos de 422B parámetros totales con 24B activos por token. Los pesos nativos están en formato MXFP4 (punto flotante microscópico de 4 bits), una elección de bajo coste de memoria típica en modelos MoE de gran escala orientados a inferencia. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del corpus ni de si se aplicaron técnicas de RLHF o DPO, ni de innovaciones tales como decodificación especulativa o atención lineal.

El aporte diferencial del checkpoint tiene lugar en el postprocesado: Xylolabs aplica una pipeline de cuantización (tensix-bfp-gptq) que reexpresa los expertos en un formato ejecutable sobre el tensor core Tensix de Blackhole. Cada experto se reparte entre los cuatro chips del anillo, de modo que la memoria por chip queda en 31,35 GiB en la variante d0, con un ligero intercambio entre rendimiento y consumo (15,6 tok/s y 173,3 W frente a 18,0 tok/s y 184,2 W). La fidelidad de la conversión se cuantifica con la divergencia KL frente al modelo MXFP4 original: 0,9446 en WikiText, 0,4618 en conjunto held-out y 0,2875 en chat, con una media de 0,5646 sobre 3 060 tokens.

## Capacidades

- Generación de texto autoregresiva en un único turno de hasta 4 224 tokens de contexto (límite impuesto por el runtime, no necesariamente por el modelo base).
- Razonamiento y generación de contenido en modo un usuario (`max_num_seqs: 1`): no soporta batching concurrente.
- Capacidades propias de un MoE de 24B activos (razonamiento, código, matemáticas, conocimiento general): el repositorio no documenta evaluaciones específicas de tarea.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas en la ficha del checkpoint; habría que consultar la card del modelo base.
- Entrada multimodal (visión, audio): no soportada; explícitamente "text only".
- No se describe modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Prototipado de modelos frontier sobre aceleradores Tenstorrent: sirve para validar pipelines de cuantización y empaquetado Strata contra el modelo MXFP4 de referencia, midiendo divergencia KL y throughput antes de llevar modelos propios al stack `tt-model`.
- Investigación en eficiencia energética de inferencia: el perfil reportado (10,24 J/token, 184,2 W con 18 tok/s) permite comparar de forma reproducible con GPUs de centros de datos en escenarios de un solo usuario.
- Evaluación de infraestructura alternativa a GPU: útil para equipos que quieran comprobar la viabilidad de servir un MoE de 422B sin depender de H100/H200, siempre con la restricción de contexto de 4 224 tokens.
- Generación de texto interactiva de baja concurrencia: un usuario único con prompts de hasta ~4 000 tokens puede obtener respuestas a 18 tok/s, suficiente para asistentes locales con latencia de 2,31 s de TTFT.
- Benchmark interno de kernels: el checkpoint actúa como carga de referencia para medir mejoras en kernels Tensix, configuración tp4-i y reparto de expertos entre los cuatro chips.
- Validación de fidelidad de cuantización: la tabla de KL (WikiText, held-out, chat) puede reproducirse para caracterizar cómo cambia la calidad al variar el esquema de cuantización.
- Demostración reproducible con agentes: la propia card propone un flujo de quickstart reproducible mediante un prompt para agentes de código, útil en entornos de evaluación automatizada.

## Benchmarks y rendimiento

Métricas de rendimiento publicadas para el perfil p300x2:

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill | Decode | Potencia | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 2,31 s | 221,2 tok/s | 18,0 tok/s | 184,2 W | 10,24 | Expertos repartidos entre 4 chips; variante d0: 15,6 tok/s, 173,3 W, 31,35 GiB/chip |

Según la card, el modelo sostiene 18,0 tok/s hasta 2 048 tokens de salida y baja a 15,6 tok/s por encima de esa longitud. Está ejecutándose en TT-QuietBox 2 (180 W por chip) con batch 1.

Tabla de fidelidad frente al modelo MXFP4 nativo (KL sobre 3 060 tokens, menor es mejor):

| Build | KL WikiText | KL held-out | KL chat | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs tt-model | 0,9446 | 0,4618 | 0,2875 | 0,5646 | 72,9 % |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 128 GB de GDDR6 en Blackhole P300x2; el reparto por chip es de 31,35 GiB en la variante d0.
- GPU/aceleradores recomendados: Tenstorrent Blackhole P300x2 (2x p300c, anillo 1x4) con TT-KMD >= 2.11 sobre Linux x86_64. No es compatible con GPU NVIDIA o AMD.
- Consumer GPU: no cabe. Los 138 GiB de store propietario descartan RTX 4090, RTX 5090 y similares, además de que el formato solo se ejecuta en tensores Tensix.
- Almacenamiento: descarga de 240 GiB y store de 138 GiB empaquetado en el primer arranque; se conservan ambos salvo que se pase `--store`.
- Despliegue: únicamente mediante `tt-model` (tenstorrent/tt-model-manager); los tags mencionan vLLM, pero la card no detalla soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 2,31 s, prefill de 221,2 tok/s y decode de 18,0 tok/s (bajo 2 048 tokens de salida) o 15,6 tok/s (por encima).
- Arranque: la primera ejecución compila kernels y tiene un coste adicional; las posteriores tardan aproximadamente 3 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto en ejecución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model | 422B / 24B | 4 224 tokens (runtime) | Mistral 5 Ecosystem Open-Weight License | Tenstorrent Blackhole P300x2 vía tt-model | KL 0,5646 frente a MXFP4; 18 tok/s, 10,24 J/tok |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | No disponible | No disponible | Hugging Face (formato nativo MXFP4) | Modelo de referencia; se ejecuta en hardware estándar, no se reportan cifras aquí |
| NemoChonk-Flash-422B-A24B-Preview-Strata (variante d0) | 422B / 24B | No disponible | No disponible | Repo de Xylolabs | Variante con 15,6 tok/s, 173,3 W y 31,35 GiB/chip |
| Otros MoE de ~400B con ~20-25B activos | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Texto únicamente: no acepta entrada multimodal.
- Un solo usuario: `max_num_seqs: 1` impide batching concurrente; no sirve como backend para aplicaciones multiinquilino.
- Contexto efectivo de 4 224 tokens: notablemente corto para tareas que requieran documentos largos o agentes con muchas vueltas; el modelo base puede admitir más, pero el runtime limita.
- Divergencia KL media de 0,5646 y Top-1 de 72,9 % frente al MXFP4 nativo: implica pérdida de fidelidad apreciable, especialmente en WikiText (KL 0,9446); conviene validar tareas concretas antes de producción.
- Rendimiento dependiente de longitud: cae de 18,0 a 15,6 tok/s por encima de 2 048 tokens de salida.
- Licencia "other" con nombre mistral-5-ecosystem-open-weight-license: no es una licencia open source estándar; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- Requiere hardware propietario Tenstorrent (Blackhole), TT-KMD >= 2.11 y el stack `tt-model`; no hay portabilidad a GPU ni formatos alternativos como GGUF.
- El primer arranque compila kernels y consume 240 GiB de disco además del store de 138 GiB.
- Riesgo de alucinación y sesgos no evaluados en la información proporcionada: no hay estudios publicados en la card del checkpoint.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; los nombres Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- Idiomas soportados no documentados; no se garantiza calidad fuera del inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Configuración de despliegue: https://github.com/tenstorrent/tt-model-manager
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model/blob/main/BENCHMARKS.md
- Licencia de pesos: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model/blob/main/LICENSE
