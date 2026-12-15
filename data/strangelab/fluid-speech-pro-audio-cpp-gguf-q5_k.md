# strangelab/Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K

## Resumen

Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K es una cuantización en formato GGUF (Q5_K) del modelo de reconocimiento automático del habla Fluid Speech Pro, publicada por el usuario strangelab para su uso con la librería audio.cpp. El modelo base, FluidVoice-Labs/fluid-speech-pro, está orientado a transcripción literal (verbatim) offline multilingüe, con soporte para 25 idiomas europeos, y esta variante reduce el tamaño de descarga a 557 MB frente a los 918 MB del Q8_0 estándar, un 39,3 % menos.

La ficha está pensada para desarrolladores que quieran ejecutar transcripción local en Apple Silicon (Metal) o CPU sin depender de servicios en la nube. El autor reporta resultados en subconjuntos de prueba de VoxPopuli (80 clips en alemán, inglés, español y francés, más 30 clips en estonio, lituano y esloveno) medidos en un Apple M4, con una tasa de error de palabras (WER) de 8,15 % en el primer panel y 27,87 % en el segundo.

La relevancia actual radica en que ofrece una alternativa compacta y de licencia permisiva (CC-BY-4.0) para dictado y transcripción offline en portátiles Apple, aunque el propio autor advierte que las muestras no demuestran ventaja de precisión ni de velocidad frente a Q8_0, solo una comparación de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet (familia de modelos ASR; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo ASR, no de texto generativo) |
| Tipos de cuantizacion | Q5_K (esta variante); el autor menciona también Q8_0 estándar y Q4_K experimental |
| Idiomas soportados | 25: en, bg, hr, cs, da, nl, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (audio.cpp) |
| Tamano del archivo | 556.868.128 bytes (557 MB) |
| Modelo base | FluidVoice-Labs/fluid-speech-pro |
| Libreria | audio.cpp |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia Parakeet y que se distribuye como un archivo GGUF compatible con audio.cpp, incluyendo configuración y tokenizador. No se han publicado en la información proporcionada detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens de audio procesados ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La innovación destacable de esta variante concreta es la cuantización Q5_K, que reduce el tamaño de descarga un 39,34 % respecto al Q8_0 estándar (de 918.042.928 a 556.868.128 bytes) manteniendo un WER comparable en los paneles de prueba reportados. El autor señala que el modelo está pensado para transcripción literal (verbatim) offline y que existe una edición "clean" aguas arriba orientada a eliminar muletillas, con un propósito distinto.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en 25 idiomas europeos.
- Transcripción literal (verbatim), preservando el texto tal como se pronuncia.
- Detección automática de idioma durante la decodificación.
- Ejecución en Apple Silicon con backend Metal y también en CPU.
- Compatible con la CLI de audio.cpp (`audiocpp_cli --task asr --family fluid_speech`).
- No se dispone de información sobre soporte de puntuación, diarización de hablantes, marcas de tiempo o streaming; el autor indica explícitamente que no se probaron reuniones ni streaming.

## Casos de uso

- Dictado local en macOS: el modelo permite transcribir grabaciones de voz en un Apple Silicon sin conexión, usando Metal para acelerar la inferencia y un archivo de 557 MB que cabe cómodamente en disco.
- Transcripción de actas parlamentarias o discursos públicos: los paneles de evaluación se basan en VoxPopuli, un corpus de discurso parlamentario, por lo que el modelo está calibrado para ese dominio en alemán, inglés, español, francés, estonio, lituano y esloveno.
- Aplicaciones de accesibilidad: subtitulado offline de audio pregrabado en 25 idiomas europeos, útil en entornos sin conectividad o con requisitos de privacidad.
- Procesamiento por lotes en CPU: el autor confirma que el ejemplo funciona también con `--backend cpu`, lo que permite integrar la transcripción en servidores sin GPU.
- Prototipado de pipelines ASR multilingües: al ser un GGUF de audio.cpp, se puede integrar en herramientas que ya usen esa librería sin cambiar de formato de pesos.
- Evaluación comparativa de cuantizaciones: útil para equipos que quieran medir el impacto de Q5_K frente a Q8_0 en sus propios audios antes de decidir el despliegue.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre subconjuntos de test de VoxPopuli, ejecutados en un Apple M4 con Metal, decodificación offline por defecto y detección automática de idioma.

