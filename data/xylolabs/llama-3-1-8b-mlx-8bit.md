# Xylolabs/Llama-3.1-8B-MLX-8bit

## Resumen

Llama-3.1-8B-MLX-8bit es una cuantizacion en 8 bits del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs y empaquetada especificamente para la libreria MLX, el framework de Apple para ejecutar modelos en silicio Apple (M-series). No es un modelo nuevo ni un ajuste fino: es una conversion de pesos con el objetivo de reducir el espacio en disco y la memoria necesaria para inferencia manteniendo una fidelidad numerica muy alta respecto al modelo original en BF16.

El modelo conserva la arquitectura Transformer decoder-only densa de Llama 3.1 8B, con 8.030.261.248 parametros reales segun los safetensors del repositorio, y hereda la ventana de contexto de 128.000 tokens de la familia Llama 3.1. La relevancia de esta ficha esta en la cuantizacion: Xylolabs reporta una divergencia KL de 0,000610 frente al BF16 en WikiText-2 y una coincidencia top-1 del 98,19%, lo que lo situa como una opcion practicamente indistinguible del original para la mayoria de tareas de generacion.

El repositorio ocupa 8,6 GB y utiliza cuantizacion afina de 8 bits con tamanos de grupo mixtos (32, 64 y 128) y escalas, sesgos y normalizaciones en float16. Su publico objetivo son desarrolladores que quieren ejecutar Llama 3.1 8B de forma local en Mac con una perdida de calidad minima, a cambio de un mayor uso de memoria que la variante de 4 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1 8B) |
| Tipos de cuantizacion | 8 bits afina, grupos mixtos de 32, 64 y 128; escalas, sesgos y normas en float16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un Transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, sin mezcla de expertos. Xylolabs no reentrena el modelo; parte de los pesos base no ajustados por instrucciones de meta-llama/Llama-3.1-8B (commit d04e592b) y aplica un proceso de cuantizacion post-entrenamiento. Segun la model card, la version actual (actualizada el 2026-12-07) se genero con un pipeline de dos pasadas basado en Full-Hessian OBS, refit Gauss-Seidel y reconstruccion por bloques, lo que explica la mejora de fidelidad respecto a versiones anteriores (KL media de 0,000569 frente al umbral de 0,000815).

Al tratarse de una conversion de pesos, no hay datos de entrenamiento propios ni fases de RLHF o DPO en este repositorio: las capacidades y el comportamiento son los del checkpoint base de Llama 3.1 8B, que es un modelo preentrenado sin ajuste por instrucciones. La innovacion tecnica destacable es la estrategia de cuantizacion mixta por grupos, que asigna tamanos de grupo distintos segun la sensibilidad de cada capa para minimizar la perdida de calidad a 8 bits.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompts, en modo modelo base (no instruct).
- Razonamiento y conocimiento general heredados de Llama 3.1 8B, con contexto largo de hasta 128.000 tokens.
- Generacion de codigo y resolucion de problemas matematicos basicos, aunque sin el alineamiento de las variantes instruct.
- Capacidades multilingues: no confirmadas en la informacion disponible; dependen del checkpoint base.
- Soporte de tool calling y function calling: no garantizado, ya que el modelo no esta ajustado por instrucciones.
- Soporte de agentes y razonamiento multi-paso: limitado por la ausencia de ajuste instruct; requeriria prompting cuidadoso o un ajuste posterior.
- Ejecucion nativa en Apple Silicon mediante MLX, con integracion directa en mlx-lm.

## Casos de uso

- Prototipado local en Mac: desarrolladores que quieren experimentar con Llama 3.1 8B en un portatil Apple sin depender de la nube, usando mlx_lm.generate con el modelo ya cuantizado y listo para ejecutar.
- Generacion de texto y completado de documentos: al ser un modelo base, encaja en tareas de continuacion, redaccion asistida y generacion de borradores donde no se requiere seguir instrucciones estrictas.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieren medir el impacto real de 8 bits frente a 4 bits y BF16 en sus propios corpus, dado que el autor publica metricas de KL y top-1 reproducibles.
- Fine-tuning ligero posterior: al mantener una fidelidad del 98% respecto al BF16, sirve como punto de partida para LoRA o ajustes por instrucciones en local antes de desplegar en produccion.
- Procesamiento de documentos largos: la ventana de 128.000 tokens permite resumir o analizar contratos, informes o transcripciones extensas en una sola pasada, siempre que la memoria del equipo lo permita.
- Base para pipelines de generacion aumentada por recuperacion (RAG): integrable como generador en sistemas RAG locales donde la privacidad impide enviar datos a APIs externas.
- Investigacion en eficiencia de inferencia: permite estudiar latencia y consumo de memoria de un modelo de 8B cuantizado en hardware Apple frente a alternativas GGUF en CPU o CUDA.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo BF16 original (WikiText-2 con 80 fragmentos de 512 tokens; texto held-out con 40 fragmentos de 512 tokens; token BOS 128000 por fragmento):

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,54 GB | 0,000610 | 98,19% | 0,000529 | 98,39% |
| Xylolabs MLX 4-bit | 4,64 GB | 0,037686 | 90,66% | 0,025261 | 91,38% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 8,6 GB y el modelo cuantizado ocupa 8,54 GB; en la practica se necesita algo mas para el contexto y los buffers de inferencia, por lo que se recomienda un minimo de 12-16 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX; no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada; en equipos de 8 GB quedaria muy justo y probablemente no cargaria con contexto amplio.
- Opciones de despliegue: mlx-lm (version 0.32.2 segun la model card) es la via oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto (el autor ofrece una variante GGUF aparte).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8,03 B | 128.000 | 8 bits MLX | Llama 3.1 Community | Hugging Face, 134 descargas |
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8,03 B | 128.000 | 4 bits MLX | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B (BF16) | 8,03 B | 128.000 | BF16 | Llama 3.1 Community | Hugging Face, oficial |

La diferencia principal entre las tres opciones es el tamano y la fidelidad: la version 8-bit ocupa 8,54 GB con KL de 0,000610, la 4-bit ocupa 4,64 GB con KL de 0,037686, y el BF16 original es la referencia de maxima calidad a mayor coste de memoria. No se dispone de datos de benchmarks de tareas para comparar rendimiento funcional con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable y puede producir continuaciones no deseadas; para uso conversacional conviene aplicar un ajuste instruct o usar la variante correspondiente.
- Riesgo de alucinacion inherente a Llama 3.1 8B, no mitigado por la cuantizacion.
- Sesgos conocidos del checkpoint base de Meta; la cuantizacion no los corrige ni los amplifica de forma sustancial segun las metricas de fidelidad, pero persisten.
- Idiomas soportados no documentados en este repositorio; la cobertura real depende del modelo original.
- Restricciones de licencia: Llama 3.1 Community License y Acceptable Use Policy de Meta; el uso comercial esta permitido con condiciones (notificacion, atribucion y limites de usuarios mensuales en algunos supuestos), por lo que conviene revisar el texto completo antes de desplegar.
- Dependencia de MLX y Apple Silicon: no es portable a CUDA ni a CPU generica sin conversion adicional; el autor ofrece una variante GGUF para otros entornos.
- La cuantizacion introduce una pequena degradacion numerica (KL de 0,000610 en WikiText-2) que puede acumularse en generaciones muy largas o dominios alejados del corpus de evaluacion.
- No hay garantias de soporte ni mantenimiento por parte de Xylolabs mas alla de las actualizaciones publicadas en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas (BENCHMARKS.md y accuracy-by-size.csv): disponibles en el propio repositorio de Hugging Face
