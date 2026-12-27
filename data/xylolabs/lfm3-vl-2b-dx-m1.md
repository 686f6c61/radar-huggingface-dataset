# Xylolabs/LFM3-VL-2B-DX-M1

## Resumen

LFM3-VL-2B-DX-M1 es una compilación del decodificador de texto del modelo visión-lenguaje LiquidAI/LFM3-VL-2B para la NPU DEEPX DX-M1, publicada por Xylolabs. El paquete no contiene los pesos en formato estándar de PyTorch (safetensors), sino grafos compilados en formato DXNN/DXRT: grafos de 6 bits para la decodificación autoregresiva y grafos INT8 que procesan el prompt en bloques de 128 tokens. Las operaciones de embeddings, normalizaciones, convoluciones cortas, atención y muestreo se ejecutan en el host (CPU x86-64 con AVX2/FMA), mientras que las proyecciones densas se descargan en la NPU.

El proyecto es relevante porque demuestra la viabilidad de ejecutar un modelo multimodal de 2B parámetros en hardware de borde dedicado para inferencia de IA (NPU de bajo consumo en formato M.2), con una tasa de decodificación medida de 23,5 tokens/s y un TTFT de 294,6 ms sobre PCIe 3.0 x4. La ficha del repositorio ocupa 3.4 GB y requiere un runtime específico (dx-open-runtime v0.7.2) en Ubuntu 26.04.

Es un proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX, y la licencia del modelo base se mantiene bajo LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LiquidAI/LFM3-VL-2B (decodificador de texto con capas convolucionales cortas y atención; el codificador de visión se distribuye aparte como LFM3-VL-2B-Vision-DEEPX) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es de 2B según su nombre) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 1024 tokens en el ejemplo de uso (`--ctx 1024`); el máximo no se indica |
| Tipos de cuantizacion | Grafos NPU de 6 bits (decodificación) e INT8 (prompt, bloques de 128 tokens) |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (etiqueta `license: other` con `license_name: lfm1.0`) |
| Formato de pesos | Grafos compilados DXNN/DXRT (`model/pack` y `model/graphs`); no safetensors ni GGUF |
| Tamaño del repositorio | 3.4 GB |
| Libreria | dxrt |
| Modelo base | LiquidAI/LFM3-VL-2B (relación: quantized) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El paquete es una recompilación de inferencia, no un modelo entrenado desde cero. Se parte de LiquidAI/LFM3-VL-2B y se compila únicamente su decodificador de texto para la NPU DX-M1. La ejecución está particionada: la NPU ejecuta grafos de 6 bits (decodificación) e INT8 (prompt en bloques de 128 tokens), y el host ejecuta embeddings, normalizaciones, convoluciones cortas, atención y muestreo. El codificador de visión se descarga por separado en el repositorio Xylolabs/LFM3-VL-2B-Vision-DEEPX.

No hay información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica del paquete es el pipeline de cuantización y compilación para NPU (denominado tensix-bfp-gptq en los repositorios de Xylolabs) y la división híbrida NPU/host que permite la ejecución completa en un dispositivo M.2.

## Capacidades

- Generación de texto autoregresiva con cuantización híbrida 6 bits/INT8 sobre NPU.
- Procesamiento de imágenes mediante el codificador de visión separado LFM3-VL-2B-Vision-DEEPX.
- Razonamiento conversacional básico: el ejemplo oficial produce "The capital of France is Paris." a partir de un prompt de chat con etiquetas think.
- Prompt de chat con formato tipo ChatML (`<|im_start|>`, `<|im_end|>`).
- Decodificación greedy soportada en el runtime (el benchmark usa 128 tokens greedy).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card incluye un "Quickstart with agents" que es simplemente una instrucción para un agente de programación que instale el runtime.
- Capacidades multilingües: no disponibles.
- Capacidad de visión: sí, siempre que se despliegue el modelo de visión separado.

## Casos de uso

- Asistentes embebidos en kioscos o dispositivos industriales sin GPU: el decodificador corre en una NPU DX-M1 (M.2, PCIe 3.0 x4) consumiendo 2,61 GiB de grafos, lo que permite integrar un modelo de 2B parámetros en equipos de bajo consumo.
- Análisis visual en borde: combinando este paquete con LFM3-VL-2B-Vision-DEEPX se puede describir o responder preguntas sobre imágenes capturadas localmente sin salir del dispositivo.
- Preprocesamiento de documentos en flotas de dispositivos: resumen y clasificación de textos con una latencia de decodificación de 42,46 ms/token, adecuado para tareas por lotes en hardware sin GPU.
- Prototipado de aplicaciones edge con presupuesto térmico y energético limitado: los benchmarks se midieron con temperaturas iniciales de 70 °C o menos, lo que documenta el comportamiento térmico real en un M.2.
- Evaluación de pipelines de cuantización 6 bits/INT8: la ficha reporta métricas de fidelidad (KL 0,0323 en WikiText-2, 0,0090 en chat, y respuesta correcta en 27/33 frente a 26/33 en BF16), útil para quienes quieran validar si su cuantización introduce regresiones.
- Integración en entornos de automatización con datos confidenciales: todo corre localmente sobre NPU + CPU, sin necesidad de servicios en la nube, para casos donde la privacidad es un requisito.
- Benchmarking de silicio NPU frente a llama.cpp: la propia card referencia una comparación con llama.cpp Q4_K_M y con las cifras publicadas por DEEPX en BENCHMARKS.md.

