# qualcomm/Qwen3-ASR-1.7B

## Resumen
Qwen3-ASR-1.7B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo Qwen a partir de la comprension de audio de Qwen3-Omni; Qualcomm publica en este repositorio una version pre-exportada y optimizada para sus dispositivos. El modelo cuenta con 1.700 millones de parametros, realiza identificacion de idioma y transcripcion, y mantiene la robustez ante audio con ruido, voz cantada y musica de fondo.

Qualcomm proporciona los pesos ya exportados para su runtime GenieX con cuantizacion q8_0, de modo que pueden desplegarse directamente en chipsets Snapdragon y Dragonwing (moviles, portatiles y soluciones edge) sin necesidad de compilar el modelo. En la informe de rendimiento publicado se alcanzan entre 27 y 50 tokens por segundo con contexto de 512 tokens en Snapdragon 8 Elite y X2 Elite, y entre 19 y 33 tokens por segundo con contexto de 4096 tokens; en el chipset Dragonwing IQ-8275 el rendimiento baja hasta 2,25 tokens por segundo con contexto 4096.

La relevancia de esta publicacion radica en que lleva un ASR de cerca de 2.000 millones de parametros a inferencia completamente local en dispositivos Qualcomm, con licencia Apache 2.0 y soporte declarado para 30 idiomas y 22 dialectos chinos. Es una pieza util para desarrolladores que necesiten transcripcion on-device sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de Qwen3-Omni con componente de comprension de audio y backbone tipo LLM |
| Parametros totales | 1.700 millones |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 y 4096 tokens segun configuracion (ventana de evaluacion reportada por Qualcomm) |
| Tipos de cuantizacion | q8_0 (precision unica reportada en los assets pre-exportados) |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos (segun la model card); listado exacto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (asset Qwen3-ASR-1.7B-Q8_0.gguf) y formato nativo PyTorch del repositorio |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna: se indica unicamente que Qwen3-ASR deriva de la comprension de audio de Qwen3-Omni y que este repositorio contiene los pesos optimizados para los runtime de Qualcomm. Por el nombre y el tamano (1,7B) y por el uso del runtime GENIEX_LLAMACPP, se trata de un modelo generativo de transcripcion basado en un backbone de lenguaje, con un modulo de audio que acepta la entrada de voz y produce texto. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, fases de RLHF o DPO ni innovaciones tecnicas especificas del entrenamiento.

En el proceso de exportacion a Qualcomm AI Hub Models se generan ficheros GGUF cuantizados en q8_0 y compilados para el runtime GenieX, con soporte de configuracion personalizada de pesos (por ejemplo, checkpoints afinados), formas de entrada y dispositivos objetivo.

## Capacidades
- Reconocimiento automatico del habla en 30 idiomas y 22 dialectos chinos.
- Identificacion del idioma de la entrada de audio.
- Transcripcion tolerante a ruido ambiental, voz cantada y canciones con musica de fondo.
- Generacion de texto derivada de la transcripcion (es un modelo generativo, no un CTC puro).
- Despliegue on-device en chipsets Snapdragon y Dragonwing mediante GenieX.
- Soporte de contexto ampliado: configuraciones evaluadas de 512 y 4096 tokens.
- Tool calling, razonamiento multimodal o capacidades de vision: no disponibles en la informacion del repositorio.

