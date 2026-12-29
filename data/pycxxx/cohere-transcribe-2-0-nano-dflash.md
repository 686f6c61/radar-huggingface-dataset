# pycxxx/cohere-transcribe-2.0-nano-dflash

## Resumen
`pycxxx/cohere-transcribe-2.0-nano-dflash` es un borrador (*draft*) de decodificacion especulativa para el modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano`. No es un modelo de ASR autonomo: necesita el modelo objetivo y un motor que implemente su formato de borrador (`format_version` 2), como `tsplash`. Lo publica el usuario `pycxxx` el 26 de diciembre de 2026 y lo distribuye bajo licencia Apache 2.0.

Su relevancia radica en la incorporacion de atencion cruzada (*cross-attention*) sobre la salida del codificador del modelo objetivo, algo que los borradores DFlash originales orientados a modelos de lenguaje no tienen. El borrador propone hasta 15 tokens por pasada (7 por defecto en tsplash) y el modelo objetivo los verifica en una sola pasada, acelerando la transcripcion sin alterar el transcript: la salida sigue siendo el transcript greedy del modelo objetivo.

El checkpoint consta de 43.812.608 parametros (43,8 M, unos 88 MB en BF16 y 0,2 GB de repositorio), dos capas de borrador que leen el codificador a traves de las K/V de atencion cruzada de las capas 1 y 3 del objetivo (indexadas desde 0) y parten de los pesos de las capas 1 y 3 del decodificador del objetivo. El autor lo marca explicitamente como experimental y en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash 2 con atencion cruzada; bloque enmascarado con selector sobre 16 candidatos (rango 256), dos convoluciones dinamicas de dos tomas por subcapa y K/V propias a partir de los estados ocultos de las capas 0, 1, 2 y 3 del objetivo |
| Parametros totales | 43.812.608 (43,8 M) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible; el borrador propone bloques de hasta 15 tokens por pasada y lee la salida del codificador del objetivo |
| Tipos de cuantizacion | BF16 (pesos publicados); el autor no documenta cuantizaciones del borrador, aunque las pruebas de velocidad usan pesos de 8 bits para el objetivo |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas, segun los del modelo objetivo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`format_version` 2 del formato de borrador) |
| Modelo objetivo | `CohereLabs/cohere-transcribe-2.0-nano` en la revision `d99838e261282b5198596c33d7a106ca66230ff0` |
| Motor compatible | tsplash 0.1.0 o posterior (`brew install pycxxx/tap/tsplash`) |
| Capas del borrador | 2, con atencion cruzada a las K/V de las capas [1, 3] del objetivo |

## Arquitectura y entrenamiento
El borrador sigue el esquema DFlash 2: un bloque enmascarado cuyas posiciones se ven entre si, K/V propias derivadas de los estados ocultos de cuatro capas del objetivo (capas 0 a 3), convoluciones dinamicas de dos tomas alrededor de cada subcapa y un selector de ruta coherente sobre 16 candidatos con rango 256. La diferencia principal respecto a DFlash 2 es la atencion cruzada a la salida del codificador del objetivo: en reconocimiento del habla, las palabras siguientes dependen de audio aun no transcrito, y el decodificador del objetivo solo accede a el token a token. El borrador reutiliza las claves y valores que el objetivo ya ha calculado, sin volver a ejecutar el codificador. Tambien reduce las capas: usa 2 frente a las 5 habituales en borradores publicados de DFlash 2, elegidas porque en el modelo 2B mas capas eran mas lentas y porque el modelo Nano solo tiene 4 capas de decodificador.

El autor evaluo el diseno con el modelo de 2B en una muestra pequena (56 horas, 2.500 pasos por configuracion), midiendo tokens por pasada de verificacion: con 5 capas, DFlash pasa de 1,71 a 5,27 en habla leida al anadir atencion cruzada; DFlash 2 pasa de 1,75 a 7,00; la configuracion de 2 capas de este diseno obtiene 5,99 en habla leida y 4,54 en espontanea. El codigo de entrenamiento y la especificacion del formato estan en el repositorio `cohere-transcribe-2.0-dflash`. Los datos de entrenamiento del borrador no se detallan; el modelo objetivo se asocia a los datasets FLEURS, Multilingual LibriSpeech, Common Voice 22.0, Zeroth Korean, YODAS, VoxPopuli y People's Speech.

## Capacidades
- Propuesta de hasta 15 tokens por pasada para verificacion simultanea por el modelo objetivo (7 tokens en el valor por defecto de tsplash).
- Transcripcion multilingue en 14 idiomas por delegacion en el objetivo, con garantia de que el transcript coincide con el greedy del objetivo salvo diferencias de redondeo entre pasadas.
- Lectura anticipada del audio mediante atencion cruzada a la salida del codificador del objetivo.
- Despliegue en linea de comandos con `tsplash`, tanto con ficheros WAV sueltos como en lotes (mediciones con lote 8).
- No realizan por si mismas reconocimiento del habla, tool calling, razonamiento, traduccion ni generacion de texto: todas esas capacidades corresponden al modelo objetivo.

## Casos de uso
- Transcripcion por lotes de archivos de middleware: con lote 8, tsplash con este borrador tarda 24,8 ms por audio chino de 31,1 s frente a 120,6 ms con transcribe.cpp (386 por ciento mas rapido), lo que permite procesar colas de audios en un servicio de subtitulado interno.
- Subtitulado en tiempo real de conferencias o reuniones: las ganancias de 50,1 ms para 35,3 s de audio ingles con lote 1 y 36,9 ms para 31,1 s de audio chino reducen la latencia respecto a mlx-audio (161,6 ms y 105,0 ms), adecuado para sistemas de transcripcion interactiva en equipos Apple Silicon.
- Aplicaciones de dictado y correccion asistida en escritorio: el modelo Nano es pequeno y el borrador lo acelera sin tocar el resultado, lo que permite integrar la transcripcion en herramientas ofimaticas donde la latencia percibida importa.
- Investigacion sobre decodificacion especulativa en ASR: el repositorio y el articulo describen el formato y el entrenamiento, y son una base para reproducir o comparar tecnicas de atenaccion cruzada en borradores.
- Evaluacion de motores de inferencia: el modelo permite medir el impacto de la decodificacion especulativa frente a motores sin borrador (transcribe.cpp, mlx-audio) en cargas concretas y escoger el mas rapido segun el caso.
- Atencion al cliente con transcripcion de llamadas multilingues: al delegar en el objetivo con 14 idiomas, sirve para pipelines que transcriben conversaciones en espanol, frances, aleman, etc., manteniendo tiempos de proceso bajos por llamada.

## Benchmarks y rendimiento
El autor publica rendimiento de velocidad (no accuracy) de tsplash con este borrador, en un MacBook Pro con M5 Pro (20 nucleos GPU) y 64 GB de memoria, todo con pesos de 8 bits:

| Grabacion | Lote | transcribe.cpp | mlx-audio | tsplash sin borrador | tsplash con este borrador |
|---|---:|---:|---:|---:|---:|
| Ingles, 35,3 s | 1 | 176,5 ms | 161,6 ms | 96,1 ms | 50,1 ms |
| Chino, 31,1 s | 1 | 125,9 ms | 105,0 ms | 67,3 ms | 36,9 ms |
| Chino, 31,1 s | 8 | 120,6 ms | - | 26,7 ms | 24,8 ms |

Tokens aceptados por pasada de verificacion (audio retenido, 11,6 horas, 15 propuestas, modos leido y espontaneo; 1 significa sin ganancia):

| Idioma | Leido | Espontaneo |
|---|---:|---:|
| ar | 11,17 | 4,62 |
| de | 9,89 | 10,61 |
| el | 8,87 | 9,42 |
| en | 8,70 | 10,90 |
| es | 10,89 | 10,97 |
| fr | 9,86 | 10,46 |
| it | 9,80 | 10,18 |
| ja | 8,20 | 8,69 |
| ko | 9,23 | 8,42 |
| nl | 8,91 | 11,14 |
| pl | 9,55 | 7,74 |
| pt | 8,95 | 8,95 |
| vi | 7,59 | 8,24 |
| zh | 7,92 | 8,39 |
| **Todos** | **9,28** | - |

Prueba de diseno (solo 2B, 56 horas, 2.500 pasos), tokens por pasada: DFlash 5 capas 1,71/1,58; DFlash 2 5 capas 1,75/1,59; DFlash 5 capas con atencion cruzada 5,27/4,42; DFlash 2 5 capas con atencion cruzada 7,00/5,44; este diseno de 2 capas 5,99/4,54. No se han publicado resultados de accuracy (WER, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- El borrador ocupa 88 MB en BF16 (fichero safetensors), por lo que su impacto en memoria es minimo frente al modelo objetivo.
- El modelo objetivo `cohere-transcribe-2.0-nano` es de decodificador de 4 capas; el autor no detalla requisitos de VRAM del objetivo en la informacion disponible.
- Las mediciones publicadas se hicieron en Apple Silicon (MacBook Pro con M5 Pro de 20 nucleos GPU y 64 GB), con `tsplash` y pesos de 8 bits.
- Comparativas de referencia en el mismo equipo: transcribe.cpp (`fcdf11ce`, Q8_0) y mlx-audio 0.6.13 con la conversion de 8 bits de `mlx-community`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI: el borrador requiere un motor que implemente el formato `format_version` 2 (tsplash 0.1.0 o posterior).
- Latencia estimada: 50,1 ms para 35,3 s de audio ingles y 36,9 ms para 31,1 s de audio chino con lote 1; 24,8 ms por audio con lote 8 (chino, 31,1 s).
- No hay datos publicados de cantidad de VRAM necesaria ni de GPU concretas (A100, H100, RTX 4090) para el objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este borrador (cohere-transcribe-2.0-nano-dflash) | 43,8 M | no disponible (hasta 15 tokens por pasada) | 9,28 tokens/pasada de media; 50,1 ms en ingles de 35,3 s | apache-2.0 | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0-nano` (objetivo) | no disponible | no disponible | transcript de referencia; sin borrador 96,1 ms (tsplash) | no disponible en la informacion | Hugging Face |
| DFlash 2 estandar (para modelos de lenguaje) | no disponible | no disponible | 1,75 tokens/pasada en la prueba de diseno del 2B | no disponible | paper y blog |
| DFlash + atencion cruzada del mismo autor | no disponible | no disponible | 5,27 tokens/pasada (5 capas, 2B) | no disponible | repo del proyecto |

