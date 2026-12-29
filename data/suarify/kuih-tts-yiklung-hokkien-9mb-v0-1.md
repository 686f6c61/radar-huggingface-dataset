# Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1

## Resumen

Kuih TTS Yiklung Hokkien 9MB v0.1 es un modelo de síntesis de voz (TTS) en formato ONNX cuantizado a int8, desarrollado por Suarify dentro del proyecto Kuih TTS. Implementa la voz masculina "Yiklung" y está especializado exclusivamente en hokkien de Singapur y Malasia con entrada en hanzi, sin capacidad para inglés, malayo ni mandarín. El paquete completo ocupa 9,27 MB, lo que lo hace apto para despliegues en dispositivos con recursos muy limitados.

Se obtiene mediante destilación desde el modelo profesor MERaLiON-OmniVoice-Hokkien-TTS, que clonó la voz de referencia de Yiklun sobre 2.000 líneas de hokkien, y un filtrado posterior con MERaLiON-3-3B-ASR que retuvo 1.351 clips con tasa de error de caracteres (CER) ≤ 0,35. El estudiante se inicializa con la etapa de texto y la etapa de sonido de Yiklun, afinadas sobre esas líneas.

Es relevante porque cubre una combinación poco común: TTS de una variedad lingüística minoritaria (hokkien SG/MY), con controles de tono, velocidad y rango de tono a través de la API, salida de audio a 24 kHz y un tamaño lo suficientemente pequeño como para ejecutarse en CPU con onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal en dos etapas (etapa de texto y etapa de sonido) derivada de Yiklun, exportada a ONNX |
| Parametros totales | no disponible (peso del artefacto int8 ONNX: 9,27 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de longitud variable `input_ids` [1, T]) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | solo hokkien de Singapur/Malasia (entrada en hanzi); no soporta inglés, malayo ni mandarín |
| Licencia | apache-2.0 (con restricciones y atribuciones heredadas de MERaLiON-OmniVoice-Hokkien-TTS, léxico CC BY-SA 4.0 y g2p Apache-2.0) |
| Formato de pesos | ONNX |

Otros datos técnicos: salida de audio mono a 24 kHz; vocabulario derivado de Kubernetes Kuih TTS v1.1; marcas de tono hokkien 1/2/3/5 reutilizan marcas de mandarín y los tonos 4, 7 y 8 emplean tres marcas nuevas (ids 26-28); controles de entrada `speed`, `pitch` (semitonos) y `range`.

## Arquitectura y entrenamiento

El modelo sigue el esquema habitual de Kuih TTS: un front end de texto que convierte hanzi en sílabas hokkien con tonos y un back end acústico en dos etapas (texto y sonido). El front end (`frontend/hokkien_layer.py`) usa el diccionario Minnan del MoE de Taiwán a través de `hokkien_g2p.py` de Paradee, más vocabulario propio de Singapur y Malasia (巴剎 pa-sat, 咖啡 ko-pi, etc.). Aplica reglas de -h como oclusión glotal, vocales nasales con tilde, cambios vocálicos de SG (ing→eng, ir→u, er→e) y palatalización ts/s/j ante i.

El proceso de entrenamiento parte del profesor MERaLiON-OmniVoice-Hokkien-TTS, que clonó la voz de referencia de Yiklun sobre 2.000 líneas hokkien. MERaLiON-3-3B-ASR transcribió cada clip y se conservaron 1.351 con CER ≤ 0,35 (mediana 0,23). La etapa de texto se afinó con early stopping (mejor paso 1.750) y la etapa de sonido durante 60 minutos, con `held_spec_loss` reduciéndose de 3,87 a 2,41. El resultado se exportó a ONNX en int8.

## Capacidades

- Síntesis de voz en hokkien de Singapur/Malasia con voz masculina concreta (Yiklung).
- Entrada en hanzi; conversión automática de hanzi a sílabas hokkien con tonos.
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango de movimiento tonal (`range`).
- Salida de audio mono a 24 kHz en WAV (vía `soundfile`).
- Ejecución en CPU mediante `onnxruntime`; no requiere GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No es multilingüe: no habla inglés, malayo ni mandarín.
- No tiene capacidad de visión, audio de entrada ni thinking mode.

## Casos de uso

- Locución de audios educativos en hokkien: el modelo permite generar narraciones en hokkien SG/MY desde guiones en hanzi, útil para materiales de aprendizaje del dialecto en comunidades peranakan o de origen hokkien en Singapur y Malasia.
- Atención telefónica o mensajes de voz automatizados en hokkien: al ejecutarse en ONNX int8 de 9 MB, puede integrarse en IVR locales o sistemas embebidos que respondan en hokkien a usuarios que solo hablan esa variedad.
- Accesibilidad para personas mayores: permite leer en voz alta notificaciones, recetas o avisos comunitarios en hokkien desde un móvil o dispositivo de bajo coste, sin GPU.
- Doblaje o locución para vídeos y pódcast locales: con los controles de speed y pitch, se pueden ajustar el ritmo y la entonación para recursos audiovisuales cortos en hokkien.
- Microservicio TTS en edge: con `onnxruntime` y 9,27 MB de pesos, cabe en raspberry o contenedores mínimos. Se usaría como API local que recibe hanzi y devuelve WAV a 24 kHz.
- Generación de voces en aplicaciones culturales o de preservación lingüística: por ejemplo, fichas de audio para un diccionario hokkien SG/MY con pronunciación de referencia controlada por los parámetros de tono.
- Integración en aplicaciones de traducción texto-a-voz para comercios de barrios históricos de Singapur/Malasia: anuncios, menús o cartelería reproducidos en hokkien.

