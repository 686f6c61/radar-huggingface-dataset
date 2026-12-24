# Xylolabs/LFM2.5-2.6B-Mobilint-ARIES

## Resumen

LFM2.5-2.6B-Mobilint-ARIES es un paquete de cuantización e empaquetado para NPU de Mobilint ARIES (MLA100) del modelo LiquidAI/LFM2.5-2.6B, publicado por Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint BF16 original al formato `.mxqpack` propietario de la NPU MLA100, con precisión W8A16/O16 (activaciones y salida en 16 bits, pesos en 8 bits) y un empaquetado `Global8` de 8 núcleos con prefill batchado `M=64`.

El modelo base es un transformer híbrido de 2,69B de parámetros y 30 capas (22 bloques de convolución corta con doble compuerta y 8 capas de atención GQA), entrenado con 34 billones de tokens y con una ventana de contexto de 131.072 tokens. Está orientado a despliegue en dispositivo y a cargas agenticas: tool calling, seguimiento de instrucciones y razonamiento multi-paso. Su relevancia reside en que demuestra la ejecución de un modelo de 2,6B en una NPU dedicada con un consumo medido de 24,54 W y 20,20 tok/s en decodificación codiciosa.

La distribución se realiza a través de los repositorios `aries-open-compiler`, `aries-open-runtime` y `aries-open-driver`, y requiere hardware Mobilint MLA100 en `/dev/aries0`. La licencia es LFM Open License v1.0, con restricción para uso comercial en entidades con ingresos anuales de 10 millones de dólares o más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 22 bloques de convolución corta con doble compuerta + 8 capas de atención GQA (30 capas) |
| Parámetros totales | 2,69B (2,6B en la denominación comercial) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | W8A16/O16 empaquetado en `.mxqpack` (Global8); checkpoint base en BF16 |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, japonés, coreano y español (según metadatos del repo); la model card upstream añade italiano, portugués, vietnamita, tailandés e indonesio |
| Licencia | LFM Open License v1.0 (`other`, `license_name: lfm1.0`) |
| Formato de pesos | `.mxqpack` (formato propietario Mobilint ARIES); el modelo base en safetensors BF16 |
| Vocabulario | 128.000 tokens |
| Tamaño del repo | 3,3 GB |
| Tamaño del bundle | 3,28 GB |
| DRAM de la NPU | 2,54 GiB |
| Librería | `mobilint` |
| Modelo base | LiquidAI/LFM2.5-2.6B (commit `3048f2902e`) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-2.6B emplea una arquitectura híbrida que combina 22 bloques de convolución corta con doble compuerta (`shortconv`) y 8 capas de atención con query grouping (GQA), sobre un total de 30 capas. Esta combinación busca reducir el coste de atención en contextos largos manteniendo capacidad de modelado local. El vocabulario es de 128.000 tokens y la ventana de contexto alcanza 131.072 tokens.

El entrenamiento del modelo base consumió 34 billones de tokens. Según la model card upstream, el modelo recibió post-entrenamiento agentico, incluyendo aprendizaje por refuerzo dentro de los entornos de agentes más utilizados para mejorar la compatibilidad con herramientas y flujos multi-paso. La variante publicada por Xylolabs parte del checkpoint BF16 y aplica una cuantización W8A16/O16 junto con un empaquetado `Global8` (8 núcleos, prefill batchado `M=64`) mediante el compilador `aries-open-compiler` (commit `aa00f0a`). La conversión fue realizada por Jiyong Youn (hletrd) en Xylolabs Inc.

## Capacidades

- Generación de texto en ocho idiomas declarados en el repo: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Razonamiento e instrucciones multi-paso, con post-entrenamiento agentico según la model card upstream.
- Uso de herramientas y function calling, entrenado dentro de entornos de agentes.
- Seguimiento de instrucciones con ventana de contexto de hasta 131.072 tokens.
- Ejecución en NPU Mobilint MLA100 mediante `aries-rt` v0.2.1 o superior, con plantilla de chat aplicada por el runtime (`--chat`).
- Capacidad de empaquetado y compilación con `aries-open-compiler` para ejecución en el hardware ARIES.
- No es multimodal: la model card upstream lo describe como modelo general-purpose solo de texto.

## Casos de uso

- Atención al cliente en dispositivo: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, ejecutándose en una NPU MLA100 con 2,54 GiB de DRAM y 24,54 W de consumo medido, lo que permite desplegarlo en equipos locales sin GPU dedicada.
- Agentes de investigación y resumen: el modelo base se distribuye con una demo de agente de investigación en navegador; la versión ARIES puede integrarse en pipelines locales que consultan fuentes y resumen respuestas.
- Automatización de flujos con tool calling: el post-entrenamiento agentico permite encadenar llamadas a funciones dentro de harnesses de agentes, con latencia de 207,3 ms hasta el primer token en un prompt de 128 tokens.
- Generación de código en local: con 131.072 tokens de contexto y plantilla de chat, puede completar funcionalidades y revisar fragmentos extensos en una estación de trabajo sin GPU.
- Procesamiento multilingüe en el borde: soporta inglés, español, francés, alemán, árabe, chino, japonés y coreano, útil para dispositivos con usuarios de varios idiomas.
- Prototipado de pipelines agenticos con NPU: el bundle `.mxqpack` permite validar el comportamiento de un modelo de 2,6B en hardware MLA100 antes de decidir un despliegue mayor, usando las métricas de fidelidad frente a FP32 (KL de 0,0067 en WikiText-2 y 0,0033 en chat EN+KO).
- Despliegue energéticamente contenido: el consumo medido de 1,215 J/token y 24,54 W lo hace adecuado para entornos con restricciones térmicas o de alimentación.

