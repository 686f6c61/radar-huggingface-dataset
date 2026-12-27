# Xylolabs/Qwen2.5-7B-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen2.5-7B, realizada por Xylolabs y publicada en Hugging Face. Esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria mlx-lm, lo que permite desplegar un modelo de 7.000 millones de parametros en ordenadores con memoria unificada desde 16 GB. El repositorio ocupa 4,4 GB e incluye pesos en safetensors.

La cuantizacion utiliza una mezcla de precisones (4, 6 y 8 bits) con cuantizacion affine de grupo 64 y normas, escalas y sesgos en BF16, lo que segun la model card mantiene una divergencia KL media de 0,032929 y una coincidencia top-1 del 91,15 % frente a la referencia en BF16 sobre WikiText-2. El modelo hereda las capacidades del Qwen2.5-7B original (generacion de texto, codigo, matematicas y conversacion multilingue) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su relevancia actual radica en ser una alternativa ligera para inferencia local en macOS sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivada de Qwen2.5-7B) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; el modelo base es de 7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 4 bits (mezcla 4/6/8 bits, affine g=64, BF16 en normas/escalas/sesgos); existe una variante de 8 bits del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del Qwen2.5-7B, un transformer denso de 7.000 millones de parametros. Xylolabs aplica cuantizacion MLX con una combinacion de 4, 6 y 8 bits por capa o grupo, con cuantizacion affine de grupo 64 y parametros de normalizacion y escalado en BF16. La model card reporta la divergencia KL media y la coincidencia top-1 frente a la referencia BF16 sobre WikiText-2 y sobre prosa reservada, lo que permite evaluar la perdida de calidad introducida por la cuantizacion.

No se proporcionan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas adicionales mas alla de la propia cuantizacion. El autor incluye un archivo BENCHMARKS.md con resultados comparativos frente a otras cuantizaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del Qwen2.5-7B base.
- Razonamiento, generacion de codigo y resolucion de problemas matematicos (capacidades del modelo base, sin verificacion especifica en la model card).
- Soporte multilingue: no disponible en la informacion proporcionada (depende del modelo base).
- Ejecucion local en Apple Silicon mediante mlx-lm.
- Compatibilidad con agentes de programacion mediante instrucciones de inicio rapido incluidas en la model card.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con 16 GB de memoria unificada: el modelo cabe con contexto de 32K, lo que permite ejecutar un LLM de 7B en un MacBook Air o Mac mini sin GPU dedicada.
- Prototipado rapido de aplicaciones de generacion de texto en macOS: con `mlx_lm.generate` se puede lanzar el modelo en un comando para pruebas de prompts y evaluacion cualitativa.
- Asistentes de programacion integrados en agentes: la model card incluye un prompt para que agentes de codigo ejecuten el modelo en mlx-lm, lo que facilita su integracion en flujos de desarrollo locales.
- Analisis y resumen de documentos largos: la ventana de 32K permite procesar articulos, informes o conversaciones extensas en equipos de sobremesa Apple.
- Generacion de codigo en entornos de desarrollo locales: al ser una cuantizacion de Qwen2.5-7B, conserva la capacidad de generacion de codigo del modelo base con un consumo de memoria reducido (4,4 GB de pesos).
- Educacion e investigacion: permite experimentar con cuantizacion y evaluar la perdida de calidad (KL, top-1) frente a la referencia BF16 sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,39 GB | 0,032929 | 91,15 % | 0,015313 | 93,55 % |
| Xylolabs MLX 8-bit | 8,09 GB | 0,001196 | 97,73 % | 0,000872 | 97,99 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 4,39 GB en formato 4 bits; la model card indica que el modelo cabe en equipos Apple con 16 GB de memoria unificada y contexto de 32K.
- GPU recomendadas: hardware Apple Silicon (MacBook Air/Mini con 16 GB, MacBook Pro/Mini con 24-64 GB, Mac Studio con 64-256 GB segun la tabla de la model card). No esta pensado para GPUs NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; el formato MLX esta orientado a Apple Silicon y no a CUDA.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`) y el flujo del Model Zoo de Xylolabs. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen2.5-7B-MLX-4bit | 7B (base) | 4 bits (mezcla 4/6/8) | 32K | Apache 2.0 | Hugging Face, 333 descargas |
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7B (base) | 8 bits | 32K | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen2.5-7B | 7B | BF16 | 32K (segun model card de la cuantizacion) | Apache 2.0 | Hugging Face (modelo base) |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion proporcionada; no se dispone de datos de otros modelos comparables de terceros.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad medible: 91,15 % de coincidencia top-1 y KL de 0,032929 frente a BF16 en WikiText-2, inferior a la variante de 8 bits (97,73 % top-1).
- El formato MLX esta restringido a Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en la mayoria de servidores Linux con CUDA.
- No se documentan idiomas soportados en la informacion disponible; las capacidades multilingues dependen del modelo base y no estan verificadas.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B, no evaluado en la model card.
- El recuento de parametros del repositorio no esta verificado; el tamano de 7B se infiere del modelo base.
- Uso comercial permitido bajo Apache 2.0, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas en la informacion proporcionada.
- No se proporcionan datos de latencia, throughput ni consumo energetico para produccion.
- La informacion sobre sesgos conocidos no esta disponible en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