El borrador no es comparable en precision con un modelo de ASR autonomo, porque su salida es siempre la del objetivo; la comparativa relevante es de velocidad y de tokens aceptados por pasada, donde la atencion cruzada multiplica por mas de tres los tokens aceptados frente a DFlash 2 sin audio.

## Limitaciones y advertencias
- Experimental y en desarrollo: el diseno, los pesos y el formato del borrador pueden cambiar sin aviso; el autor recomienda fijar una revision.
- Incompatible con herramientas que esperen un checkpoint DFlash 2 estandar: anade atencion cruzada y usa el formato `format_version` 2.
- No funciona sin el modelo objetivo ni sin un motor compatible con el formato de borrador (tsplash).
- La salida puede diferir del transcript greedy del objetivo por diferencias de redondeo entre pasadas anchas y de un token.
- El borrador nunca ve audio real: lee las K/V calculadas por el objetivo; cualquier cambio en el modelo objetivo invalida los pesos.
- En la evaluacion de tokens aceptados, YODAS no identifica canales, por lo que un mismo hablante puede aparecer en entrenamiento y en prueba; se excluyeron 93 clips cuyo texto tambien estaba en entrenamiento.
- El resultado mas bajo se da en arabe espontaneo (4,62 tokens/pasada) y vietnamita leido (7,59), frente a valores cercanos a 11 en espanol, neerlandes o aleman espontaneo.
- No hay datos de sesgos ni de riesgo de alucinacion del borrador al margen de los del modelo objetivo; al usar el objetivo de forma greedy, los errores de transcripcion son los del objetivo.
- Licencia Apache 2.0 para el borrador; las condiciones de uso del modelo objetivo deben consultarse en su propia ficha.
- Las pruebas de velocidad con 2B fueron con una muestra pequena (56 horas, 2.500 pasos), no representativa de un entrenamiento completo.

## Enlaces
- [Hugging Face: pycxxx/cohere-transcribe-2.0-nano-dflash](https://huggingface.co/pycxxx/cohere-transcribe-2.0-nano-dflash)
- [Modelo objetivo: CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [Repositorio del proyecto y formato](https://github.com/pycxxx/cohere-transcribe-2.0-dflash)
- [tsplash (motor compatible)](https://github.com/pycxxx/tsplash)
- [Articulo DFlash (arXiv 2602.06036)](https://arxiv.org/abs/2602.06036)
- [Blog DFlash 2](https://inco.ai/blog/dflash2/)
