# Xylolabs/Qwen3-4B-GGUF

## Resumen

Xylolabs/Qwen3-4B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B, preparadas por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4,02 mil millones) desarrollado por Qwen, orientado a generacion de texto conversacional y tareas de razonamiento, codigo y matematicas.

La relevancia de esta publicacion reside en que ofrece variantes cuantizadas con metricas de fidelidad publicadas (divergencia KL y acuerdo top-1 frente a los pesos de referencia en BF16), lo que permite elegir el compromiso entre tamano en disco y perdida de calidad. Las cuantizaciones van desde 1,670 GB (IQ3_XXS) hasta 4,280 GB (Q8_0), de modo que el modelo cabe en GPU de 8 GB o superiores y en Mac con Apple Silicon con contextos de hasta 32K.

El repositorio declara los idiomas ingles (en) y coreano (ko) en sus metadatos, licencia Apache 2.0 y compatibilidad con endpoints. Es una opcion practica para desplegar un modelo de 4B en entornos con recursos limitados sin depender de infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_XXS |
| Idiomas soportados | en, ko (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de aproximadamente 4,02 mil millones de parametros. Esta publicacion no entrena un modelo nuevo: convierte los pesos originales de Qwen/Qwen3-4B a formato GGUF y los cuantiza con llama.cpp. La model card indica que los pesos de referencia eran BF16 y que la evaluacion de fidelidad se hizo frente a esos pesos.

Las cuantizaciones emplean tecnicas de cuantizacion post-entrenamiento de llama.cpp, con ficheros sidecar de imatrix (`Qwen3-4B-2m.imatrix` y `Qwen3-4B-imat.imatrix`, 7,75 MB cada uno) para guiar la asignacion de bits. Para IQ3_XXS se menciona el uso de una implementacion propia de GSQ (Gumbel-softmax code search) de IST Austria, con escala de salida calibrada. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que esa informacion no aparece en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, con soporte de plantillas de chat mediante la opcion `--jinja` de llama.cpp.
- Razonamiento y resolucion de problemas, incluidas matematicas y generacion de codigo, heredados del modelo base Qwen3-4B.
- Ejecucion local en llama.cpp con backend CUDA, Metal o CPU, lo que permite integracion en aplicaciones de escritorio y servidores sin GPU dedicada.
- Compatibilidad con `llama-server` para exponer el modelo como endpoint HTTP.
- Contexto de hasta 32K tokens en configuraciones de 8 GB o mas de memoria, segun la model card.
- Soporte de cuantizaciones con distintos niveles de fidelidad, desde Q8_0 (practicamente sin perdida) hasta IQ3_XXS (para entornos muy restringidos).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento con etiquetas think; deben verificarse en la model card del modelo base Qwen/Qwen3-4B.

## Casos de uso

- Asistente conversacional local en escritorio: usar `llama-server` con Q5_K_M (2,890 GB) y contexto de 8K para atender conversaciones multi-turno en una aplicacion de escritorio en GPU de 8 GB o Mac con Apple Silicon, sin enviar datos a la nube.
- Generacion de codigo en entornos de desarrollo: integrar el modelo en un plugin de editor o en un pipeline de CI/CD mediante `llama-cli` o `llama-server` con la cuantizacion Q6_K (3,306 GB) para tareas de autocompletado y explicacion de codigo, manteniendo la fidelidad top-1 en torno al 96,9% frente a BF16.
- Atencion al cliente automatizada en ingles o coreano: desplegar la variante Q4_K_M (2,493 GB) en un servidor con GPU de 8 GB y contexto de hasta 32K para gestionar conversaciones con historial largo en los dos idiomas declarados.
- Procesamiento de documentos y resumenes: usar Q4_K_S (2,383 GB) para tareas de extraccion y sintesis sobre textos de hasta 32K tokens en maquinas sin GPU dedicada, aprovechando la ejecucion en CPU de llama.cpp.
- Prototipado de agentes y flujos multi-paso: emplear Q8_0 (4,280 GB) cuando la fidelidad de decodificacion es critica (98,4% de acuerdo top-1 en WikiText-2) y el entorno dispone de al menos 8 GB de memoria.
- Evaluacion comparativa de cuantizaciones: usar las metricas KL y top-1 publicadas para seleccionar la cuantizacion adecuada en funcion del presupuesto de memoria, por ejemplo IQ4_XS (2,271 GB, 91,5% top-1) para entornos con menos de 4 GB disponibles.
- Educacion e investigacion: ejecutar el modelo en portatiles con Apple Silicon para experimentos de prompting, evaluacion de sesgos o analisis de comportamiento del modelo base Qwen3-4B sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001566 | 98,407% | 0,001625 | 98,147% |
| Q6_K | 3,306 GB | 0,006034 | 96,887% | 0,006976 | 96,676% |
| Q5_K_M | 2,890 GB | 0,011236 | 95,456% | 0,010252 | 95,980% |
| Q4_K_M | 2,493 GB | 0,028130 | 93,319% | 0,021732 | 93,912% |
| Q4_K_S | 2,383 GB | 0,035409 | 92,495% | 0,028137 | 93,284% |
| IQ4_XS | 2,271 GB | 0,048621 | 91,529% | 0,037710 | 92,441% |
| IQ3_XXS | 1,670 GB | 0,198634 | 82,760% | 0,183483 | 82,931% |

| Cuantizacion | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001453 | 98,686% |
| Q6_K | 3,306 GB | 0,006422 | 97,627% |
| Q4_K_M | 2,493 GB | 0,032165 | 94,962% |
| Q4_K_S | 2,383 GB | 0,038771 | 94,118% |

## Requisitos de hardware

- VRAM estimada: entre 1,7 GB (IQ3_XXS) y 4,3 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV, que crece con la longitud de contexto configurada.
- La model card indica que el modelo cabe en GPU de 8 GB o superiores y en Mac con Apple Silicon con contextos de hasta 32K usando Q8_0 (4,3 GB).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con las cuantizaciones Q4_K_M o inferiores; Q8_0 requiere aproximadamente 4,3 GB solo de pesos.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en CUDA, Metal o CPU; requiere una version de llama.cpp igual o posterior a `cd959bae99ff4bed22bef2604f45241c09bbb8c8`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ficheros sidecar: `Qwen3-4B-2m.imatrix` y `Qwen3-4B-imat.imatrix` (7,75 MB cada uno) para el proceso de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-GGUF | 4,02B | hasta 32K | GGUF (7 cuantizaciones) | Apache 2.0 | Hugging Face, ejecucion con llama.cpp |
| Qwen/Qwen3-4B | 4,02B | no disponible en la informacion | safetensors (pesos originales BF16) | Apache 2.0 | Hugging Face, requiere framework de inferencia completo |
| Alternativas GGUF de Qwen3-4B de otros autores | 4,02B | depende de la configuracion | GGUF | Apache 2.0 | Hugging Face; no se dispone de datos concretos de comparacion |

La diferencia principal frente al modelo base es el formato y el tamano en disco: las cuantizaciones GGUF permiten ejecucion en llama.cpp con menos memoria, a costa de una perdida de fidelidad medida en las tablas anteriores. No se dispone de datos de benchmarks estandar para comparar el rendimiento de tareas frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: IQ3_XXS baja el acuerdo top-1 al 82,8% en WikiText-2, por lo que no es adecuada para tareas que requieran alta fidelidad.
- Los metadatos declaran solo ingles y coreano; el comportamiento en castellano no esta documentado en la informacion disponible.
- El modelo base Qwen3-4B puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; no se documentan evaluaciones de sesgo en esta publicacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-4B y del fichero LICENSE incluido en el repositorio.
- La model card indica que Q4_K_S y Q4_K_M fueron reemplazados el 2026-12-08; verificar la version de los ficheros antes de desplegar en produccion.
- El contexto maximo practico depende de la memoria disponible: 32K solo es viable con cuantizaciones pequenas y suficiente VRAM o memoria unificada.
- No se documentan capacidades de tool calling, agentes ni vision en la informacion disponible; deben confirmarse en la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico de Qwen3: disponible en la model card del modelo base Qwen/Qwen3-4B
