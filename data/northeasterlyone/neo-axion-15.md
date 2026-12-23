# northeasterlyone/neo-axion-15

## Resumen

Neo Axion 15 es un modelo de síntesis de voz (text-to-speech) centrado en turco, desarrollado por Northeasterly One. Se trata de un sistema TTS completo que integra un modelo acústico y un generador de voz propios (NeoStyle), un codificador de estilo basado en Neo-BERT, un modelo de pausas, un limpiador de ruido y un conversor de texto a fonemas turco, todo entrenado o escrito con datos propios del autor.

El modelo destaca por su control emocional y de estilo: ofrece tres estilos base (`normal`, `neşeli`, `enerjik`, más `oto`) y etiquetas de emoción insertables en el texto como `[nötr]`, `[sevinçle]`, `[üzgün]` o `[fısıltıyla]`, además de pausas controladas por puntuación, alargamiento de vocales y énfasis mediante `*palabra*`. La versión 15 corresponde a un punto de control de 94.000 pasos de entrenamiento y añade el corpus Neo Veri 60 (unos 45,7 horas adicionales).

Con 200.811.067 parámetros y un tamaño de repositorio de 0,8 GB, es un modelo de tamaño contenido, orientado a síntesis en tiempo real con salida a 24 kHz y capacidad de generación en streaming. Su licencia OpenRAIL-M permite uso comercial con atribución obligatoria, tras resolverse en diciembre de 2026 una incidencia temporal sobre la licencia de un corpus intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (modelo acustico y generador de voz NeoStyle) con codificador de estilo Neo-BERT |
| Parametros totales | 200.811.067 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Neo Axion OpenRAIL-M 1.0 (openrail), uso comercial permitido con atribucion obligatoria |
| Formato de pesos | safetensors (PyTorch) |
| Frecuencia de muestreo | 24 kHz |
| Nivel de sonido | -18 LUFS, pico real <= -1 dBTP |
| Version / checkpoint | Axion 15, paso 94.000 |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, una familia de modelos TTS que combina un modelo acústico con un generador neuronal de forma de onda. La descripción del autor indica que el modelo acústico y el generador de voz (denominado NeoStyle) son propios, al igual que el codificador de estilo basado en Neo-BERT, el modelo de pausas, el limpiador de ruido y el conversor de texto a fonemas turco. No se incluyen pesos de terceros.

El entrenamiento de la versión 15 corresponde a un checkpoint de 94.000 pasos. Respecto a Axion 14 Plus, se añadió el corpus Neo Veri 60, con aproximadamente 45,7 horas de audio (párrafos, conversación, lectura difícil, habla emocional y narración de roles) filtrado con el criterio de calidad Q15. También se incorporaron pérdidas específicas para melodía y ritmo: varianza global de intervalos de tono, extremos del percentil 5-95, movimiento de tono intra-palabra y dispersión de duración de fonemas.

Otra innovación destacable es el uso de referencias directas: cada emoción y estilo toma su prosodia de un único clip real seleccionado (15 grupos, 180 clips, puntuados con el resultado de la síntesis), en lugar de promediar varios clips como hacía la versión anterior. El modelo incluye además un codificador de instrucciones que fue entrenado pero permanece desactivado porque no superó la puerta de calidad del producto.

## Capacidades

- Síntesis de voz en turco a 24 kHz con salida de audio en formato WAV.
- Tres estilos base (`normal`, `neşeli`, `enerjik`) y modo automático (`oto`).
- Etiquetas de emoción insertables en el texto: `[nötr]`, `[sevinçle]`, `[neşeyle]`, `[coşkuyla]`, `[heyecanla]`, `[şaşırarak]`, `[üzgün]`, `[sakin]`, `[ciddi]`, `[gergin]`, `[yorgun]`, `[kızgın]`, `[fısıltıyla]`, `[gülerek]`, `[anlatarak]`.
- Tarjeta de emoción por palabra: Neo-BERT deriva la prosodia del contexto léxico.
- Pausas controladas por puntuación: `.` 0,55 s, `?` 0,60 s, `!` 0,55 s, `…` 0,70 s, párrafo 0,90 s.
- Alargamiento de vocales mediante diccionario y factor de duración x1,7 (por ejemplo "haa-rika", "hâlâ").
- Énfasis de palabra mediante `*palabra*` y sonidos intercalados como `[gülme]`.
- Normalización de texto turco: números, horas, fechas, porcentajes, moneda, teléfonos y abreviaturas.
- Generación en streaming mediante `tts.akis()`, con primer audio en torno a 1166 ms en una NVIDIA RTX PRO 6000 Blackwell Server Edition.
- No dispone de soporte de tool calling, agentes, visión ni audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Audiolibros y narración en turco: el modelo permite insertar etiquetas de emoción y pausas por párrafo, lo que facilita la producción de narraciones largas con variedad prosódica sin intervención manual en cada frase.
- Atención al cliente automatizada: la salida a 24 kHz con -18 LUFS y pico <= -1 dBTP cumple niveles de emisión de voz listos para telefonía o IVR, y la normalización de números, fechas y horas evita errores de lectura en datos dinámicos.
- Generación de contenido para redes y vídeo: los estilos `neşeli` y `enerjik` más las etiquetas de emoción permiten producir locuciones con tono comercial o publicitario de forma reproducible.
- Accesibilidad y lectura de pantalla: el streaming (`tts.akis()`) con un primer audio de aproximadamente 1,2 s en GPU permite leer texto en pantalla con baja latencia percibida.
- Sistemas de anuncios y megafonía: la normalización de horas, porcentajes y moneda cubre avisos de transporte, comercio y servicios públicos con lectura correcta de cifras.
- Doblaje y prototipado de personajes: la combinación de etiquetas de emoción, énfasis y sonidos intercalados (`[gülme]`) sirve para generar borradores de voz para animación o videojuegos antes de una grabación humana.
- Pruebas de integración continua de pipelines de audio: al instalarse vía `pip install neo-axion` y descargar los pesos automáticamente desde Hugging Face, puede integrarse en tests que validen la generación de audio en cada compilación.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son los de Freya-TR-Eval, comparando con la versión anterior:

| Metrica | Axion 14 Plus | Axion 15 |
|---|---|---|
| Freya-TR-Eval, WER normalizado | 1,48 % | 1,35 % |
| Freya-TR-Eval, UTMOS v1 | 3,86 | 3,90 |
| Primer audio en streaming | no disponible | ~1166 ms (RTX PRO 6000 Blackwell Server Edition) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de síntesis de voz y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 200,8 millones de parámetros y pesos en safetensors de un repositorio de 0,8 GB, la huella en memoria es reducida y cabe con holgura en GPU de consumo.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA RTX PRO 6000 Blackwell Server Edition; no se publican requisitos mínimos ni comparativas con otras GPU.
- Compatibilidad con GPU de consumo: por el tamaño del modelo (0,8 GB de repositorio), es esperable que quepa en cualquier GPU de consumo moderna, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: paquete Python `neo-axion` (o `northeasterlyone` para toda la familia) instalable desde PyPI, con interfaz de línea de comandos (`neo-axion konus ...`) y API Python (`neo_axion.konus`, `neo_axion.yukle`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer audio en streaming de aproximadamente 1166 ms en la GPU citada; no se publican cifras de throughput ni de latencia para otros equipos.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos TTS (por ejemplo, XTTS, Bark, Piper o modelos StyleTTS2 de terceros). Los únicos datos comparativos son internos, frente a la versión anterior Axion 14 Plus:

| Aspecto | Axion 14 Plus | Axion 15 |
|---|---|---|
| Checkpoint | Fase 2, paso 52.000 | Paso 94.000 |
| Datos de entrenamiento | ~120 h (v3) + grabaciones + lectura dirigida | + Neo Veri 60 (~45,7 h) |
| Estilos y emociones | 3 estilos + emoción automática desde texto | + etiquetas de emoción en el texto + tarjeta de emoción por palabra |
| Fuente de estilo | Promedio de 48 clips | Referencia directa de un único clip real |
| Pausas | Espacio fijo breve entre frases | Controladas por puntuación (0,55-0,90 s) |
| Streaming | No | Sí, `tts.akis()` |
| WER normalizado (Freya-TR-Eval) | 1,48 % | 1,35 % |
| UTMOS v1 (Freya-TR-Eval) | 3,86 | 3,90 |

## Limitaciones y advertencias

- Idioma único: el modelo solo soporta turco; no hay datos de rendimiento en otros idiomas.
- Una sola voz: el modelo está entrenado con la voz de una única persona (Neo), con su consentimiento, por lo que no permite clonación de voz ni selección de hablante.
- Riesgo de alucinación y errores de pronunciación: no se publican tasas de error para palabras poco frecuentes, nombres propios o extranjerismos; el WER normalizado de 1,35 % corresponde a un conjunto de evaluación concreto (Freya-TR-Eval) y no garantiza el mismo comportamiento en dominios arbitrarios.
- Codificador de instrucciones desactivado: la función de habla guiada por instrucciones fue entrenada pero no superó la puerta de calidad del producto y está deshabilitada.
- Restricciones de licencia: el uso comercial está permitido bajo Neo Axion OpenRAIL-M 1.0, pero con atribución obligatoria. El código del paquete Python es MIT, mientras que los pesos se rigen por la licencia del modelo.
- Uso responsable: la licencia prohíbe explícitamente suplantar a personas reales sin consentimiento, fraude, contenido engañoso y presentar las salidas como palabras de una persona real. Los audios generados deben identificarse como producidos por inteligencia artificial.
- Historial de licencia: entre el 13 de noviembre y el 17 de diciembre de 2026 el modelo se ofreció temporalmente bajo una licencia experimental no comercial mientras se aclaraba la licencia de un corpus intermedio; la incidencia se resolvió y el modelo volvió a OpenRAIL-M, pero conviene revisar el archivo ATIF.md y la licencia vigente antes de desplegarlo en producción.
- Sin datos de cuantización ni de despliegue en entornos sin GPU: no se documentan opciones de ejecución en CPU ni requisitos mínimos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northeasterlyone/neo-axion-15
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/northeasterlyone/neo-axion-15
- Paper de referencia de la arquitectura StyleTTS2: https://arxiv.org/abs/2306.07691
- Archivo de atribución: https://huggingface.co/northeasterlyone/neo-axion-15/blob/main/ATIF.md
- Licencia: https://huggingface.co/northeasterlyone/neo-axion-15/blob/main/LICENSE
- Ejemplos de audio: https://huggingface.co/northeasterlyone/neo-axion-15/tree/main/ornekler
