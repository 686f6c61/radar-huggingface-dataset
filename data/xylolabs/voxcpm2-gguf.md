# Xylolabs/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es la version cuantizada en formato GGUF de VoxCPM2, un modelo de sintesis de voz (text-to-speech) desarrollado originalmente por OpenBMB y empaquetado por Xylolabs mediante cuantizacion con imatrix. El modelo base es un sistema de TTS autoregresivo con difusion y sin tokenizer, con aproximadamente 1.470 millones de parametros en los pesos completos segun los metadatos del Hub (la model card del modelo original declara 2B parametros), capaz de generar audio a 48 kHz en 30 idiomas sin necesidad de etiquetas de idioma.

La relevancia de esta version radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, con ficheros que van desde 0,76 GB (Q3_K_M) hasta 1,57 GB (Q8_0), mas un proyector de audio `mmproj-VoxCPM2-Q8_0.gguf` de 1,24 GB. La model card incluye mediciones de divergencia KL frente a BF16 para cada nivel de cuantizacion, lo que facilita elegir el compromiso entre tamano y fidelidad.

El modelo esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y soporta clonacion de voz, diseno de voz a partir de descripcion textual y sintesis en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoregresiva con difusion, sin tokenizer (text-to-speech) |
| Parametros totales | 1.471.744.128 (metadatos del Hub); la model card del modelo base declara 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | 30 idiomas (arabe, birmano, chino, danes, neerlandes, ingles, finlandes, frances, aleman, griego, hebreo, hindi, indonesio, italiano, japones, jemer, coreano, lao, malayo, noruego, polaco, portugues, ruso, espanol, suajili, sueco, tagalo, tailandes, turco, vietnamita) mas 10 dialectos del chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de audio `mmproj-VoxCPM2-Q8_0.gguf` de 1,24 GB) |

## Arquitectura y entrenamiento

VoxCPM2 es un modelo de sintesis de voz autoregresivo con difusion y sin tokenizer, segun la model card del modelo base. Genera audio a 48 kHz y acepta referencias de audio de 16 kHz, que eleva mediante superresolucion integrada en su AudioVAE V2 sin necesidad de un upsampler externo. El modelo base fue entrenado con mas de 2 millones de horas de datos de voz multilingues en 30 idiomas.

La version GGUF de Xylolabs aplica cuantizacion con imatrix sobre los pesos de `openbmb/VoxCPM2` (revision `7936080b41`). La model card documenta la fidelidad de cada nivel de cuantizacion medida con llama.cpp (build b13270, `-ngl 99`) frente a BF16 sobre WikiText-2, chat y texto reservado: Q8_0 alcanza una KL media de 0,01403 y un 91,91 % de acuerdo top-1; Q4_K_M baja a 0,16106 de KL media y 74,03 % de top-1; Q3_K_M cae a 0,42493 de KL media y 59,69 % de top-1.

## Capacidades

- Generacion de voz a partir de texto en 30 idiomas sin etiqueta de idioma explicita.
- Diseno de voz nueva a partir de una descripcion en lenguaje natural (genero, edad, tono, emocion, ritmo) sin audio de referencia.
- Clonacion de voz controlable desde un clip corto, con guia opcional de estilo para modular emocion, ritmo y expresion manteniendo el timbre.
- Clonacion por continuacion de audio cuando se proporciona audio de referencia junto con su transcripcion.
- Salida de audio a 48 kHz con superresolucion integrada desde referencias de 16 kHz.
- Sintesis consciente del contexto: infiere prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real con RTF de aproximadamente 0,3 en una NVIDIA RTX 4090, y de aproximadamente 0,13 con aceleracion mediante Nano-VLLM.
- Soporte de dialectos del chino (sichuanes, cantones, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan).
- No se documentan capacidades de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Narracion de articulos y audiolibros: el modelo genera voz natural a 48 kHz y permite disenar un narrador concreto describiendo su tono y edad, sin grabar muestras.
- Atencion al cliente con voz sintetica: la clonacion de voz controlable permite mantener un timbre de marca consistente y ajustar emocion y ritmo segun el contexto de la conversacion.
- Doblaje y localizacion de contenido: con 30 idiomas y 10 dialectos del chino, un mismo flujo puede generar versiones localizadas del mismo guion sin cambiar de modelo.
- Accesibilidad y lectura de pantalla: la ejecucion en llama.cpp con cuantizaciones de 0,76 a 1,57 GB permite integrar TTS en aplicaciones de escritorio o dispositivos con VRAM limitada.
- Generacion de voces para videojuegos y prototipado: el diseno de voz por descripcion textual agiliza la creacion de personajes antes de contratar locucion real.
- Asistentes de voz en tiempo real: el streaming con RTF de aproximadamente 0,3 en RTX 4090 y de aproximadamente 0,13 con Nano-VLLM hace viable la respuesta hablada de baja latencia en agentes conversacionales.
- Produccion de podcasts y avances promocionales: la clonacion por continuacion de audio reproduce matices vocales concretos cuando se dispone de una grabacion y su transcripcion.

