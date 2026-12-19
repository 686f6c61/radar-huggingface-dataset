# strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4 es una cuantización Q4_K en formato GGUF del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab para su uso con llama.cpp y llama-server. El modelo base pertenece a Cohere Labs y está orientado a transcripción de audio multilingüe en 14 idiomas, con licencia Apache 2.0.

La relevancia de esta publicación concreta es práctica: reduce el peso en disco de la variante 2B de 2,20 GB (Q8_0) a 1,21 GB (Q4_K), un ahorro del 44,8 %, manteniendo una tasa de error de palabras prácticamente idéntica (2,46 % frente a 2,49 % en FLEURS). Esto permite ejecutar transcripción local en equipos con recursos limitados, incluidos Apple Silicon, mediante llama-server.

El repositorio ocupa 1,2 GB y declara 151.024.640 parámetros de pesos completos en los metadatos del Hub, aunque la model card describe el modelo como "2B" y menciona también una variante "Nano" de 438 MB. Esta discrepancia entre el recuento de parámetros del Hub y la nomenclatura de la model card debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de transcripción de audio; la model card distingue un codificador de audio y un decodificador, ambos cuantizados) |
| Parametros totales | 151.024.640 según metadatos del Hub; la model card se refiere a la variante como "2B" |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (codificador de audio) con decodificador Q4_K_M; la model card compara con Q8_0 del codificador |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp / llama-server) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. La model card de esta cuantización indica que el paquete consta de dos componentes cuantizados: un codificador de audio (encoder) y un decodificador, y que la cuantización Q4_K se aplica al codificador mientras que el decodificador usa Q4_K_M. El modelo base es CohereLabs/cohere-transcribe-2.0, del que no se detallan en esta ficha el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación destacable de esta publicación es la propia cuantización: el autor demuestra que reducir el codificador a Q4_K apenas degrada la precisión frente a Q8_0 (2,46 % frente a 2,49 % de WER en FLEURS) mientras recorta el tamaño descargable casi a la mitad. También se menciona una variante "Nano" (Q8_0, 438 MB) pensada para velocidad o instalaciones mínimas, con mayor tasa de error (4,07 % en FLEURS).

## Capacidades

- Reconocimiento automático del habla (ASR) y transcripción de audio a texto.
- Soporte multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Ejecución local y offline mediante llama.cpp y llama-server.
- Compatible con endpoints (etiqueta endpoints_compatible en el Hub).
- Orientado a Apple Silicon según las etiquetas del repositorio.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo puede procesar audio en el propio equipo sin enviar datos a la nube, gracias a su formato GGUF y a su tamaño de 1,21 GB, adecuado para portátiles y equipos de sobremesa.
- Subtitulado y transcripción de contenido audiovisual multilingüe: al cubrir 14 idiomas, permite generar transcripciones en español, inglés, francés, alemán, japonés y otros sin depender de servicios externos.
- Dictado y entrada de voz en aplicaciones de escritorio: integrado vía llama-server, puede servir como backend de ASR para herramientas de productividad en macOS con Apple Silicon.
- Análisis de llamadas y grabaciones de atención al cliente: la model card reporta un WER del 5,88 % en llamadas de resultados financieros (Earnings22 Cleaned), lo que lo hace utilizable para transcripción de audio profesional con revisión posterior.
- Procesamiento por lotes de archivos de audio en pipelines de datos: al ejecutarse con llama-server y ser compatible con endpoints, puede integrarse en flujos automatizados de transcripción masiva en servidores modestos.
- Prototipado e investigación en ASR: investigadores que necesitan evaluar o ajustar un modelo de transcripción multilingüe pueden desplegarlo con una descarga de 1,21 GB y comparar su comportamiento con las variantes Q8_0 y Nano.
- Transcripción en entornos con restricciones de privacidad o conectividad: sectores como sanidad, legal o administración pública pueden transcribir audio sensible sin salida de datos a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor de la cuantización (no verificados):

