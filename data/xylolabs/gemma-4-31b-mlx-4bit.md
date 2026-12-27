# Xylolabs/gemma-4-31B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-31B-MLX-4bit` es una cuantizacion en 4 bits de los pesos del modelo `google/gemma-4-31B` de Google DeepMind, empaquetada en formato MLX para su ejecucion con `mlx-lm` en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts (MoE), con soporte multimodal de texto e imagen (y audio en los modelos E2B, E4B y 12B) y una ventana de contexto de hasta 256K tokens en los modelos medianos.

El paquete de Xylolabs esta orientado a inferencia local en Macs con memoria unificada: los pesos 4-bit ocupan 17,735 GB, lo que permite ejecutar un modelo de 31B de parametros en equipos con 36 GB o mas de memoria unificada, algo inviable con los pesos en BF16. La cuantizacion reporta una divergencia KL media de 0,031330 frente a los pesos MLX BF16 del modelo base, con un 93,275% de coincidencia top-1 en WikiText-2.

Su relevancia radica en que ofrece una via de despliegue local de un modelo de razonamiento y codigo de la familia Gemma 4 sin depender de GPUs NVIDIA ni de servicios en la nube, a costa de una perdida medible de fidelidad respecto a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base (familia Gemma 4 con variantes densas y MoE); pesos cuantizados en 4 bits en formato MLX |
| Parametros totales | 31B (segun el nombre del modelo base; dato sin verificar por el autor) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card del cuantizador); el modelo base soporta hasta 256K |
| Tipos de cuantizacion | 4-bit (esta variante); existe tambien una variante 8-bit de 32,6 GB del mismo autor |
| Idiomas soportados | Mas de 140 idiomas en el modelo base; no se lista un desglose especifico para esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm` 0.32.2) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B` forma parte de la familia Gemma 4 de Google DeepMind, disponible en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) con variantes densas y Mixture-of-Experts. La familia introduce modos de razonamiento configurables, multimodalidad ampliada (texto e imagen con soporte de relacion de aspecto y resolucion variable, video y audio en los modelos pequenos), soporte nativo del rol `system` y function calling nativo. La model card del cuantizador reproduce parcialmente la model card del modelo base; los detalles completos sobre datos de entrenamiento, numero de tokens, composicion del dataset y etapas de RLHF/DPO no estan disponibles en la informacion proporcionada.

La contribucion de Xylolabs es exclusivamente de cuantizacion: pesos de 4 bits empaquetados para MLX, con un aviso de changelog del 2 de diciembre de 2026 indicando que se reemplazaron los pesos base de 4 bits. La model card documenta la fidelidad frente a los pesos MLX BF16 del modelo base mediante tres conjuntos de evaluacion (WikiText-2, conversacion sin procesar y texto reservado). No se describe en la informacion disponible el metodo concreto de cuantizacion empleado, aunque el repositorio del autor se llama `tensix-bfp-gptq`, lo que sugiere una variante de GPTQ.

## Capacidades

- Generacion de texto, razonamiento y codigo, heredados del modelo base Gemma 4.
- Modos de razonamiento configurables (la model card base menciona etiquetas think, sin detallar su comportamiento en esta cuantizacion).
- Soporte multimodal del modelo base (texto e imagen); esta cuantizacion se etiqueta como `text-generation` y pesos "text-only", por lo que no se garantiza el uso de la torre de vision con estos pesos.
- Function calling / tool calling nativo en el modelo base.
- Capacidades agenticas y de razonamiento multi-paso en el modelo base.
- Multilingue: mas de 140 idiomas segun el modelo base.
- Soporte nativo del rol `system` en el modelo base.
- Ejecucion en dispositivos Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente de codigo local en macOS: con `mlx-lm` y 32K de contexto, el modelo puede gestionar sesiones de autocompletado y explicacion de codigo en un Mac Studio con 36 GB o mas, sin enviar codigo a la nube.
- Agente autonomo en portatil o sobremesa Apple: el soporte de function calling del modelo base permite encadenar herramientas locales (lectura de ficheros, ejecucion de comandos) con un coste de memoria de 17,7 GB.
- Procesamiento de documentos largos: la ventana de 32K permite resumir y extraer informacion de informes tecnicos o contractos de varias decenas de paginas en una sola pasada.
- Prototipado de aplicaciones de razonamiento: la cuantizacion reduce el coste de iteracion para probar prompts de razonamiento multi-paso antes de desplegar la version 8-bit o el modelo base en BF16.
- Generacion de contenido multilingue: con soporte de mas de 140 idiomas en el modelo base, es util para traduccion, redaccion y revision en entornos sin acceso a APIs externas.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL y top-1 frente a BF16, lo que permite usarla como referencia en estudios sobre perdida de calidad por cuantizacion.
- Inferencia en entornos con restricciones de conectividad: el despliegue local con `mlx-lm` elimina dependencias de red y permite operar en instalaciones aisladas.

