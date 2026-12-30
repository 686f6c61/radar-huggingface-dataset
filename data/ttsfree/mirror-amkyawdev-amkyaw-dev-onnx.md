# ttsfree/mirror-amkyawdev-amkyaw-dev-onnx

## Resumen

`ttsfree/mirror-amkyawdev-amkyaw-dev-onnx` es un espejo en Hugging Face de los ficheros de ejecución ONNX del repositorio original `amkyawdev/amkyaw-dev-onnx`, publicado por la cuenta `ttsfree` para que las voces de la aplicación TTSFree4U sigan funcionando si el repositorio de origen se mueve. El espejo no modifica los ficheros: la model card indica que las copias están verificadas por SHA-256 contra la revisión `631ee18fefa8d68f48b1550bdf5a58d7f2502bf1` del origen.

El modelo real es un conjunto de voces de síntesis de voz (text-to-speech) en birmano basadas en VITS, destiladas en ficheros ONNX autocontenidos. Cada `.onnx` acepta texto y devuelve una forma de onda mono a 16 kHz sin necesidad de tokenizador ni de framework de inferencia más allá de `onnxruntime` y `numpy`. El modelo base es `facebook/mms-tts-mya` (VITS, 36,3 millones de parámetros), afinado sobre 288 enunciados por hablante del conjunto `amkyawdev/amkyaw-dev-dataset`.

Su relevancia es acotada pero clara: permite desplegar TTS en birmano con un único fichero de ~109 MB por voz y una dependencia mínima, algo útil para aplicaciones ligeras o entornos sin GPU. El repositorio espejo ocupa 0,2 GB y declara descargas y likes iguales a 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (codificador de texto, predictor estocastico de duracion, flujo, decodificador HiFi-GAN) |
| Parametros totales | 36,3 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a voz por caracteres; no hay ventana de contexto) |
| Tipos de cuantizacion | No disponible (los ficheros distribudios son ONNX en precision de exportacion; la model card no detalla tipos de cuantizacion) |
| Idiomas soportados | Birmano (`my`) |
| Licencia | `other` (mezcla de fuentes); el modelo base es CC BY-NC 4.0, solo uso no comercial |
| Formato de pesos | ONNX (un fichero `.onnx` por voz mas un `.json` de vocabulario y metadatos) |
| Muestreo de salida | 16 000 Hz, mono, forma de onda `float32` |
| Tamano por voz | ~109 MB (114 222 786 bytes en `hazel.onnx` y `yadanar.onnx` segun el espejo) |
| Runtime | `onnxruntime` + `numpy` (opcionalmente `soundfile` para guardar WAV) |
| Repositorio | 0,2 GB |
| Fecha de creacion | 2026-12-30T06:52:38Z |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es VITS clásica: un codificador de texto, un predictor estocástico de duración, un flujo normalizador y un decodificador neuronal del tipo HiFi-GAN. El resultado se exporta a ONNX con las escalas de ruido puestas a cero mediante `torch.onnx.export`, lo que produce salida determinista y longitud de texto dinámica. Cada fichero `.onnx` incorpora la totalidad del modelo, de modo que no hace falta tokenizador externo ni el framework original para la inferencia.

El ajuste fino parte de `facebook/mms-tts-mya` y se realiza con el objetivo original de VITS: pérdida mel L1 (×45) más KL, verosimilitud negativa de duración estocástica y pérdidas adversarias LSGAN con feature matching frente a discriminadores MPD (periodos 2/3/5/7/11) y MSD (tres escalas). El codificador de texto y el predictor de duración permanecen congelados para conservar la prosodia y el ritmo del modelo base; se entrenan decodificador, flujo y codificador posterior. La optimización usa AdamW con learning rate 1e-4 para generador y discriminador, tamaño de lote 4, recortes de 6 s, precisión fp16 y 20 épocas (aproximadamente 45 minutos por voz en una T4). Los datos de cada hablante son 288 enunciados, muestreados de audio original a 44,1 kHz y reubicados a 16 kHz con normalización de pico a 0,95.

## Capacidades

- Síntesis de voz en birmano a 16 kHz a partir de texto en escritura birmana, a nivel de carácter.
- Salida determinista (escalas de ruido a cero durante la exportación).
- Inferencia sin GPU: `onnxruntime` y `numpy` bastan; `soundfile` se usa solo para escribir WAV.
- Modo de realce opcional `brighten=6.0` (estante alto de +6 dB por encima de ~1,2 kHz) para compensar que el modelo base suena apagado; `brighten=0` devuelve la salida cruda.
- Voces disponibles por hablante: Hein (masculina, 10,5 min de audio), Hazel (femenina, 14,6 min), yadanar (femenina, 32,4 min) y nway_nway (femenina, 25,8 min). El espejo publicado en `ttsfree` solo incluye `hazel.onnx` y `yadanar.onnx`.
- No soporta cambios de hablante en el mismo fichero, clonación de voz, SSML, control de prosodia ni alternancia de idiomas.
- No soporta números ni texto latino: se descartan antes de la síntesis.
- No hay soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo de TTS puro.

## Casos de uso