## Benchmarks y rendimiento

Los datos publicados se obtienen en un DX-M1 M.2 (PCIe 3.0 x4) junto a un Ryzen 5 9600X con dxm1-open 3.2.2, proceso completo sobre un prompt WikiText-2 de 128 tokens seguido de 128 tokens greedy, media de 4 ejecuciones iniciadas a 70 °C o menos.

| Metrica | Valor |
|---|---:|
| Decode | 23,5 tok/s (42,46 ms/tok) |
| TTFT | 294,6 ms |
| Grafos NPU | 2,61 GiB (90 grafos de decode, 120 de prompt) |
| WikiText-2 KL / top-1 | 0,0323 / 91,9 % |
| Chat KL / top-1 | 0,0090 / 98,1 % |
| Answer check | 27/33 (BF16: 26/33, ninguno perdido) |

No se han publicado resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con enlace PCIe 3.0 x4.
- Los grafos NPU ocupan 2,61 GiB, y el repositorio completo ocupa 3,4 GB.
- El host debe ser Ubuntu 26.04 x86-64 con AVX2/FMA y curl; el runtime necesita 4 hilos en el ejemplo oficial (`--threads 4`).
- No cabe en GPU de consumo; el destino es exclusivamente la NPU DX-M1.
- Despliegue mediante `dx-open-runtime` v0.7.2 (script de instalación oficial) y, opcionalmente, `uv` para descargar los ficheros con `huggingface-hub` y tokenizar.
- Latencia y throughput medidos: 23,5 tok/s de decodificación, 42,46 ms/token y 294,6 ms de TTFT en el hardware descrito.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos grafos; la comparación con llama.cpp Q4_K_M se ofrece solo como referencia teórica en BENCHMARKS.md.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-DX-M1 | Basado en LFM3-VL-2B (2B) | 1024 en ejemplo | 23,5 tok/s, TTFT 294,6 ms, 2,61 GiB grafos NPU | LFM Open License v1.0 | Repo HF Xylolabs; requiere DX-M1 |
| LiquidAI/LFM3-VL-2B (BF16) | LFM3-VL-2B (2B) | No disponible | Referencia BF16 en answer check: 26/33 vs 27/33 en NPU | LFM Open License v1.0 | HF LiquidAI; ejecución en GPU/CPU |
| LFM3-VL-2B-Vision-DEEPX | Codificador de visión (no disponible) | No disponible | No disponible | LFM Open License v1.0 | Repo HF Xylolabs; complementario a este paquete |
| llama.cpp Q4_K_M (referencia) | No disponible | No disponible | Comparación en BENCHMARKS.md | No disponible | Referencia en documentación del repo |

## Limitaciones y advertencias

- Es un paquete de inferencia específico para DX-M1: no se puede cargar con transformers, llama.cpp, vLLM ni Ollama.
- Está dividido en dos repositorios; siguió "el decodificador de texto" y "codificador de visión" van separados, por lo que la parte de visión requiere descargar LFM3-VL-2B-Vision-DEEPX.
- La licencia LFM Open License v1.0 impone restricciones de uso comercial; conviene revisar LICENSE y NOTICE antes de desplegar.
- La longitud de contexto máxima no está documentada; el ejemplo usa 1024 tokens y la cuantización a 6 bits/INT8 puede degradar el rendimiento a contextos más largos.
- La fidelidad medida frente a BF16 es alta pero no perfecta (KL 0,0323 en WikiText-2; 27/33 frente a 26/33 en answer check, con una ganancia de 1 acierto), por lo que conviene validar en tareas propias.
- El modelo base es de 2B con foco en eficiencia; no es competitivo en razonamiento complejo o generación de código frente a modelos de 7B o superiores.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos y cobertura idiomática no documentados.
- Proyecto comunitario no afiliado a DEEPX; las marcas DEEPX y DX-M1 pertenecen a DEEPX Co., Ltd.
- El proceso de compilación y empaquetado depende de una versión concreta del runtime (v0.7.2) y de Ubuntu 26.04; versiones distintas pueden no ser compatibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-DX-M1
- Modelo base LiquidAI/LFM3-VL-2B: https://huggingface.co/LiquidAI/LFM3-VL-2B y revisión concreta https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Codificador de visión: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm3-vl-2b-deepx/
- Suite abierta: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime (script de instalación v0.7.2 en raw.githubusercontent.com)
- Repositorio de cuantización/compilación: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarking en el repositorio: BENCHMARKS.md
- Licencias: LICENSE y NOTICE en el repositorio Hugging Face
