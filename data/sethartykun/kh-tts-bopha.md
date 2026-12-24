# sethartykun/kh-tts-bopha

## Resumen

Bopha (បុប្ផា) es una voz femenina de síntesis de voz (text-to-speech) en jemer (khmer), publicada por Sethar TyKun bajo el identificador `sethartykun/kh-tts-bopha`. Es la voz por defecto del paquete de Python `kh-tts` y se distribuye como modelo ONNX de Piper con arquitectura VITS en calidad "medium" a 22.050 Hz. El modelo cubre una carencia concreta: hasta la fecha hay muy pocos recursos TTS abiertos para jemer, un idioma con 16 millones de hablantes y tipografía propia muy poco representada en los conjuntos de datos públicos.

El modelo se obtuvo afinando la voz "medium" de LJ Speech de Piper (datos de dominio público) sobre 845 grabaciones (45 minutos) de la hablante 6753 del corpus *High quality TTS data for Khmer* de Google (OpenSLR 42), convertidas previamente a IPA con `kh-phonemizer`. El repo ocupa 0,1 GB y contiene dos ficheros: `km_KH-bopha-medium.onnx` y su configuración `.onnx.json`.

Su relevancia actual es práctica: permite integrar una voz jemer en aplicaciones mediante `pip install kh-tts`, un único modelo ONNX de tamaño reducido y una API de línea de comandos, sin necesidad de GPU dedicada. Se encuentra en estado de vista previa (1.637 de 2.000 épocas previstas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (variational inference with adversarial learning for end-to-end TTS), salida ONNX, calidad "medium" |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (modelo TTS sin ventana de contexto textual) |
| Tipos de cuantizacion | ONNX, calidad "medium" (sin cuantizaciones alternativas documentadas) |
| Idiomas soportados | jemer (khmer, código `km`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`km_KH-bopha-medium.onnx` + `.onnx.json`) |
| Frecuencia de muestreo | 22.050 Hz |
| Tipo de entrada | IPA generado por `kh-phonemizer`, un id por carácter (`phoneme_type: text`); los diptongos cortos ĕə, ŏə, ŭə se escriben ɛə, ɔə, ʊə |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es VITS en la implementación de Piper, un modelo end-to-end que combina un codificador de fonemas, un prior variacional condicionado por duración, un decoder generativo y un discriminador adversarial durante el entrenamiento, con salida final a 22.050 Hz. Piper expone el modelo en formato ONNX para inferencia CPU con baja latencia. La entrada no es texto crudo: `kh-tts` convierte el jemer a representación fonética IPA mediante `kh-phonemizer` y Piper consume un id por carácter, con los diptongos cortos normalizados a ɛə, ɔə y ʊə.

El entrenamiento parte de la voz "medium" de LJ Speech de Piper (inglés, datos de dominio público) y se afina sobre 845 grabaciones (45 minutos) de la hablante 6753 del corpus *High quality TTS data for Khmer* de Google (OpenSLR 42). El ajuste se realizó en una GPU gratuita de Kaggle, en dos ejecuciones que sumaron aproximadamente 22 horas y alcanzaron 1.637 de las 2.000 épocas previstas. No se documenta uso de RLHF, DPO ni decodificación especulativa; la innovación relevante es la cadena de fonemización jemer-a-IPA que hace viable el ajuste con tan solo 45 minutos de audio.

## Capacidades

- Síntesis de voz femenina en jemer a partir de texto en escritura khmer, con salida WAV a 22.050 Hz.
- Conversión integrada de texto jemer a IPA mediante `kh-phonemizer` dentro del paquete `kh-tts`.
- Ejecución en CPU gracias al formato ONNX de Piper, sin requerir GPU.
- Instalación y uso por línea de comandos: `kh-tts "texto" -o salida.wav`; descarga automática de la voz en la primera ejecución.
- Uso programático a través del paquete `kh-tts` y de la librería Piper (`piper1-gpl`).
- Demostración interactiva en navegador alojada en Hugging Face Spaces.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada. El modelo es exclusivamente TTS.

## Casos de uso

- Atención al cliente en jemer: integrado en un flujo de IVR o chatbot que genere respuestas habladas; al ser un ONNX de 0,1 GB se puede desplegar en el mismo servidor de aplicación sin GPU.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido web, avisos o documentos en jemer, con la ventaja de que no requiere infraestructura de inferencia pesada.
- Audiolibros y narración de contenidos: generación por lotes con `kh-tts` desde un script, aprovechando que el modelo descarga la voz una sola vez y funciona en CPU.
- Aprendizaje de jemer: material de práctica auditiva para estudiantes, dado que la voz es nativa y la fonemización IPA del proyecto está abierta bajo MIT.
- Localización de aplicaciones móviles y videojuegos: generación de avisos y diálogos en jemer, con la advertencia de la licencia CC BY-SA 4.0 sobre el audio resultante.
- Pruebas de concepto y prototipos de investigación en TTS de bajos recursos: el modelo sirve como línea base reproducible (45 minutos de audio, ajuste desde LJ Speech medium) para comparar técnicas de fonemización o de ajuste.
- Sistemas de megafonía o avisos públicos en entornos con conectividad limitada: la inferencia en CPU con ONNX permite desplegar en dispositivos de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que, en las 1.637 épocas completadas, la mayoría de palabras se pronuncian correctamente, que el timbre puede resultar algo robótico y que los sonidos poco frecuentes en los datos de entrenamiento (por ejemplo ហួ) pueden resultar poco claros.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo ONNX es de 0,1 GB y está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se documenta ninguna. Al ser un modelo Piper, cualquier CPU moderna es suficiente; una GPU no es necesaria.
- Cabe en GPU de consumo: sí, de forma sobrada, al ser un modelo de 0,1 GB; también cabe en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: `kh-tts` (Paquete de PyPI), Piper (`piper1-gpl`), ONNX Runtime, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos de benchmarks ni comparativas publicadas en la información disponible. Como referencia estructural, Piper dispone de voces VITS en calidad "medium" a 22.050 Hz para decenas de idiomas con licencias variables; Bopha sigue exactamente ese formato (ONNX + `.onnx.json`), por lo que es intercambiable con las voces estándar de Piper en lo relativo al runtime. No se dispone de otros modelos TTS en jemer de código abierto en la información facilitada para establecer una comparación cuantitativa.

| Modelo | Idioma | Arquitectura | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Bopha (sethartykun/kh-tts-bopha) | jemer | Piper VITS medium, 22.050 Hz | ONNX | CC BY-SA 4.0 | Vista previa (1.637/2.000 épocas) |
| Voz LJ Speech medium de Piper | inglés | Piper VITS medium | ONNX | datos de dominio público (base del ajuste) | Publicada |
| Otros TTS jemer | jemer | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de vista previa: el entrenamiento se detuvo en la época 1.637 de 2.000; la calidad puede mejorar en versiones futuras.
- Timbre potencialmente robótico y problemas de pronunciación en sonidos escasos en el corpus, como ហួ.
- Los datos de entrenamiento son solo 45 minutos de una única hablante femenina (hablante 6753 de OpenSLR 42), lo que limita la variedad de estilo, entonación y cobertura fonética.
- No es un modelo multilingüe: únicamente jemer. No maneja code-switching con inglés u otros idiomas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de pronunciaciones incorrectas o poco inteligibles en palabras fuera de la distribución de entrenamiento.
- Licencia CC BY-SA 4.0: obliga a dar atribución y a compartir bajo la misma licencia cualquier versión modificada de la voz y **también el audio generado con ella**. Esto es un caveat importante para uso comercial en producción: debe revisarse la compatibilidad de la licencia con el producto final.
- Atribución requerida: "Voice trained on Google's *High quality TTS data for Khmer* (OpenSLR 42), CC BY-SA 4.0. Bopha voice by Sethar TyKun."
- La calidad de la salida depende de `kh-phonemizer`; errores de fonemización se traducen directamente en errores de pronunciación.
- El modelo no tiene parámetros de control de prosodia (velocidad, emoción, hablante) documentados.

## Enlaces

- Hugging Face: https://huggingface.co/sethartykun/kh-tts-bopha
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/sethartykun/kh-tts
- Repositorio GitHub de kh-tts: https://github.com/SetharTyKun/kh-tts
- Paquete PyPI: https://pypi.org/project/kh-tts/
- Fonemizador jemer a IPA (kh-phonemizer): https://github.com/SetharTyKun/kh-phonemizer
- Piper (herramienta de entrenamiento e inferencia): https://github.com/OHF-Voice/piper1-gpl
- Corpus de entrenamiento (Google, High quality TTS data for Khmer, OpenSLR 42): https://openslr.org/42
