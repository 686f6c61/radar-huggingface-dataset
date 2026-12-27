# Xylolabs/Qwen3-4B-Base-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo base Qwen/Qwen3-4B-Base, publicada por Xylolabs para ejecucion local en Apple Silicon mediante la libreria mlx-lm. No es un modelo entrenado desde cero: se trata de pesos derivados del modelo base de Qwen (familia Qwen3, ~4.000 millones de parametros) transformados a un formato de 4 bits compatible con el framework MLX de Apple, con un tamano de repositorio de 2,5 GB.

El modelo resuelve un problema practico muy concreto: ejecutar un modelo de ~4.000 millones de parametros en ordenadores con chip de Apple sin necesidad de GPUs dedicadas, reduciendo la huella de memoria a unos 2,48 GB en lugar de los ~8 GB del original en BF16. El README incluye datos de fidelidad frente a la referencia BF16 (KL divergence y top-1 agreement) sobre WikiText-2 y un conjunto held-out, lo que permite estimar la perdida de calidad introducida por la cuantizacion.

Su relevancia actual es limitada pero clara: es un artefacto de despliegue para desarrolladores que trabajan en macOS y quieren prototipar o servir generacion de texto en local sin infraestructura de nube. La licencia Apache-2.0 heredada del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Base; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (la arquitectura base se denomina Qwen3-4B; el recuento de parametros de la ficha no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del README) |
| Tipos de cuantizacion | 4-bit (MLX); existe tambien una variante 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con cuantizacion MLX (libreria mlx) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3-4B-Base. El README no detalla la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de atencion, regimen de entrenamiento ni datos utilizados), por lo que estos datos deben consultarse en la ficha de Qwen/Qwen3-4B-Base.

La innovacion tecnica relevante de esta publicacion esta en el proceso de cuantizacion y su evaluacion: el autor publica metricas de fidelidad frente a la referencia BF16, con KL divergence y top-1 agreement sobre WikiText-2 y un conjunto held-out (0,024561 / 91,70% y 0,019352 / 93,04% respectivamente para la version 4-bit), asi como una comparativa con su propia variante 8-bit (0,001638 / 97,18% y 0,001325 / 97,52%). El changelog indica que el 2026-12-02 se sustituyeron los pesos 4-bit por una build de 2,48 GB. No se proporciona informacion sobre RLHF, DPO ni proceso de alineacion, lo que es coherente con tratarse de un modelo base.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Modelo base, no instruido: no dispone de alineacion conversacional ni de plantilla de chat garantizada, aunque la ficha incluye la etiqueta "conversational".
- Capacidad de continuacion de texto y tareas de modelado de lenguaje general.
- Ventana de contexto de hasta 32K tokens segun la tabla de hardware del README.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado en local en macOS: desarrolladores con Mac de Apple Silicon pueden ejecutar el modelo con `mlx_lm.generate` en unos 2,5 GB de memoria, lo que permite iterar sobre prompts y pipelines sin coste de nube.
- Continuacion de texto y generacion de documentacion tecnica: al ser un modelo base, encaja en tareas de completado de texto, resumen extractivo o generacion de borradores donde no se requiere seguimiento estricto de instrucciones.
- Evaluacion de impacto de cuantizacion: los datos de KL divergence y top-1 agreement permiten usar este checkpoint como referencia para comparar tecnicas de cuantizacion en un entorno reproducible.
- Fine-tuning ligero en local: al ser un modelo base de ~4B en 4-bit, sirve como punto de partida para experimentos de ajuste con LoRA en Apple Silicon antes de escalar a infraestructura mayor.
- Clasificacion y etiquetado de texto por perplejidad: el modelo puede puntuar secuencias para filtrar o priorizar contenido en pipelines de datos.
- Servicio de generacion de bajo consumo en equipos de desarrollo: con 32K de contexto y 2,5 GB de pesos, es viable mantener una instancia local para pruebas de integracion de aplicaciones de texto.
- Baseline en benchmarks internos: util para comparar frente a modelos mayores o cuantizaciones alternativas en tareas de lenguaje general.

## Benchmarks y rendimiento

Datos de fidelidad frente a la referencia BF16 publicados en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,48 GB | 0,024561 | 91,70% | 0,019352 | 93,04% |
| Xylolabs MLX 8-bit | 4,274 GB | 0,001638 | 97,18% | 0,001325 | 97,52% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden fidelidad respecto al modelo BF16, no capacidad absoluta.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,5 GB de pesos en 4-bit; el README recomienda configuraciones de Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada, aunque el modelo cabe en equipos con mucha menos memoria.
- GPU recomendadas: no se indican GPU dedicadas; el formato MLX esta orientado a Apple Silicon (M-series).
- Cabe en GPU de consumo: no aplica en el sentido habitual; el formato MLX no esta pensado para GPUs NVIDIA/AMD. En Apple Silicon cabe en cualquier equipo con al menos ~4-6 GB de memoria unificada libre, aunque el autor solo documenta configuraciones de 128 GB o superiores.
- Opciones de despliegue: mlx-lm (libreria ml-explore/mlx-lm) sobre el framework MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-4bit | Base Qwen3-4B | 32K | MLX 4-bit (2,48 GB) | Apache-2.0 | KL 0,0246 / top-1 91,70% (WikiText-2) |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | Base Qwen3-4B | 32K | MLX 8-bit (4,27 GB) | Apache-2.0 | KL 0,0016 / top-1 97,18% (WikiText-2) |
| Qwen/Qwen3-4B-Base | Base Qwen3-4B | No disponible en esta ficha | BF16 original | Apache-2.0 | Referencia BF16 |

No se dispone de comparativas con modelos de otros autores o formatos (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones de forma fiable ni mantiene formato conversacional sin plantilla o ajuste adicional.
- La cuantizacion a 4 bits introduce perdida medible de calidad: top-1 agreement del 91,70% en WikiText-2 frente al BF16, con KL de 0,0246; para tareas sensibles a precision puede ser preferible la variante 8-bit.
- Riesgo de alucinacion propio de un modelo de lenguaje sin alineacion; mayor en contexto largo o dominios especializados.
- Idiomas soportados no documentados en esta ficha; conviene verificar la cobertura multilingue en la ficha del modelo base.
- Compatibilidad restringida al ecosistema MLX/Apple Silicon; no es directamente portable a vLLM, llama.cpp u otros runtimes sin conversion.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las obligaciones de atribucion y el archivo NOTICE incluido por el autor.
- El changelog registra una sustitucion de pesos el 2026-12-02; conviene fijar una revision concreta en produccion para garantizar reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