## Benchmarks y rendimiento

La model card de la version GGUF publica mediciones de divergencia KL frente a BF16 con llama.cpp (b13270, `-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Fichero | Tamano | KL WikiText-2 | KL chat | KL reservado | KL media | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | `VoxCPM2-Q8_0.gguf` | 1,57 GB | 0,02129 | 0,01144 | 0,00937 | 0,01403 | 91,91 % |
| Q6_K | `VoxCPM2-Q6_K.gguf` | 1,21 GB | 0,04769 | 0,03026 | 0,02393 | 0,03396 | 87,12 % |
| Q5_K_M | `VoxCPM2-Q5_K_M.gguf` | 1,06 GB | 0,07389 | 0,05014 | 0,03911 | 0,05438 | 84,33 % |
| Q5_K_S | `VoxCPM2-Q5_K_S.gguf` | 1,03 GB | 0,07900 | 0,05160 | 0,04231 | 0,05764 | 83,80 % |
| Q4_K_M | `VoxCPM2-Q4_K_M.gguf` | 0,92 GB | 0,20157 | 0,15061 | 0,13100 | 0,16106 | 74,03 % |
| Q4_K_S | `VoxCPM2-Q4_K_S.gguf` | 0,87 GB | 0,21690 | 0,15746 | 0,13877 | 0,17104 | 73,20 % |
| IQ4_XS | `VoxCPM2-IQ4_XS.gguf` | 0,83 GB | 0,24820 | 0,15857 | 0,14873 | 0,18517 | 72,54 % |
| Q3_K_M | `VoxCPM2-Q3_K_M.gguf` | 0,76 GB | 0,54150 | 0,38004 | 0,35324 | 0,42493 | 59,69 % |

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, similitud de hablante) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,76 GB (Q3_K_M) y 1,57 GB (Q8_0) para los pesos, mas 1,24 GB del proyector de audio `mmproj-VoxCPM2-Q8_0.gguf`; el total se situa aproximadamente entre 2 GB y 2,8 GB.
- GPU recomendadas: la model card del modelo base cita una NVIDIA RTX 4090 para el rendimiento en streaming (RTF de aproximadamente 0,3, y de aproximadamente 0,13 con Nano-VLLM). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o inferiores y el proyector de audio, el consumo total ronda los 2 GB de VRAM.
- Opciones de despliegue: llama.cpp (el ejemplo de la model card usa `llama-tts` con `-hf` y `--mmproj`), Nano-VLLM para aceleracion, y la libreria `voxcpm` de Python para el modelo original.
- Latencia y throughput: RTF de aproximadamente 0,3 en RTX 4090 y de aproximadamente 0,13 con Nano-VLLM, segun la model card del modelo base.

## Comparativa con modelos similares

No se dispone de datos de otros modelos TTS cuantizados en GGUF en la informacion proporcionada para establecer una comparativa con cifras. La model card menciona una tabla de rivales en `BENCHMARKS.md`, pero su contenido no esta incluido en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2-GGUF (Xylolabs) | 1,47B (metadatos Hub); 2B segun model card base | no disponible | KL media 0,01403 (Q8_0) frente a BF16 | Apache 2.0 | GGUF en Hugging Face |
| openbmb/VoxCPM2 | 2B | no disponible | BF16 de referencia | Apache 2.0 | Pesos originales en Hugging Face |
| Otros modelos TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion Q3_K_M degrada notablemente la fidelidad (KL media de 0,42493 y 59,69 % de top-1): no es recomendable para produccion salvo en entornos con memoria muy limitada.
- La divergencia KL se mide sobre texto, no sobre la calidad perceptual del audio generado; no hay datos publicados de MOS o similitud de hablante para las versiones cuantizadas.
- La clonacion de voz puede utilizarse para suplantar identidades; es responsabilidad del usuario cumplir la normativa aplicable sobre consentimiento y derechos de imagen y voz.
- No se documentan sesgos especificos del modelo en la informacion disponible, aunque el entrenamiento con mas de 2 millones de horas de voz multilingue implica sesgos derivados de la composicion del corpus.
- El modelo esta orientado exclusivamente a sintesis de voz; no soporta generacion de texto, codigo, razonamiento ni tool calling.
- La longitud de contexto no esta documentada, lo que dificulta planificar la sintesis de textos muy largos sin fragmentarlos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio GitHub de VoxCPM: https://github.com/OpenBMB/VoxCPM
- Documentacion: https://voxcpm.readthedocs.io/en/latest/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Pagina de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Nano-VLLM para VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- Paper referenciado en los tags: https://arxiv.org/abs/2509.24650
- Tabla de benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/VoxCPM2-GGUF/blob/main/BENCHMARKS.md