| Conjunto de evaluación | Métrica | 2B Q4_K (este modelo) | 2B Q8_0 | Nano Q8_0 |
|---|---|---:|---:|---:|
| FLEURS test (40 clips por idioma en en, es, pl, de; 160 clips, 3.658 palabras) | WER (%) | 2,46 | 2,49 | 4,07 |
| FLEURS test | Errores de palabra | 90 | 91 | 149 |
| HCRC Map Task (24 extractos mono de 12 diálogos en inglés; 1.753 palabras) | WER (%) | 20,54 | 20,99 | 22,53 |
| HCRC Map Task | Errores de palabra | 360 | 368 | 395 |
| Earnings22 Cleaned AA (6 llamadas, 341 clips, 16.305 palabras) | WER (%) | 5,88 | 5,92 | 6,55 / 6,70 (Q4_K / Q8_0) |
| Earnings22 Cleaned AA | Coincidencias de nombres (de 99 menciones) | 46 | 46 | 41 |

Latencia medida en Apple M4 con llama-server b13368 sobre 20 peticiones en caliente de FLEURS:

| Modelo | Mediana de tiempo por petición (ms) | Tamaño en disco |
|---|---:|---:|
| 2B Q4_K (este modelo) | 496,52 | 1,21 GB |
| 2B Q8_0 | 482,09 | 2,20 GB |
| Nano Q8_0 | 195,86 | 438 MB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,21 GB de pesos para la variante 2B Q4_K, más el audio de entrada y las estructuras de trabajo de llama.cpp.
- GPU recomendadas: no se especifican en la información disponible; la model card está orientada a Apple Silicon (mediciones realizadas en Apple M4).
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con al menos 2 GB de memoria libre debería poder cargarlo, aunque no se documentan pruebas en GPU dedicadas.
- Opciones de despliegue: llama.cpp, llama-server (versión b13368 usada en las pruebas), y se menciona compatibilidad con Unsloth Studio mediante un archivo audio.cpp alternativo del mismo autor.
- Latencia y throughput estimados: mediana de 496,52 ms por petición en caliente en Apple M4 (20 peticiones FLEURS); no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | WER FLEURS (%) | WER HCRC Map Task (%) | WER Earnings22 (%) | Licencia |
|---|---:|---:|---:|---:|---|
| Este modelo (2B Q4_K) | 1,21 GB | 2,46 | 20,54 | 5,88 | Apache 2.0 |
| Cohere Transcribe 2.0 2B Q8_0 (ggml-org) | 2,20 GB | 2,49 | 20,99 | 5,92 | Apache 2.0 |
| Cohere Transcribe 2.0 Nano Q8_0 (ggml-org) | 438 MB | 4,07 | 22,53 | 6,55 (Q4_K) / 6,70 (Q8_0) | Apache 2.0 |

No se dispone en la información proporcionada de comparativas con otros modelos ASR de terceros (por ejemplo, Whisper o similares).

## Limitaciones y advertencias

- En conversaciones (HCRC Map Task) el WER sube al 20,54 %, muy por encima del 2,46 % en habla leída; el autor recomienda revisar la transcripción antes de usarla en producción.
- En las llamadas de resultados financieros solo se acertaron 46 de 99 menciones de nombres de una lista fija, lo que indica debilidad en nombres propios y entidades.
- El recuento de parámetros del Hub (151 M) no coincide con la nomenclatura "2B" de la model card; conviene verificar el tamaño real del modelo base antes de dimensionar el despliegue.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados.
- No se dispone de información sobre sesgos, límites de longitud de audio, ni comportamiento fuera de los 14 idiomas listados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Cohere Labs; se recomienda revisar las condiciones del modelo base original.
- La model card advierte de que Unsloth Studio no pudo usar este par llama.cpp para transcripción en las pruebas del autor; para ese caso se ofrece un archivo audio.cpp alternativo.
- Las mediciones de latencia proceden de un único Apple M4; no hay datos de rendimiento en GPU dedicada ni en otros procesadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Q8_0 de ggml-org: https://huggingface.co/ggml-org/cohere-transcribe-2.0-GGUF/tree/85835b317ef5a84e574b0fc0bce3e9bb11880f84
- Variante Nano Q8_0 de ggml-org: https://huggingface.co/ggml-org/cohere-transcribe-2.0-nano-GGUF/tree/5f9f904d20e6f5184dbf8458400d4782dc272b58
- Archivo audio.cpp del mismo autor: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4