## Benchmarks y rendimiento

Resultados medidos en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación codiciosa, `Global8` con prefill batchado `M=64`), evaluados sobre WikiText-2 de 256 tokens y prompts de chat en inglés y coreano frente a FP32 de Hugging Face.

| Métrica | Valor |
|---|---|
| Precisión | W8A16 (Global8) |
| Tamaño del bundle | 3,28 GB |
| DRAM de la NPU | 2,54 GiB |
| Fidelidad WikiText-2 | KL 0,0067 (95,31 % top-1) |
| Fidelidad chat EN+KO | KL 0,0033 (98,05 % top-1) |
| Throughput (tg128) | 20,20 tok/s |
| TTFT @128 | 207,3 ms |
| Consumo | 24,54 W |
| Energía por token | 1,215 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card upstream menciona para el modelo base 220 tok/s en Apple M5 Max y 113 tok/s en CPU AMD Ryzen, en menos de 2,5 GB de memoria, sin cifras de benchmarks de calidad.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint MLA100, accesible como `/dev/aries0`. El bundle `.mxqpack` no está pensado para GPU ni CPU convencionales.
- DRAM de la NPU: 2,54 GiB para el bundle W8A16/O16 `Global8`.
- Repo descargado: 3,3 GB en disco.
- Software: `aries-open-runtime` v0.2.1 o superior, `aries-open-driver` (commit `13c3856` como referencia), `aries-rt` v0.2.1 o posterior. Con versiones anteriores, `--chat` no aplica la plantilla de chat del modelo.
- Plataforma de referencia de las mediciones: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, enlace PCIe 4.0 x8, firmware 1.2.8.
- Throughput medido: 20,20 tok/s en `tg128`; TTFT de 207,3 ms en 128 tokens; 24,54 W y 1,215 J/token.
- Opciones de despliegue: `aries-rt pack-llm` con el comando de descarga `hf download Xylolabs/LFM2.5-2.6B-Mobilint-ARIES --local-dir ...`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este bundle.
- No cabe en GPU de consumo: el formato `.mxqpack` es específico de la NPU MLA100. Para el modelo base sin empaquetar, la model card upstream cita 220 tok/s en Apple M5 Max y 113 tok/s en CPU AMD Ryzen con menos de 2,5 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / formato | Hardware | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/LFM2.5-2.6B-Mobilint-ARIES | 2,69B | 131.072 | W8A16/O16, `.mxqpack` | NPU MLA100 | LFM1.0 | 20,20 tok/s y 24,54 W en MLA100 |
| LiquidAI/LFM2.5-2.6B | 2,69B | 131.072 | BF16, safetensors | GPU, CPU, NPU | LFM1.0 | Modelo base; 220 tok/s en M5 Max y 113 tok/s en Ryzen según la model card |
| LiquidAI/LFM2.5-2.6B-Base | 2,6B | No disponible en la información | BF16 | GPU, CPU | LFM1.0 | Checkpoint preentrenado para ajuste fino |

No se dispone de datos de rendimiento frente a otros modelos de tamaño comparable en la información proporcionada, por lo que la comparación se limita a variantes de la misma familia y al mismo modelo base.

## Limitaciones y advertencias

- Vincuación al hardware: el bundle `.mxqpack` solo se ejecuta en NPU Mobilint MLA100; no es portable a GPU ni a otras NPU sin recompilación.
- Dependencia de versiones: con `aries-rt` anterior a v0.2.1, la opción `--chat` no aplica la plantilla de chat del modelo, lo que degrada los resultados en prompts conversacionales.
- Licencia: LFM Open License v1.0. El uso comercial por entidades con ingresos anuales de 10 millones de dólares o más requiere una licencia independiente de Liquid AI, Inc.
- Sesgos y alucinación: la información disponible no documenta evaluaciones de sesgos ni tasas de alucinación del modelo base. Al ser un modelo de 2,69B, cabe esperar degradación en tareas de conocimiento extenso frente a modelos mayores, aunque no hay datos que lo cuantifiquen aquí.
- Fidelidad de la cuantización: la pérdida medida frente a FP32 es de KL 0,0067 (95,31 % top-1) en WikiText-2 y 0,0033 (98,05 % top-1) en chat EN+KO; en tareas sensibles a la precisión puede aparecer deriva adicional.
- Idiomas: los metadatos del repo declaran 8 idiomas, mientras que la model card upstream enumera más (incluyendo italiano, portugués, vietnamita, tailandés e indonesio). La cobertura real de ese último grupo no está validada en la información disponible.
- Marcas: "Mobilint" y "ARIES" son marcas de Mobilint, Inc. El proyecto es independiente y no está afiliado ni respaldado por Mobilint.
- Uso en producción: no se documentan evaluaciones de seguridad, control de contenido ni pruebas de estrés; las métricas publicadas se limitan a un único hardware y a prompts cortos de chat y WikiText-2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Modelo base preentrenado: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de la NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repo de GPTQ (referencia de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de LFM2.5-2.6B: https://www.liquid.ai/blog/lfm2-5-2-6b
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Demo de agente de investigación en navegador: https://huggingface.co/spaces/LiquidAI/LFM2.5-2.6B-WebGPU
- Playground de Liquid: https://playground.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Paper referenciado en los metadatos: arxiv:2511.23404
