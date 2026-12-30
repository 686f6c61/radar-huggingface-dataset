# Xylolabs/granite-4.2-8b-MLX-4bit

## Resumen

`Xylolabs/granite-4.2-8b-MLX-4bit` es una cuantizacion en 4 bits para MLX del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por Xylolabs con el objetivo de ejecutar un modelo de 8.000 millones de parametros en Apple Silicon (chips M) mediante el framework MLX de Apple. El repositorio ocupa 6,5 GB y utiliza un esquema de cuantizacion mixta 4/6/8 bits con pesos, escalas y sesgos en BF16, orientado a reducir el consumo de memoria unificado sin degradar apenas la distribucion de probabilidades del modelo original.

El modelo base es un transformer autoregresivo de proposito general para generacion de texto y conversacion, cuantizado con relacion `quantized` respecto a `ibm-granite/granite-4.2-8b` (revision `a7042144`). La relevancia de esta ficha radica en que permite desplegar un modelo de calidad de 8B en portatiles con 16 GB de memoria unificada, algo imposible con el checkpoint BF16 completo, manteniendo una ventana de contexto de 32K segun la propia model card.

La cuantizacion se publica junto a una version de 8 bits (`Xylolabs/granite-4.2-8b-MLX-8bit`) y una tabla de fidelidad frente a la referencia BF16 en WikiText-2 y prosa reservada, lo que facilita decidir entre ambas variantes segun la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (modelo base `ibm-granite/granite-4.2-8b`); arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | No disponible (recuento de parametros sin verificar; no se debe inferir a partir del tamano del repo) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | MLX, precision mixta 4/6/8 bits con affine grouping g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, `library_name: mlx`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo `ibm-granite/granite-4.2-8b` de IBM, realizada con un esquema de precision mixta que asigna 4, 6 u 8 bits segun la sensibilidad de cada capa o tensor, manteniendo las normas, escalas y sesgos en BF16. El agrupamiento affine es de 64 elementos (`g=64`). No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

El autor publica metricas de fidelidad frente a la referencia BF16: la version de 4 bits obtiene una divergencia KL media de 0,08167 y una tasa de coincidencia top-1 del 90,02 % en WikiText-2, y 0,04484 de KL con 91,72 % de top-1 en prosa reservada. La variante de 8 bits alcanza 0,00948 de KL y 97,12 % de top-1 en WikiText-2, y 0,00426 de KL con 97,5 % de top-1 en prosa reservada. No se indica que la cuantizacion incluya calibracion especifica, decodificacion especulativa ni tecnicas de atencion lineal; el unico punto tecnico destacable documentado es la precision mixta orientada a minimizar la perdida de calidad.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Ejecucion en Apple Silicon mediante `mlx-lm`, con soporte de generacion por linea de comandos (`mlx_lm.generate`).
- Ventana de contexto de 32K tokens segun la model card, adecuada para conversaciones multi-turno y documentos largos.
- Capacidades del modelo base (razonamiento, codigo, matematicas, tool calling, agentes) no verificadas en la informacion proporcionada para este checkpoint cuantizado.
- Soporte multilingue no disponible.
- No se documentan capacidades de vision, audio ni modo de pensamiento en este repositorio.

## Casos de uso

- **Asistente local en portatil Apple Silicon:** con 6,5 GB de pesos y 32K de contexto, el modelo cabe en un MacBook Air o Mac mini de 16 GB de memoria unificada, lo que permite ejecutar un asistente conversacional offline sin depender de APIs externas.
- **Procesamiento de documentos largos en local:** la ventana de 32K permite resumir informes, contratos o transcripciones que no caben en modelos de 4K-8K, manteniendo los datos en el dispositivo.
- **Prototipado de pipelines de generacion de texto en MLX:** desarrolladores que construyen aplicaciones con `mlx-lm` pueden usar este checkpoint como sustituto economico del modelo BF16 durante iteraciones rapidas.
- **Generacion de codigo asistida en entornos sin GPU NVIDIA:** al usar MLX, se integra en flujos de trabajo en macOS donde no hay acceso a CUDA ni a servidores con VRAM dedicada.
- **Chatbots multi-turno con presupuesto de memoria reducido:** la cuantizacion de 4 bits permite servir conversaciones en un Mac Studio o Mac mini compartiendo memoria con otras aplicaciones, a cambio de una perdida de fidelidad media de 0,08 KL respecto al BF16.
- **Evaluacion comparativa de cuantizaciones:** el repositorio incluye metricas KL y top-1 frente a la referencia BF16 y una variante de 8 bits, lo que lo convierte en un banco de pruebas para medir el impacto de la precision mixta en tareas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Unicamente se reportan metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8 bits, g=64) | 6,55 GB | 0,08167 | 90,02 % | 0,04484 | 91,72 % |
| Xylolabs MLX 8-bit | 9,34 GB | 0,00948 | 97,12 % | 0,00426 | 97,5 % |

La model card remite a un `BENCHMARKS.md` en el repositorio para mas comparativas, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- **Memoria unificada minima:** 16 GB en MacBook Air o Mac mini, con contexto de 32K segun la model card.
- **Configuraciones recomendadas:** 24, 36, 48, 64, 128 y 256 GB de memoria unificada en MacBook Pro, Mac Studio y Mac Studio Ultra, todas indicadas para 32K de contexto con esta variante de 4 bits.
- **Tamano en disco:** 6,5 GB de repositorio; la model card indica 6,55 GB de pesos.
- **GPU compatibles:** exclusivamente Apple Silicon (MLX); no se documenta soporte para CUDA, ROCm ni CPU en la informacion proporcionada.
- **Opciones de despliegue:** `mlx-lm` (libreria y CLI `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-4bit | No disponible (base 8B) | 32K | 6,5 GB | Apache 2.0 | Hugging Face (412 descargas) |
| Xylolabs/granite-4.2-8b-MLX-8bit | No disponible (base 8B) | No disponible | 9,34 GB | Apaches 2.0 | Hugging Face |
| ibm-granite/granite-4.2-8b | 8B (segun nombre del modelo) | No disponible | No disponible | Apache 2.0 (modelo base) | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una divergencia KL de 0,08167 y una coincidencia top-1 del 90,02 % frente al BF16 en WikiText-2; para tareas sensibles a la exactitud conviene valorar la variante de 8 bits.
- La model card advierte de que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM; el unico dato de tamano fiable es el del repositorio (6,5 GB).
- No se documentan idiomas soportados ni sesgos conocidos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en este checkpoint; los modelos de 8B cuantizados a 4 bits suelen amplificar ligeramente errores en tareas de razonamiento y codigo.
- Ejecucion restringida a Apple Silicon con MLX: no hay instrucciones de despliegue para NVIDIA, AMD o CPU.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `ibm-granite/granite-4.2-8b`.
- La fecha de creacion del repositorio es 2026-12-03 y tiene 0 likes, por lo que la comunidad de validacion es todavia reducida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante de 8 bits: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-8b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
