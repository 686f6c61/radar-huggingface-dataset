# ttsfree/mirror-matiaslin-sherpa-onnx-vits-rasa-13

## Resumen

`ttsfree/mirror-matiaslin-sherpa-onnx-vits-rasa-13` es un espejo no modificado de los ficheros de runtime que el servicio TTSFree4U descarga del repositorio original `MatiasLin/sherpa-onnx-vits-rasa-13`, creado para que las voces sigan funcionando si el repositorio de origen se mueve o desaparece. No es un modelo nuevo: es una copia binaria (un unico `model.onnx` de 123.338.635 bytes) verificada por SHA-256 contra el origen, fijada a la revision `b5afd4e991e3bdd6195528de650e2ed219d47506`.

El modelo subyacente es una exportacion ONNX de `ai4bharat/vits_rasa_13`, un sintetizador de voz VITS para 13 idiomas indicos con 1024 hablantes y 32 emociones, empaquetado para su uso con el runtime `sherpa-onnx`. La exportacion la firma MatiasLin y su relevancia practica radica en que anade `emotion_id` como septima entrada del grafo ONNX, algo que el runner VITS estandar de `sherpa-onnx` no conoce y que exige una compilacion con soporte de emociones (PR #3849).

Es, por tanto, un artefacto de infraestructura de TTS mas que un modelo de proposito general: util para quien necesite sintesis de voz multilingue indico con control de hablante y emocion en local, y tambien como ejemplo de trazabilidad de licencias en espejos de modelos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (TTS neuronal end-to-end), exportado a ONNX |
| Parametros totales | No disponible (grafo ONNX de 123.338.635 bytes, fp32, ~150 MB segun el README de origen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo autoregresivo de texto; la unidad de entrada es la frase) |
| Tipos de cuantizacion | No disponible; el unico fichero publicado es `model.onnx` en fp32 |
| Idiomas soportados | 13 idiomas indicos: as, bn, brx, gu, hi, kn, ml, mni, mr, or, pa, ta, te |
| Licencia | CC-BY-4.0 (pesos y arquitectura de `ai4bharat/vits_rasa_13`); las herramientas de exportacion son MIT |
| Formato de pesos | ONNX (`model.onnx`) mas `tokens.txt` (frontend de caracteres) |
| Repositorio | `ttsfree/mirror-matiaslin-sherpa-onnx-vits-rasa-13` |
| Tamano del repo | 0.1 GB |
| Hablantes | 1024 (`speaker_id` en [0, 1024)) |
| Emociones | 32 (`emotion_id` en [0, 32)) |
| Frecuencia de muestreo | 22050 Hz |
| Metadata ONNX | `model_type=vits`, `frontend=characters`, `add_blank=1`, `language=multilingual-indic`, `punctuation` vacio |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end de tipo conditional VAE con modelado normalizante de flujo y un discriminador adversarial en entrenamiento, que genera la forma de onda directamente a partir de la secuencia de fonemas o caracteres sin pasar por un modelo acustico intermedio y un vocoder separados. Aqui el frontend es de caracteres (`characters`, `add_blank=1`), la salida se genera a 22050 Hz y el grafo es un unico ONNX en fp32.

La exportacion a ONNX esta pensada para `sherpa-onnx` y anade `emotion_id` como septima entrada del grafo, ademas de las entradas estandar del runner VITS. Para reproducirla se publica un repositorio de herramientas separado (`github.com/matiaslin/sherpa-onnx-vits-rasa-13-exporter`, licencia MIT). No se documenta en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si el entrenamiento original de `vits_rasa_13` incluyo etapas de ajuste fino o refuerzo; el espejo solo conserva el artefacto de inferencia.

Hay diferencias conocidas frente a la inferencia de referencia en Hugging Face: `sherpa-onnx` usa `length_scale=1.0` por defecto mientras que la implementacion HF aplica `length_scale=1.0/config.speaking_rate`, de modo que la duracion y la prosodia pueden variar; ademas `sherpa-onnx` envuelve los token ids con un blank BOS/EOS extra (id 0) alrededor de la salida de `add_blank`, lo que puede introducir unos pocos frames de silencio en cada extremo.

## Capacidades

- Sintesis de voz (texto a audio) en 13 idiomas indicos: asamés, bengalí, bodo, guyaratí, hindi, canarés, malayalam, meitéi, maratí, oriya, punyabí, tamil y telugu.
- Seleccion de hablante entre 1024 identidades de voz distintas mediante `speaker_id`.
- Control emocional con 32 categorias seleccionables mediante `emotion_id`.
- Inferencia local y sin conexion sobre un unico grafo ONNX fp32, sin dependencias de Python para el runtime.
- Salida a 22050 Hz directamente en forma de onda.
- Entrada por caracteres con segmentacion automatica de frases por `.`, `?` y `!` en `sherpa-onnx`.
- Multilingue en el sentido de que un mismo modelo cubre los 13 idiomas listados, no de que soporte codigo mezclado dentro de una frase (no documentado).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No se documentan capacidades de clonacion de voz, voice conversion ni control explicito de prosodia mas alla de `length_scale`, `noise_scale` y `noise_scale_w`.

## Casos de uso

- Locucion en aplicaciones indicas locales: integracion del `model.onnx` y `tokens.txt` en una app movil o de escritorio con `sherpa-onnx` para narrar menus, notificaciones o contenidos en hindi, tamil o bengali sin depender de un servicio en la nube.
- Audiolibros y contenido editorial multilingue: la combinacion de 1024 voces y 32 emociones permite asignar voces diferenciadas a personajes y variar el tono segun la escena, con salida a 22050 Hz mas que suficiente para escucha en movilidad.
- Generacion de avisos corporativos con control emocional: mensajes de atencion, felicitaciones o avisos internos en varios idiomas indicos usando `emotion_id` para seleccionar el registro adecuado, siempre que el caso de uso respete las limitaciones de la licencia.
- Doblaje y localizacion de material educativo: sintetizar transcripciones de cursos en los 13 idiomas soportados con voces consistentes por asignatura, aprovechando que el modelo es un unico fichero y se puede desplegar en un contenedor sin GPU.
- Sistemas de accesibilidad: lectura de texto en pantalla para usuarios con discapacidad visual hablantes de lenguas indicas de menor recursos (bodo, meitei, oriya), una combinacion dificil de cubrir con modelos comerciales.
- Pipeline de evaluacion de runtimes TTS: dado que el repo documenta las diferencias exactas de duracion y prosodia frente a la inferencia HF, sirve como banco de pruebas para validar portabilidad de exportaciones VITS a ONNX y para reproducir el build de `sherpa-onnx` con soporte de `emotion_id`.
- Cache local de voces en un servicio web: el espejo garantiza disponibilidad si el repositorio de origen desaparece, lo que permite mantener un espejo propio con verificacion SHA-256 del fichero `model.onnx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye MOS, WER de reconocimiento sobre el audio sintetizado, ni comparativas objetivos con `ai4bharat/vits_rasa_13` u otros modelos TTS indicos. Tampoco se documentan medidas de latencia o throughput.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el grafo ONNX fp32 pesa 123.338.635 bytes, por lo que la huella de memoria de sustente ronda los cientos de MB, apto para cualquier GPU con 1-2 GB libres y tambien para CPU.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU consumer (GTX 1060 en adelante, RTX 3060/4090) es sobrada; para batched offline en servidor, A100/H100 no aportan ventaja significativa frente a una T4 o L4.
- Cabe en GPU consumer: si, con amplio margen; tambien funciona en inferencia solo CPU.
- Opciones de despliegue: `sherpa-onnx` es el runtime de referencia (CLI `sherpa-onnx-offline-tts` y bindings de C++/C/Python/Kotlin/Swift/Java). Requiere una build con soporte de entrada `emotion_id` (PR #3849); en builds anteriores falla con `unexpected input 'emotion_id'`. Tambien es posible cargar el `model.onnx` directamente con ONNX Runtime si se suministran a mano las siete entradas del grafo. No hay ficheros GGUF ni soporte documentado para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: `sherpa-onnx` parte el texto por `.`, `?` y `!` independientemente de la metadata `punctuation`; si la entrada termina en puntuacion de cierre se genera una frase corta final que puede sintetizarse como ruido. Remedios documentados: eliminar la puntuacion final o ajustar `--vits-noise-scale-w`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Hablantes | Emociones | Licencia | Runtime |
|---|---|---|---|---|---|---|
| `ttsfree/mirror-matiaslin-sherpa-onnx-vits-rasa-13` (espejo) | Export ONNX de VITS | 13 indicos | 1024 | 32 | CC-BY-4.0 (pesos), MIT (tooling) | sherpa-onnx con soporte `emotion_id` |
| `ai4bharat/vits_rasa_13` | VITS en formato HF | 13 indicos | 1024 | 32 | CC-BY-4.0 | Python / PyTorch (referencia) |
| `MatiasLin/sherpa-onnx-vits-rasa-13` | Export ONNX de VITS | 13 indicos | 1024 | 32 | CC-BY-4.0 | sherpa-onnx con soporte `emotion_id` |
| `facebook/mms-tts-*` | VITS por idioma | 1 por checkpoint (muchos idiomas) | 1 (voz fija) | No | CC-BY-NC-4.0 | ONNX conversion disponible; no comercial |

Frente al original en HF, el espejo no cambia pesos ni arquitectura: solo garantiza disponibilidad de los ficheros de runtime. Frente a los MMS-TTS de Meta, el punto clave no es la calidad (no hay benchmarks en la informacion disponible) sino la licencia: MMS-TTS es no comercial (CC-BY-NC-4.0), mientras que Rasa-13 es CC-BY-4.0 y permite uso comercial con atribucion.

## Limitaciones y advertencias

- Es un espejo, no un modelo propio: no anade licencia nueva, todos los derechos quedan en los autores originales y solo se verifica integridad por SHA-256.
- Requiere `sherpa-onnx` compilado con soporte de `emotion_id`; con builds estandar el modelo no carga.
- No apto para generacion de texto, razonamiento, codigo ni agentes: es exclusivamente un sintetizador de voz.
- Las voces comercializadas bajo etiquetas del proyecto TTSFree4U no son las originales; los nombres mostrados los asigna ese proyecto, no los autores del modelo.
- Riesgo de alucinacion en sentido estricto bajo, pero el TTS puede producir artefactos audibles (ruido) en frases cortas generadas por la segmentacion de `sherpa-onnx` cuando el texto termina en puntuacion.
- Diferencia de prosodia y duracion frente a la inferencia HF si no se ajusta `--vits-length-scale` a `1.0/config.speaking_rate`.
- La metadata `punctuation` del modelo esta vacia, por lo que la normalizacion de puntuacion recae en el llamador.
- Restricciones de licencia: CC-BY-4.0 exige atribucion a `ai4bharat/vits_rasa_13` (cita BibTeX de Ashwin Sankar, 2024) y a la herramienta de exportacion MIT. No hay clausula no comercial en el modelo espejo, pero conviene revisar tambien las condiciones de TTSFree4U si se reutilizan sus ficheros.
- Comunidad nula: 0 descargas y 0 likes; sin soporte, sin issues publicos y sin historial de mantenimiento en el espejo.
- Cobertura linguistica limitada a 13 lenguas indicas; para otras lenguas no es aplicable.
- No se documenta comportamiento con codigo mezclado entre idiomas ni con texto fuera de la distribucion del frontend de caracteres.
- Despliegue solo en `sherpa-onnx` u ONNX Runtime con firma manual; fuera de esos entornos no hay integracion probada.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-matiaslin-sherpa-onnx-vits-rasa-13
- Repositorio de origen (export): https://huggingface.co/MatiasLin/sherpa-onnx-vits-rasa-13
- Modelo original (pesos y arquitectura): https://huggingface.co/ai4bharat/vits_rasa_13
- Cita del modelo original: https://huggingface.co/ai4bharat/vits_rasa_13#citation
- Herramientas de exportacion (MIT): https://github.com/matiaslin/sherpa-onnx-vits-rasa-13-exporter
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte de entrada de emociones en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/3849
- Servicio TTSFree4U (consumidor del espejo): https://ttsfree4u.vercel.app
