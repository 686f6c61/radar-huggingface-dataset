# TraceofLight/Gemma-4-E4B-it-Basalt

## Resumen

Gemma-4-E4B-it-Basalt es un empaquetado en FP8 del modelo multimodal google/gemma-4-E4B-it de Google DeepMind, distribuido en el formato propietario Basalt y publicado por el usuario TraceofLight. El pack integra en un unico archivo de 11,86 GiB los pesos cuantizados del modelo, las torres de vision y audio en BF16 y el drafter de decodificacion especulativa MTP (google/gemma-4-E4B-it-assistant), habilitando inferencia any-to-any con entrada de texto, imagen, video y audio.

La relevancia de esta ficha es operativa: las versiones oficiales de Basalt no ejecutan todavia Gemma 4 E4B, por lo que el autor mantiene un fork con la rama feature/gemma4-e4b_multimodal que es obligatoria para cargar el pack. El modelo base pertenece a la familia Gemma 4 en variante E4B "it" (instruida), con licencia Apache-2.0 y modelo base google/gemma-4-E4B-it.

No se dispone de datos sobre arquitectura interna, numero de parametros, longitud de contexto ni composicion del entrenamiento en la informacion proporcionada; la model card se centra en el proceso de cuantizacion, la comparativa de calidad frente al BF16 original y las cifras de velocidad frente a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de Google; el pack incluye torres de vision y audio mas drafter MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido prompts de hasta 6.000 tokens, sin confirmar el limite) |
| Tipos de cuantizacion | FP8 (E4M3) en atencion, MLP y output head; proyecciones PLE en FP8 con tabla en BF16; token embedding, torres de vision y audio en BF16; drafter MTP en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`Gemma-4-E4B-it-F8.basalt`, 11,86 GiB) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la informacion disponible. Lo que si documenta la ficha del pack es el esquema de cuantizacion y empaquetado: atencion, MLP y output head en FP8 E4M3; capa PLE con tabla en BF16 y proyecciones en FP8; token embedding, torre de vision y torre de audio en BF16; y decodificacion especulativa mediante el modelo asistente google/gemma-4-E4B-it-assistant de tipo MTP, tambien en FP8. Todo ello en un unico archivo Basalt.

El proceso de ajuste del pack se valida frente al modelo BF16 original en respuestas greedy propias: KLD media de 0,0069 y 97,5 % de coincidencia en el token top sobre 4.088 posiciones de texto; KLD entre 0,007 y 0,018 con 94,2 % en 5 imagenes y 120 posiciones; KLD 0,017 con 16/16 en 32 fotogramas de video y 16 posiciones; y KLD igual o inferior a 0,012 con 26/27 en 2 clips de audio y 27 posiciones. El changelog v0.1.1 indica la correccion de un byte corrupto en un peso del MLP de la capa 28.

## Capacidades

- Generacion de texto en modo any-to-any con pipeline_tag any-to-any.
- Comprension de imagen, video y audio: las torres de vision y audio estan incluidas en el pack y se activan con `--vision dynamic`.
- Entrada de audio en formato WAV nativo; otros formatos y video requieren FFmpeg.
- Decodificacion especulativa mediante drafter MTP incluido, con configuracion de 2 y 4 tokens de borrador.
- Procesamiento de audio largo mediante fragmentacion automatica en bloques de 30 segundos.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo de razonamiento explicito ni el conjunto de idiomas soportados.

## Casos de uso

- Transcripcion y analisis de audio: el pack procesa entradas de audio WAV (y otros formatos via FFmpeg) y divide automaticamente grabaciones de mas de 30 segundos en bloques, lo que permite alimentar reuniones o notas de voz ejecutando VAD previo para descartar silencios.
- Analisis de video: con `--vision dynamic` se pueden pasar fotogramas de video (la medicion usa 32 fotogramas) para tareas de comprension visual con un primer token en torno a 123 ms en una RTX 5070 Ti con PCIe 4.0 x4.
- Asistentes multimodales autoalojados: al empaquetar texto, imagen, video y audio en un unico archivo de 11,86 GiB, el despliegue con `basalt serve` simplifica entornos donde no se quieren ensamblar multiples modelos.
- Servicio de baja latencia con decodificacion especulativa: el uso del drafter MTP eleva el throughput de generacion de 154,7 tok/s sin borrador a 323,9 tok/s con 4 tokens de borrador en una RTX 5080, adecuado para chatbots interactivos.
- Procesamiento de prompts largos: los tiempos de prompt medidos (57 ms para 2.000 tokens y 172 ms para 6.000 tokens) favorecen cargas de resumen o analisis de documentos extensos en un unico archivo.
- Valoracion de calidad de cuantizacion en pipelines propios: los datos de KLD y coincidencia de token top permiten usar este pack como referencia para decidir si la perdida de FP8 es aceptable frente al BF16 original en una aplicacion concreta.

## Benchmarks y rendimiento

Calidad frente al BF16 original (respuestas greedy del propio modelo):

