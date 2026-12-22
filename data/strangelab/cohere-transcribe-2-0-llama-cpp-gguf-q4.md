# strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4 es una cuantización en formato GGUF (Q4_K) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab para su uso con llama.cpp y llama-server. El modelo original lo desarrolla Cohere Labs y está pensado para transcripción de audio multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino). Esta variante empaqueta el decodificador y el proyector de audio en pesos de 4 bits para reducir el consumo de memoria a aproximadamente 1,2 GB, lo que permite ejecutar transcripción en equipos de consumo, incluidos Mac con Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa local y sin dependencia de API para ASR multilingüe, con una tasa de error de palabras (WER) del 2,46 % en FLEURS (inglés, español, polaco y alemán) y del 5,88 % en Earnings22 Cleaned AA, según los datos declarados por el autor. El repositorio ocupa 1,2 GB y los metadatos del Hub indican 151.024.640 parámetros de pesos completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripción de audio; decodificador y proyector de audio en GGUF) |
| Parámetros totales | 151.024.640 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K (decodificador y proyector); el autor compara también con Q8_0 y una variante Nano Q8_0 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-server) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 en la información proporcionada: no se especifica si emplea un codificador de audio acoplado a un decodificador tipo transformer, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicó RLHF o DPO. La variante publicada por strangelab es una cuantización Q4_K del decodificador y del proyector de audio, empaquetada en GGUF para ejecutarse en llama.cpp y llama-server; el autor reporta también variantes Q8_0 y Nano Q8_0 en sus mediciones comparativas, con tamaños de 2.199.752.288 bytes y 437.836.384 bytes respectivamente frente a los 1.213.466.336 bytes de la Q4_K.

La innovación práctica de esta publicación es la integración con llama-server (builds b13368 y b13494) y con clientes como Whispering 7.11.0 y whisper.el en Emacs, lo que permite servir transcripción por HTTP local con audio WAV o MP3. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas.
- Transcripción de audio en formato WAV y MP3 mediante peticiones HTTP a llama-server.
- Integración con clientes de escritorio: Whispering 7.11.0 y whisper.el en Emacs 31.1.
- Ejecución local en Apple Silicon (mediciones sobre Apple M4) y, por extensión, en otras plataformas soportadas por llama.cpp.
- Soporte de audio mono; el autor evalúa diálogos mono en HCRC Map Task.
- No se documentan capacidades de tool calling, agentes, visión, razonamiento multi-paso ni modo de pensamiento; el pipeline declarado es exclusivamente automatic-speech-recognition.

## Casos de uso