- Narración en birmano dentro de una aplicación web ligera: basta con cargar el `.onnx` en el servidor y llamar a `VitsOnnx.tts(text)`, sin instalar PyTorch ni dependencias de framework, lo que simplifica el contenedor de despliegue.
- Lectura de titulares o avisos para una audiencia birmana: el modelo convierte texto limpio en escritura birmana en forma de onda a 16 kHz en un único paso, con ficheros de ~109 MB que caben en imágenes de contenedor pequeñas.
- Prelectura de contenido corto en dispositivos de baja potencia: la inferencia con `onnxruntime` en CPU es viable para frases cortas, de modo que se puede ofrecer audio en clientes sin GPU.
- Integración en servicios de accesibilidad: convertir notificaciones de texto en audio en birmano para usuarios con dificultades de lectura, manteniendo una única voz por fichero para evitar cambios de locutor no deseados.
- Prototipado e investigación en TTS para birmano de bajo recurso: es un punto de partida reproducible con solo 288 enunciados por voz y una receta de entrenamiento documentada en `amkyawdev/amkyaw-vits-code`.
- Diversificación de voces en aplicaciones de medios: las dos voces femeninas del espejo (`hazel` y `yadanar`) permiten alternar locutores entre segmentos de una misma pieza, cuidando que las frases sean limpias y sin caracteres latinos ni cifras.
- Evaluación comparativa del efecto de `brighten`: el parámetro permite cuantificar cómo cambia la salida del decodificador HiFi-GAN al cambiar el perfil de agudos, útil para validar post-proceso de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa ~109 MB por voz en ONNX, por lo que cabe en GPUs muy modestas; la model card no da cifras de VRAM.
- GPU recomendadas: no disponibles en la documentación. La model card indica que la exportación se hizo con `torch.onnx.export` y que el entrenamiento se hizo en una T4, pero no hay recomendaciones de inferencia.
- ¿Cabe en GPU de consumo? Sí, por tamaño (un fichero de ~109 MB). Concretamente, no hay lista publicada de GPU específicas.
- Opciones de despliegue: el propio runtime del repositorio (`runtime/vits_tts.py` con `VitsOnnx`), sobre `onnxruntime` + `numpy` + `soundfile`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card solo refiere el tiempo de entrenamiento (~45 min por voz en una T4) y que el export es determinista.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-amkyawdev-amkyaw-dev-onnx` | VITS ONNX, TTS birmano | 36,3 M | Salida 16 kHz mono | `other` (fuentes CC BY-NC 4.0) | Espejo en Hugging Face, 0 descargas |
| `amkyawdev/amkyaw-dev-onnx` (origen) | VITS ONNX, TTS birmano | 36,3 M | Salida 16 kHz mono | `other` (mezcla de fuentes) | Repositorio original en Hugging Face; incluye cuatro voces |
| `facebook/mms-tts-mya` | VITS, TTS birmano (modelo base) | No disponible en la informacion | No disponible | CC BY-NC 4.0 | Hugging Face; modelo base del ajuste |
| `willwade/mms-tts-multilingual-models-onnx` | ONNX, TTS multilingue | No disponible | No disponible | CC BY-NC 4.0 | Hugging Face; origen de la conversión ONNX de MMS-TTS |

## Limitaciones y advertencias

- Salida a 16 kHz: no es calidad de estudio; el techo lo fija el vocodificador del modelo base.
- Una única voz por fichero: no hay cambio de hablante, clonación de voz ni control de prosodia o SSML.
- Sin alternancia de idiomas: solo escritura birmana; los caracteres latinos y los números se descartan antes de la síntesis.
- Entrenado con unos 10 a 33 minutos de audio por hablante: las palabras poco frecuentes y las frases largas pueden degradarse.
- Licencia: la model card del espejo califica el modelo como `other` y la documentación atribuye CC BY-NC 4.0 al modelo base y a los datos; según la nota de TTSFree4U, las voces son solo para uso no comercial y se retiran antes de cualquier uso comercial del sitio.
- Atribución: los derechos siguen siendo de los autores originales; el espejo no añade licencia nueva. Los nombres de voz Hazel y Yadanar son los del origen, aunque la nota de TTSFree4U indica que los nombres de visualización los asigna ese proyecto.
- El espejo solo contiene `speakers/hazel.onnx` y `speakers/yadanar.onnx`; las otras voces (Hein, nway_nway) no están en este repositorio.
- Verificación de integridad: las copias del espejo se validan por SHA-256 contra la revisión `631ee18fefa8d68f48b1550bdf5a58d7f2502bf1` del origen; si se usa el origen directamente, conviene fijar esa revisión.
- Se recomienda `brighten=0` solo si se quiere la salida cruda; el perfil por defecto (`brighten=6.0`) compensa el exceso de filtrado paso bajo del modelo base.

## Enlaces

- Repositorio espejo: https://huggingface.co/ttsfree/mirror-amkyawdev-amkyaw-dev-onnx
- Repositorio original: https://huggingface.co/amkyawdev/amkyaw-dev-onnx
- Modelo base: https://huggingface.co/facebook/mms-tts-mya
- Conversión ONNX multilingüe: https://huggingface.co/willwade/mms-tts-multilingual-models-onnx
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/amkyawdev/amkyaw-dev-dataset
- Código de entrenamiento VITS: https://huggingface.co/datasets/amkyawdev/amkyaw-vits-code
- Conjunto de voz `zero-vc-lite`: https://huggingface.co/amkyawdev/zero-vc-lite (referencia incompleta en la model card)
- Aplicación TTSFree4U: https://ttsfree4u.vercel.app
- Revisión fijada del origen: `631ee18fefa8d68f48b1550bdf5a58d7f2502bf1`
- Muestras de audio: https://huggingface.co/amkyawdev/amkyaw-dev-onnx/resolve/main/samples/hazel_intro.wav y https://huggingface.co/amkyawdev/amkyaw-dev-onnx/resolve/main/samples/yadanar_intro.wav
