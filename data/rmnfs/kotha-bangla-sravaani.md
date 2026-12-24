# rmnfs/kotha-bangla-sravaani

## Resumen

Kotha Bangla SraVaani es una conversión no oficial a GGUF de SraVaani 1.5, un modelo de reconocimiento automático del habla (ASR) desarrollado por ARTPARK-IISc. La versión publicada por el usuario rmnfs está pensada para la aplicación de dictado Kotha y para ejecutarse en local mediante transcribe.cpp, sin conexión a red. El modelo original está orientado a lenguas de la India, pero esta variante se ha restringido a bangla y a inglés.

El modelo tiene 458.240.134 parámetros (unos 458 millones) y se distribuye como un único archivo GGUF cuantizado en Q8_0 de 540 MB, que requiere alrededor de 1 GB de memoria. Acepta audio mono de 16 kHz y no espera parámetro de idioma, lo que simplifica su integración en aplicaciones de transcripción.

Su relevancia ahora radica en ser una de las pocas opciones abiertas y offline para transcripción en bangla con licencia MIT, con un tamaño que permite ejecución en portátiles y dispositivos sin GPU dedicada. La contrapartida es una validación muy limitada: el autor solo ha probado bangla con un pequeño conjunto de grabaciones de un único hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de ASR; arquitectura concreta no especificada en la información disponible) |
| Parametros totales | 458.240.134 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única publicada) |
| Idiomas soportados | Bangla (bn) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

| Parametro adicional | Valor |
|---|---|
| Archivo principal | `kotha-bangla-sravaani-Q8_0.gguf` (540 MB) |
| Memoria estimada | Aproximadamente 1 GB |
| Entrada de audio | Mono, 16 kHz |
| Biblioteca | transcribe.cpp (probado con 0.1.3) |
| Modelo base | ARTPARK-IISc/SraVaani-1.5 |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna en la información proporcionada: la model card no especifica si se trata de un transformer encoder-decoder, un modelo conformer u otra variante. Lo que sí se indica es que el modelo deriva de SraVaani 1.5 de ARTPARK-IISc, que en su versión original cubre múltiples lenguas de la India. Esta conversión concreta no añade ningún entrenamiento adicional ni fine-tuning: es únicamente una conversión de formato y una restricción de salida.

La única modificación funcional declarada consiste en desactivar, mediante el sesgo de la capa de salida, los fragmentos de texto que contengan letras fuera del bangla y del inglés. Con eso se evita que el modelo transcriba habla bangla usando otro sistema de escritura, algo que el modelo original podía hacer. El resto de pesos permanece igual que en el modelo de origen. El modelo conserva el comportamiento de mantener en alfabeto latino las palabras inglesas insertadas dentro de una frase en bangla. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineamiento como RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en bangla, con palabras en inglés escritas en alfabeto latino dentro de la frase bangla.
- Reconocimiento de habla en inglés.
- Funcionamiento completamente offline, sin llamadas a servicios externos.
- Entrada de audio mono a 16 kHz, sin necesidad de configurar el idioma.
- Soporte de marcas de tiempo opcionales por línea de comandos (desactivables con `--timestamps none`).
- Ejecución en transcribe.cpp, con un único archivo GGUF y sin dependencias pesadas.
- No incorpora puntuación ni formato numérico: los números se escriben como palabras.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo, modo de razonamiento ni diálogo multi-turno.

## Casos de uso

