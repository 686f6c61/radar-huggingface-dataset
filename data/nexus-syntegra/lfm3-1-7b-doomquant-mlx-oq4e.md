# nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e

## Resumen
LFM3-1.7B-DoomQuant-MLX-oQ4e es una cuantización de 5 bits en formato MLX del modelo LFM3-1.7B de LiquidAI (1.728.801.536 par?) publicada por nexus-syntegra. El modelo base resuelve tareas de generación de texto conversacional con una ventana de contexto de 262.144 tokens y soporte declarado para 16 idiomas. La versión oQ4e reduce el tamaño en disco de 3,46 GB a 1,08 GB (un 69% menos) manteniendo una coincidencia del 94,0% en la siguiente palabra elegida frente al modelo original.

El interés actual de esta ficha radica en que demuestra un enfoque de cuantización que prioriza la fidelidad al modelo base antes que el tamaño mínimo: frente a 13 ficheros MLX publicados con el mismo modelo, esta versión resulta más cercana al original que 9 de ellos y está a la par con 1. La cuantización está pensada para ejecutarse en Macs con chip Apple (M1 o posterior) mediante mlx-lm o LM Studio, sin dependencias adicionales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 5 bits en formato MLX (media de 5,00 bits por parámetro); familia DoomQuant con variantes oQ3e, oQ3.5e, oQ4e, oQ5e y oQ6e |
| Idiomas soportados | 16 idiomas: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru y pl |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
La model card disponibles no describen la arquitectura interna del modelo base (tipo de capa, número de capas, atención o mecanismos híbridos) ni el proceso de entrenamiento seguido por LiquidAI (número de tokens, composición del dataset o fases de RLHF/DPO). Los datos confirmados son: un modelo transformer de generación de texto con 1.728.801.536 parámetros y 262.144 tokens de contexto, una ventana de contexto excepcionalmente larga para su tamaño, y soporte multilingüe en 16 idiomas. Todos los demás detalles arquitectónicos quedan como "no disponible".

La contribución técnica documentada es únicamente la cuantización: DoomQuant es un método desarrollado por nexus-syntegra que optimiza cada versión de forma específica para el modelo y el programa de ejecución concreto, con el objetivo de minimizar la "deriva" frente al original antes de reducir tamaño. Para oQ4e, la deriva medida es de 23,5 puntos (frente a 0 del original), lo que se traduce en 6 palabras cambiadas de cada 100 respecto a la predicción del modelo base. La cuantización se validó sobre 279.459 tokens de texto que no participaron en el proceso de cuantización.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de 262.144 tokens.
- Razonamiento y generación de código según la etiqueta de pipeline `text-generation`.
- Multilingüismo en 16 idiomas, entre ellos castellano, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Compatibilidad directa con `mlx-lm` (versión probada 0.32.3.dev0+bd0c171), sin módulos extra.
- Servidor compatible con la API de OpenAI mediante `mlx_lm.server`.
- Uso desde LM Studio en equipos Mac.
- Tool calling, soporte de agentes o modos de pensamiento: no disponible en la información proporcionada.

## Casos de uso
- **Asistente conversacional local en Mac**: el modelo se ejecuta en un M1 o posterior sin GPU dedicada mediante `mlx_lm.chat`, cubriendo atención al cliente o asistencia personal con un contexto de 262.144 tokens que permite mantener consultas largas sin recortes.
- **Análisis de documentos extensos en equipo de escritorio**: con una ventana de 262.144 tokens, el modelo puede resumir informes, transcripciones o expedientes legales de cientos de páginas en un portátil con chip Apple sin exportar datos a la nube, útil por motivos de privacidad y cumplimiento.
- **Servidor de inferencia interno mediante API OpenAI-compatible**: `mlx_lm.server` expone el modelo en `http://localhost:8080` con el esquema de la API de OpenAI, lo que facilita su integración en herramientas existentes (LangChain, SDKs oficiales) sin adaptar el código cliente.
- **Generación de código en entornos con restricciones de conectividad**: el modelo cabe en 1,08 GB, por lo que puede llevarse en portátiles para tareas de autocompletado o generación de fragmentos en entornos sin conexión; la licencia lfm1.0 debe revisarse antes de uso comercial.
- **Prototipado de aplicaciones multilingües**: al cubrir 16 idiomas, permite probar pipelines de atención al cliente o traducción en castellano y otras lenguas europeas y asiáticas antes de pasar a modelos más grandes.
- **Experimentación en investigación sobre cuantización**: siendo un caso publicado con métricas de deriva y comparativas frente a 13 ficheros MLX del mismo modelo, sirve como referencia reproducible para estudiar métodos de cuantización con MLX sobre 279.459 tokens de evaluación.
- **Integración en LM Studio para usuarios no técnicos**: la carga directa en LM Studio permite disponer del modelo en un Mac para tareas de redacción, resumen y análisis sin escribir código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la fidelidad respecto al modelo base:

| Metrica | oQ4e | Modelo original |
|---|---|---|
| Descarga | 1,08 GB | 3,46 GB |
| Coincidencia en la siguiente palabra | 94,0% | 100% |
| Deriva | 23,5 | 0 |
| Bits por parámetro (media) | 5,00 | 16 |
| Contexto (tokens) | 262.144 | 262.144 |

Comparativa entre variantes de la familia DoomQuant:

| Version | Descarga | Palabras cambiadas de 100 | Deriva |
|---|---:|---:|---:|
| oQ3e | 0,76 GB | 16,0 | 180,9 |
| oQ3.5e | 0,92 GB | 9,6 | 61,7 |
| oQ4e | 1,08 GB | 6,0 | 23,5 |
| oQ5e | 1,24 GB | 3,7 | 8,87 |
| oQ6e | 1,40 GB | 2,5 | 3,73 |
| Original | 3,46 GB | 0 | 0 |

Según la model card, el modelo también se compara con 13 ficheros MLX publicados del mismo modelo base: oQ4e queda más cerca del original que 9 y a la par con 1; 3 quedan por delante. No se detallan los nombres ni las métricas de esos ficheros.

## Requisitos de hardware
- Repo de 1,1 GB en disco; descarga de 1,08 GB según la model card.
- ejecución prevista en Macs con chip Apple M1 o posterior según el autor; el tamaño de memoria no se detalla. (El recuento de parámetros no está verificado por Hugging Face; no debe inferirse la VRAM a partir de él.)
- Sin soporte para GPU NVIDIA, AMD o Intel en esta versión: para esas plataformas la model card remite a las variantes GGUF y vLLM del mismo modelo.
- Despliegue recomendado: `mlx-lm` (versión probada 0.32.3.dev0+bd0c171) o LM Studio en Mac. No se documenta despliegue con vLLM, llama.cpp ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DoomQuant-MLX-oQ4e | 1.728.801.536 | 262.144 | MLX, 5 bits, 1,08 GB | lfm1.0 | Hugging Face (0 descargas, 1 like) |
| LiquidAI/LFM3-1.7B | 1.728.801.536 | 262.144 | Pesos originales, 3,46 GB | lfm1.0 | Hugging Face, publicado por LiquidAI |
| LFM3-1.7B-DoomQuant-MLX-oQ3e | 1.728.801.536 | 262.144 | MLX, 3 bits, 0,76 GB | lfm1.0 | Hugging Face, nexus-syntegra |
| LFM3-1.7B-DoomQuant-MLX-oQ6e | 1.728.801.536 | 262.144 | MLX, 6 bits, 1,40 GB | lfm1.0 | Hugging Face, nexus-syntegra |

El autor menciona además 13 ficheros MLX publicados del mismo modelo base frente a los cuales se evaluó, pero sus nombres y prestaciones no se detallan. Respecto a modelos de otros fabricantes en esta categoría, no hay datos en la información disponible.

## Limitaciones y advertencias
- La cuantización introduce deriva: 6 de cada 100 palabras elegidas difieren del modelo original y la métrica de deriva es 23,5. Para tareas sensibles a la precisión léxica conviene evaluar la variante oQ5e u oQ6e.
- Riesgo de alucinación propio de un modelo base de generación de texto: no se ofrecen datos adicionales en la information proporcionada.
- Licencia `lfm1.0` (etiquetada como "other"): es la misma del modelo base y debe revisarse antes de uso comercial; no se detalla el texto de la licencia en la información disponible.
- El modelo solo se ha probado con `mlx-lm` 0.32.3.dev0+bd0c171; versiones anteriores pueden no reconocerlo.
- Al ser una conversión de terceros, los datos de descargas y likes son mínimos (0 y 1) y el mantenedor no es LiquidAI.
- El modelo está pensado para Apple Silicon; no es directamente utilizable en GPU NVIDIA o AMD sin acudir a las versiones GGUF o vLLM del mismo autor.
- La model card corta el listado de formatos; no se puede confirmar la cobertura completa de la familia de cuantizaciones (se menciona una variante vLLM INT4 para RTX 50 series sin descripción).
- Idiomas soportados: 16, pero la mayor parte de la documentación y prueba se orienta al inglés; el rendimiento por idioma no se detalla.

## Enlaces
- Repositorio principal: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B (referenciado en los metadatos como `base_model`)
- Variante oQ3e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3e
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3.5e
- Variante oQ5e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ5e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ6e
- Variante GGUF: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante vLLM INT4: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16
- Variante vLLM INT4 grande: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16-L
- Licencia lfm1.0: fichero LICENSE en el repositorio
- Paper, blog o repositorio de código de DoomQuant: no disponible en la información proporcionada.
