# nerualdreming/Mat-TTS-v3-GGUF

## Resumen

Mat-TTS-v3-GGUF es una conversión no oficial a formato GGUF del modelo de síntesis de voz en ruso matreek/mat-tts-v3, publicada por el usuario nerualdreming para su uso con audio.cpp, una implementación nativa de inferencia de audio. Se trata de un único archivo de 502.825.504 bytes (aproximadamente 0,5 GB) que empaqueta la ruta completa de fonemas a forma de onda a 24 kHz: modelo acústico, Ru-PL-BERT, módulo de prosodia, códecs de cuantización vectorial, decodificador y vocoder Vocos RU.

La relevancia de esta conversión radica en que permite ejecutar el modelo de voz en CPU mediante audio.cpp sin depender del stack de Python original, aunque se trata de una arquitectura personalizada y no de un modelo de lenguaje de llama.cpp, por lo que requiere una build de audio.cpp con soporte específico para Mat-TTS v3. El modelo base suma 383.764.552 parámetros según los metadatos del Hub y está orientado exclusivamente al idioma ruso (código `ru`), con licencia OpenRAIL para los pesos.

No se ha publicado ninguna información de entrenamiento, benchmarks ni requisitos de hardware más allá del smoke test en CPU descrito por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (no es un transformer de llama.cpp): modelo acústico + Ru-PL-BERT + prosodia + decodificador + vocoder Vocos RU |
| Parametros totales | 383.764.552 (metadatos del Hub); 937 tensores en el GGUF |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (pesos lineales INT8 reempaquetados con escala por bloque); matrices no alineadas expandidas a F32; resto de tensores en precisión mixta |
| Idiomas soportados | Ruso (ru) |
| Licencia | OpenRAIL (términos de uso responsable del autor original) |
| Formato de pesos | GGUF (archivo `mat-tts-v3-int8.gguf`, 502.825.504 bytes, SHA-256 `dc1e86bfbe02d15325bddb9685caf21a1025f29f7427c395c7f1ad37738dc6a7`) |

## Arquitectura y entrenamiento

La arquitectura es personalizada y específica para texto a voz, no un transformer de propósito general. El archivo GGUF contiene en un único binario la cadena completa del pipeline de síntesis: modelo acústico, encoder Ru-PL-BERT para contexto lingüístico, módulo de prosodia, códecs de cuantización vectorial, decodificador y vocoder Vocos RU, además de los datos necesarios para generar voces. No se incluyen en el archivo los vocabularios, el normalizador de texto, RUAccent ni el encoder externo de muestras de voz.

El proceso de conversión es puramente de formato, sin reentrenamiento: los pesos lineales INT8 del original se repaquetearon como GGML Q8_0 repitiendo la escala de cada fila por bloque, y las matrices no alineadas se expandieron a F32. No es una cuantización todo-INT8. La revisión upstream fijada es `221edba97e34718eef57f7ed257f6c8002f7acfe`. No hay datos disponibles sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en ruso a 24 kHz, mono, con salida de forma de onda a partir de IDs de fonemas.
- Generación de voces sintéticas mediante semilla (el smoke test usa semilla 42 y produce una voz femenina).
- Ruta de fonemas a forma de onda verificada en CPU: el ejemplo «Привет!» se generó desde los IDs 24, 53, 22, 46, 15, 26, 7 (36.352 muestras, 24 kHz).
- Incluye vocoder Vocos RU dentro del propio archivo GGUF.
- No se ha verificado el pipeline completo de texto libre a voz, clonación de voz ni streaming.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingües: es un modelo de TTS monoingüe (ruso).

## Casos de uso

- Lectura de textos en ruso en aplicaciones de escritorio o servidores sin GPU: al ser un GGUF de 0,5 GB ejecutable con audio.cpp en CPU, se puede integrar en herramientas locales que necesiten convertir texto a voz sin depender de Python.
- Asistentes de voz offline para usuarios rusoparlantes: la inferencia nativa en CPU con un único archivo simplifica el empaquetado en aplicaciones de escritorio.
- Generación de locuciones para contenido en ruso: dado el soporte de semilla para variar voces, permite producir narraciones sintéticas reproducibles en pipelines de audio.
- Pruebas de integración de audio.cpp: sirve como modelo de referencia para validar builds de audio.cpp con soporte Mat-TTS v3 en Windows y otras plataformas.
- Prototipado de sistemas de accesibilidad: lectura de interfaces o documentos en voz alta en entornos rusoparlantes con hardware modesto.
- Investigación sobre cuantización GGUF de modelos de audio: la conversión documenta explícitamente el repaquetado de pesos INT8 a Q8_0 y la expansión a F32 de matrices no alineadas, lo que la convierte en un caso de estudio reproducible.