## Casos de uso
- Subtitulado y transcripcion local en moviles: usar el asset GGUF Q8_0 con GenieX para transcribir audio sin salir del dispositivo, aprovechando los 27-50 tokens por segundo con contexto 512 documentados en Snapdragon 8 Elite y X2 Elite.
- Grabacion y actas de reuniones en portatiles con Snapdragon X: lanzar la transcripcion con ventana de 4096 tokens para cubrir segmentos largos, con 19-33 tokens por segundo segun el chipset.
- Asistentes de voz para aplicaciones Android: integrar la identificacion de idioma y la transcripcion en el flujo de captura de voz, con la ventaja de no enviar audio a servidores externos.
- Transcripcion de contenido musical: la robustez frente a voz cantada y musica de fondo permite generar letras o subtitulos en produccion de contenido.
- Baile y karaoke con subtitulos en tiempo real: con latencia controlada en dispositivos moviles, el modelo puede transcribir fragmentos en streaming con contexto corto (512 tokens).
- Soluciones edge industriales y de campo con Dragonwing: escenarios sin conectividad ni nube, aceptando el rendimiento inferior documentado (aproximadamente 2,25 tokens por segundo con contexto 4096 en Dragonwing IQ-8275).
- Pipelines de transcripcion en servidores con runtime llama.cpp: al tratarse de un GGUF q8_0, puede desplegarse en CPU o GPU vanilla para prototipado y comparacion frente a otras variantes del modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (WER, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es el rendimiento en tokens por segundo en dispositivos Qualcomm con precision q8_0 y runtime GENIEX_LLAMACPP, expresada como rango por chipset y contexto:

| Chipset | Contexto | Throughput (tokens/s) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 512 | 28,82 - 33,46 |
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 4096 | 11,38 - 21,34 |
| Snapdragon 8 Elite for Galaxy Mobile | 512 | 27,50 - 29,60 |
| Snapdragon 8 Elite for Galaxy Mobile | 4096 | 10,59 - 19,95 |
| Snapdragon X2 Elite | 512 | 44,04 - 49,89 |
| Snapdragon X2 Elite | 4096 | 27,25 - 33,20 |
| Snapdragon X Elite | 512 | 12,05 - 31,69 |
| Snapdragon X Elite | 4096 | 8,26 - 15,47 |
| Dragonwing IQ-8275 | 512 | 4,14 - 19,20 |
| Dragonwing IQ-8275 | 4096 | 2,25 - 11,66 |
| Dragonwing IQ-9075 | 512 | 12,74 - 26,21 |

Los rangos reflejan las tres ejecuciones por combinacion reportadas en la model card.

## Requisitos de hardware
- VRAM/RAM estimada: el asset publicado pesa lo propio de un modelo de 1,7B en q8_0 (del orden de 1,8 GB de pesos; no se publica cifra oficial). No se proporciona estimacion para otras cuantizaciones.
- Dispositivos objetivo recomendados: chipsets Qualcomm Snapdragon 8 Elite, Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon X Elite, Snapdragon X2 Elite y Dragonwing IQ-8275 / IQ-9075.
- GPU de consumo: no se documentan pruebas en RTX 4090 u otras GPU NVIDIA. Al existir un GGUF q8_0, la inferencia en PC con llama.cpp u Ollama es tecnicamente posible, pero no hay metricas oficiales.
- Opciones de despliegue: GenieX (runtime recomendado por Qualcomm), exclusivamente para chipsets Qualcomm; llama.cpp / Ollama para entornos vanilla usando el GGUF.
- Latencia y throughput: 27-50 tokens por segundo en contexto 512 en chipsets moviles de gama alta y portatiles X2 Elite; 19-33 tokens por segundo en contexto 4096 en esas mismas plataformas; hasta 2,25 tokens por segundo en Dragonwing IQ-8275 con contexto 4096.
- Contexto de trabajo: configuraciones de 512 y 4096 tokens evaluadas; no se documenta el maximo nativo del modelo base.

## Comparativa con modelos similares
Los modelos de ASR comparables de otros fabricantes (por ejemplo, Whisper large-v3, Parakeet o Canary) no se incluyen en la informacion proporcionada con sus cifras, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural:

| Aspecto | Qwen3-ASR-1.7B (Qualcomm) | Qwen3-ASR-1.7B original | Otros ASR (Whisper, Parakeet, Canary) |
|---|---|---|---|
| Parametros | 1.700 millones | 1.700 millones | no disponible |
| Contexto | 512 / 4096 | no disponible | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Disponibilidad | Pre-exportado para Qualcomm GenieX y GGUF | Hugging Face (Qwen) | no disponible |
| Rendimiento | 27-50 tokens/s en Snapdragon (q8_0) | no disponible | no disponible |

## Limitaciones y advertencias
- La model card no publica metricas de error de transcripcion (WER) ni evaluaciones por idioma; el rendimiento cualitativo no esta documentado.
- No se detalla la lista de los 30 idiomas ni los 22 dialectos chinos soportados.
- El tamanio de contexto evaluado es reducido (512 y 4096 tokens); audios largos requieren troceado en fragmentos.
- El modelo es generativo, por lo que existe riesgo de alucinacion de texto o de deriva en pasajes ambiguos o con ruido extremo; conviene validar en produccion.
- La version publicada por Qualcomm esta optimizada exclusivamente para chipsets Qualcomm y runtime GenieX; en otras plataformas solo se ofrece el GGUF q8_0 sin metricas oficiales.
- No hay datos sobre sesgos por idioma, acento, edad o genero en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de Qwen3-Omni original, del que deriva.
- No se documenta soporte de tool calling ni capacidades de agente en este repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/qualcomm/Qwen3-ASR-1.7B
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Asset GGUF q8_0: https://huggingface.co/unslothai/Qwen3-ASR-1.7B-GGUF/resolve/main/Qwen3-ASR-1.7B-Q8_0.gguf
- Repositorio qualcomm/ai-hub-models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/qwen3_asr_1_7b
- Qualcomm AI Hub (ficha del modelo): https://aihub.qualcomm.com/models/qwen3_asr_1_7b
- Guia de inicio de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Referencia bibliografica: arXiv 2601.21337