- Aplicación de dictado en escritorio: es el caso para el que se preparó esta variante. El usuario graba voz con el micrófono, la app convierte el audio a 16 kHz mono y transcribe con transcribe.cpp en local, sin enviar audio a la nube; la licencia MIT permite redistribuirla.
- Transcripción de notas de voz personales: grabaciones cortas de un único hablante en bangla, con inserción ocasional de términos técnicos en inglés que se conservan en alfabeto latino, lo que evita transliteraciones ambiguas.
- Subtitulado preliminar de vídeo en bangla: uso del modo de marcas de tiempo por segmento para generar un borrador de subtítulos que después se corrige manualmente, asumiendo que el modelo no añade puntuación ni escribe números en dígitos.
- Integración en aplicaciones de toma de notas en entornos sin conectividad: el modelo cabe en torno a 1 GB de memoria y corre en CPU, lo que permite desplegarlo en dispositivos donde no hay red ni acelerador.
- Procesamiento por lotes de grabaciones en un servidor modesto: al ser un único GGUF de 540 MB, se pueden lanzar transcripciones secuenciales con `transcribe-cli` sin infraestructura GPU.
- Base para experimentos de ASR de bajo recurso en bangla: al ser una conversión reproducible y con licencia permisiva, sirve como punto de partida para medir exactitud en corpus propios antes de decidir si se pasa a un modelo mayor.
- Evaluación comparativa de la restricción de alfabeto: equipos que trabajen con SraVaani 1.5 pueden usar esta variante para comparar la salida restringida a bangla e inglés frente a la del modelo original multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 1 GB con la cuantización Q8_0 publicada (archivo de 540 MB). Al ejecutarse en CPU, esta cifra corresponde a memoria RAM del sistema.
- GPU recomendadas: no se especifican. Con menos de 1 GB de memoria, cabe en cualquier GPU consumer, desde una GTX 1050 o integrada hasta una RTX 4090 o A100/H100; no requiere GPU dedicada.
- GPU consumer: sí, el modelo cabe en cualquier GPU de consumo actual y también en CPU.
- Opciones de despliegue: transcribe.cpp (probado con la versión 0.1.3); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato GGUF aquí se consume con transcribe.cpp.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tiempo real ni de factor RTF.
- Requisito de entrada: audio mono a 16 kHz; no se acepta ajuste de idioma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kotha-bangla-sravaani (esta ficha) | 458.240.134 | No disponible | Bangla, inglés | MIT | GGUF en Hugging Face, transcribe.cpp |
| ARTPARK-IISc/SraVaani-1.5 (modelo base) | No disponible en la informacion | No disponible | Varias lenguas de la India | MIT | Pesos originales en Hugging Face |
| RamanaS25/sravaani-1.5-gguf | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparado entre estas tres opciones en la información proporcionada. La diferencia documentada entre esta variante y el modelo base es que esta última se ha limitado a bangla e inglés desactivando categóricamente otras escrituras.

## Limitaciones y advertencias

- Solo se ha probado bangla, y con un conjunto pequeño de grabaciones cotidianas de un único hablante: la exactitud en otros hablantes, acentos, dialectos o condiciones de ruido no está validada.
- Restricción intencional de idioma: no sirve para otras lenguas distintas del bangla y el inglés; para ellas hay que usar el modelo original.
- No añade puntuación y escribe los números como palabras, lo que obliga a postprocesado si el texto final necesita formato normalizado.
- Puede omitir palabras o tramos completos de habla poco clara; el propio autor recomienda un modelo mayor si se necesita más precisión.
- Riesgo de alucinación propio de un ASR: ante audio ruidoso o silencios puede generar texto no contenido en la grabación; no dispone de mecanismo documentado de detección de confianza.
- No se ha documentado sesgos específicos en la información disponible, aunque un modelo entrenado con datos de habla bangla puede presentar sesgo de hablante o de dominio.
- Licencia MIT: permite uso comercial y redistribución con atribución; al ser una conversión no oficial, el autor declara no tener afiliación con ARTPARK-IISc.
- Es una conversión no oficial: no hay garantía de soporte, actualizaciones ni correspondencia con futuras versiones del modelo base.
- No se ha validado en inglés; la documentación solo menciona pruebas en bangla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmnfs/kotha-bangla-sravaani
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Conversión GGUF de referencia: https://huggingface.co/RamanaS25/sravaani-1.5-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Paper: SraVaani 1.0: Scaling Inclusive Speech Recognition for Indic Languages: https://arxiv.org/abs/2608.08235