Advertencia común a todos estos casos: la integración pública de Speech Studio / Dub no está verificada y la funcionalidad de texto libre a voz no se ha probado; los usos descritos asumen integración propia del normalizador de texto, RUAccent y el encoder de voz de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento empírico es el smoke test descrito por el autor: generación de 36.352 muestras a 24 kHz (aproximadamente 1,5 segundos de audio) desde una secuencia de 7 IDs de fonemas en una build de desarrollo de audio.cpp (revisión local `0c0c45e7f5bbc8861a9cbc998dc33f44573904b8`) sobre Windows. No se indica latencia ni throughput.

## Requisitos de hardware

- VRAM/espacio: el archivo GGUF ocupa 502 MBA, aproximadamente 0,5 GB en disco; el smoke test se ejecutó en CPU, por lo que no se requiere GPU.
- GPU recomendadas: no disponible; no se han documentado requisitos de GPU.
- Cabe en hardware consumer: sí, al menos en configuración CPU (Windows, build de desarrollo de audio.cpp).
- Opciones de despliegue: audio.cpp (única opción verificada); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que se trata de una arquitectura personalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Estado de verificación |
|---|---|---|---|---|---|
| Mat-TTS-v3-GGUF (esta ficha) | 383.764.552 | Ruso | GGUF (Q8_0 mixto) | OpenRAIL | Smoke test en CPU; texto libre no verificado |
| matreek/mat-tts-v3 (upstream) | No disponible en la información proporcionada | Ruso | No disponible | OpenRAIL (pesos), Apache-2.0 (código) | Versión original en Python |
| Otros modelos TTS comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay información sobre modelos de TTS comparables en los datos proporcionados más allá de la versión upstream, que difiere de esta conversión únicamente en formato y runtime de ejecución, no en pesos.

## Limitaciones y advertencias

- Conversión no oficial: no ha sido validada por el autor original del modelo base, y la integración con Speech Studio / Dub no está verificada.
- La prueba realizada solo cubre la ruta de fonemas a forma de onda; no se ha validado texto libre, clonación de voz, streaming ni paridad de calidad con la versión en Python.
- No incluye vocabulario, normalizador de texto, RUAccent ni el encoder de muestras de voz: es necesario disponer de esos componentes por separado para un pipeline completo de texto a voz.
- Requiere una build específica de audio.cpp compatible con Mat-TTS v3; no funciona con llama.cpp.
- Las semillas aleatorias no seleccionan las mismas voces entre implementaciones, por lo que la voz generada no será reproducible entre audio.cpp y el original.
- Monolingüe (solo ruso); cualquier texto en otro idioma necesita traducción previa.
- Licencia OpenRAIL en los pesos: prohíbe el uso para suplantación de identidad sin consentimiento, fraude, desinformación, acoso o actividades ilegales; las voces solo deben usarse con permiso. La licencia Apache-2.0 del código upstream no sustituye estos términos. Vocos está cubierto por una licencia MIT independiente.
- Riesgo de salida defectuosa en texto no normalizado correctamente, al no incluirse el normalizador.
- Sin benchmarks ni datos de entrenamiento publicados, la evaluación de calidad debe hacerse de forma empírica.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/nerualdreming/Mat-TTS-v3-GGUF
- Modelo base: https://huggingface.co/matreek/mat-tts-v3
- Revisión upstream fijada: https://huggingface.co/matreek/mat-tts-v3/tree/221edba97e34718eef57f7ed257f6c8002f7acfe
- Términos de licencia del modelo base: https://huggingface.co/matreek/mat-tts-v3/blob/221edba97e34718eef57f7ed257f6c8002f7acfe/README.md#license--responsible-use
- Muestra de audio (privet.wav): https://huggingface.co/nerualdreming/Mat-TTS-v3-GGUF/blob/main/privet.wav
- Aviso de licencia de Vocos (LICENSE-Vocos.txt): https://huggingface.co/nerualdreming/Mat-TTS-v3-GGUF/blob/main/LICENSE-Vocos.txt