- Transcripción de reuniones y llamadas de empresa: el modelo obtiene un WER del 5,88 % en Earnings22 Cleaned AA (seis llamadas, 341 clips, 16.305 palabras de referencia), lo que lo hace adecuado para actas automáticas de llamadas de resultados o reuniones internas en inglés.
- Subtitulado y transcripción de contenido audiovisual multilingüe: al cubrir 14 idiomas, puede generar transcripciones en español, francés, alemán, japonés o chino desde una única instancia local de llama-server.
- Dictado por voz en el escritorio: la integración con whisper.el en Emacs 31.1 (80 archivos de LibriSpeech test-clean insertados correctamente, mediana de 187,5 ms por archivo con la variante Nano Q4) permite dictar texto directamente en el editor sin salir del entorno.
- Asistentes de voz locales y privados: al ejecutarse en Apple Silicon con unos 1,2 GB de pesos Q4_K, se puede desplegar en un Mac sin enviar audio a servicios externos, útil en entornos con requisitos de privacidad.
- Procesamiento por lotes de archivos de audio: el autor reporta 40/40 peticiones WAV y 40/40 peticiones MP3 devolviendo texto en LibriSpeech test-clean, con 25 y 24 ediciones de palabras respectivamente, lo que respalda su uso en pipelines de transcripción masiva.
- Investigación en ASR y evaluación de cuantizaciones: las métricas comparativas entre Q4_K, Q8_0 y Nano Q8_0 sobre FLEURS, HCRC Map Task y Earnings22 permiten estudiar el impacto de la cuantización en la precisión de transcripción.
- Transcripción de diálogos y entrevistas: aunque el WER sube al 20,54 % en HCRC Map Task (diálogos mono en inglés), el modelo sigue siendo utilizable para borradores que luego se revisan manualmente.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`):

| Dataset | Configuración | Métrica | Valor |
|---|---|---|---|
| FLEURS test (40 clips por idioma: en, es, pl, de; 160 clips, 3.658 palabras) | 2B Q4_K | WER | 2,46 % (90 ediciones) |
| FLEURS test | 2B Q8_0 | WER | 2,49 % (91 ediciones) |
| FLEURS test | Nano Q8_0 | WER | 4,07 % (149 ediciones) |
| HCRC Map Task (24 extractos mono, 12 diálogos en inglés, 1.753 palabras) | 2B Q4_K | WER | 20,54 % (360 ediciones) |
| HCRC Map Task | 2B Q8_0 | WER | 20,99 % (368 ediciones) |
| HCRC Map Task | Nano Q8_0 | WER | 22,53 % (395 ediciones) |
| Earnings22 Cleaned AA (6 llamadas, 341 clips, 16.305 palabras) | 2B Q4_K | WER | 5,88 % (958 ediciones; 46/99 menciones de nombres) |
| Earnings22 Cleaned AA | 2B Q8_0 | WER | 5,92 % (966 ediciones; 46/99 menciones) |
| Earnings22 Cleaned AA | Nano Q4_K | WER | 6,55 % (1.068 ediciones; 41/99 menciones) |
| Earnings22 Cleaned AA | Nano Q8_0 | WER | 6,70 % (1.092 ediciones; 41/99 menciones) |
| FLEURS warm server (20 clips, Apple M4, llama-server b13368) | 2B Q4_K | Mediana de tiempo por petición | 496,52 ms |
| FLEURS warm server | 2B Q8_0 | Mediana de tiempo por petición | 482,09 ms |
| FLEURS warm server | Nano Q8_0 | Mediana de tiempo por petición | 195,86 ms |
| LibriSpeech test-clean (40 clips en inglés, 829 palabras, Whispering 7.11.0 + llama-server b13494) | WAV / MP3 | Peticiones con texto / ediciones | 40/40 con 25 ediciones (WAV, 10.349.840 bytes) y 40/40 con 24 ediciones (MP3, 1.109.088 bytes) |
| LibriSpeech test-clean (40 clips) | Recomendado / Preserve Audio / Smallest | Peticiones con texto | 0/40 en las tres configuraciones |
| LibriSpeech test-clean en Emacs 31.1 (80 archivos, 40 hablantes, Apple M4, servidor caliente) | Nano Q4 | Inserciones usables / mediana de tiempo | 80/80 inserciones; 187,5 ms por archivo |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,2 GB para el decodificador y el proyector en Q4_K (1.213.466.336 bytes reportados); 2,2 GB en Q8_0 y 438 MB en Nano Q8_0.
- GPU recomendadas: no se especifican GPU dedicadas en la información disponible; las mediciones se realizaron en Apple M4 con llama-server.
- Cabe en GPU de consumo: sí, por el tamaño de pesos (1,2 GB en Q4_K), aunque no se documentan pruebas en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: llama.cpp y llama-server (builds b13368 y b13494); clientes Whispering 7.11.0 y whisper.el en Emacs 31.1.
- Latencia y throughput: mediana de 496,52 ms por petición en FLEURS con 2B Q4_K en Apple M4 (servidor caliente); 195,86 ms con Nano Q8_0; 187,5 ms por archivo en Emacs con Nano Q4.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de ASR (como Whisper o modelos de Cohere sin cuantizar). La única comparación interna es entre las variantes de cuantización del propio autor:

| Variante | Bytes (decodificador + proyector) | WER FLEURS | WER Earnings22 | Mediana FLEURS (ms) |
|---|---|---|---|---|
| 2B Q4_K | 1.213.466.336 | 2,46 % | 5,88 % | 496,52 |
| 2B Q8_0 | 2.199.752.288 | 2,49 % | 5,92 % | 482,09 |
| Nano Q8_0 | 437.836.384 | 4,07 % | 6,70 % | 195,86 |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El WER en diálogos (HCRC Map Task) es del 20,54 %, muy superior al de audio limpio de un solo hablante; no es fiable para transcripción precisa de conversaciones solapadas.
- En LibriSpeech test-clean, las configuraciones "Recomendado", "Preserve Audio" y "Smallest" devolvieron 0/40 peticiones con texto; solo WAV y MP3 funcionaron en las pruebas del autor.
- La identificación de nombres propios en Earnings22 es baja: 46 de 99 menciones correctas con 2B y 41 de 99 con Nano.
- No se dispone de información sobre sesgos, riesgo de alucinación, longitud máxima de audio soportada ni contexto.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base CohereLabs/cohere-transcribe-2.0 antes de desplegarlo en producción.
- No se documentan pruebas fuera de Apple Silicon ni con GPU dedicadas; el rendimiento en otras plataformas es desconocido.
- El repositorio tiene 0 likes y 5.619 descargas en el momento de la consulta; es una publicación de terceros, no oficial de Cohere Labs.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-llama.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