## Benchmarks y rendimiento

La model card del cuantizador publica metricas de fidelidad frente a los pesos MLX BF16 del modelo base, no benchmarks de tareas:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat sin procesar KL | Chat sin procesar top-1 | Texto reservado KL | Texto reservado top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,735 GB | 0,031330 | 93,275% | 0,026509 | 93,784% | 0,032655 | 93,255% |
| Xylolabs MLX 8-bit | 32,600188 GB | 0,001769 | 97,853% | 0,002050 | 98,275% | 0,002043 | 98,000% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: 17,735 GB de pesos en 4-bit; la model card recomienda un Mac Studio M5 Max con 32-core GPU y 36 GB de memoria unificada para 32K de contexto.
- Alternativa de mayor fidelidad: la variante 8-bit de 32,6 GB requiere 48 GB de memoria unificada o mas (Mac Studio M5 Max de 40-core GPU, M5 Ultra de 96 GB o superior).
- Solo Apple Silicon: los pesos son MLX, por lo que no son directamente utilizables en GPUs NVIDIA o AMD; para otros aceleradores habria que usar los pesos originales de Gemma 4 en safetensors o GGUF (no disponible en esta informacion).
- Opciones de despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/gemma-4-31B-MLX-4bit | 31B | 32K (cuantizacion); hasta 256K en el modelo base | Apache 2.0 | Apple Silicon (MLX) | 17,735 GB; KL 0,031330 en WikiText-2 |
| Xylolabs/gemma-4-31B-MLX-8bit | 31B | 32K | Apache 2.0 | Apple Silicon (MLX) | 32,6 GB; KL 0,001769; requiere 48 GB+ |
| google/gemma-4-31B | 31B | Hasta 256K | Apache 2.0 | Multiplataforma | Pesos originales en BF16; referencia de calidad y multimodalidad completa |

No hay informacion disponible sobre otros modelos comparables de terceros en la busqueda realizada.

## Limitaciones y advertencias

- Perdida de fidelidad: la cuantizacion 4-bit presenta una KL media de 0,031330 frente a BF16 y un 93% de coincidencia top-1, lo que implica degradacion medible en tareas sensibles a la precision.
- Contexto reducido: la model card del cuantizador especifica 32K de contexto frente a los hasta 256K del modelo base; no se documenta si la extension completa funciona con estos pesos.
- Solo texto: los pesos se describen como "text-only MLX weights"; las capacidades de vision y video del modelo base no estan garantizadas.
- Plataforma exclusiva: los pesos MLX solo funcionan en Apple Silicon con `mlx-lm`; no hay version para CUDA, ROCm ni CPU generica en esta informacion.
- Idiomas: la model card base afirma soporte en mas de 140 idiomas, pero no se han publicado evaluaciones por idioma para esta cuantizacion.
- Riesgo de alucinacion: no se proporcionan datos especificos de tasas de alucinacion para el modelo base ni para la cuantizacion.
- Licencia: Apache 2.0 permite uso comercial; la model card remite al fichero `LICENSE` y a las modificaciones en `NOTICE` del repositorio.
- Cambios recientes: el changelog del 2 de diciembre de 2026 indica que se reemplazaron los pesos 4-bit base, por lo que resultados obtenidos antes de esa fecha podrian no ser comparables.
- El numero de parametros (31B) proviene del nombre del modelo base y el autor indica que el recuento no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-4bit/
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind: https://deepmind.google/models/gemma/
