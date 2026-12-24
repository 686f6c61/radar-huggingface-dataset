# Xylolabs/Qwen3-8B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3-8B-Base-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base Qwen3-8B-Base, desarrollado originalmente por Alibaba Qwen y redistribuido por Xylolabs. Su proposito es ofrecer una version de los pesos optimizada para Apple silicon (SoC M1/M2/M3/M4 y superiores) que pueda ejecutarse con la libreria mlx-lm de Apple sin salir del ecosistema MLX.

El modelo resuelve el problema de desplegar un transformer de 8.000 millones de parametros en hardware con memoria unificada de Apple manteniendo una fidelidad numerica muy alta frente al original en BF16: la cuantizacion de 8 bits ocupa 8,70 GB en disco y presenta una divergencia KL de 0,002972 en WikiText-2 y un 95,69 % de acuerdo top-1 con la referencia. Es relevante ahora porque permite prototipar y servir modelos de la familia Qwen3 en portatiles y equipos de escritorio Apple sin recurrir a GPU dedicadas NVIDIA.

Al tratarse de una cuantizacion de un modelo base (no de la variante instruct), el uso esperado es el ajuste fino o la generacion de texto cruda, no el dialogo alineado. La ficha se centra en las caracteristicas verificables de esta distribucion cuantizada; los datos de arquitectura y entrenamiento del modelo original se resumen a partir de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Base); detalles internos no disponibles en la ficha |
| Parametros totales | 8.000 millones (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe una variante hermana de 4 bits publicada por el mismo autor |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen3 soporta multilingue pero no se especifica el listado |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B-Base; cambios listados en NOTICE) |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

Datos adicionales de la distribucion: tamano del repositorio 8,7 GB, 265 descargas, 0 likes, creado el 2026-12-01 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-8B-Base, un transformer decoder-only de la familia Qwen3. La model card de esta distribucion no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF, DPO o ajuste por preferencias; al tratarse de una version base, cabe esperar entrenamiento autoconsciente sin alineamiento instructivo, pero esto no se explicita en la informacion proporcionada.

La innovacion tecnica de esta publicacion no esta en el modelo, sino en el procedimiento de cuantizacion a 8 bits en MLX. El autor reporta metricas de fidelidad frente a una referencia BF16: divergencia KL media de 0,002972 en WikiText-2 con 95,69 % de acuerdo top-1, y divergencia KL de 0,001163 en un conjunto held-out con 97,73 % de acuerdo top-1. La variante de 4 bits del mismo autor alcanza valores sensiblemente peores (KL 0,024076 en WikiText-2, 92,373 % top-1), lo que situa a la version de 8 bits como la opcion de mayor fidelidad de las disponibles en este repositorio. No se especifica si la cuantizacion fue post-entrenamiento (GPTQ/AWQ) pese a que la URL del proyecto en GitHub apunta a un repositorio denominado tensix-bfp-gptq.

## Capacidades

- Generacion de texto autoregresiva en modo completar (el modelo es base, no instruct).
- Razonamiento y matematicas en la medida en que el modelo base Qwen3-8B-Base las soporta; no hay benchmarks en la ficha de esta distribucion que lo cuantifiquen.
- Generacion de codigo como capacidad inherida del modelo base; sin datos especificos para esta cuantizacion.
- Soporte multilingue no documentado en la model card (los idiomas aparecen como "no disponibles").
- Contexto de hasta 32K tokens segun la tabla de recomendaciones de hardware.
- Inferencia en Apple silicon mediante mlx-lm.
- No se documenta tool calling, function calling, agentes ni modos de razonamiento extendido en esta model card. Al ser un modelo base sin alineamiento, el uso como asistente conversacional requeriria ajuste fino posterior.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Prototipado local en portatiles Apple: cargar los pesos con mlx-lm y ejecutar completados sobre prompts tecnicos para evaluar rapidamente el comportamiento de Qwen3-8B-Base sin salir del entorno macOS, aprovechando el backend Metal de MLX.
- Ajuste fino en Apple silicon: al ser un modelo base en 8 bits y con licencia Apache-2.0, puede usarse como punto de partida para LoRA o fine-tuning ligero sobre datos propios antes de desplegar en dispositivos con memoria unificada.
- Generacion de texto de dominio especifico en aplicaciones de escritorio: integrar el modelo en una app macOS que necesite completar informes, resumentes internos o texto tecnico con contexto largo de hasta 32K tokens, sin depender de API externas.
- Evaluacion comparativa de cuantizacion: usar los pesos de 8 bits como referencia de fidelidad frente a la version de 4 bits del mismo autor (4,99 GB) para decidir el compromiso entre memoria y calidad en un pipeline propio.
- Investigacion sobre cuantizacion en MLX: al publicar el autor tanto los pesos como las metricas KL y top-1 en CSV, resulta util como caso de estudio reproducible para estudiar el impacto de la cuantizacion en modelos Qwen3 de 8B.
- Servicio de completado interno en equipos de sobremesa Apple con 128 GB o mas de memoria unificada: desplegar el modelo como endpoint local para tareas de autocompletado o generacion de borradores donde no se requiera alineamiento instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,70 GB | 0,002972 | 95,69 % | 0,001163 | 97,73 % |
| Xylolabs MLX 4-bit | 4,996857 GB | 0,024076 | 92,373 % | 0,015168 | 94,294 % |

