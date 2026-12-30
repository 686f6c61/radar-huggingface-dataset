# strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4 es una cuantizacion en formato GGUF (Q4) del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario strangelab. El modelo original lo desarrolla CohereLabs y esta pensado para transcripcion de audio a texto multilingue. Esta version concreta incluye el decodificador y el proyector de audio cuantizados para su uso con llama.cpp y llama-server, con especial atencion a Apple Silicon.

El paquete pesa aproximadamente 0,3 GB en el repositorio y expone 83.901.440 parametros de pesos completos segun los metadatos del Hub. La cuantizacion Q4_K reduce el espacio ocupado por decodificador y proyector a 258.938.592 bytes, lo que permite ejecutar transcripcion en respuesta practicamente interactiva (mediana de 215,21 ms por peticion en caliente sobre Apple M4) sin necesitar GPU dedicada.

Su relevancia actual esta en que permite desplegar un motor de transcripcion multilingue (14 idiomas) dentro de infraestructura ligera y local, con Apache 2.0, y con resultados medidos en FLEURS (WER del 4,26 % en Q4_K y 4,06 % en Q8_0 sobre 240 clips en ingles, espanol, polaco y aleman). La ficha se centra en esta cuantizacion concreta, no en el modelo base sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de transcripcion de audio con decodificador y proyector, segun la model card; familia llama.cpp) |
| Parametros totales | 83.901.440 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (esta publicacion) y Q8_0 (mencionada en las mediciones de la model card) |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-server) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre el entrenamiento del modelo base en los datos proporcionados. La model card identifica el modelo como CohereLabs/cohere-transcribe-2.0-nano con relacion "quantized", es decir, esta publicacion es una cuantizacion del modelo base y no un reentrenamiento. La arquitectura declarada en el pipeline es automatic-speech-recognition y la model card hace referencia a un decodificador y a un proyector de audio, cuyo peso cuantizado en Q4_K ocupa 258.938.592 bytes (frente a 437.836.384 bytes en Q8_0).

No se indica numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base. Lo relevante de esta publicacion es la conversion a GGUF para su uso con llama-server (builds b13368, b13418 y b13494 en las pruebas), incluyendo la integracion en flujos como whisper.el en Emacs o el cliente web Whispering 7.11.0.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) con salida en texto.
- Soporte multilingue en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Entrada de audio en WAV y MP3: en LibriSpeech test-clean devuelve texto en las 40 peticiones tanto en WAV como en MP3.
- Ejecucion con llama.cpp y llama-server, exponiendo compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Funcionamiento en Apple Silicon, con pruebas medidas sobre Apple M4.
- Capacidad para transcribir conversaciones y llamadas de audio en ingles (pruebas en HCRC Map Task y Earnings22).
- Integracion en aplicaciones de dictado y transcripcion mediante clientes que hablan con llama-server (por ejemplo, whisper.el y Whispering).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; el modelo esta orientado exclusivamente a transcripcion.

## Casos de uso

- Dictado local en macOS: el modelo transcribe archivos de audio en menos de 200 ms de mediana en Emacs con whisper.el sobre Apple M4 (187,5 ms en Q4 frente a 407,6 ms del modelo de 2B Q4). Es adecuado por su baja latencia y por no requerir GPU, aunque el Q4 tiene 39 errores de palabra frente a 1.731 palabras de referencia en esa prueba, ligeramente peor que el 2B.
- Transcripcion de reuniones o llamadas en ingles: en Earnings22 Cleaned AA, seis llamadas con 341 clips y 16.305 palabras de referencia, el modelo Nano Q4_K obtiene un WER del 6,55 %. Es util en escenarios donde el WER objetivo ronda el 6-7 % y se prioriza tamaño reducido.
- Subtitulado y transcripcion de audio multilingue: cubre 14 idiomas, lo que permite procesar contenido en espanol, frances, aleman, japones o chino con una sola instalacion y sin cambiar de modelo.
- Aplicaciones interactivas de voz a texto en escritorio: la latencia de 187,5 ms en Emacs y de 215,21 ms por peticion en caliente facilita interfaces donde el usuario ve el texto insertado casi al instante.
- Integracion en servidores ligeros con llama-server: el modelo cuantizado expone una API endpoints compatible, apta para desplegar un servicio interno de transcripcion con una huella de disco de unos 260 MB para decodificador y proyector.
- Procesamiento de audio en entornos con recursos limitados: al ocupar pocos cientos de megabytes y funcionar en Apple Silicon, se puede ejecutar en portatiles o equipos sin GPU dedicada.
- Transcripcion de clips cortos y control de nombre propios en contenido financiero: en las llamadas de Earnings22 el modelo Nano Q4_K identifico correctamente 41 de 99 menciones de nombres de la lista fija, por debajo de las 46 del modelo 2B Q4_K, dato a tener en cuenta si se busca exactitud en entidades.

## Benchmarks y rendimiento

Los resultados siguientes proceden de la model card del autor y estan marcados como no verificados.

**FLEURS test (60 clips por idioma en ingles, espanol, polaco y aleman; 240 clips; 5.613 palabras de referencia; llama-server b13368):**

| Metrica | Q8_0 | Q4_K |
|---|---|---|
| Tamano decodificador + proyector (bytes) | 437.836.384 | 258.938.592 |
| Mediana de tiempo en caliente en Apple M4 (ms) | 211,22 | 215,21 |
| Ediciones de palabra | 228 | 239 |
| WER (%) | 4,06 | 4,26 |

