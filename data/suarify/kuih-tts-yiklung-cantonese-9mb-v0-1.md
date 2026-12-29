# Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1

## Resumen
`kuih-tts-yiklung-cantonese-9mb-v0.1` es un modelo de síntesis de voz (text-to-speech) en formato ONNX cuantizado en int8, con un peso de 9,27 MB, desarrollado por Suarify. Está especializado exclusivamente en cantonés (`yue`) con voz masculina derivada de la referencia Yiklung, y acepta entrada en hanzi (tradicional o simplificado). El modelo forma parte de la familia Kuih TTS y emplea una arquitectura de dos etapas (texto y sonido) destilada a partir de un modelo profesor con la voz de Yiklun clonada sobre 2.000 frases cotidianas en cantonés.

Su relevancia radica en el tamaño tan reducido para un TTS específico de cantonés: al ocupar apenas 9 MB en int8 ONNX puede ejecutarse en dispositivos con recursos muy limitados, lo que facilita la integración en aplicaciones locales, móviles o de borde sin depender de servicios en la nube. El modelo permite controlar velocidad, tono (pitch en semitonos) y rango de movimiento tonal, e incorpora un front-end específico que convierte hanzi a Jyutping y después a IPA dentro del vocabulario del modelo.

Según la model card, la calidad evaluada sobre 125 frases retenidas arroja un error de carácter mediano de 0,15 con SenseVoice (`language yue`), aunque el propio autor señala que aún no ha sido revisado por escucha humana. Se publica bajo licencia CC-BY-4.0 y se distribuye sin necesidad de token ni acceso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas (etapa de texto + etapa de sonido), exportada a ONNX; detalles internos de la arquitectura no disponibles |
| Parametros totales | no disponible (peso int8 ONNX de 9,27 MB, ~9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | cantonés (`yue`) únicamente |
| Licencia | cc-by-4.0 (zona de pesos y código en Apache-2.0 salvo fuentes upstream) |
| Formato de pesos | ONNX (int8) |
| Entrada | `input_ids` int64 [1, T]; `speed` float32; `pitch` float32 (semitonos, por defecto 0); `range` float32 (1 normal) |
| Salida | Audio mono a 24 kHz |
| Front-end | Hanzi → Jyutping (ToJyutping) → IPA (vocabulario del modelo); tonos 1/2/4 reutilizan marcas de tono mandarín (55, 25, 21); tonos 3/5/6 con marcas nuevas (ids 26-28) |
| Libreria | onnx |
| Tamano del repo | 0,0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura TTS de dos etapas: una etapa de texto y una etapa de sonido. Fue construido a partir de una fórmula de destilación: se partió de un modelo profesor base (denominado "`k2-fsa/the teacher model`" en la model card, idioma `yue`) que clonó la voz de referencia de Yiklun sobre 2.000 líneas cotidianas en cantonés provenientes del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). Cada clip fue transcrito con SenseVoice (`iic/SenseVoiceSmall`, idioma `yue`) y se conservaron 1.842 clips con una tasa de error de caracteres ≤ 0,35 (mediana 0,10).

El modelo estudiante (Yiklun, etapa de texto + etapa de sonido) se afinó sobre esos clips: la etapa de texto se detuvo temprano en el mejor paso (2.500) y la etapa de sonido se entrenó durante 60 minutos, con una `held_spec_loss` que pasó de 3,62 a 2,38. La model card no detalla la arquitectura interna (tipo de transformer, capas, atención o mecanismo acústico), por lo que esos datos deben considerarse no disponibles. El front-end de cantonés (`frontend/cantonese_layer.py`) convierte hanzi a Jyutping y luego a IPA en el vocabulario del modelo, gestionando los tonos cantonesses 1/2/4 mediante marcas de tono mandarín y los tonos 3/5/6 con tres marcas específicas (ids 26-28).

## Capacidades
- Síntesis de voz en cantonés a partir de texto en hanzi (tradicional o simplificado), con salida mono a 24 kHz.
- Voz masculina única (voz de Yiklung derivada de la referencia Yiklun).
- Control de velocidad (`speed`), tono (`pitch` en semitonos) y rango de movimiento tonal (`range`).
- Front-end especializado de cantonés: hanzi → Jyutping → IPA, con gestión explícita de los seis tonos cantonesses.
- Ejecución en ONNX Runtime para inferencia local y de bajo recurso (peso int8 de ~9 MB).
- No habla inglés, malayo, mandarín ni hokkien: el modelo es exclusivamente cantonés (la model card remite a otras variantes de la familia para esos idiomas).
- No se documentan capacidades de tool calling, agentes, razonamiento, visión ni audio de entrada.

## Casos de uso
- Aplicaciones móviles o de borde con TTS en cantonés: el peso int8 de ~9 MB permite embarcar síntesis de voz local sin conexión, integrándose en apps de lectura o asistentes offline mediante ONNX Runtime.
- Lectura de textos en cantonés para aprendizaje de idioma: el modelo puede leer frases en hanzi (simplificado o tradicional) y permite ajustar `speed` y `pitch` para practicar pronunciación y tonos, útil en aplicaciones de autoaprendizaje de cantonés.
- Generación de avisos y locuciones cotidianas en comercios o transporte de Hong Kong y Guangdong: frases como "請問最近嘅地鐵站喺邊度？" o "落雨喇，記得帶遮呀！" son ejemplos proporcionados que muestran el tipo de contenido que el modelo sintetiza.
- Integración en pipelines de accesibilidad para personas con problemas de lectura: convertir avisos y mensajes escritos en cantonés a audio en tiempo real en dispositivos de bajo consumo.
- Prototipado de asistentes de voz cantonesses en entornos de investigación o pruebas: la licencia CC-BY-4.0 y la disponibilidad abierta sin token permiten experimentar con el modelo para evaluar su calidad antes de decidir su uso en producción.
- Producción de audiolibros o guiones narrados en cantonés con un único locutor masculino: el control de `speed`, `pitch` y `range` permite ajustar el ritmo y la expresividad de la locución sin reentrenar.
- Doblaje o locución de microcontenidos en redes sociales en cantonés: al ser ligero y ejecutable en local, puede integrarse en herramientas de creación de contenido que necesitan voces en cantonés para vídeos cortos o publicaciones.