Estas metricas miden divergencia respecto a una referencia BF16 del mismo modelo, no rendimiento en tareas. El autor enlaza ademas un archivo `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio, aunque su contenido no se detalla en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria requerida: aproximadamente 8,7 GB en disco y una cifra similar en memoria unificada para cargar los pesos en 8 bits, mas los overhead de contexto y activaciones.
- Hardware objetivo: Apple silicon con memoria unificada. La model card recomienda esta version de 8 bits para equipos con 128 GB, 256 GB y 512 GB de memoria unificada, aunque por tamano de pesos deberia caber en configuraciones mas modestas de Apple silicon; no se documenta el minimo real.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica directamente, porque el formato MLX esta orientado a Apple silicon. No se indica en la informacion disponible si los pesos son convertibles a otros backends.
- Opciones de despliegue: mlx-lm (libreria `mlx_lm`), con el comando de generacion documentado en la model card. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto operativo recomendado: 32K tokens segun la tabla de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/Backend | Tamano en disco | Contexto | Licencia | Notas |
|---|---|---:|---:|---:|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8B | Safetensors MLX | 8,70 GB | 32K | Apache-2.0 | Foco en fidelidad (KL 0,002972) |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8B | Safetensors MLX | 4,996857 GB | 32K | Apache-2.0 | Variante de menor tamano y menor fidelidad |
| Qwen/Qwen3-8B-Base | 8B | Safetensors BF16 | No disponible en la informacion | No disponible en la informacion | Apache-2.0 | Modelo original de Alibaba Qwen; referencia BF16 |

No se han proporcionado datos de otros modelos comparables (por ejemplo, otras cuantizaciones no MLX del mismo base) en la informacion disponible.

## Limitaciones y advertencias

- Al ser un modelo base (base-model) sin ajuste instructivo, no esta alineado para dialogos de asistente; las respuestas pueden ser completados literales sin seguir instrucciones.
- La cuantizacion a 8 bits introduce divergencia numerica frente al BF16 original (KL 0,002972 en WikiText-2), aunque el impacto es bajo segun el autor.
- Idiomas soportados no documentados: la ficha marca "no disponibles", por lo que no se puede garantizar calidad multilingue ni en castellano.
- Riesgo de alucinacion inherente a cualquier modelo de lenguaje de 8B sin datos de evaluacion; no hay benchmarks de tareas que acoten este riesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; cualquier cambio realizado por Xylolabs debe consultarse en el archivo NOTICE del repositorio.
- Hardware: el formato MLX limita el uso a Apple silicon; no se documenta compatibilidad con CUDA ni con motores de inferencia habituales como vLLM o llama.cpp.
- El contador de parametros no esta verificado; las cifras de 8B son nominales.
- La tabla de hardware recomendado solo cubre equipos Apple con 128 GB o mas de memoria unificada, lo que puede sobreestimar el requisito real.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (proyecto de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del repositorio: `BENCHMARKS.md`
- Archivo de precision por tamano: `accuracy-by-size.csv`
