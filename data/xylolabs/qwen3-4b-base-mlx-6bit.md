# Xylolabs/Qwen3-4B-Base-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-6bit es una version cuantizada a 6 bits del modelo base Qwen3-4B-Base de Alibaba Qwen, convertida y optimizada para el framework MLX de Apple. El modelo original es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens. La cuantizacion emplea OBS/GPTQ con precision mixta: 6 bits para las proyecciones de atencion y MLP, 8 bits para los embeddings y BF16 para las normalizaciones RMSNorm.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware Apple Silicon con un compromiso controlado entre tamano (3,366 GB) y fidelidad numerica frente al modelo BF16 de referencia: la divergencia KL en WikiText-2 es de 0,004360 y la coincidencia top-1 del 96,69 %, muy superior a la variante de 4 bits (KL 0,027769, top-1 91,50 %). Al derivar de Qwen3-4B-Base, hereda el corpus de preentrenamiento de 36 billones de tokens en 119 idiomas y la licencia Apache 2.0, lo que facilita su uso comercial. Es una opcion practica para desarrolladores que necesitan ejecutar inferencia de texto en Mac sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA 32Q/8KV, 36 capas, qk layernorm |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits OBS/GPTQ en proyecciones de atencion y MLP; 8 bits affine (group_size=64) en embeddings; BF16 en RMSNorm |
| Idiomas soportados | No disponible en la ficha del cuantizador; el modelo base Qwen3 se preentreno en 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

El modelo subyacente Qwen3-4B-Base es un transformer causal denso con 36 capas, 32 cabezas de atencion para consultas y 8 para clave/valor (GQA), y normalizacion qk layernorm para mejorar la estabilidad del entrenamiento. Qwen3 se preentreno en tres fases sobre 36 billones de tokens en 119 idiomas: la primera fase cubre modelado general del lenguaje y conocimiento; la segunda refuerza razonamiento STEM, codigo y logica; y la tercera extiende la longitud de secuencia hasta 32k tokens para mejorar la comprension de contexto largo. El ajuste de hiperparametros se guio por estudios de scaling law diferenciados para modelos densos y MoE.

La contribucion especifica de Xylolabs es la cuantizacion OBS/GPTQ para MLX con un mapa de precision mixta: los embeddings (con lm_head atado) se mantienen en 8 bits affine con group_size=64, las proyecciones q, k, v, o, gate, up y down en 6 bits affine con group_size=64, y los pesos RMSNorm en BF16. Esta combinacion busca preservar la fidelidad de las capas mas sensibles a la cuantizacion mientras reduce el tamano del checkpoint a 3,366 GB. No se documenta en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en modo completado, con decodificacion greedy verificada en 7/7 comprobaciones frente a la referencia BF16.
- Razonamiento, conocimiento general, matematicas y codigo heredados del preentrenamiento de Qwen3 en tres fases.
- Comprension de contexto largo hasta 32.768 tokens.
- Capacidades multilingues derivadas del corpus de 119 idiomas del modelo base (el cuantizador no publica evaluacion por idioma).
- No es un modelo instruct ni de chat: al ser una variante Base, no incorpora etiquetas think ni modo de razonamiento explicito, ni tool calling o function calling entrenado.
- No soporta vision, audio ni multimodalidad.
- No dispone de soporte documentado de agentes o razonamiento multi-paso mas alla de lo que permita el prompt.

## Casos de uso

- Generacion de texto local en Mac: el modelo se ejecuta con `mlx_lm.generate` sobre Apple Silicon, aprovechando la cuantizacion de 6 bits para caber en memoria unificada de equipos con 8-16 GB y mantener una fidelidad top-1 del 96,69 % frente al BF16.
- Prototipado de aplicaciones de completado de texto: al ser un modelo Base, es adecuado para tareas de continuacion, resumen y reescritura mediante prompts de few-shot, sin necesidad de GPU dedicada.
- Fine-tuning ligero en local: su tamano de 3,366 GB y la licencia Apache 2.0 permiten adaptarlo con LoRA/QLoRA en hardware Apple para dominios especificos antes de desplegarlo.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a las variantes de 4 y 8 bits, lo que lo convierte en un punto de referencia para estudios de degradacion por cuantizacion en MLX.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir o extraer informacion de articulos, informes o contratos en una sola pasada.
- Generacion de codigo asistida en entornos sin GPU: el modelo base conserva capacidad de completado de codigo del preentrenamiento STEM/coding, util en editores locales en macOS.
- Investigacion en eficiencia de inferencia: sirve como caso de estudio de precision mixta (6/8 bits + BF16) y su impacto en la divergencia KL.

## Benchmarks y rendimiento

El cuantizador publica metricas de fidelidad frente a la referencia PyTorch BF16 (evaluada en fp16), medidas en WikiText-2 (80x512) y prosa reservada (40x512):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,366 | 0,004360 | 96,69 % | 0,003641 | 97,08 % | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20 % | 0,002210 | 97,24 % | No disponible |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50 % | 0,020365 | 92,55 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada; la model card del modelo base remite al blog de Qwen3 para evaluaciones detalladas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,4 GB para los pesos en 6 bits, mas overhead de contexto y activaciones; en la practica, entre 4 y 6 GB segun la longitud de la secuencia.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta disenado para GPUs NVIDIA.
- Cabe en equipos consumer con 8 GB de memoria unificada, con margen mayor en configuraciones de 16 GB o superiores.
- Opciones de despliegue: `mlx_lm.generate` y la libreria ml-explore/mlx-lm; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Base MLX 6-bit | 4,0B | 32.768 | 3,366 GB | Apache 2.0 | MLX (safetensors) |
| Xylolabs Qwen3-4B-Base MLX 8-bit | 4,0B | 32.768 | 4,274 GB | Apache 2.0 | MLX (safetensors) |
| Xylolabs Qwen3-4B-Base MLX 4-bit | 4,0B | 32.768 | 2,482 GB | Apache 2.0 | MLX (safetensors) |
| Qwen/Qwen3-4B-Base (BF16 original) | 4,0B | 32.768 | No disponible | Apache 2.0 | safetensors (transformers) |

La variante de 6 bits ocupa un punto intermedio entre la de 4 bits (mas pequena pero con KL 6,4 veces mayor) y la de 8 bits (mas fiel, KL 0,002198, pero 908 MB mas grande). Frente al BF16 original, reduce el tamano aproximadamente a la mitad a cambio de un incremento de KL de 0,004360.

## Limitaciones y advertencias

- Al ser un modelo Base sin ajuste instructivo, puede generar contenido no alineado, repetitivo o incoherente con instrucciones; no debe usarse directamente en atencion al cliente sin fine-tuning o RLHF posterior.
- Riesgo de alucinacion inherente a modelos de 4B parametros en tareas de conocimiento factual; la cuantizacion a 6 bits anade una degradacion adicional medible (KL 0,004360).
- La cuantizacion introduce divergencia numerica frente al BF16; la variante de 4 bits muestra una caida notable (top-1 91,50 %), lo que advierte de la sensibilidad del modelo a precisiones mas bajas.
- El cuantizador no publica evaluacion multilingue especifica; aunque el modelo base cubre 119 idiomas, el rendimiento por idioma tras la cuantizacion no esta verificado.
- Formato exclusivo MLX: no es directamente compatible con ecosistemas CUDA como vLLM o llama.cpp, lo que restringe su despliegue a hardware Apple.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de la licencia del modelo base Qwen3-4B-Base.
- El contexto maximo de 32.768 tokens puede degradarse en tareas de recuperacion en mitad de secuencias largas, comportamiento no evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-6bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
