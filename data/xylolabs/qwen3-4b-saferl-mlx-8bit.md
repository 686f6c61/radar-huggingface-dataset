# Xylolabs/Qwen3-4B-SafeRL-MLX-8bit

## Resumen

Qwen3-4B-SafeRL-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria ml-explore/mlx-lm. El modelo base pertenece a la familia Qwen3 de Alibaba, con 4.000 millones de parametros (segun el identificador del modelo) y una variante SafeRL orientada a respuestas alineadas con criterios de seguridad. Esta version cuantizada reduce el peso del repositorio a 4,3 GB y mantiene una fidelidad muy alta respecto al modelo de referencia en BF16.

El interes de esta ficha radica en que permite ejecutar un modelo de 4B con contexto de 32K en equipos Apple con 16 GB de memoria unificada o mas, algo inviable con los pesos originales en BF16. La cuantizacion de 8 bits logra una divergencia KL media de 0,002046 en WikiText-2 y una coincidencia top-1 del 97,74%, lo que la convierte en la opcion recomendada por el autor para entornos con memoria suficiente, reservando las variantes de 6, 4 y 3 bits para configuraciones mas limitadas.

La licencia Apache 2.0 y la disponibilidad de pesos safetensors en el repositorio facilitan su integracion en proyectos comerciales y de investigacion, siempre que se respeten las condiciones de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun el modelo base) |
| Parametros totales | 4B (segun el identificador del modelo base; no verificado en la informacion disponible) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 6, 4 y 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3-4B-SafeRL mas alla de su pertenencia a la familia Qwen3 y su naturaleza de modelo de generacion de texto conversacional. El identificador indica 4.000 millones de parametros. La variante SafeRL sugiere un ajuste adicional orientado a seguridad y alineacion, aunque la model card no especifica el metodo de entrenamiento (RLHF, DPO u otro) ni la composicion del dataset.

El proceso de cuantizacion aplicado por Xylolabs es una cuantizacion de 8 bits en formato MLX, disenada para ejecucion en Apple Silicon con ml-explore/mlx-lm. La model card reporta metricas de fidelidad frente al modelo de referencia en BF16: divergencia KL media y coincidencia top-1 sobre WikiText-2, chat y prosa reservada. Para la variante de 8 bits, los valores son 0,002046 de KL y 97,74% de top-1 en WikiText-2; 0,001606 y 98,28% en chat; y 0,002007 y 97,58% en prosa reservada. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno, segun el pipeline declarado (text-generation).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el pipeline es exclusivamente de texto.
- Ejecucion local en Apple Silicon mediante mlx-lm, con contexto de hasta 32K segun la tabla de hardware del autor.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con mlx_lm.generate en un MacBook Air o Mac mini con 16 GB de memoria unificada, gestionando conversaciones con hasta 32K tokens de contexto sin depender de la nube.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: al estar cuantizado en 8 bits y ocupar 4,274 GB, permite iterar sobre prompts y flujos conversacionales en equipos de desarrollo sin GPU dedicada.
- Procesamiento de documentos largos en local: con 32K de contexto, es adecuado para resumir o extraer informacion de contratos, articulos o informes que quepan en esa ventana, manteniendo los datos en el dispositivo.
- Evaluacion de modelos alineados con seguridad: al tratarse de una variante SafeRL, sirve para comparar el comportamiento de respuestas seguras frente a la version base en tareas de moderacion o generacion controlada.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse integramente en local via MLX, evita el envio de datos sensibles a servicios externos, util en sectores regulados.
- Integracion en pipelines de investigacion sobre cuantizacion: las metricas KL y top-1 publicadas frente a BF16 permiten usar esta variante como referencia para estudiar el impacto de la cuantizacion en modelos de 4B.
- Despliegue en estaciones de trabajo Mac Studio para cargas concurrentes: con 64 GB o mas de memoria unificada, el modelo puede convivir con otras tareas y mantener el contexto completo de 32K.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo de referencia en BF16, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,002046 | 97,74% | 0,001606 | 98,28% | 0,002007 | 97,58% | - |
| Xylolabs MLX 6-bit | 3,366 | 0,004809 | 96,97% | 0,004280 | 97,65% | 0,004101 | 97,15% | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,064354 | 88,68% | 0,061976 | 90,41% | 0,066913 | 88,16% | 6/7 |
| Xylolabs MLX 3-bit | 1,713 | 0,244273 | 80,23% | 0,210908 | 82,47% | 0,220540 | 79,49% | 6/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,274 GB de pesos para la variante de 8 bits, mas el overhead de contexto y runtime; el autor indica que cabe en 16 GB de memoria unificada con 32K de contexto.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra) con memoria unificada de 16 GB o superior.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato MLX esta orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: ml-explore/mlx-lm (comando mlx_lm.generate); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tabla de hardware del autor: 16 GB (MacBook Air / Mac mini), 24 GB (MacBook Pro / Mac mini), 36 GB (MacBook Pro), 48 GB (MacBook Pro / Mac mini), 64 GB (MacBook Pro / Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), todos con 32K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4B (segun identificador) | 32K | 8 bits MLX | Apache 2.0 | Hugging Face, mlx-lm |
| Xylolabs/Qwen3-4B-SafeRL-MLX-6bit | 4B (segun identificador) | 32K | 6 bits MLX | Apache 2.0 | Hugging Face, mlx-lm |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4B (segun identificador) | 32K | 4 bits MLX | Apache 2.0 | Hugging Face, mlx-lm |
| Qwen/Qwen3-4B-SafeRL (BF16) | 4B (segun identificador) | No disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor y al modelo original en BF16, ya que la informacion disponible no incluye otros modelos comparables de la misma categoria. Las variantes de 6, 4 y 3 bits ofrecen menor huella de memoria (3,366 GB, 2,318 GB y 1,713 GB respectivamente) a costa de mayor divergencia KL y menor coincidencia top-1 frente a BF16.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una variante SafeRL del modelo base, se espera un comportamiento alineado con criterios de seguridad, pero no se documentan sesgos especificos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de 4B de generacion de texto, cabe esperar alucinaciones en tareas factuales o de razonamiento complejo, aunque no hay datos publicados.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 32K tokens; los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base Qwen/Qwen3-4B-SafeRL; la model card no detalla restricciones adicionales.
- Caveat de produccion: el formato MLX solo es ejecutable en Apple Silicon; no es portable a GPU NVIDIA ni a servidores x86 con CUDA sin reconvertir los pesos.
- La cuantizacion de 8 bits introduce una divergencia KL media de 0,002046 frente a BF16; aunque pequena, puede afectar a tareas sensibles a la precision.
- El recuento de parametros no esta verificado en la informacion disponible; el tamano de 4B se infiere del identificador del modelo.
- La model card no documenta soporte de tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
