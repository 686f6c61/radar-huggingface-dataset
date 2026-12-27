# Xylolabs/Qwen3.5-2B-Mobilint-ARIES

## Resumen

Qwen3.5-2B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` para el acelerador NPU Mobilint MLA100 (denominación comercial ARIES), derivado del modelo Qwen3.5-2B de Alibaba (`Qwen/Qwen3.5-2B`, commit `15852e8c16`). Lo han cuantizado y empaquetado Jiyong Youn (hletrd) desde Xylolabs Inc., un proyecto independiente de la comunidad que no está afiliado, respaldado ni patrocinado por Mobilint, Inc.

El modelo base es un transformer causal de 2.000 millones de parámetros con arquitectura híbrida que combina Gated DeltaNet (atención lineal) y atención con compuertas, pensado para inferencia de alto rendimiento con baja latencia. Esta versión concreta (W8A16 en configuración Global8, 8 núcleos de prefill batcheado con `M=64`) ocupa 2,94 GB en disco y requiere 1,77 GiB de DRAM del NPU, con una calidad medida de KL 0,0017 en WikiText-2 y 0,0015 en chat EN+KO respecto al original en FP32.

Su relevancia radica en ofrecer un despliegue de LLM de 2B sobre hardware NPU dedicado con consumo medido de 23,79 W y 0,892 J/token a 26,68 tok/s, lo que lo hace atractivo para entornos embebidos o de bajo consumo donde una GPU no es viable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 6 bloques compuestos por 3 × (Gated DeltaNet -> FFN) y 1 × (Gated Attention -> FFN) |
| Parámetros totales | 2B (modelo base); dimensión oculta 2048, 24 capas |
| Parámetros activos | No aplica en el empaquetado ARIES (el modelo base declara MoE disperso en la familia Qwen3.5, pero no se detallan parámetros activos para la variante de 2B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | W8A16 con estrategia Global8; formato `.mxqpack` |
| Idiomas soportados | Inglés, chino, coreano y multilingüe (metadatos); el modelo base declara 201 idiomas y dialectos; `aries-rt` v0.1.5 o superior corrige problemas con texto en hindi, bengalí, vietnamita descompuesto y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para `aries-rt` / NPU MLA100); el modelo base se distribuye en safetensors para Transformers, vLLM, SGLang y KTransformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura híbrida con 24 capas y dimensión oculta de 2048, con un patrón de 6 bloques repetidos, cada uno formado por tres sub-bloques de Gated DeltaNet seguidos de un sub-bloque de Gated Attention. Las capas de Gated DeltaNet tienen 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; las de Gated Attention usan 8 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. El vocabulario está compuesto por 248.320 entradas con relleno.

La familia Qwen3.5 introduce fusión temprana de tokens multimodales (visión-lenguaje) y un enfoque híbrido de Gated Delta Networks más mezcla dispersa de expertos. El entrenamiento combinó pre-entrenamiento y post-entrenamiento con escalado de aprendizaje por refuerzo en entornos de hasta un millón de agentes, según la model card del modelo base. Los datos concretos de tokens y la composición del dataset no se detallan en la información disponible. En el empaquetado ARIES se ha cuantizado con precisión W8A16 y perfil Global8 para el runtime `aries-rt` (v0.1.5 o posterior), reduciendo el tamaño a 2,94 GB y la DRAM del NPU a 1,77 GiB.

## Capacidades

- Generación de texto causal en inglés, chino y coreano, con soporte declarado multilingüe.
- Comprensión de imágenes y visión gracias a la fusión temprana multimodal del modelo base (aunque el empaquetado ARIES está etiquetado como `text-generation`).
- Razonamiento y resolución de problemas de código y matemáticas a nivel del modelo base Qwen3.5-2B.
- Ejecución sobre NPU MLA100 con intervención mínima del CPU anfitrión, mediante el runtime `aries-rt`.
- Chat estructurado a través de la bandera `--chat` de `aries-rt`.
- El modelo base soporta tool calling, agentes y razonamiento de varios pasos, aunque no se detallan en el empaquetado ARIES.
- No se documentan modos especiales como etiquetas think o visión para el empaquetado NPU.

## Casos de uso

- Despliegue en dispositivos con NPU MLA100: el paquete `.mxqpack` se carga directamente en el runtime para ejecutar inferencia local sin GPU, con 26,68 tok/s medidos y 23,79 W de consumo, adecuado para dispositivos de borde o cajas con presupuesto térmico reducido.
- Asistente conversacional embebido para usuarios coreanos o chinos: el modelo soporta inglés, chino, coreano y multilingüe, y la ejecución mediante `--chat` permite conversaciones multi-turno en hardware de bajo consumo.
- Prototipado de agentes en entornos de laboratorio: el modelo base está pensado para prototipado y fine-tuning específico, y el paquete ARIES facilita validar flujos de agente en NPU antes de llevar el modelo a producción.
- Generación de texto de bajo coste energético: con 0,892 J/token medidos, encaja en casos donde el coste energético por token es el principal criterio, como logging continuo o resúmenes periódicos.
- Pruebas de cuantización y despliegue: útil para investigadores que quieran comparar la fidelidad de la cuantización W8A16 (KL 0,0017 en WikiText, 95,70% top-1) frente a FP32 en tareas de evaluación estándar.
- Demostraciones con `aries-rt`: la guía de inicio rápido con `aries-rt pack-llm` permite lanzar prompts directos para validar el stack (driver, runtime y modelo) en una máquina con Ryzen 5 9600X y PCIe 4.0 x8.

## Benchmarks y rendimiento

Las métricas disponibles corresponden a la evaluación del empaquetado respecto al modelo FP32 original, medidas en WikiText-2 (256 tokens) y en prompts de chat EN+KO:

| Métrica | Valor |
|---|---|
| Precisión | W8A16 (Global8) |
| Tamaño en disco | 2,94 GB |
| DRAM del NPU | 1,77 GiB |
| WikiText-2 KL / top-1 | 0,0017 / 95,70% |
| Chat EN+KO KL / top-1 | 0,0015 / 96,48% |
| Throughput (MLA100) | 26,68 tok/s |
| TTFT @128 | 342 ms |
| Consumo | 23,79 W |
| Eficiencia energética | 0,892 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador NPU Mobilint MLA100 (ARIES) con conexión PCIe 4.0 x8, firmware 1.2.8 en las mediciones.
- 1,77 GiB de DRAM del NPU en la configuración W8A16 Global8.
- Máquina anfitriona recomendada por el autor para las cifras publicadas: Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS.
- No cabe en GPU de consumo: el formato `.mxqpack` solo es compatible con el runtime de NPU de Mobilint, no con CUDA ni con GPUs convencionales.
- Software necesario: `aries-open-driver`, `aries-open-runtime` (`aries-rt` v0.1.5 o posterior) y acceso a `/dev/aries0`.
- No se describen opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este paquete, ya que el formato de pesos es específico de `aries-rt`.
- Latencia y throughput medidos: TTFT @128 de 342 ms y 26,68 tok/s con decodificación voraz y prefills por lotes de `M=64` en 8 núcleos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B (original) | 2B | No disponible | Transformers, vLLM, SGLang, KTransformers | Apache-2.0 | Hugging Face (`Qwen/Qwen3.5-2B`) |
| Qwen3.5-2B-Mobilint-ARIES | 2B | No disponible | NPU Mobilint MLA100 (ARIES) | Apache-2.0 | Hugging Face (`Xylolabs/Qwen3.5-2B-Mobilint-ARIES`) |
| Qwen3.5 (familia) | No disponible | No disponible | Transformers y ecosistema Qwen | Apache-2.0 | Qwen Chat y Hugging Face |

El paquete ARIES es esencialmente una versión cuantizada del Qwen3.5-2B original, restringida al runtime de NPU de Mobilint, por lo que no hay comparaciones directas de rendimiento con alternativas fuera de ese hardware en la información disponible.

## Limitaciones y advertencias

- El paquete `.mxqpack` solo funciona con la NPU MLA100 y el stack `aries-rt`; no es portable a CUDA, ROCm ni CPU.
- Las versiones de `aries-rt` anteriores a la 0.1.5 rechazan texto en hindi, bengalí, vietnamita descompuesto y coreano.
- La decodificación voraz limita la calidad de generación en tareas abiertas; no se han documentado muestreos alternativos en el empaquetado.
- El modelo base está orientado a prototipado, fine-tuning específico e investigación, no a producción de alto valor añadido.
- No se detallan sesgos conocidos ni riesgo de alucinación del modelo base en la información disponible.
- La longitud de contexto del modelo no se especifica en la información proporcionada.
- Es un proyecto de la comunidad, no afiliado ni respaldado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener el aviso de NOTICE y el aviso de licencia del modelo base.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Repositorio del compilador: https://github.com/XylolabsInc/aries-open-compiler
- Repositorio del runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio del driver: https://github.com/XylolabsInc/aries-open-driver
- Métricas de benchmark del NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Documentos locales del paquete: `BENCHMARKS.md`, `MANIFEST`, `LICENSE`, `NOTICE` dentro del repositorio de Hugging Face.