**HCRC Map Task (24 extractos mono de 12 dialogos en ingles; 1.753 palabras de referencia):**

| Metrica | Q8_0 | Q4_K |
|---|---|---|
| Ediciones de palabra | 395 | 397 |
| WER (%) | 22,53 | 22,65 |

**Earnings22 Cleaned AA (6 llamadas en ingles; 341 clips; 16.305 palabras de referencia; 99 menciones de nombres):**

| Metrica | 2B Q8_0 | 2B Q4_K | Nano Q8_0 | Nano Q4_K |
|---|---|---|---|---|
| Ediciones de palabra | 966 | 958 | 1.092 | 1.068 |
| WER (%) | 5,92 | 5,88 | 6,70 | 6,55 |
| Menciones de nombres acertadas | 46 | 46 | 41 | 41 |

**LibriSpeech test-clean con Whispering 7.11.0 y llama-server b13494 (40 clips en ingles; 829 palabras de referencia):**

| Metrica | WAV | MP3 |
|---|---|---|
| Peticiones con texto devuelto | 40/40 | 40/40 |
| Bytes de audio totales | 10.349.840 | 1.109.088 |
| Ediciones de palabra | 27 | 29 |

En la misma prueba, las peticiones etiquetadas como "Recommended", "Preserve Audio" y "Smallest" devolvieron 0 de 40 respuestas con texto.

**LibriSpeech test-clean con whisper.el en Emacs 31.1 en Apple M4 (80 archivos; 40 hablantes; 1.731 palabras de referencia):**

| Metrica | Nano Q4 | 2B Q4 |
|---|---|---|
| Inserciones usables en Emacs | 80 | 80 |
| Mediana de tiempo de archivo a insercion (ms) | 187,5 | 407,6 |
| Ediciones de palabra | 39 | 38 |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el decodificador y el proyector en Q4_K ocupan 258.938.592 bytes (unos 247 MiB). El repositorio completo ocupa 0,3 GB. El consumo total de memoria dependerá del backend y del contexto de audio, que no se documenta.
- GPU recomendadas: no disponible. Las mediciones publicadas se hicieron sobre Apple M4 sin GPU dedicada.
- Compatibilidad con GPU de consumo: no se han publicado pruebas con RTX 4090 u otras GPU de consumo. El tamaño reducido sugiere que cabria en cualquier GPU con al menos 1 GB de VRAM, pero no hay datos que lo confirmen.
- Opciones de despliegue: llama.cpp y llama-server (builds b13368, b13418 y b13494 en las pruebas), con API compatible con endpoints. Tambien se ha integrado con whisper.el y el cliente Whispering.
- Latencia y throughput: mediana de 215,21 ms por peticion en caliente con Q4_K y 211,22 ms con Q8_0 en FLEURS sobre Apple M4. En la prueba de Emacs, mediana de 187,5 ms por archivo con Nano Q4. El throughput en tokens por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano Q4_K (esta publicacion) | 83,9 M | No disponible | 4,26 % en FLEURS; 6,55 % en Earnings22 | Apache 2.0 | GGUF en Hugging Face |
| Cohere-Transcribe-2.0-Nano Q8_0 | 83,9 M | No disponible | 4,06 % en FLEURS; 6,70 % en Earnings22 | Apache 2.0 | Mencionado en la model card |
| Cohere Transcribe 2.0 (modelo de 2B) Q4_K | No disponible | No disponible | 5,88 % en Earnings22 | No disponible en la informacion | Comparado en la model card |
| Cohere Transcribe 2.0 (modelo de 2B) Q8_0 | No disponible | No disponible | 5,92 % en Earnings22 | No disponible en la informacion | Comparado en la model card |

No se proporcionan datos de otros modelos de transcripcion (por ejemplo, Whisper o alternativas de la misma categoria) en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks declarados en la model card estan marcados como no verificados.
- El rendimiento cae de forma acusada en dialogos espontaneos: el WER en HCRC Map Task es del 22,65 % en Q4_K, muy superior al 4,26 % en FLEURS.
- En transcripcion de llamadas financieras con nombres propios, el modelo Nano solo acierta 41 de 99 menciones, por debajo de las 46 del modelo de 2B.
- En la prueba con Whispering, las peticiones "Recommended", "Preserve Audio" y "Smallest" no devolvieron texto en ninguna de las 40 solicitudes, lo que indica problemas de integracion o compatibilidad con ciertos clientes.
- La cuantizacion Q4_K introduce ligeras perdidas frente a Q8_0: 4,26 % frente a 4,06 % en FLEURS y 39 frente a 38 ediciones en Emacs.
- No hay informacion sobre sesgos, riesgo de alucinacion, limites de longitud de audio o contexto de entrada.
- El modelo solo cubre transcripcion; no se documentan capacidades de razonamiento, generacion ni tool calling.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base CohereLabs/cohere-transcribe-2.0-nano en la informacion proporcionada.
- El soporte de los 14 idiomas solo esta respaldado por pruebas en ingles, espanol, polaco y aleman; no hay mediciones publicadas para el resto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Nano-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano (referenciado en los metadatos, sin URL explicita en la informacion)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
