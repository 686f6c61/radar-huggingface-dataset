# Xylolabs/Qwen3-4B-Thinking-2507-DEEPX

## Resumen

Qwen3-4B-Thinking-2507-DEEPX es una compilación del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen en grafos DXNN cuantizados a 6 y 8 bits, publicada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No es un modelo entrenado de nuevo: es un artefacto de despliegue que traduce los pesos del modelo base a 56 grafos (una capa `l00_qkv`, 36 bloques transformer fusionados y 19 shards de LM-head) que permanecen residentes en 3,35 GiB de DRAM de la NPU sin intercambios de banco.

El problema que resuelve es la ejecución de un modelo de razonamiento de 4.000 millones de parámetros en aceleradores de borde con memoria muy limitada, donde una implementación FP16 estándar no cabe. El modelo base es un transformer causal de 4,0B parámetros (3,6B sin embeddings), 36 capas, atención con GQA (32 cabezas Q, 8 KV) y 262.144 tokens de contexto nativo, entrenado en modo thinking exclusivamente.

Es relevante ahora porque demuestra que la decodificación en NPU de borde, con cuantización mixta 6/8 bits, mantiene una fidelidad alta frente a PyTorch FP32 (KL de 0,0382 en WikiText-2 y top-1 del 91,3 %) a cambio de un throughput de aproximadamente 10 tok/s, suficiente para asistentes locales de razonamiento y pipelines offline sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; la configuracion de ejemplo del runtime usa `--ctx 2176` |
| Tipos de cuantizacion | Mixta: grafos DXNN de 6 y 8 bits (KV cache configurable: FP32, int8 o bit-exacto frente a FP32) |
| Idiomas soportados | No disponibles en los metadatos; la card menciona pruebas en ingles y coreano (EN/KO) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-4B-Thinking-2507) |
| Formato de pesos | Grafos DXNN propietarios en `model/graphs` y pack en `model/pack` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer decoder-only denso de 36 capas y 4,0B parámetros, con atención de grupo por consultas (32 cabezas de consulta y 8 de clave-valor) y una ventana de 262.144 tokens. Se entrenó en dos fases (pretraining y post-training) y está especializado en modo thinking: la plantilla de chat inserta la etiqueta think de apertura de forma automatica, de modo que la salida puede contener solo la etiqueta de cierre. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

Sobre el modelo base, Xylolabs aplica un proceso de compilación y cuantización (el repositorio asociado se llama `tensix-bfp-gptq`, lo que sugiere GPTQ con representación bfp) que produce 56 grafos DXNN: la capa QKV inicial, los 36 bloques transformer fusionados y 19 shards de LM-head. La cuantización es mixta de 6 y 8 bits, convalidados contra PyTorch FP32 en WikiText-2 y en un conjunto de chat de 315 filas.

## Capacidades

- Generación de texto autoregresiva con modo thinking obligatorio (etiquetas think insertadas por la plantilla).
- Razonamiento lógico, matemáticas, ciencia y programación, con mayor longitud de razonamiento que la versión instruct del mismo tamaño.
- Seguimiento de instrucciones y uso de herramientas (tool calling), según la model card del modelo base.
- Comprensión de contexto largo: hasta 262.144 tokens en el modelo base; la configuración de ejecución de ejemplo limita a 2.176 tokens de contexto.
- Capacidades multilingües: la card del base no detalla la lista de idiomas; las pruebas de verificación del runtime cubren inglés y coreano.
- Ejecución en NPU DX-M1 con los 56 grafos residentes en 3,35 GiB de DRAM y sin particionado de banco.
- Modo de KV cache int8 opcional, además de FP32 y bit-exacto frente a FP32.

## Casos de uso

- Asistente de razonamiento local en dispositivos de borde: el modelo se embarca en una tarjeta DX-M1 (M.2, PCIe 3.0 x4) con ~3,35 GiB de DRAM de NPU y atiende consultas complejas de matemáticas, lógica o programación sin GPU ni conexión a la nube.
- Generación de explicaciones técnicas y resúmenes de documentos largos: el base admite 262.144 tokens de contexto, útil para digestionar informes o transcripciones extensas cuando se dispone de más DRAM y se reduce el `--ctx` para ajustarse a la capacidad de la tarjeta.
- Automatización de código en entornos aislados: el base soporta tool calling, por lo que puede integrarse en un cliente que envíe comandos a un intérprete o a un ejecutor de tests; el throughput de ~10 tok/s lo hace adecuado para procesos no interactivos o batch.
- Tutoría offline en aulas o fábricas: un PC x86-64 con DX-M1 y el runtime `dx-open-runtime` puede desplegar sesiones de preguntas y respuestas de razonamiento sin depender de servicios externos.
- Evaluación de calidad de modelos de razonamiento en hardware de borde: el repositorio incluye métricas de KL, top-1 y comprobaciones de thinking en silicio real, lo que sirve para validar cuantizaciones alternativas frente a FP32.
- Prototipado con agentes de programación: la card incluye un prompt listo para que un agente instale el runtime, descargue el pack y ejecute `dx_open_llm`, acelerando la incorporación del modelo a flujos de desarrollo.