## Benchmarks y rendimiento
La model card reporta una evaluación de calidad mediante transcripción automática con SenseVoice (`language yue`) sobre 125 frases retenidas en cantonés (no vistas en entrenamiento), con error de carácter normalizado en chino simplificado:

| Metrica | Valor |
|---|---|
| Frases evaluadas | 125 (retenidas) |
| Error de caracter mediano | 0,15 |
| Error de carácter en clips del profesor | 0,10 (referencia) |
| Frases con error ≤ 0,35 | 102 / 125 |
| Frases de ≤ 5 caracteres | mediana 0,50 (6 frases; más débiles) |
| Resultados por frase | `samples/bench_qc.json` |

El autor advierte de que parte del error corresponde a variantes homófonas o de escritura que el ASR transcribe de forma distinta (por ejemplo, 返/翻, 嘅/噶) y no necesariamente a errores de pronunciación. No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, dado el peso de 9,27 MB en int8 ONNX; el modelo cabe en memoria de CPU o GPU de forma holgada (cifra exacta no disponible).
- GPU recomendadas: no disponible; dado el tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente, y la ejecución en CPU es viable.
- ¿Cabe en consumer GPU? Sí, con amplio margen, incluso en GPU de gama baja o mediante ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (librería declarada en la model card); compatible con entornos Python locales. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables/oh disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponibles.
- Requisitos de entorno citados en la model card: `onnxruntime`, `soundfile`, `numpy`, herramientas de conversión, `tools-python-reimplemented` y utilidades de fonemas de cantonés.

## Comparativa con modelos similares
No se han encontrado en la información proporcionada modelos comparables de TTS en cantonés con tamaños, licencias y disponibilidad detallados. La model card menciona otros modelos de la familia (Yiklun rojak y Yiklung para hokkien) como alternativas del propio autor para otros idiomas, pero no aporta sus especificaciones para una comparativa. Por tanto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yiklung-cantonese-9mb-v0.1 | ~9 MB int8 ONNX (conteo exacto no disponible) | No aplica (TTS) | CER mediano 0,15 en 125 frases (SenseVoice) | CC-BY-4.0 | Público en Hugging Face, sin token |
| Yiklun (rojak) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Yiklung (hokkien) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo habla exclusivamente cantonés; no soporta inglés, malayo, mandarín ni hokkien. Enviar texto en otros idiomas no producirá una locución válida.
- Voz única: solo dispone de una voz masculina (Yiklung). No permite clonar o cambiar de locutor.
- Calidad no verificada por escucha humana: el autor indica explícitamente "Not yet ear-checked by the owner"; los resultados de CER provienen de transcripción automática con SenseVoice, no de evaluación perceptual.
- Frases cortas (≤ 5 caracteres) rinden peor: mediana de CER 0,50 en las 6 frases evaluadas de ese tipo.
- Parte del error medido es atribuible a variantes homófonas o de escritura del ASR (返/翻, 嘅/噶), por lo que la CER no equivale necesariamente a errores de pronunciación reales.
- Licencia: los pesos se declaran CC-BY-4.0 en la frontmatter, aunque la model card menciona Apache-2.0 para pesos y código de ejecución, con fuentes upstream (por ejemplo, el corpus de entrenamiento y fuentes CC BY 4.0 de cantonés) que mantienen sus propias condiciones. Es necesario revisar `LICENSE` y `NOTICE` del repositorio GitHub `suarify/kuih-tts` para uso comercial y atribución.
- Sin garantías: el modelo y sus salidas se suministran "AS IS", sin garantía de ningún tipo, y el autor declara no asumir responsabilidad por su uso.
- El repositorio de Hugging Face reporta tamaño 0,0 GB y 0 descargas en el momento de la consulta, lo que puede indicar un proyecto recién publicado o poca validación comunitaria.
- La conversión de texto requiere el front-end específico (`frontend/cantonese_layer.py`); usar directamente los ids del modelo sin ese front-end producirá resultados incorrectos.
- Sesgos y riesgos de alucinación en TTS: no se documentan sesgos específicos, pero al tratarse de un modelo de síntesis de voz, el riesgo principal es una pronunciación incorrecta de texto fuera de distribución o caracteres raros, no la generación de contenido factual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Repositorio GitHub de la familia Kuih TTS: https://github.com/suarify/kuih-tts
- Corpus de texto de entrenamiento: https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus (referenciado como `leeduckgo/cantonese-life-scenarios-corpus`, CC-BY-4.0)
- Modelo profesor referenciado: `k2-fsa/the teacher model` (y también `k2-fsa/OmniVoice` en la sección de licencias y fuentes)
- Modelo de comprobación ASR: https://huggingface.co/iic/SenseVoiceSmall (FunAudioLLM)
- Resultados de evaluación por frase: `samples/bench_qc.json` (dentro del repositorio del modelo)
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1/resolve/main/samples/01_HK.wav (y del 02 al 10 en la misma carpeta)
