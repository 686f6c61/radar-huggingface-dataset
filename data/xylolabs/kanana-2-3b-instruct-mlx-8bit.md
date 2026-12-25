# Xylolabs/kanana-2-3b-instruct-MLX-8bit

## Resumen
kanana-2-3b-instruct-MLX-8bit es una cuantizacion en 8 bits para el framework MLX de Apple del modelo kakaocorp/kanana-2-3b-instruct, desarrollado por Kakao (Corea del Sur) como parte de su segunda generacion de Small Language Models (SLM). Kakao lo publico en julio de 2026 junto con las variantes base e instruct y una version comprimida de 1.3B derivada mediante poda en cascada y destilacion. La cuantizacion la ha realizado Xylolabs y esta pensada para ejecutar el modelo en hardware Apple Silicon mediante mlx-lm.

El modelo original es un transformer de 3B parametros preentrenado desde cero sobre clusters de TPU y ajustado con supervised fine-tuning y reinforcement learning para mejorar el seguimiento de instrucciones y el razonamiento. Soporta de forma nativa contextos de hasta 32.768 tokens y emplea un tokenizador propio (Kanana-2) que mejora en mas de un 30% la eficiencia de tokenizacion en coreano respecto a la generacion anterior.

La version MLX-8bit ocupa 3.38 GB y es la cuantizacion de mayor fidelidad de la serie publicada por Xylolabs, con una divergencia KL media de 0.00296 frente al modelo BF16 de referencia y un 97.42% de acuerdo top-1. Es relevante porque permite ejecutar un modelo instructivo de 3B con contexto largo en portatiles Mac sin GPU dedicada, manteniendo una calidad practicamente indistinguible del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 segun tags); atencion hibrida sliding-window/full-attention en variantes 1.3B, no confirmado para 3B |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | 8-bit, 6-bit, 4-bit, 3-bit (esta ficha: 8-bit MLX) |
| Idiomas soportados | no disponible en la ficha; el modelo base destaca en coreano e ingles |
| Licencia | Kanana Open License (license: other) |
| Formato de pesos | safetensors (formato MLX), tamano del repo 3.4 GB |

## Arquitectura y entrenamiento
El modelo base kanana-2-3b-instruct es un transformer de 3B parametros preentrenado desde cero por Kakao sobre clusters de TPU. El post-entrenamiento combino supervised fine-tuning y reinforcement learning, lo que produce un modelo instructivo con buen seguimiento de instrucciones y capacidades de razonamiento. Los tags de Hugging Face indican la familia qwen3, y la documentacion de Kakao menciona un esquema de atencion hibrida 3:1 (sliding window de 1024 tokens y full attention) con YaRN en las capas de atencion completa y RoPE en las capas SWA, que reduce el uso de KV-cache hasta un 72,7% a 32K de contexto; esta innovacion se describe explicitamente para las variantes 1.3B derivadas por poda en cascada.

La cuantizacion MLX-8bit de Xylolabs convierte los pesos BF16 del modelo base a 8 bits en el formato de MLX. Segun la model card, la fidelidad se midio en una GPU NVIDIA H200 usando el modelo BF16 como referencia sobre 80 fragmentos de WikiText-2, 35 de chat sintetico y 39 de prosa retenida, todos de 512 tokens. El resultado es una divergencia KL media de 0.00296 y un acuerdo top-1 del 97.42%, lo que indica una degradacion minima respecto al modelo original.