## Benchmarks y rendimiento

Resultados medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, firmware 2.8.1 y `dx_open_llm` (runtime `dx-open-runtime`), con prompt WikiText-2 de 128 tokens y 128 tokens greedy, mediana de 3 ejecuciones en frío (59-61 °C). Precisión medida frente a PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 9,77 tok/s (102,3 ms/tok) |
| Decode (`--async-reap`, bit-exacto frente a KV FP32) | 9,92 tok/s (100,8 ms/tok) |
| Decode (`--kv-dtype int8`) | 10,14 tok/s (98,7 ms/tok) |
| Huella en NPU | 3,35 GiB (56 grafos, carga en 2,18-2,26 s) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0382 / 91,3 % |
| Chat KL / top-1 (315 filas) | 0,0485 / 92,1 % |
| Comprobacion de thinking en silicio (7 items, EN/KO) | 6/7 (el septimo se corto por el limite de tiempo; FP32: 6/7) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2 con PCIe 3.0 x4); el modelo ocupa 3,35 GiB de DRAM de la NPU con los 56 grafos residentes.
- Host x86-64 con Ubuntu 26.04, extensiones AVX2/FMA, `dxm1-open` y `curl` para instalar el runtime.
- GPU: no aplicable; el artefacto DXNN no se ejecuta en GPUs convencionales.
- No cabe en GPUs de consumo con este formato; para consumir el modelo base serían necesarios formatos estándar (safetensors/GGUF) y un runtime distinto.
- Opciones de despliegue: `dx-open-runtime` (`dx_open_llm` desde v0.1.2; el ejemplo usa v0.7.2) y la libreria `dxrt`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,77-10,14 tok/s según el modo de KV cache; 100,8-102,3 ms por token; carga de grafos en 2,18-2,26 s.
- Requisito de modelado: se descarga el repositorio completo (~4,4 GB) en local con `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime / hardware | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-DEEPX (este) | 4,0B | 262.144 nativos; 2.176 en el ejemplo | dx-open-runtime sobre DX-M1 | Apache 2.0 | Cuantizacion mixta 6/8 bits, ~10 tok/s, 3,35 GiB en NPU |
| Qwen3-4B-Thinking-2507 (base) | 4,0B | 262.144 | Transformers, vLLM, llama.cpp (según card del base) | Apache 2.0 | Requiere GPU de consumo o servidor; no corre en NPU DX-M1 sin compilación |
| Qwen3-30B-A3B Thinking | 30B (MoE, 3B activos) | no disponible en la información | no disponible | no disponible | Referenciado en la tabla de rendimiento del base; mayor calidad, no cabe en DX-M1 |

Los datos comparativos de rendimiento entre variantes de Qwen3-4B no aparecen completos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona en modo thinking; no hay modo instruct alternativo y el razonamiento consume muchos tokens de salida, lo que penaliza la latencia en un acelerador de ~10 tok/s.
- La cuantización mixta 6/8 bits introduce pérdida de fidelidad frente a FP32 (KL 0,0382 en WikiText-2), aceptable pero no nula.
- La ventana de 262.144 tokens del base no se puede aprovechar con la DRAM de 3,35 GiB del DX-M1; el ejemplo limita a 2.176 tokens.
- Riesgo de alucinación propio de los modelos de razonamiento de 4B, especialmente en tareas de conocimiento factual y fuera del dominio de entrenamiento.
- Idiomas: no hay lista oficial de idiomas en los metadatos del artefacto; las pruebas solo cubren inglés y coreano.
- Licencia Apache 2.0: uso comercial permitido con atribución; se recomienda revisar el archivo NOTICE del repo.
- El artefacto es un proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Requiere Ubuntu 26.04 x86-64 y la versión de firmware 2.8.1 para reproducir las métricas publicadas; versiones distintas pueden degradar la precisión o el rendimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Revisión concreta del base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/tree/768f209d9ea81521153ed38c47d515654e938aea
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación (v0.7.2): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en tags: arxiv:2505.09388
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Chat: https://chat.qwen.ai/
