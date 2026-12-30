# ttsfree/mirror-gweltou-breton-tts

## Resumen

`ttsfree/mirror-gweltou-breton-tts` es un espejo sin modificaciones de los ficheros de inferencia del modelo `gweltou/breton-tts`, un sistema de texto a voz (TTS) multihablante en bretón. El espejo lo mantiene el proyecto TTSFree4U para garantizar que las voces sigan funcionando si el repositorio original se mueve o desaparece; los derechos siguen siendo de los autores originales. Se publica con licencia MIT y el fichero principal, `model.onnx`, ocupa unos 120 MB.

El modelo es un VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) exportado a ONNX, con 2 hablantes: Aziliz (`--sid=0`) y Per/Paol (`--sid=1`). Es relevante para desarrolladores que trabajen en bretón, una lengua minoritaria con pocos recursos, y necesiten un TTS local y ligero para aplicaciones accesibles, locución de contenidos o integración en pipelines offline mediante `sherpa-onnx`.

Existe una advertencia importante de licencias: la model card del repositorio original declara MIT, pero el corpus de entrenamiento (`Bretagne/audio-breton-corpus`, de Ofis Publik ar Brezhoneg / IRISA) tiene licencia desconocida y TTSFree4U lo clasifica como restringido o poco claro, por lo que debe evitarse su uso comercial sin permiso expreso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (texto a voz end-to-end), exportado a ONNX |
| Parametros totales | no disponible (el fichero `model.onnx` pesa 120 303 422 bytes, ~120 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; depende del texto de entrada) |
| Tipos de cuantizacion | no disponible (se distribuye un único fichero ONNX) |
| Idiomas soportados | bretón (`br`) |
| Licencia | MIT (card), con reservas sobre el corpus de entrenamiento |
| Formato de pesos | ONNX (`model.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura es VITS multihablante: un modelo generativo end-to-end que combina un codificador de texto, un prior variacional normalizador de flujos, un decoder generativo y un discriminador adversarial, exportado a un único grafo ONNX para inferencia. La identificación de hablante se selecciona con el parámetro `--sid` (0 para Aziliz, 1 para Per/Paol).

El entrenamiento se realizó sobre el corpus de audio en bretón de Ofis Publik ar Brezhoneg (`github.com/Ofis-publik-ar-brezhoneg/audio-breton-corpus`), citado también como Bretagne/audio-breton-corpus (IRISA BreizhCorpus). No se dispone de información sobre el número de tokens, horas de audio, composición del dataset ni si se aplicaron técnicas como RLHF o DPO. El agradecimiento incluye a Stephen Russell y al departamento de Tecnologías del Lenguaje de la Universidad de Bangor (Canolfan Bedwyr / techiaith).

## Capacidades

- Síntesis de voz (texto a voz) en bretón para 2 voces diferenciadas (Aziliz y Per/Paol).
- Generación offline mediante `sherpa-onnx` sin necesidad de GPU ni servicios en la nube.
- Ejecución con un único modelo ONNX y fichero `tokens.txt`, lo que simplifica el despliegue.
- Soporte multihablante con selección de voz mediante `--sid`.
- No dispone de clonación de voz, control de emociones, ni salida en streaming documentada.
- No dispone de capacidades de generación de texto, razón, código, visión, tool calling ni agentes.
- El repo está verificado por SHA-256 contra el repositorio original, lo que facilita la integridad del despliegue.

## Casos de uso

- Locución de artículos y noticias en bretón: convertir textos de medios, blogs o boletines en audio con las dos voces disponibles para ampliar la accesibilidad del contenido.
- Lectores de pantalla y accesibilidad: integrar el modelo en aplicaciones que necesiten leer en voz alta texto en bretón para personas con discapacidad visual o dislexia.
- Aprendizaje de la lengua: generar audios de vocabulario, frases o diálogos para materiales didácticos de euskera... en bretón, aprovechando las dos voces para diálogos.
- Aplicaciones de movilidad o mapas: mensajes de navegación e instrucciones en bretón mediante `sherpa-onnx` en dispositivos sin conexión.
- Audio para contenidos culturales y patrimoniales: narración de textos históricos o literarios en bretón para museos, archivos y proyectos de preservación lingüística.
- Prototipado de asistentes de voz locales: usar el modelo como base de un asistente embebido (Raspberry Pi, dispositivos sin internet) para servicios públicos o comunitarios.
- Publicidad y planes comerciales: no recomendado sin permiso expreso de OPLO/IRISA por la incertidumbre sobre la licencia del corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: al ser un modelo ONNX de ~120 MB, es adecuado para CPU; el tiempo de síntesis dependerá del texto de entrada.
- VRAM estimada: no requiere VRAM si se ejecuta en CPU; en GPU, el modelo cabe con menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU es opcional; para despliegues en producción con `sherpa-onnx` basta una CPU moderna.
- Dispositivos de consumo: cabe con holgura en Raspberry Pi, portátiles y dispositivos embebidos.
- Opciones de despliegue: `sherpa-onnx` (Python CLI y bindings C++/Java/C#/Kotlin), con soporte ONNX Runtime.
- Latencia y throughput: no disponibles (no publicado).

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Hablantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gweltou/breton-tts (original) | VITS ONNX | ~120 MB | 2 | MIT (con reservas sobre corpus) | Hugging Face |
| ttsfree/mirror-gweltou-breton-tts | VITS ONNX (espejo) | ~120 MB | 2 | MIT (con reservas sobre corpus) | Hugging Face |
| Otros modelos TTS en bretón | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación/prosodia: como en todo TTS, puede generar pronunciaciones incorrectas de nombres propios o extranjerismos, así como entonación artificial en frases largas.
- Licencia del corpus: la card declara MIT, pero el corpus de entrenamiento (OPLO/IRISA) tiene licencia desconocida y TTSFree4U lo clasifica como restringido; se requiere permiso escrito antes de uso comercial, publicidad o monetización.
- Cobertura lingüística limitada: solo bretón; no soporta castellano ni otros idiomas.
- Número de voces reducido: solo 2 voces.
- Es un espejo: los autores originales podrían retirar o modificar el repositorio origen; el mantenimiento del espejo depende de TTSFree4U.
- Repositorio sin pipeline declarado en Hugging Face y sin descargas ni likes, lo que indica poca validación comunitaria.
- No está cuantizado explícitamente; las opciones de optimización dependen de ONNX Runtime y de `sherpa-onnx`.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-gweltou-breton-tts
- Repositorio original: https://huggingface.co/gweltou/breton-tts
- Corpus de audio en bretón: https://github.com/Ofis-publik-ar-brezhoneg/audio-breton-corpus
- TTSFree4U: https://ttsfree4u.vercel.app
- sherpa-onnx (inferencia): instalación vía `pip install sherpa-onnx`
- Perfil de colaborador: https://huggingface.co/str20tbl (Stephen Russell)
- Departamento de Tecnologías del Lenguaje, Bangor University: https://huggingface.co/techiaith