| Modelo | Descarga | Errores en 80 clips | Errores en 30 clips adicionales |
|---|---:|---:|---:|
| Q8_0 estándar | 918 MB | 97 / 1.178 (8,23 %) | 204 / 732 (27,87 %) |
| Q5_K (este) | 557 MB | 96 / 1.178 (8,15 %) | 204 / 732 (27,87 %) |
| Q4_K experimental | 490 MB | 97 / 1.178 (8,23 %) | 214 / 732 (29,23 %) |

Desglose por idioma del panel Q5_K:

| Idioma | Clips | Palabras de referencia | Errores Q8_0 | Errores Q5_K | WER Q5_K |
|---|---:|---:|---:|---:|---:|
| Alemán | 20 | 257 | 22 | 22 | 8,56 % |
| Inglés | 20 | 301 | 28 | 27 | 8,97 % |
| Español | 20 | 292 | 29 | 29 | 9,93 % |
| Francés | 20 | 328 | 18 | 18 | 5,49 % |
| Estonio | 10 | 215 | 43 | 45 | 20,93 % |
| Lituano | 10 | 222 | 53 | 52 | 23,42 % |
| Esloveno | 10 | 295 | 108 | 107 | 36,27 % |

Otros datos reportados: coincidencia de transcripción normalizada con Q8_0 en 78 de 80 clips del primer panel y 15 de 30 del segundo; en el segundo panel, 5 clips con más errores y 5 con menos; una salida vacía en el primer panel y ninguna en el segundo; los tres modelos fallaron el mismo saludo alemán de 0,84 segundos.

## Requisitos de hardware

- VRAM/RAM: el archivo pesa 557 MB; el autor indica que el archivo de audio.cpp añade 46 MB adicionales. No se especifica el consumo de memoria en inferencia.
- GPU recomendadas: Apple Silicon con Metal (el autor probó en un Apple M4). También funciona en CPU.
- GPU de consumo: no hay datos sobre GPUs NVIDIA o AMD; el modelo está orientado a Apple Silicon y CPU.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli`), release macOS arm64 con Metal (v0.9.8-mr3-acemusic). El autor advierte que otros lectores GGUF pueden requerir metadatos distintos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Idiomas | Licencia | Notas |
|---|---|---:|---|---|---|
| Fluid-Speech-Pro Q5_K (este) | GGUF (audio.cpp) | 557 MB | 25 | CC-BY-4.0 | WER 8,15 % en 80 clips |
| Fluid-Speech-Pro Q8_0 estándar | GGUF (audio.cpp) | 918 MB | 25 | CC-BY-4.0 | WER 8,23 % en 80 clips |
| Fluid-Speech-Pro Q4_K experimental | GGUF (audio.cpp) | 490 MB | 25 | CC-BY-4.0 | WER 8,23 % en 80 clips; 29,23 % en 30 clips |

No se dispone de comparativas con otros modelos ASR (Whisper, Parakeet original, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente que las muestras no demuestran ventaja de precisión ni de velocidad frente a Q8_0; solo comparan tamaño.
- El WER en esloveno es muy alto (36,27 %) y en estonio y lituano supera el 20 %; revisar con cuidado las salidas en esos idiomas.
- Se recomienda revisar expresiones cortas: el modelo produjo una salida vacía en un clip de 0,84 segundos.
- No se probaron reuniones, streaming ni otros dominios distintos del parlamentario.
- La licencia CC-BY-4.0 exige atribución; no hay restricciones adicionales conocidas para uso comercial, pero debe cumplirse la atribución.
- El modelo está empaquetado específicamente para audio.cpp; otros lectores GGUF pueden no funcionar sin ajustar metadatos.
- No hay información sobre sesgos del modelo ni sobre riesgos de alucinación en ASR más allá de los errores de transcripción medidos.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K
- Modelo base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Variante Q8_0 estándar: https://huggingface.co/Etherll/Fluid-Speech-Pro-GGUF
- Release de audio.cpp: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Issue con ejemplo de audio: https://github.com/0xShug0/audio.cpp/issues/1642#issuecomment-7639814088
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
