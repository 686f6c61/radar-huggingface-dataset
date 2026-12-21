# Xylolabs/Cosmos3-Nano-Text-MLX-4bit

## Resumen

Cosmos3-Nano-Text-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo de texto nvidia/Cosmos3-Nano, publicada por Xylolabs. El objetivo es ofrecer una variante de bajo peso (4,72 GB en disco) que pueda ejecutarse en Mac con memoria unificada desde 16 GB, manteniendo una fidelidad alta respecto al modelo de referencia en BF16. La model card indica que la cuantizacion emplea calibracion Hessian OBS con precision mixta (4-bit/6-bit/8-bit, affine g=64, normas, escalas y sesgos en BF16).

El modelo base pertenece a la familia Cosmos3-Nano de NVIDIA, y la etiqueta `qwen3` en los metadatos sugiere que la arquitectura subyacente es de tipo transformer denso basada en Qwen3. El contexto declarado en la tabla de hardware es de 32K tokens. Esta ficha se centra en la variante cuantizada MLX 4-bit, que es la que se distribuye en este repositorio.

La relevancia actual es practica: permite desplegar un modelo de texto de la familia Cosmos3-Nano en portatiles y equipos de sobremesa Apple sin GPU dedicada, con una perdida de calidad medida (KL media de 0,023283 en WikiText-2 y 92,75 % de acuerdo top-1 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3` en metadatos; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit con precision mixta 4-bit/6-bit/8-bit, affine g=64, normas/escalas/sesgos en BF16, calibracion Hessian OBS |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | MLX (safetensors), tamano de repo 4,7 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base nvidia/Cosmos3-Nano mas alla de la etiqueta `qwen3` presente en los metadatos de Hugging Face, que apunta a una arquitectura transformer de la familia Qwen3. No se proporcionan datos sobre numero de capas, dimensiones de atencion, cabezas, ni si existe atencion lineal o decodificacion especulativa.

Respecto al proceso de cuantizacion, la model card si detalla la metodologia: cuantizacion MLX en 4 bits con precision mixta (combinacion de 4, 6 y 8 bits), agrupacion affine con tamano de grupo 64, y normas, escalas y sesgos mantenidos en BF16. La calibracion se realiza mediante Hessian OBS (Optimal Brain Surgeon) y se evalua con divergencia KL en BF16 frente al modelo de referencia. No hay informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la model card; depende de las capacidades del modelo base nvidia/Cosmos3-Nano, no documentadas aqui.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidad especial: la variante esta optimizada para ejecucion en Apple Silicon mediante la libreria MLX (`mlx-lm`), con contexto de hasta 32K tokens.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos Apple Silicon desde 16 GB de memoria unificada, gestionando conversaciones multi-turno con hasta 32K tokens de contexto. Es adecuado para prototipos y uso personal sin GPU dedicada.
- Procesamiento de documentos largos en portatil: con 32K tokens de contexto, permite resumir o extraer informacion de contratos, articulos o informes en un MacBook, manteniendo los datos en local sin enviar contenido a la nube.
- Generacion de texto en aplicaciones de escritorio para macOS: la integracion con `mlx-lm` facilita incrustar el modelo en herramientas nativas de Apple Silicon para autocompletado, redaccion asistida o generacion de borradores.
- Evaluacion y experimentacion con cuantizacion: el repositorio incluye metricas de fidelidad (KL y top-1 frente a BF16) que lo convierten en una referencia util para investigar el impacto de la cuantizacion 4-bit con calibracion OBS en modelos de la familia Cosmos3.
- Despliegue en entornos con memoria limitada: al ocupar 4,72 GB en disco y caber en equipos de 16 GB, es una opcion para entornos de desarrollo donde no se dispone de GPUs NVIDIA ni de servidores dedicados.
- Comparacion de variantes 4-bit y 8-bit: al existir una version 8-bit emparejada (Xylolabs/Cosmos3-Nano-Text-MLX-8bit), permite elegir el compromiso entre calidad (98,08 % top-1 en 8-bit frente a 92,75 % en 4-bit en WikiText-2) y consumo de memoria.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo de referencia en BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,72 GB | 0,023283 | 92,75 % | 0,019598 | 93,70 % |
| Xylolabs MLX 8-bit | 8,7 GB | 0,0013939 | 98,08 % | 0,0011967 | 98,31 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 4,72 GB de pesos en disco; la model card indica que cabe en equipos Apple Silicon con 16 GB de memoria unificada o superior.
- Equipos compatibles segun la model card: MacBook Air / Mac mini (16 GB), MacBook Pro / Mac mini (24 GB), MacBook Pro (36 GB), MacBook Pro / Mac mini (48 GB), MacBook Pro / Mac Studio (64 GB), Mac Studio (128 GB) y Mac Studio Ultra (256 GB), todos con contexto de 32K tokens.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series). No aplica a GPUs NVIDIA en este formato; para CUDA habria que usar el modelo base nvidia/Cosmos3-Nano u otra cuantizacion.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama consumer con al menos 16 GB de memoria unificada.
- Opciones de despliegue: MLX (`mlx-lm`), con el comando `mlx_lm.generate --model Xylolabs/Cosmos3-Nano-Text-MLX-4bit --prompt "Hello"`. Otras opciones (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | no disponible | 32K | KL 0,0233 / top-1 92,75 % (WikiText-2) | other | MLX, 4,72 GB |
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | no disponible | no disponible | KL 0,00139 / top-1 98,08 % (WikiText-2) | other | MLX, 8,7 GB |
| nvidia/Cosmos3-Nano (base, BF16) | no disponible | no disponible | referencia | other | Hugging Face |

No se dispone de datos de modelos comparables de otros autores para esta categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una degradacion medible: 92,75 % de acuerdo top-1 en WikiText-2 frente a 98,08 % de la variante 8-bit; para tareas sensibles a la precision conviene evaluar la variante 8-bit o el modelo base.
- Licencia "other": no se detallan los terminos; es necesario revisar la licencia del modelo base nvidia/Cosmos3-Nano antes de cualquier uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera de los idiomas cubiertos por el modelo base.
- Riesgo de alucinacion: no documentado en la model card; aplican las advertencias habituales de los modelos generativos de texto.
- Formato MLX exclusivo para Apple Silicon: no es directamente desplegable en entornos Linux/CUDA sin reconvertir.
- El repositorio tiene 189 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; se trata de una publicacion reciente con poca validacion de la comunidad.
- No se documentan sesgos conocidos ni limitaciones especificas de contexto o idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Variante 8-bit: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-text-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
