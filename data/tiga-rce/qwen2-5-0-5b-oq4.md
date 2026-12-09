# TiGa-RCE/Qwen2.5-0.5B-oQ4

## Resumen

Qwen2.5-0.5B-oQ4 es una cuantizacion mixta del modelo Qwen2.5-0.5B, publicado por el usuario TiGa-RCE en Hugging Face. El modelo base es Qwen2.5-0.5B, desarrollado por el equipo Qwen de Alibaba, un transformer decoder-only de 494 millones de parametros. Esta version concreta ha sido cuantizada con la herramienta oQ (oMLX v0.8.6rc1) en formato MLX, pensado para ejecucion eficiente en hardware Apple Silicon.

La particularidad de esta ficha es que no se trata de un modelo entrenado desde cero, sino de una re-cuantizacion con precision mixta: la mayor parte de los pesos se almacena en 4 bits afines con grupo de 64 (70,9% de los pesos logicos), una parte en 5 bits (28,1%) y una fraccion minima en 6 bits y BF16. El resultado es un checkpoint de 0,276 GiB con un promedio efectivo de 4,802 bits por peso, lo que reduce el espacio ocupado a aproximadamente 0,3 GB.

Es relevante para desarrolladores que trabajan en entornos con memoria limitada, especialmente en Macs con chip Apple Silicon, donde MLX permite cargar y ejecutar el modelo de forma nativa. Al estar basado en Qwen2.5, hereda las capacidades del modelo original (generacion de texto, codigo, matematicas basicas, multilingue), aunque la cuantizacion agresiva puede degradar ligeramente la calidad respecto al checkpoint original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (0,494B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64 (70,9%), affine 5-bit grupo 64 (28,1%), affine 6-bit grupo 64 (0,9%), BF16 (0,01%); promedio 4,802 bits/peso |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | no disponible en la informacion proporcionada |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings atados (tied embeddings). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card oficial de Qwen2.5-0.5B, que no se incluye aqui.

La innovacion de esta publicacion concreta es el proceso de cuantizacion mixta con oQ (oMLX v0.8.6rc1). En lugar de aplicar una precision uniforme, el algoritmo asigna distintos niveles de bits por tensor segun su sensibilidad: los pesos mas criticos se mantienen en 5 o 6 bits, mientras que la mayoria se comprime a 4 bits. El checkpoint resultante ocupa 0,297 GB (0,276 GiB) y declara un promedio de 4,802 bits por peso. La model card indica que fue re-cuantizado el 2026-12-09 con la version v0.8.6rc1 de oMLX, por lo que versiones anteriores del repositorio deben descartarse.

## Capacidades

- Generacion de texto autoregresiva en el idioma y estilo que se le indique, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano reducido del modelo (0,5B).
- Generacion de codigo y explicaciones tecnicas sencillas, asi como resolucion de problemas matematicos de baja complejidad.
- Capacidades multilingues heredadas del modelo base (Qwen2.5 soporta varios idiomas), aunque no se confirma en esta ficha que la cuantizacion preserve el rendimiento en todos ellos.
- No se documenta en la informacion proporcionada soporte explicito de tool calling, function calling ni modo de razonamiento extendido con etiquetas think.
- No se documenta soporte de vision ni audio; el checkpoint es unicamente de lenguaje.
- No se documenta soporte de agentes multi-paso especifico para esta cuantizacion.

## Casos de uso

- Prototipado rapido en Mac con Apple Silicon: gracias al formato MLX y a los 0,276 GiB del checkpoint, se puede cargar el modelo en un MacBook con 8 GB de RAM unificada y probar prompts en local sin necesidad de GPU dedicada.
- Clasificacion y etiquetado de texto en local: el modelo puede usarse para tareas de clasificacion zero-shot o few-shot en flujos de preprocesamiento de datos, donde la latencia y la privacidad importan mas que la precision maxima.
- Generacion de texto auxiliar en aplicaciones de escritorio: resumenes cortos, reescritura de frases o generacion de borradores en herramientas ofimaticas que corren en el propio dispositivo.
- Educacion y demostraciones: al ser un modelo pequeno y ligero, sirve para ensenar conceptos de cuantizacion, inferencia en local y funcionamiento de transformers sin requerir infraestructura cloud.
- Pruebas de integracion con MLX: util para validar pipelines de inferencia con la libreria MLX antes de escalar a modelos Qwen de mayor tamano cuantizados con la misma herramienta oQ.
- Filtrado y moderacion de contenido basica: puede emplearse como primera capa de cribado en un pipeline mas grande, derivando los casos dudosos a un modelo mayor.
- Generacion de codigo en entornos con recursos muy limitados: para autocompletado simple o generacion de snippets en editores ligeros, siempre que se acepte la perdida de calidad frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: aproximadamente 0,3 GB solo para los pesos; con overhead de runtime MLX, el consumo tipico ronda 0,5-1 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no se documenta soporte para CUDA en esta publicacion.
- Cabe en cualquier Mac con 8 GB de RAM unificada o superior; tambien en iPhone/iPad con MLX si se adapta el runtime.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para generacion; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en el formato publicado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-oQ4 (este) | 0,494B | no disponible | Mixta 4/5/6-bit (MLX) | no disponible | Hugging Face (MLX) |
| Qwen2.5-0.5B (original) | 0,494B | 32.768 tokens (segun model card oficial) | BF16 | Apache 2.0 (segun model card oficial) | Hugging Face |
| Gemma 2 2B | 2,6B | 8.192 tokens | BF16 / int8 | Gemma Terms of Use | Hugging Face |
| SmolLM2-360M | 0,36B | 8.192 tokens | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma categoria (menos de 3B parametros). Los datos del modelo original Qwen2.5-0.5B y de los alternativos provienen de sus model cards oficiales, no de la informacion proporcionada en esta busqueda, por lo que deben verificarse antes de usarse en produccion.

## Limitaciones y advertencias

- La cuantizacion mixta a 4,802 bits/peso puede degradar la calidad respecto al checkpoint original en BF16, especialmente en tareas de razonamiento, matematicas y generacion de codigo.
- El modelo base tiene solo 0,5B parametros, por lo que su capacidad de razonamiento complejo, conocimiento factual y coherencia en contextos largos es limitada en comparacion con modelos de 7B o superiores.
- Riesgo de alucinacion elevado en preguntas factuales, dado el reducido tamano del modelo y la compresion adicional de pesos.
- No se dispone de informacion sobre la licencia en esta publicacion; antes de un uso comercial debe consultarse la licencia del modelo base Qwen2.5-0.5B (Apache 2.0 segun su model card oficial) y confirmar que la cuantizacion no anade restricciones.
- El formato es exclusivamente MLX, por lo que no es directamente utilizable en entornos CUDA, ROCm ni en la mayoria de servidores de inferencia tradicionales.
- No se documentan los idiomas soportados tras la cuantizacion; el rendimiento multilingue puede verse afectado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha, lo que sugiere que no ha sido validado por la comunidad.
- La model card advierte que la version actual (2026-12-09) sustituye a versiones anteriores; si se descargo una copia previa, debe reemplazarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TiGa-RCE/Qwen2.5-0.5B-oQ4
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen2.5-0.5B (referencia): https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria MLX (Apple): https://github.com/ml-explore/mlx
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
