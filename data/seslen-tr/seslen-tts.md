# seslen-tr/seslen-tts

## Resumen
Seslen TTS es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por el proyecto seslen-tr. Se distribuye como grafo ONNX y funciona con ONNX Runtime sin depender de PyTorch, lo que permite inferencia en CPU. Ofrece 16 voces (adultas, jóvenes, mayores, infantiles y de dibujos animados) combinables con 9 emociones, e incorpora acento léxico turco y entonación interrogativa correctos.

El modelo es un estudiante StyleTTS2 destilado a partir de datos generados por VoxCPM2 (voces diseñadas, no personas reales). Los ficheros de pesos suman unos 325 MB para el sistema principal (`metin.onnx` de 78 MB y `ses.onnx` de 247 MB) más un reconocedor opcional de autoverificación de 356 MB; el repositorio completo ocupa 1,0 GB, incluyendo ejemplos de audio. La salida es audio a 24 kHz.

Su relevancia actual radica en ser una alternativa abierta para TTS en turco con despliegue ligero en CPU, licencia CC BY-SA 4.0 y un paquete Python propio (`seslen-tts`) que resuelve la normalización de texto (horas, números y abreviaturas) y la entonación. La versión de pesos está congelada desde la 0.3.0; las mejoras posteriores (hasta 0.3.20) se concentran en código de preparación de texto, melodía, velocidad, pausas y autoverificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 destilado con decodificador iSTFTNet; codificador de texto con PL-BERT en turco y predictor de duración |
| Parámetros totales | No disponible (los artefactos ONNX pesan 78 MB el codificador de texto y 247 MB el decodificador; no se publica el número de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible para los modelos principales; el reconocedor opcional de autoverificación se publica en ONNX a 8 bits |
| Idiomas soportados | Turco (código `tr`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`metin.onnx`, `ses.onnx`, `denetim.onnx`) más `stiller.npz` (vectores de estilo) y ficheros JSON de configuración |

## Arquitectura y entrenamiento
El modelo sigue la familia StyleTTS2 orientada a la síntesis con estilo y emoción controlables. El flujo se divide en dos redes ONNX: `metin.onnx` agrupa el codificador de texto, el modelo PL-BERT para turco y el predictor de duración, que recibe la secuencia de tokens y un vector de estilo de 256 dimensiones y produce alineamiento, embeddings de texto y duración; `ses.onnx` es el decodificador iSTFTNet, que a partir de las características alineadas, el vector de estilo, la información de tono y la melodía interrogativa genera la forma de onda a 24 kHz. Los estilos de las 16 voces × 9 emociones se almacenan como vectores de 256 dimensiones en `stiller.npz`.

El entrenamiento parte de destilación: es un estudiante StyleTTS2 entrenado con datos generados por VoxCPM2, es decir, voces diseñadas sintéticamente y no grabaciones de personas reales. No se detallan en la información disponible el número de tokens de audio, la composición del dataset ni si se emplearon técnicas de refuerzo o preferencias como RLHF o DPO. Como módulo de control de calidad, el repositorio incluye un reconocedor CTC en turco para autoverificación (`denetim.onnx`), derivado de `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` (XLS-R 300M con Common Voice 8.0 en turco, licencia Apache 2.0), convertido a ONNX y cuantizado a 8 bits.

## Capacidades
- Síntesis de voz en turco a 24 kHz a partir de texto plano, con 16 voces diferenciadas por edad y tipo (adulta, joven, mayor, infantil y personajes de dibujos animados).
- Control de emoción explícito mediante estilos: 9 emociones por voz, seleccionables por frase (por ejemplo, neutral, curiosidad, alegría, entusiasmo, enfado, aviso).
- Prosodia turca: acento léxico correcto y entonación interrogativa; la melodía puede seleccionarse automáticamente según el texto.
- Normalización de texto integrada en el paquete: horas (por ejemplo, 10:30), números y abreviaturas se convierten en su forma hablada.
- Ajustes de velocidad, pausas y melodía a través del paquete Python `seslen-tts` (a partir de la versión 0.3.20).
- Autoverificación opcional mediante reconocimiento de voz CTC en turco para validar el audio generado.
- Inferencia en CPU con ONNX Runtime, sin necesidad de PyTorch.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es exclusivamente un modelo de texto a voz.

## Casos de uso
- Atención al cliente telefónica en turco: un bot puede responder con voces adultas estables (Ayşe, Nehir) y cambiar de emoción según el estado de la conversación; al ejecutarse en CPU con ONNX Runtime, se integra en servidores sin GPU junto al resto de la lógica del IVR.
- Anuncios y avisos automáticos: Serdar o Ayşe encajan en avisos institucionales o anuncios de llegada; la normalización de horas y números permite leer tal cual horarios («toplantı saat 14:00'te») sin preprocesado adicional.
- Audiolibros y cuentacuentos infantiles: Fatma (voz de abuela) aplica automáticamente un estilo de narración de cuentos, y las voces infantiles (Elif, Can, Ece) o de personajes (Koca, Pıtırcık, Fırfır, Kara) cubren diálogos de personajes con emociones distintas por frase.
- Accesibilidad y lectura de contenidos: convertir artículos, avisos o correos en audio para personas con discapacidad visual o para escucha en movilidad; la velocidad ajustable y las pausas configurables mejoran la comprensión de textos largos.
- Contenido para redes y vídeo corto: generación de locuciones con cambios de emoción (por ejemplo, Zeynep con entusiasmo a alegría y luego curiosidad) en un pipeline por lotes ejecutado en CPU para abaratar costes de producción.
- Integración en aplicaciones de estudio de idiomas: los 16 perfiles de voz permiten practicar comprensión auditiva con distintos hablantes y edades, y el reconocedor CTC opcional puede comprobar que el audio sintetizado se reconoce correctamente antes de entregarlo.
- Sistemas embebidos o entornos sin GPU: el peso total del sistema principal (unos 325 MB en ONNX) y la ausencia de PyTorch permiten ejecutar la síntesis en máquinas modestas o en despliegues offline, apuntando el paquete a una carpeta local mediante la variable `SESLEN_TTS_MODEL` o el parámetro `Seslen(klasor="...")`.

## Benchmarks y rendimiento
La model card incluye evaluaciones de calidad percibida mediante UTMOS para parte de las voces:

| Voz | Descripción | UTMOS |
|---|---|---|
| Nehir | Mujer joven, clara y vivaz | 3,08 |
| Ege | Hombre joven, grave y cálido | 3,82 |
| Ayşe | Mujer adulta, voz de confianza | 4,01 |
| Serdar | Hombre adulto, autoritario pero cercano | 3,46 |

No se han publicado en la información disponible valores de UTMOS para el resto de las voces ni resultados de otras métricas (MOS por panel humano, WER del reconocedor sobre audio sintetizado, latencia o throughput). Tampoco se han publicado comparaciones con otros sistemas TTS en turco.

## Requisitos de hardware
- VRAM: no aplica de forma obligatoria; el modelo está pensado para inferencia en CPU con ONNX Runtime. No se publica el consumo de memoria RAM del proceso.
- Huella en disco: unos 325 MB para el sistema principal (`metin.onnx` 78 MB y `ses.onnx` 247 MB, más ficheros de estilo y configuración); 356 MB adicionales si se activa el reconocedor de autoverificación; 1,0 GB de repositorio completo con los audios de ejemplo.
- GPU: no se especifican GPU recomendadas ni se documenta un camino de ejecución en GPU. Cualquier tarjeta consumer (RTX 4090, etc.) queda fuera de las recomendaciones publicadas; el caso de uso declarado es CPU.
- Despliegue: paquete Python `seslen-tts` sobre ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no están orientados a modelos TTS. Se admite instalación offline apuntando a una carpeta local de ficheros.
- Latencia y throughput: no disponibles. No hay cifras de tiempo real ni de factores de velocidad en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seslen TTS | StyleTTS2 destilado, ONNX en CPU | 325 MB principales (78 MB + 247 MB) | Solo turco | CC BY-SA 4.0 | Hugging Face (`seslen-tr/seslen-tts`) y paquete `seslen-tts` |
| VoxCPM2 | Generador de datos del modelo | No disponible | No disponible | No disponible | No disponible en la información |
| wav2vec2-xls-r-300m-cv8-turkish (mpoyraz) | Reconocedor CTC en turco (usado como autoverificación) | XLS-R 300M, ONNX 8 bits | Turco | Apache 2.0 | Hugging Face |

No se dispone de datos públicos en la información proporcionada para comparar Seslen TTS con otros sistemas TTS en turco (por ejemplo, modelos multilingües de gran tamaño) en parámetros, contexto, licencia o calidad. La fila de mpoyraz no es un TTS sino el reconocedor incluido como módulo de control de calidad, y se incluye por su relación directa con el repositorio.

## Limitaciones y advertencias
- Las voces están diseñadas y son sintéticas: el modelo destila datos de VoxCPM2 y no clona ni representa a personas reales; no hay soporte documentado de clonación de voz.
- Monolingüe: solo turco. Texto en otros idiomas o con caracteres ajenos al alfabeto turco puede producir lecturas erróneas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir derivados bajo la misma licencia; conviene revisar obligaciones si se distribuye el modelo o adaptaciones. El reconocedor opcional tiene licencia Apache 2.0, distinta del modelo principal.
- Calidad variable entre voces: hay diferencias apreciables de UTMOS (3,08 en Nehir frente a 4,01 en Ayşe), por lo que conviene validar la voz elegida en el caso de uso concreto.
- No se publican métricas formales de calidad, latencia ni throughput; las afirmaciones de rendimiento en producción deben medirse en el entorno objetivo.
- No hay evidencia publicada sobre sesgos por género, edad o acento más allá de las descripciones de las voces, ni sobre el comportamiento del modelo ante texto ambiguo, siglas poco frecuentes o extranjerismos.
- La información sobre el entrenamiento (volumen de datos, composición, posible alineamiento con preferencias) no está disponible, lo que dificulta evaluar riesgos de artefactos o comportamientos indeseados.
- El repositorio muestra 0 descargas y 2 likes en el momento de la consulta, con creación en octubre de 2026 y última actualización en diciembre de 2026; el ecosistema es joven y requiere fijar versiones del paquete (`seslen-tts` ≥ 0.3.20) para reproducir la calidad de lectura.

## Enlaces
- Hugging Face: https://huggingface.co/seslen-tr/seslen-tts
- Repositorio del paquete Python: https://github.com/seslen-tr/seslen-tts
- Changelog del paquete: https://github.com/seslen-tr/seslen-tts/blob/main/CHANGELOG.md
- Ejemplos de audio en el repositorio: https://huggingface.co/seslen-tr/seslen-tts/resolve/main/ornekler/ayse.wav (y el resto de ficheros `ornekler/*.wav`)
- Reconocedor CTC de referencia (sugerido en la model card): `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` (sin URL directa proporcionada)
