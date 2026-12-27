# seslen-tr/seslen-tts

## Resumen

Seslen TTS es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por seslen-tr, diseñado para ejecutarse íntegramente en CPU mediante ONNX Runtime, sin dependencias de PyTorch. Se basa en una arquitectura StyleTTS2 destilada como estudiante a partir de datos generados por VoxCPM2, con voces diseñadas (no de personas reales) y soporte para 16 voces y 9 emociones, incluyendo voces adultas, juveniles, de personas mayores, infantiles y de personajes de dibujos animados.

El modelo resuelve la síntesis de voz en turco con acentuación léxica correcta e entonación interrogativa adecuada, un aspecto especialmente relevante en una lengua de acento fijo como el turco. Su principal valor diferencial es que puede desplegarse en entornos sin GPU, lo que lo hace accesible para aplicaciones de producción con requisitos de cómputo modestos. El repositorio ocupa aproximadamente 1,0 GB e incluye los pesos en formato ONNX junto con un paquete Python (`seslen-tts`) que gestiona la normalización de texto, la prosodia y el control de velocidad y pausas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (estudiante destilado de VoxCPM2), con codificador de texto + PL-BERT turco + predictor de duración y decodificador iSTFTNet |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | Pesos ONNX en precisión nativa; el reconocedor opcional de autoverificación está en 8 bits |
| Idiomas soportados | Turco (tr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (`metin.onnx`, `ses.onnx`), vectores de estilo en NPZ (`stiller.npz`), JSON de configuración |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2 en su variante estudiante, destilada a partir de datos sintéticos generados con VoxCPM2. El pipeline se divide en dos grafos ONNX: `metin.onnx` (78 MB), que integra el codificador de texto, un modelo PL-BERT para turco y el predictor de duración, y `ses.onnx` (247 MB), que contiene el decodificador iSTFTNet encargado de convertir las características alineadas, el vector de estilo, el tono y la entonación interrogativa en audio a 24 kHz.

Los vectores de estilo (`stiller.npz`) codifican 16 voces multiplicadas por 9 emociones en vectores de 256 dimensiones, lo que permite seleccionar tanto la identidad de la voz como su tono emocional de forma independiente. El modelo incluye además un reconocedor CTC opcional (`denetim.onnx`, 356 MB, 8 bits) basado en `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` (Apache-2.0), entrenado con XLS-R 300M y Common Voice 8.0 en turco, que permite autoverificar la salida generada. No se han publicado detalles sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Síntesis de voz en turco con 16 voces diferenciadas (adultas, juveniles, mayores, infantiles y personajes de dibujos animados).
- Control de 9 emociones por voz mediante vectores de estilo de 256 dimensiones.
- Acentuación léxica correcta en turco y entonación interrogativa adecuada.
- Normalización automática de texto: horas, números y abreviaturas se convierten a su forma hablada.
- Control de velocidad, pausas y prosodia a través del paquete `seslen-tts`.
- Ejecución en CPU con ONNX Runtime, sin necesidad de PyTorch ni GPU.
- Modo de autoverificación opcional mediante reconocedor CTC en turco.
- Soporte de instalación sin conexión mediante la variable de entorno `SESLEN_TTS_MODEL` o el parámetro `Seslen(klasor="...")`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Atención al cliente automatizada en turco: el modelo permite generar respuestas habladas con voces adultas y tono neutro o empático, adecuadas para sistemas de IVR y asistentes telefónicos que se ejecutan en servidores sin GPU.
- Audiolibros y narración de contenidos: las voces de persona mayor y los estilos de cuento (como el de Fatma, con estilo de fábula automático) permiten narrar textos largos con entonación adecuada y acentuación léxica correcta en turco.
- Contenido infantil y educativo: las voces infantiles (Elif, Can, Ece) y los personajes de dibujos animados (Pıtırcık, Fırfır, Kara) facilitan la creación de materiales didácticos y cuentos interactivos.
- Sistemas de megafonía y anuncios automatizados: la normalización integrada de horas, números y abreviaturas permite generar avisos como "Randevunuz yarın saat 10:30'da" sin preprocesado manual del texto.
- Accesibilidad y lectores de pantalla: al ejecutarse en CPU con ONNX Runtime, puede integrarse en aplicaciones de escritorio o dispositivos de bajo consumo para leer texto en turco con voces naturales.
- Doblaje y prototipado de vídeo: la combinación de 16 voces y 9 emociones permite generar borradores de locución para vídeos explicativos o contenidos de redes sociales antes de contratar voces humanas.
- Sistemas de autoverificación de audio: el reconocedor CTC opcional permite comprobar la inteligibilidad de la salida generada en pipelines de control de calidad.

## Benchmarks y rendimiento

La model card incluye mediciones UTMOS por voz (escala de calidad percibida de síntesis de voz):

| Voz | Perfil | UTMOS |
|---|---|---|
| nehir | mujer joven, clara y viva | 3,08 |
| ege | hombre joven, grave y cálido | 3,82 |
| ayse | mujer adulta, transmite confianza | 4,01 |
| serdar | hombre adulto, autoritario pero cercano | 3,46 |
| zeynep | chica joven | no disponible |

No se han publicado resultados de benchmarks adicionales (como MOS subjetivo, WER de reconocimiento o comparativas con otros sistemas TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU de consumo: sí, aunque no es necesario; los pesos ONNX (78 MB + 247 MB) son ligeros.
- Opciones de despliegue: ONNX Runtime (vía el paquete Python `seslen-tts`), con soporte de instalación sin conexión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El reconocedor opcional de autoverificación añade 356 MB en 8 bits y solo se carga si se solicita (`Seslen(denetim=True)`).

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Voces/Emociones | Ejecución en CPU | Licencia |
|---|---|---|---|---|---|
| Seslen TTS | Turco | StyleTTS2 (ONNX) | 16 voces × 9 emociones | Sí (ONNX Runtime) | CC-BY-SA-4.0 |
| VoxCPM2 | Multilingüe | TTS neuronal | no disponible | no disponible | no disponible |
| Otros TTS turcos open source | Turco | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Las voces son diseñadas por el autor y no corresponden a personas reales; no se ha documentado el proceso de consentimiento ni la procedencia de los datos de entrenamiento más allá de la generación con VoxCPM2.
- El modelo solo soporta turco; no hay capacidades multilingües.
- La licencia CC-BY-SA-4.0 exige atribución y compartir igual, lo que puede restringir el uso comercial en productos propietarios.
- Riesgo de alucinación o artefactos de pronunciación en palabras poco frecuentes, extranjerismos o nombres propios no cubiertos por la normalización.
- El reconocedor de autoverificación es opcional y añade 356 MB; su precisión no está documentada.
- No se han publicado métricas subjetivas (MOS) ni comparativas con sistemas comerciales.
- La calidad percibida varía entre voces (UTMOS de 3,08 a 4,01 en las voces medidas), por lo que conviene evaluar cada voz en el caso de uso concreto.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/seslen-tr/seslen-tts
- Repositorio GitHub: https://github.com/seslen-tr/seslen-tts
- Changelog: https://github.com/seslen-tr/seslen-tts/blob/main/CHANGELOG.md
- Reconocedor CTC base: `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` (Apache-2.0)