| Entrada | KLD media | Coincidencia token top |
|---|---|---|
| Texto (4.088 posiciones) | 0,0069 | 97,5 % |
| Imagen (5 imagenes, 120 posiciones) | 0,007–0,018 | 94,2 % |
| Video (32 fotogramas, 16 posiciones) | 0,017 | 16/16 |
| Audio (2 clips, 27 posiciones) | <= 0,012 | 26/27 |

Como referencia, en el mismo texto llama.cpp Q8_0 obtiene 0,0018 y 98,6 % de coincidencia.

Velocidad frente a llama.cpp (`8387d23`, Q8_0, mismo drafter), texto en RTX 5080, una peticion, greedy (formatos de peso distintos, por lo que no es una comparacion a calidad equivalente):

| Metrica | Este pack | llama.cpp |
|---|---|---|
| Generacion sin drafting | 154,7 tok/s | 136,7 tok/s |
| Generacion con 2 tokens de borrador | 294,7 tok/s | 239,0 tok/s |
| Generacion con 4 tokens de borrador | 323,9 tok/s | 262,0 tok/s |
| Prompt de 2.000 tokens | 57 ms | 105 ms |
| Prompt de 6.000 tokens | 172 ms | 299 ms |

Tiempo al primer token en RTX 5070 Ti (PCIe 4.0 x4):

| Entrada | Este pack | llama.cpp |
|---|---|---|
| Una imagen | 123 ms | 97 ms |
| 17 s de audio | 180 ms | 96 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El archivo de pesos ocupa 11,86 GiB en FP8; el repositorio completo suma 25,5 GB.
- Los datos publicados se han medido en una RTX 5080 y en una RTX 5070 Ti, ambas GPU consumer para escritorio, lo que indica que el pack cabe en consumer GPU con 16 GB o mas de VRAM; no se indica la holgura marginal.
- No se documentan requisitos para GPU de datacenter (A100, H100 u otras).
- Despliegue: exclusivamente mediante el fork de Basalt en la rama `feature/gemma4-e4b_multimodal` (`basalt serve Gemma-4-E4B-it-F8.basalt --vision dynamic`). Las versiones oficiales de Basalt no ejecutan Gemma 4 E4B todavia.
- La entrada de video y de audio distinto de WAV requiere FFmpeg instalado.
- Latencia y throughput medidos: 323,9 tok/s de generacion con 4 tokens de borrador, 57 ms para un prompt de 2.000 tokens y 172 ms para 6.000 tokens (RTX 5080); 123 ms para primer token con una imagen y 180 ms con 17 s de audio (RTX 5070 Ti, PCIe 4.0 x4).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-E4B-it (BF16, base) | no disponible | safetensors/BF16 (no especificado) | Apache-2.0 | Referencia de calidad original; el pack mantiene 97,5 % de coincidencia en token top sobre texto |
| Gemma-4-E4B-it en llama.cpp Q8_0 (con mismo drafter) | no disponible | GGUF Q8_0 | Apache-2.0 | Mejor calidad en texto (KLD 0,0018 y 98,6 %) pero menor throughput (262,0 tok/s con 4 tokens de borrador) |
| Gemma-4-E4B-it-Basalt (este pack) | no disponible | Basalt FP8 | Apache-2.0 | Mayor velocidad en generacion y prompt; ligeramente peor KLD en texto |

## Limitaciones y advertencias

- Las muestras multimodales evaluadas son muy pequenas (5 imagenes, 120 posiciones; 32 fotogramas, 16 posiciones; 2 clips de audio, 27 posiciones), por lo que las cifras de calidad en imagen, video y audio no son estadisticamente robustas.
- En texto, el pack es menos fiel al BF16 que llama.cpp Q8_0 (KLD 0,0069 frente a 0,0018); los resultados de velocidad frente a llama.cpp no son comparaciones a igual calidad porque los formatos de peso difieren.
- Audio de mas de 30 segundos se divide en bloques de 30 segundos, lo que puede perder contexto en conversaciones o grabaciones largas.
- El audio silencioso puede describirse erroneamente como habla; el modelo original tiene el mismo comportamiento y el autor recomienda ejecutar deteccion de actividad de voz (VAD) previa.
- Requiere compilar un fork no oficial de Basalt: las versiones oficiales no soportan Gemma 4 E4B, lo que implica dependencia de una rama mantenida por un particular.
- El changelog refleja un error de corrupcion corregido en la v0.1.1 (un byte en un peso MLP de la capa 28); conviene verificar la version del archivo antes de desplegar.
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto maxima ni capacidades de tool calling del modelo base en la informacion proporcionada.
- Al ser una cuantizacion FP8 (E4M3), se espera degradacion en tareas de precision numerica, aunque no cuantificada en benchmarks estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TraceofLight/Gemma-4-E4B-it-Basalt
- README en coreano: ./README.ko.md (referenciado en el repositorio)
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Drafter MTP: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Proyecto Basalt original: https://github.com/jesdga95/basalt
- Fork con soporte Gemma 4 E4B: https://github.com/TraceofLight/basalt/tree/feature/gemma4-e4b_multimodal
- Guia de compilacion de la rama: https://github.com/TraceofLight/basalt/blob/feature/gemma4-e4b_multimodal/docs/building.md
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