## Capacidades
- Generacion de texto conversacional en modo instruct (pipeline text-generation).
- Seguimiento de instrucciones mejorado mediante SFT y reinforcement learning.
- Razonamiento y resolucion de tareas de varios pasos, segun la documentacion del modelo base.
- Contexto largo nativo de hasta 32.768 tokens.
- Tokenizacion optimizada para coreano (Kanana-2 tokenizer, mas de un 30% mas eficiente que la generacion anterior).
- Capacidades multilingues: no se detallan en la informacion disponible, aunque el modelo base esta orientado a coreano e ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente conversacional en local para macOS: el modelo se ejecuta con mlx-lm en Apple Silicon y responde en modo instruct sin conexion a la nube, adecuado para prototipos y uso personal con requisitos de privacidad.
- Procesamiento de documentos largos en portatil: con 32.768 tokens de contexto, puede resumir o responder preguntas sobre contratos, informes o articulos extensos en un Mac con memoria unificada.
- Generacion de codigo y scripts asistida en local: su naturaleza instructiva y su tamano de 3B permiten autocompletado y explicacion de codigo dentro de editores o flujos de desarrollo sin depender de APIs externas.
- Atencion al cliente en coreano: el tokenizador Kanana-2 reduce el numero de tokens por mensaje en coreano, lo que abarata el coste de inferencia en conversaciones multi-turno en ese idioma.
- Clasificacion y extraccion de informacion estructurada: el modelo puede etiquetar texto, extraer entidades o resumir tickets en pipelines por lotes ejecutados en hardware Apple.
- Evaluacion y benchmarking de cuantizaciones: al existir versiones 8, 6, 4 y 3 bits con metricas KL publicadas, sirve como caso de estudio para medir el impacto de la cuantizacion en calidad.
- Despliegue en entornos con memoria limitada: la version 8-bit (3.38 GB) cabe en Macs con 8-16 GB de memoria unificada, y las versiones 4-bit (1.99 GB) y 3-bit (1.59 GB) amplian el rango a equipos mas modestos.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de cuantizacion frente al modelo BF16 de referencia (medidas en una H200 sobre 80 fragmentos de WikiText-2, 35 de chat sintetico y 39 de prosa retenida a 512 tokens). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| kanana-2-3b-instruct-MLX-8bit | 3.38 GB | 0.00296 | 0.00297 | 0.00296 | 0.00296 | 97.42% | 7/7 |
| kanana-2-3b-instruct-MLX-6bit | 2.58 GB | 0.00645 | 0.00659 | 0.00651 | 0.00652 | 95.89% | 7/7 |
| kanana-2-3b-instruct-MLX-4bit | 1.99 GB | 0.04280 | 0.05182 | 0.04911 | 0.04791 | 88.79% | 7/7 |
| kanana-2-3b-instruct-MLX-3bit | 1.59 GB | 0.20069 | 0.22717 | 0.20392 | 0.21059 | 77.03% | 6/7 |

La cuantizacion 3-bit esta pensada para entornos con memoria muy limitada y muestra una degradacion notable (Mean KL 0.21059, Top-1 77.03%), mientras que 8-bit y 6-bit mantienen una fidelidad alta.

## Requisitos de hardware
- VRAM/memoria estimada: 3.38 GB de pesos en 8-bit; en Apple Silicon se usa memoria unificada, por lo que se recomienda al menos 8 GB de RAM para el modelo mas overhead de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con mlx-lm. No esta pensado para GPUs NVIDIA; para esas plataformas habria que usar el modelo base en BF16 o cuantizaciones GGUF de terceros.
- Cabe en GPU consumer: si, en Macs con 8 GB o mas de memoria unificada; las versiones 4-bit (1.99 GB) y 3-bit (1.59 GB) caben en equipos de 8 GB con mas margen.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), integracion con agentes de codigo mediante el prompt de quickstart de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-MLX-8bit | 3B | 32.768 | 8-bit MLX | Kanana Open License | Apple Silicon (MLX) |
| kanana-2-3b-instruct-MLX-4bit | 3B | 32.768 | 4-bit MLX | Kanana Open License | Apple Silicon (MLX) |
| kakaocorp/kanana-2-3b-instruct | 3B | 32.768 | BF16 | Kanana Open License | GPU (BF16) |
| kakaocorp/kanana-2-1.3b-instruct | 1.3B | 32.768 | BF16 | Kanana Open License | GPU / on-device |

La comparativa se limita a la propia familia Kanana-2, ya que la informacion disponible no incluye datos de rendimiento de modelos de otros autores. Frente a la version BF16, la 8-bit reduce el tamano a 3.38 GB con una divergencia KL media de 0.00296; frente a la 4-bit, ofrece mayor fidelidad (Top-1 97.42% vs 88.79%) a cambio de 1.39 GB adicionales.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible; al estar orientado a coreano e ingles, el rendimiento en castellano puede ser inferior.
- Riesgo de alucinacion: inherente a un modelo de 3B; no se han publicado evaluaciones de factualidad.
- Limitaciones de contexto o idioma: el contexto maximo es de 32.768 tokens; los idiomas soportados no se detallan en la ficha, aunque el modelo base prioriza coreano.
- Restricciones de licencia: Kanana Open License (license: other); es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial, ya que no es una licencia estandar como Apache 2.0 o MIT.
- Caveat de plataforma: los pesos estan en formato MLX y solo son utilizables con mlx-lm en Apple Silicon; no son compatibles con vLLM, llama.cpp ni GPUs NVIDIA sin conversion.
- La cuantizacion 8-bit es la de mayor fidelidad de la serie, pero sigue siendo una cuantizacion: para tareas sensibles a errores de baja probabilidad conviene validar frente al modelo BF16.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 3B proviene de la documentacion del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Cuantizacion MLX-6bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Cuantizacion MLX-4bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Cuantizacion MLX-3bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
