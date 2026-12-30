# ttsfree/mirror-openvoiceos-model-exports-vits-lb_lu-femalelod-espeak

## Resumen

`ttsfree/mirror-openvoiceos-model-exports-vits-lb_lu-femalelod-espeak` es un espejo no modificado de un modelo de síntesis de voz (text-to-speech) VITS en luxemburgués (`lb-LU`), exportado a ONNX para la biblioteca `phoonnx` de OpenVoiceOS. El modelo original lo desarrolla `mbarnig` a partir de `mbarnig/lb_rhasspy_piper_tts/lb/lb_LU/femaleLOD/medium`, y este repositorio lo replica para que las voces de TTSFree4U sigan funcionando si el repositorio de origen se mueve.

El repositorio contiene únicamente dos ficheros verificados por SHA-256: `config.json` (2917 bytes) y `model.onnx` (63.511.038 bytes), con un total de unos 0,1 GB. La entrada de texto es en fonemas eSpeak/IPA, no en texto plano, por lo que requiere un fonemizador eSpeak-NG en el pipeline.

Su relevancia es acotada pero concreta: es una voz femenina de calidad media para un idioma con muy poca cobertura en TTS open source, empaquetada en un formato (ONNX) que se ejecuta en Python, en OVOS y también en navegador mediante `phoonnx.js`. La licencia declarada es CC BY 4.0, aunque las notas de TTSFree4U advierten de que la procedencia de los datos de entrenamiento no está documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (texto-a-voz condicional, extremo a extremo) |
| Parametros totales | no disponible (peso ONNX de 63.511.038 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible; exportacion ONNX en precision original sin cuantizar declarada |
| Idiomas soportados | luxemburgues (`lb-LU`) |
| Licencia | CC BY 4.0 (declarada); notas del espejo la marcan como "non-commercial / unclear" |
| Formato de pesos | ONNX (`model.onnx`) + `config.json` |
| Entrada de texto | fonemas eSpeak-NG en alfabeto IPA |
| Biblioteca de ejecucion | phoonnx (Python), `ovos-tts-plugin-phoonnx`, phoonnx.js (navegador) |
| Revision de origen fijada | `5b2bf981043069ccf195e9dfff201745c9445bc8` |
| Tamano del repositorio | ~0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz extremo a extremo que combina un codificador de texto, un prior normalizador de flujo y un decodificador generativo (habitualmente HiFi-GAN) entrenado de forma adversarial con pérdidas de reconstrucción. En esta variante "medium" el modelo consume fonemas eSpeak/IPA y produce audio directamente, sin módulos separados de duración o prosodia.

El modelo es un fine-tuning declarado de `hifi_tts_92` (Cori Samuel, Hi-Fi TTS, CC BY 4.0) según las notas del espejo. La model card de origen no documenta el número de tokens, horas de audio, composición del dataset ni si hubo etapas de ajuste con preferencias (RLHF/DPO); en un modelo VITS esos procedimientos no son habituales. Las notas de TTSFree4U afirman que la voz luxemburguesa se entrenó con `marylux-data` bajo CC BY-NC-SA 4.0, lo que contradice en la práctica la licencia CC BY 4.0 declarada en la model card.

## Capacidades

- Síntesis de voz femenina en luxemburgués (`lb-LU`) a partir de texto en fonemas eSpeak/IPA.
- Generación de audio WAV mediante `voice.synthesize_wav(text, wav_file)` en Python.
- Integración con asistentes de voz OpenVoiceOS mediante el plugin `ovos-tts-plugin-phoonnx` y `mycroft.conf`.
- Ejecución en navegador con `phoonnx.js` (entrada eSpeak o Unicode).
- Normalización de texto y conversión a fonemas mediante `scriptconv` y su extra `scriptconv[espeak]`.
- No soporta tool calling, agentes, visión, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo TTS.

## Casos de uso

- Asistente de voz local en OpenVoiceOS: el modelo se selecciona como voz en `mycroft.conf` y responde en luxemburgués en un entorno doméstico, con inferencia local vía ONNX y sin depender de servicios en la nube.
- Interfaces de accesibilidad en luxemburgués: lectura de notificaciones, correos o avisos del sistema en voz femenina para usuarios con discapacidad visual, usando el pipeline `phoonnx` + `scriptconv` sobre CPU.
- Síntesis en aplicaciones web sin servidor: `phoonnx.js` ejecuta el `model.onnx` en el navegador para locuciones de interfaz (botones, avisos, tutoriales) sin enviar texto a terceros.
- Generación de audio para contenidos educativos en luxemburgués: material de aprendizaje de idioma o audiolibros cortos, con la ventaja de un modelo de 63 MB que cabe en cualquier dispositivo.
- Prototipado de pipelines TTS multilingües: sirve como caso de prueba para validar el flujo fonemizador eSpeak-NG → ONNX → WAV antes de escalar a otras voces de la colección VITS de phoonnx.
- Evaluación de viabilidad de TTS para idiomas de bajos recursos: permite medir inteligibilidad y latencia en `lb-LU` con un coste de recursos mínimo (CPU, <1 GB de RAM).
- Pruebas de integración de espejos y verificación de integridad: el repositorio incluye SHA-256 de ambos ficheros, útil para pipelines que auditan réplicas de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de origen no incluye métricas MOS, WER de fonemas ni comparativas con otras voces VITS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un `model.onnx` de 63,5 MB, la huella en memoria es del orden de unos cientos de MB, ejecutable en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU (VITS "medium").
- Cabe en GPU de consumo: sí, por tamaño; no hay datos de rendimiento por GPU.
- Opciones de despliegue:
  - `phoonnx` (Python) con `pip install --pre phoonnx`.
  - `ovos-tts-plugin-phoonnx` para OpenVoiceOS.
  - `phoonnx.js` en navegador.
  - Requiere `espeak-ng` del sistema (`apt install espeak-ng`) o el extra `phoonnx[espeak]` (espyak).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Idioma | Licencia | Contexto / uso |
|---|---|---|---|---|---|
| vits-lb_lu-femalelod-espeak (este) | VITS ONNX | no disponible (peso 63,5 MB) | lb-LU | CC BY 4.0 declarada; notas de espejo non-commercial/unclear | TTS fonemas eSpeak |
| mbarnig/lb_rhasspy_piper_tts (origen) | VITS | no disponible | lb-LU | CC BY 4.0 | TTS luxemburgués, voces femaleLOD/male |
| denZLS/luxembourgish-male-vits-tts | VITS | no disponible | lb-LU | CC BY-NC 4.0 (no comercial) | TTS masculino luxemburgués |
| Hi-Fi TTS (Cori Samuel) | VITS | no disponible | en | CC BY 4.0 | TTS inglés, base del fine-tuning |

No hay datos de benchmarks que permitan comparar calidad de audio entre estas alternativas.

## Limitaciones y advertencias

- Licencia ambigua: la model card declara CC BY 4.0, pero las notas de TTSFree4U indican que los datos de entrenamiento (`marylux-data`) son CC BY-NC-SA 4.0, no comercial. Antes de cualquier uso comercial debe verificarse la procedencia.
- El repositorio es un espejo de terceros (`ttsfree`), no el original; los derechos permanecen en `mbarnig` / OpenVoiceOS.
- Idioma único (`lb-LU`); no soporta castellano ni otros idiomas.
- La entrada debe ser fonemas eSpeak/IPA: sin `espeak-ng` instalado, o usando espyak, algunos fonemas difieren y ciertas palabras se pronuncian de forma incorrecta.
- La fonemización depende de `scriptconv` con el extra `scriptconv[espeak]`, que arrastra componentes GPL-3.0-or-later (eSpeak-NG), con implicaciones de licencia si se distribuye.
- Riesgo de mala pronunciación en palabras fuera del vocabulario de entrenamiento, préstamos y números; el modelo no dispone de normalización de texto por sí mismo.
- Sin métricas publicadas de MOS/WER, no hay garantía objetiva de calidad.
- Tamaño de muestra reducido para un idioma de bajos recursos: cobertura limitada de estilos y emociones.
- Repositorio con 0 descargas y 0 likes; sin mantenimiento declarado.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-vits-lb_lu-femalelod-espeak
- Repositorio de origen: https://huggingface.co/OpenVoiceOS-Model-Exports/vits-lb_lu-femalelod-espeak
- Upstream VITS: https://huggingface.co/mbarnig/lb_rhasspy_piper_tts/tree/main/lb/lb_LU/femaleLOD/medium
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- TTSFree4U: https://ttsfree4u.vercel.app
- TTSFree: https://ttsfree.com/
