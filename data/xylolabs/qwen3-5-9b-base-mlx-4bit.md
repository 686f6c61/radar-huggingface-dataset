# Xylolabs/Qwen3.5-9B-Base-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-9B-Base-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo base Qwen3.5-9B-Base, desarrollado originalmente por el equipo Qwen (Alibaba). La ficha corresponde al artefacto publicado por Xylolabs, un tercero que redistribuye los pesos cuantizados para su ejecucion eficiente en hardware Apple Silicon mediante la libreria mlx-lm. El modelo resuelve el problema de desplegar un transformer de aproximadamente 9.000 millones de parametros en equipos con memoria unificada, reduciendo el peso de los pesos de unos 18 GB en BF16 a 5,04 GB en 4 bits.

Se trata de un modelo base, no ajustado por instrucciones (no instruct, no chat), por lo que su proposito principal es la continuacion de texto y el ajuste fino posterior (fine-tuning) por parte del usuario. La cuantizacion conserva una fidelidad alta respecto a la referencia BF16: la divergencia KL sobre WikiText-2 es de 0,024769 con un 91,32 % de acuerdo top-1, lo que lo hace util para tareas de generacion donde no se requiere la maxima precision numerica.

La relevancia actual radica en que permite ejecutar un modelo de casi 9B en portatiles y equipos de sobremesa con chip Apple (M1/M2/M3/M4) sin GPU dedicada, con una ventana de contexto declarada de 32K tokens. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), segun el modelo base; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien 8 bits MLX y GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm); el repo ocupa 5,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-9B-Base, un transformer decoder-only de aproximadamente 8,95B parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF, DPO o ajuste por preferencias; tampoco se especifican innovaciones como atencion lineal, decodificacion especulativa o modulos hibridos. Cualquier afirmacion al respecto seria especulativa y no se incluye.

El artefacto de Xylolabs es una cuantizacion post-entrenamiento. El autor documenta el proceso de medida de fidelidad comparando contra una referencia BF16: sobre WikiText-2 reporta una divergencia KL de 0,024769 y un 91,32 % de acuerdo top-1; sobre un conjunto held-out, 0,030472 de KL y 91,36 % de top-1. Estos valores permiten estimar la degradacion introducida por la cuantizacion a 4 bits, que es moderada pero no despreciable frente a la version de 8 bits (KL de 0,000773 y 97,853 % de top-1). El autor mantiene un archivo NOTICE con los cambios respecto al modelo original.

## Capacidades

- Generacion de texto y continuacion de secuencias: es un modelo base, por lo que su funcion natural es completar prompts, no seguir instrucciones.
- Razonamiento y conocimiento general: heredado del modelo base Qwen3.5-9B-Base; el nivel concreto no esta documentado en la informacion disponible.
- Codigo y matematicas: capacidad presumible por el entrenamiento del modelo base, pero sin datos de benchmarks disponibles en esta ficha.
- Tool calling / function calling: no disponible para un modelo base sin ajuste de instrucciones.
- Soporte de agentes y razonamiento multi-paso: no disponible en esta variante base.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Ajuste fino supervisado (SFT) en equipos Apple: el modelo base en 4 bits MLX sirve como punto de partida para LoRA o QLoRA sobre corpus propios, aprovechando que cabe en 5 GB y deja memoria libre para el estado del optimizador y los datos.
- Generacion de texto asistida en local para desarrolladores: continuacion de documentacion tecnica, redaccion de borradores y autocompletado en editores, ejecutado con `mlx_lm.generate` en un Mac sin GPU dedicada.
- Prototipado de pipelines de NLP: al ser un modelo base, se puede usar para evaluar tecnicas de prompting, decodificacion y evaluacion de perplejidad antes de pasar a un modelo ajustado.
- Investigacion sobre cuantizacion: la model card incluye tablas de KL y acuerdo top-1 frente a BF16, 8 bits y GGUF Q4_K_M, lo que lo convierte en un caso de estudio reproducible para medir el impacto de la cuantizacion a 4 bits.
- Generacion de datos sinteticos: continuacion de plantillas y semillas para producir corpus de entrenamiento, con la ventaja de que el modelo base no impone un estilo de respuesta conversacional.
- Despliegue en entornos con memoria unificada limitada: con 5,04 GB de pesos y contexto de 32K, encaja en equipos Apple de 16 GB o mas, permitiendo inferencia local sin conexion y sin enviar datos a la nube.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,04 GB | 0,024769 | 91,32 % | 0,030472 | 91,36 % |
| Xylolabs MLX 8-bit | 9,514534 GB | 0,000773 | 97,853 % | 0,000771 | 98,147 % |
| Xylolabs GGUF Q4_K_M | 5,780091 GB | 0,024531 | 92,309 % | 0,027924 | 92,255 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5,04 GB solo para los pesos en 4 bits; con contexto de 32K y cache KV hay que sumar varios GB adicionales, por lo que se recomienda un minimo de 16 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible de forma nativa con CUDA.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada; la model card lista configuraciones de 128, 256 y 512 GB, aunque por tamano de pesos deberia funcionar en configuraciones bastante menores.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`). Para CUDA o CPU generica habria que usar las variantes GGUF del mismo autor con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | 8,95B | 32K | MLX safetensors 4-bit | Apache-2.0 | Objeto de esta ficha; orientado a Apple Silicon |
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 8,95B | 32K | MLX safetensors 8-bit | Apache-2.0 | Mayor fidelidad (KL 0,000773) a cambio de 9,5 GB |
| Xylolabs/Qwen3.5-9B-Base-GGUF (Q4_K_M) | 8,95B | 32K | GGUF 4-bit | Apache-2.0 | 5,78 GB; compatible con llama.cpp/Ollama, ligeramente mejor top-1 que la version MLX 4-bit |
| Qwen/Qwen3.5-9B-Base | 8,95B | 32K | safetensors BF16 | Apache-2.0 | Referencia sin cuantizar; requiere aproximadamente el doble de memoria |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a modelos de otros autores.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato conversacional; usarlo directamente como asistente producira respuestas incoherentes o continuaciones no deseadas.
- La cuantizacion a 4 bits introduce degradacion medible: 91,32 % de acuerdo top-1 frente a BF16 implica que aproximadamente 1 de cada 11 tokens predichos difiere del modelo de referencia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluacion publicada de factualidad en la informacion disponible.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y la licencia del modelo base Qwen3.5-9B-Base para confirmar obligaciones de atribucion.
- Dependencia de plataforma: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; para otros entornos hay que recurrir a las variantes GGUF.
- Contexto de 32K declarado en la tabla de hardware, pero sin verificacion publicada de rendimiento en el extremo de la ventana (agujas en el pajar, degradacion por longitud).
- Repositorio con muy pocas descargas (86) y sin likes, lo que reduce la validacion comunitaria y el soporte ante problemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 8 bits MLX: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
- Documentacion de mlx-lm: https://github.com/ml-explore/mlx-lm
