# ttsfree/mirror-ttsfree-wolof-pocket-tts-onnx

## Resumen

`ttsfree/mirror-ttsfree-wolof-pocket-tts-onnx` es un espejo sin modificaciones de los ficheros de runtime que el proyecto TTSFree4U descarga del repositorio origen `ttsfree/wolof-pocket-tts-onnx`. Se trata de un bundle ONNX de síntesis de voz (text-to-speech) para el idioma wolof, exportado a partir del modelo `abdazizsall/wolof-pocket-tts`, que a su vez deriva de Kyutai Pocket TTS (francés) más el códec de audio Mimi de Kyutai. El repositorio pesa unos 0,1 GB y declara licencia CC BY-SA 4.0.

El bundle está pensado para ejecutarse en navegador: incluye un transformer de flujo (`flow_lm_main.onnx`, 76,6 MB), una cabeza de flow-matching de un solo paso (`flow_lm_flow.onnx`, 10 MB), el decodificador de audio Mimi (`mimi_decoder.onnx`, 22,7 MB), el acondicionador de texto (`text_conditioner.onnx`, 3,1 MB), el tokenizador unigram de 3000 piezas y embeddings de dos voces predefinidas ("Awa", femenina, y "Modou", masculina). No hay codificador de voz ni capacidad de clonación.