## Benchmarks y rendimiento

| Métrica | Valor | Notas |
|---|---|---|
| CER mediana en 125 líneas held-out | 0,25 | Evaluado con MERaLiON-3-3B-ASR, normalización de chino simplificado |
| CER mediana de clips del profesor | 0,23 | Referencia interna |
| Líneas con CER ≤ 0,35 | 77 / 125 | |
| Líneas de 5 caracteres o menos | CER mediana 1,2 | 15 / 125 líneas; el ASR a veces las interpreta como inglés o malayo |
| `held_spec_loss` de la etapa de sonido | 3,87 → 2,41 | Durante 60 minutos de ajuste |

No se han publicado resultados estandar de benchmarks (por ejemplo MMLU o HumanEval) porque el modelo no es un LLM. No se han publicado pruebas perceptivas de oyentes humanos ("not yet ear-checked by the owner").

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU vía `onnxruntime`. El artefacto int8 ONNX pesa 9,27 MB, por lo que la memoria de trabajo marginable es muy reducida.
- GPU recomendadas: no requerida; funciona en cualquier CPU x86/ARM con `onnxruntime` instalado.
- Consumer GPU: no necesaria; cabe en cualquier equipamiento convencional.
- Opciones de despliegue: `onnxruntime` (Python u otros bindings de ONNX), con `soundfile` y `numpy` para gestión de audio; también puede empaquetarse en contenedores pequeños. No se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un TTS ONNX).
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Dependencias declaradas: `onnxruntime`, `soundfile`, `numpy` y "conversion tools-python-reimplemented"; la generación se invoca con `python synth.py "汝今仔日欲去佗位食飯？" out.wav`.
- Salida: audio mono a 24 kHz en WAV.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yiklung Hokkien 9MB v0.1 | TTS neuronal (ONNX int8) | 9,27 MB | Hokkien SG/MY | Apache-2.0 (con atribuciones de terceros) | Hugging Face, público, sin token |
| MERaLiON-OmniVoice-Hokkien-TTS | TTS neuronal (profesor) | no disponible | Hokkien | Licencia pública MERaLiON v3 | Hugging Face, MERaLiON/A*STAR |
| Paradee Hokkien TTS (`sivasub987/paradee-hokkien-tts`) | TTS neuronal + g2p | no disponible | Hokkien | Apache-2.0 (g2p) | Hugging Face / GitHub |
| Yiklun (familia Kuih TTS) | TTS neuronal | no disponible | Hokkien, inglés, malayo, mandarín (según la card) | Apache-2.0 | Repositorio suarify/kuih-tts |

No se dispone de una comparativa cuantitativa de benchmarks entre estas alternativas en la información proporcionada; los datos objetivos de calidad disponibles son los CER del propio autor.

## Limitaciones y advertencias

- Sesgo y alcance: solo habla hokkien de Singapur/Malasia. Si se le pasa texto en inglés, malayo o mandarín no se produce la voz correspondiente.
- Frases cortas: las líneas de 5 caracteres o menos tienen CER mediana de 1,2 y el verificador ASR las confunde con inglés o malayo en 15 de 125 casos.
- Error atribuible a variantes ortográficas de hokkien (por ejemplo 这/即, 啥物/啥乜) y no a mala pronunciación; parte del CER mide diferencias de transcripción.
- No se ha realizado validación perceptual humana publicada ("not yet ear-checked by the owner"); la calidad percibida podría diferir del CER reportado.
- Licencia: el modelo se libera como Apache-2.0, pero hereda obligaciones de terceros (g2p de Paradee bajo Apache-2.0, léxico Taiwán MoE vía g0v/moedict-data-twblg bajo CC BY-SA 4.0). Hay que revisar `LICENSE` y `NOTICE` en el repositorio `suarify/kuih-tts` antes de uso comercial.
- Dependencia del profesor: la voz deriva de MERaLiON-OmniVoice-Hokkien-TTS bajo licencia pública MERaLiON v3; el autor declara permiso confirmado el 23-12-2026, pero cualquier uso comercial debe verificarlo.
- Riesgo de alucinación: siendo un TTS, la "alucinación" se manifiesta como pronunciaciones incorrectas en texto ambiguo, fuera de vocabulario o en terminología ausente del lexicón.
- Tamaño del repositorio reportado como 0,0 GB en la metadata de Hugging Face, lo que puede deberse a redondeo; el archivo ONNX declarado es de 9,27 MB.
- Repositorio recién creado (2026-12-23) con 0 descargas y 0 likes: no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1/resolve/main/samples/01_HK.wav (y `01_HK.wav` a `10_HK.wav` en la misma ruta)
- Resultados por línea: `samples/bench_qc.json` dentro del repo
- Profesor MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Licencia pública MERaLiON: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS/resolve/main/MERaLiON-Public-Licence-v3.pdf
- Verificador ASR: MERaLiON-3-3B-ASR (no se proporciona URL)
- G2P hokkien: `sivasub987/paradee-hokkien-tts` (Apache-2.0)
- Léxico: g0v/moedict-data-twblg (CC BY-SA 4.0)
- Aviso legal: los autores declaran el software y pesos "AS IS", sin garantía.
