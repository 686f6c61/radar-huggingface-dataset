# openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0-OMK

## Resumen

Ternary-Bonsai-2.5-27B-PQ2_0-OMK es un paquete de distribucion ("kit") publicado por openmodelkit que empaqueta los pesos cuantizados PQ2_0 del modelo prism-ml/Ternary-Bonsai-2.5-27B-GGUF junto con el motor exacto con el que fue probado: un fork de llama.cpp mantenido por PrismML (release `prism-b12368-cefef7c`). No es un modelo entrenado desde cero, sino una cuantizacion derivada de Ternary-Bonsai-2.5-27B de Prism ML, a su vez basado en Qwen3.8-27B de Alibaba Qwen.

El modelo tiene 26.895.998.464 parametros segun los metadatos del Hub y se distribuye en formato GGUF con una cuantizacion ternaria PQ2_0 de 7,3 GB, mas un proyector de vision de 931,1 MB. El kit completo ocupa 8,2 GB y esta pensado para ejecutarse en Apple Silicon con 16 GB o mas de memoria unificada, macOS 14 o superior.

Su relevancia actual reside en la combinacion de tamano (27B) con una huella de memoria inferior a 10 GB en ejecucion, manteniendo capacidades de vision, uso de herramientas y razonamiento. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; cuantizacion ternaria PQ2_0) |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens (receta de ejecucion del kit) |
| Tipos de cuantizacion | PQ2_0 (cuantizacion ternaria de Prism ML) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (7,3 GB de pesos + 931,1 MB de proyector de vision) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base es Qwen3.8-27B de Alibaba Qwen, sobre el que Prism ML aplica una cuantizacion ternaria denominada PQ2_0. La cuantizacion ternaria reduce el peso de los parametros a valores de baja precision, lo que explica que un modelo de 27B ocupe 7,3 GB en disco y 9,7 GB de memoria pico en ejecucion.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas del entrenamiento. La cuantizacion PQ2_0 y el fork de llama.cpp de PrismML son los elementos tecnicos diferenciadores del paquete.

## Capacidades

- Generacion de texto conversacional (el modelo esta etiquetado como conversational).
- Vision: incluye un proyector de vision de 931,1 MB, lo que habilita el procesamiento de imagenes.
- Uso de herramientas (tools / function calling), segun las capacidades declaradas en el kit.
- Razonamiento con niveles configurables: "reasoning medium, none, xhigh" (por defecto medium), gestionado mediante etiquetas think.
- Soporte de conversaciones multi-turno con ventana de contexto de 16384 tokens.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el kit esta disenado para ejecutarse en macOS 14+ con 16 GB de memoria unificada, permitiendo un chatbot de 27B completamente local sin GPU dedicada.
- Analisis de imagenes en local: el proyector de vision incluido permite describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Agentes con uso de herramientas: la capacidad de tool calling permite integrar el modelo en flujos donde debe invocar APIs o funciones externas, con razonamiento multi-paso configurable (niveles medium, none, xhigh).
- Razonamiento con presupuesto ajustable: el nivel de razonamiento configurable permite usar "none" para respuestas rapidas y "xhigh" para tareas complejas de analisis, adaptando latencia y calidad.
- Prototipado de aplicaciones de IA en portatiles: con 9,7 GB de memoria pico y ~19 tok/s de generacion en un M2 Pro, es viable desarrollar y probar aplicaciones de IA generativa en un equipo de desarrollo estandar.
- Procesamiento de documentos largos: la ventana de 16384 tokens permite resumir o consultar documentos extensos en una sola pasada, con prompts de hasta 14K tokens medidos a ~78 tok/s de preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las mediciones del kit en Apple M2 Pro (32 GB):

| Metrica | Prompt 130 tok | Prompt 4K tok | Prompt 14K tok |
|---|---|---|---|
| Velocidad de preprocesado (tok/s) | 59,4 | 82,2 | 78 |
| Generacion (tok/s) | 19,4 | 18,1 | 16 |
| Memoria pico | 9,7 GB | 9,7 GB | 9,7 GB |

Medido con `omk test`, tres prompts con reinicio del motor entre cada uno y 512 tokens de salida.

## Requisitos de hardware

- VRAM/memoria estimada: 9,7 GB de memoria pico en ejecucion (medido en M2 Pro con 32 GB); el kit requiere 16 GB+ de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M2 Pro verificado); no se han publicado mediciones para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: llama.cpp (fork de PrismML, release `prism-b12368-cefef7c`) y el CLI `omk` de Open Model Kit; argumentos de ejecucion `-ngl 99 -fa on`.
- Latencia y throughput: ~19,4 tok/s de generacion con prompt corto y ~16 tok/s con prompt de 14K tokens en M2 Pro; preprocesado entre 59 y 82 tok/s.
- Parametros de muestreo de la receta: temperature 1, top_p 0,95, top_k 20, min_p 0, presence_penalty 0, repeat_penalty 1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base Qwen3.8-27B de Alibaba Qwen seria el comparable mas directo en parametros (27B), pero no se han facilitado sus cifras de contexto, licencia ni rendimiento en esta ficha.

## Limitaciones y advertencias

- La cuantizacion ternaria PQ2_0 introduce perdida de precision respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion: no disponible informacion especifica; aplican los riesgos habituales de los modelos de lenguaje.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento en castellano sin evaluacion previa.
- La ventana de contexto esta limitada a 16384 tokens en la receta del kit.
- El kit esta probado unicamente en Apple Silicon (M2 Pro, 32 GB); el rendimiento en otras plataformas no esta verificado.
- La licencia Apache 2.0 del modelo permite uso comercial, pero la licencia del motor (fork de llama.cpp) se incluye dentro del archivo de release y debe revisarse por separado.
- El motor es un fork no oficial de llama.cpp (`prism-b12368-cefef7c`); la compatibilidad con versiones upstream de llama.cpp no esta garantizada.
- El modelo tiene 0 likes y fecha de creacion en 2026-12-12; es un artefacto reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0-OMK
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Revision de pesos del modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf
- Repositorio Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Release del motor (fork de llama.cpp): https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12368-cefef7c