Es relevante porque documenta un caso poco común de TTS de bajos recursos para un idioma africano (wolof), con pesos cuantizados a int8 dinámico y un diseño legal explícito orientado a evitar la suplantación de identidad. Para desarrolladores, sirve como referencia de despliegue de TTS en el cliente con ONNX Runtime Web y de gestión de atribución en cadenas de modelos derivados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flujo (flow LM) con cabeza de flow-matching de 1 paso y decodificador de audio Mimi; exportación ONNX |
| Parametros totales | No disponible (el bundle ocupa ~0,1 GB en disco; tamaños por fichero detallados abajo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 posiciones (KV cache del flow LM) |
| Tipos de cuantizacion | int8 dinámico por canal (per-channel) en `flow_lm_main`, `flow_lm_flow` y `mimi_decoder`; weight-only int8 en `text_conditioner` |
| Idiomas soportados | Wolof (wo) |
| Licencia | CC BY-SA 4.0 (repositorio espejo); el modelo origen y sus componentes heredan sus propias licencias |
| Formato de pesos | ONNX (`.onnx`), más `tokenizer.json`, `bundle.json` y embeddings en `.npy` |

Detalle de ficheros del bundle:

| Fichero | Tamano (bytes) | Funcion |
|---|---:|---|
| `flow_lm_main.onnx` | 76 570 479 | Flow LM transformer (int8 dinámico), KV cache 384 |
| `mimi_decoder.onnx` | 22 657 665 | Decodificador de audio Mimi (int8 dinámico) |
| `flow_lm_flow.onnx` | 9 964 246 | Cabeza de flow-matching de 1 paso (int8 dinámico) |
| `text_conditioner.onnx` | 3 073 465 | Embedding lookup de tokens (weight-only int8) |
| `tokenizer.json` | 184 029 | Tokenizador unigram original, 3000 piezas |
| `bundle.json` | 21 071 | Manifiestos de estado y constantes de generación |
| `bos_before_voice.npy` | 4 224 | Vector de condicionamiento de voz al inicio de secuencia |
| `voice_female.npy` | 221 312 | Embedding de voz predefinida "Awa" |
| `voice_male.npy` | 209 024 | Embedding de voz predefinida "Modou" |

## Arquitectura y entrenamiento

La arquitectura combina un transformer de flujo (flow LM) que produce representaciones latentes de audio y una cabeza de flow-matching de un solo paso, seguida de un decodificador de códec de audio Mimi (Kyutai, CC BY 4.0) que convierte esas latentes en forma de onda. El texto se condiciona mediante una tabla de embeddings (tokenizador unigram de 3000 piezas) y un vector de inicio de secuencia (`bos_before_voice.npy`), y la identidad vocal se fija con embeddings predefinidos de dos altavoces. El contexto de atención está limitado a 384 posiciones por el KV cache exportado.

El modelo origen `abdazizsall/wolof-pocket-tts` es un fine-tuning de Kyutai Pocket TTS (francés), y su model card atribuye el entrenamiento a varios corpus: galsenai Wolof TTS (Baamtu Datamation / GalsenAI, AI4D, CC BY 4.0), ALFFA (MIT), Waxal (CC BY-SA 4.0), Kallaama (CC BY 4.0) y WolBanking77 (CC BY 4.0). No se indica en la información disponible el número de tokens de entrenamiento, la composición exacta de mezcla ni si hubo etapas de alineado por preferencias (RLHF/DPO). La exportación a ONNX y los embeddings de voz predefinidos los realizó el proyecto TTSFree4U, que además portó el normalizador de texto wolof del repo original.

## Capacidades

- Síntesis de voz (text-to-speech) en wolof con dos voces predefinidas: femenina ("Awa") y masculina ("Modou").
- Ejecución íntegra en navegador mediante ONNX Runtime Web, con pesos cuantizados a int8 dinámico para reducir tamaño y ancho de banda.
- Generación de audio mediante flow-matching de un solo paso, lo que reduce el coste de muestreo frente a difusión iterativa.
- Normalización de texto wolof incluida (portada del repositorio original), necesaria para manejar la ortografía latina del idioma.
- No soporta clonación de voz ni codificador de voz: el bundle contiene deliberadamente solo embeddings presenciales.
- No hay soporte de tool calling, agentes, multimodalidad ni razonamiento conversacional: es un modelo puramente de TTS.
- Tokenizador unigram específico de 3000 piezas, no adaptado a otros idiomas.

## Casos de uso

- **Lector de noticias o artículos en wolof en una web**: integrar el bundle con ONNX Runtime Web para que el usuario pulse un botón y escuche el texto en su navegador, sin enviar datos a un servidor; el tamaño de ~0,1 GB y el int8 dinámico hacen viable la descarga bajo demanda.
- **Accesibilidad para personas con baja visión o dificultades lectoras en wolof**: generar versiones en audio de textos administrativos, educativos o comunitarios usando las voces Awa o Modou como alternativa accesible.
- **Aprendizaje de idiomas para hablantes de wolof o estudiantes**: reproducir frases con pronunciación nativa en aplicaciones educativas, aprovechando la normalización de texto incluida.
- **Contenido de bajo coste para medios locales**: producir locuciones de anuncios, boletines o resúmenes periodísticos en wolof sin contratar estudio de grabación, con dos perfiles vocales disponibles.
- **Sistemas de anuncios en espacios públicos o transporte en Senegal y Gambia**: generar mensajes de megafonía pregrabados a partir de texto dinámico que se actualiza con frecuencia, usando el bundle en un equipo local con ONNX Runtime.
- **Asistentes de voz offline en aplicaciones sociales o de ONG**: desplegar el modelo en dispositivos con recursos limitados para dar respuesta hablada en wolof en zonas con conectividad intermitente, dado el peso reducido del bundle.
- **Evaluación y replicación de TTS de bajos recursos**: emplear el bundle como referencia reproducida y verificada (SHA-256 de cada fichero) en investigación sobre síntesis de voz para idiomas poco representados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas subjetivas (MOS) ni objetivas (WER, CER) para el modelo origen ni para la exportación ONNX.

## Requisitos de hardware

- Tamaño total del bundle en disco: ~0,1 GB (120 millones de bytes aproximados), por lo que cabe en memoria de cualquier móvil o portátil actual.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; los pesos int8 suman aproximadamente 112 MB, a lo que hay que añadir buffers del KV cache (384 posiciones) y activaciones del decodificador Mimi.
- Puede ejecutarse solo en CPU y en GPU consumer: el diseño int8 y el tamaño del paquete lo hacen apto para navegador, móviles y ordenadores sin GPU dedicada.
- GPU recomendadas: no aplica de forma específica; cualquier GPU con soporte ONNX Runtime (RTX 4090, RTX 3060, Apple Silicon con Core ML, etc.) acelerará la inferencia si se dispone de ella.
- Opciones de despliegue: ONNX Runtime Web (objetivo principal), ONNX Runtime (Python/C++/C#), y en general cualquier runtime compatible con ONNX; no se distribuye en GGUF ni en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; dependerá del backend (WASM, WebGPU, CPU con AVX) y del hardware.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de otros modelos de TTS en wolof en la información proporcionada para establecer una comparativa cuantitativa. A continuación se comparan únicamente aspectos estructurales frente al modelo origen y al TTS base, con los datos disponibles:

| Modelo | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-ttsfree-wolof-pocket-tts-onnx` (espejo) | Wolof | No disponible (~0,1 GB de pesos) | 384 posiciones | CC BY-SA 4.0 | Hugging Face, pesos ONNX |
| `ttsfree/wolof-pocket-tts-onnx` (origen del espejo) | Wolof | No disponible | 384 posiciones | CC BY-SA 4.0 | Hugging Face, pesos ONNX |
| `abdazizsall/wolof-pocket-tts` (modelo base del bundle) | Wolof | No disponible | No disponible | CC BY-SA 4.0 | Hugging Face, pesos originales |
| Kyutai Pocket TTS (francés) | Francés | No disponible | No disponible | Términos del modelo cerrado original + CC BY 4.0 en Mimi | Modelo con *gate*; el bundle no lo incluye |

## Limitaciones y advertencias

- Solo soporta wolof; no está entrenado ni validado para otros idiomas.
- Contexto de 384 posiciones en el flow LM: las entradas de texto muy largas requerirán troceado en fragmentos.
- Solo dos voces predefinidas y ninguna capacidad de clonación o control fino de prosodia por voz; no hay codificador de voz en el bundle por restricciones de la licencia del modelo original.
- Riesgo de alucinación acústica o pronunciación incorrecta en nombres propios, préstamos y texto fuera de dominio, no evaluado en la información disponible.
- Licencia CC BY-SA 4.0 con obligación de atribución y *share-alike*: cualquier obra derivada debe distribuirse bajo la misma licencia; además hereda términos de Kyutai Pocket TTS que prohíben clonación, suplantación, engaño y contenido dañino.
- El repositorio es un espejo no modificado: las actualizaciones del modelo origen no se propagan automáticamente y la revisión fijada es la única verificada.
- Los nombres de las voces ("Awa" y "Modou") los asignó el proyecto TTSFree4U, no proceden del dataset original; los hablantes no están nombrados en `galsenai/wolof_tts`.
- No se han publicado métricas de calidad (MOS, inteligibilidad) ni datos de latencia que permitan garantizar un uso en producción sin evaluación propia.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-ttsfree-wolof-pocket-tts-onnx
- Repositorio origen del bundle ONNX: https://huggingface.co/ttsfree/wolof-pocket-tts-onnx
- Modelo base de TTS en wolof: https://huggingface.co/abdazizsall/wolof-pocket-tts
- Dataset de voces `galsenai/wolof_tts`: https://huggingface.co/datasets/galsenai/wolof_tts
- Sitio del proyecto TTSFree4U: https://ttsfree4u.vercel.app
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Modelo Kyutai Pocket TTS (referencia de origen): https://huggingface.co/kyutai/pocket-tts
- Códec de audio Mimi (Kyutai): https://huggingface.co/kyutai/mimi
