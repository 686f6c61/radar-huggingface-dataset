# seslen-tr/seslen-tts

## Resumen
Seslen TTS es un modelo de sintesis de voz en turco desarrollado por el proyecto `seslen-tr`. Es un modelo StyleTTS2 destilado, entrenado con datos generados por VoxCPM2 (voces diseñadas, no personas reales), y distribuido en formato ONNX para ejecutarse solo con ONNX Runtime, sin necesidad de PyTorch. El documento de la model card destaca como valor diferencial que funciona en CPU, con acento lexico y entonacion interrogativa turcos correctos.

El modelo ofrece 16 voces y 9 emociones, con voces de adulto, joven, anciano, nino y personajes de dibujos animados. El repositorio ocupa aproximadamente 1 GB y se distribuye bajo licencia CC-BY-SA-4.0. Segun la model card, los pesos no han cambiado desde la version 0.3.0 del paquete Python, mientras que las versiones 0.3.1 a 0.3.16 han incorporado mejoras en el codigo del paquete (preparacion de texto, melodia, pausas y autosupervision).

La relevancia actual del modelo reside en su enfoque de despliegue ligero: al estar en ONNX y orientado a CPU, permite integrar TTS en turco en entornos sin GPU. No obstante, la informacion publicada es escasa en cuanto a arquitectura detallada, datos de entrenamiento y benchmarks comparativos, por lo que varias especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 destilado; codificador de texto con Turkish PL-BERT y predictor de duracion; decodificador iSTFTNet. Distribuido en dos modulos ONNX: `metin.onnx` (codificador de texto) y `ses.onnx` (decodificador/vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz; no se especifica longitud de secuencia) |
| Tipos de cuantizacion | ONNX float; el reconocedor opcional de autosupervision esta en ONNX de 8 bits. No se detallan otras cuantizaciones |
| Idiomas soportados | Turco (tr) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (`metin.onnx`, `ses.onnx`; reconocedor opcional `denetim.onnx`), vectores de estilo en `stiller.npz`, metadatos en `sesler.json` y `semboller.json` |

## Arquitectura y entrenamiento
La model card describe un modelo StyleTTS2 destilado. El componente `metin.onnx` (78 MB) incluye el codificador de texto, un modelo Turkish PL-BERT y el predictor de duracion, y transforma entradas de marcas `(1, L)` mas un vector de estilo `(1, 256)` en salidas `d`, `t_en` y duracion. El componente `ses.onnx` (247 MB) actua como sintetizador iSTFTNet y convierte caracteristicas alineadas, estilo, tono/entonacion y melodia interrogativa en audio a 24 kHz.

El entrenamiento se realizo a partir de datos generados por VoxCPM2 con voces diseñadas, no de personas reales, segun indica la model card. No se especifica el numero de tokens ni la composicion del dataset. Ademas del modelo principal, existe un reconocedor de autosupervision opcional (`denetim.onnx`, 356 MB) basado en un CTC turco derivado de `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` (XLS-R 300M + Common Voice 8.0 turco, licencia Apache-2.0), convertido a ONNX en 8 bits. Se desconocen detalles sobre RLHF/DPO u otras tecnicas de alineacion.

## Capacidades
- Sintesis de voz en turco con 16 voces y 9 emociones por voz.
- Voces de adulto, joven, anciano, nino y personajes de dibujos animados (por ejemplo, dev, fox, witch).
- Acento lexico turco y entonacion interrogativa correcta, segun la model card.
- Procesamiento de texto de entrada con normalizacion de horas, numeros y abreviaturas mediante el paquete `seslen-tts` (por ejemplo, horas como 10:30 y fechas).
- Execucion en CPU con ONNX Runtime, sin dependencia de PyTorch.
- Vectores de estilo por voz y emocion almacenados en `stiller.npz` (256 dimensiones).
- Autosupervision opcional mediante un reconocedor CTC turco para validar la salida.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada (ASR); el modelo es exclusivamente TTS.

## Casos de uso
- Sintesis de voz en aplicaciones moviles o de escritorio en turco sin GPU: el modelo ONNX funciona en CPU, por lo que puede embeberse en entornos con recursos limitados.
- Lectura de noticias o articulos en turco: el paquete normaliza numeros, horas y abreviaturas, lo que permite convertir texto editorial en audio para bots de noticias o podcasts automaticos.
- Atencion al cliente y avisos automaticos: la entonacion interrogativa y las voces adultas (por ejemplo, Ayse o Serdar) resultan adecuadas para mensajes informativos y confirmaciones.
- Contenido infantil y cuentos: las voces de nino y personajes de dibujos animados (Elif, Can, Ece, Pitircik, Firfir, Kara) permiten narrar cuentos interactivos.
- e-learning y audiolibros: la seleccion de emociones por frase permite generar narraciones con variacion expresiva a partir de texto.
- Sistemas de accesibilidad: lectura de pantalla y generacion de audio para personas con discapacidad visual en turco.
- Prototipado de asistentes de voz: el paquete Python `seslen-tts` permite generar archivos WAV en pocas lineas, lo que acelera la experimentacion.
- Validacion de calidad: el reconocedor CTC opcional permite estimar si la salida de voz es inteligible en pipelines de evaluacion.

## Benchmarks y rendimiento
La model card incluye metricas UTMOS por voz, pero no se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los valores UTMOS disponibles son los siguientes:

| Voz | Descripcion | UTMOS |
|---|---|---|
| nehir | joven mujer, clara y viva | 3,08 |
| ege | joven hombre, grave y calido | 3,82 |
| ayse | mujer madura, de confianza | 4,01 |
| serdar | hombre maduro, autoritario pero amable | 3,46 |
| zeynep | joven chica | no disponible (dato truncado en la informacion proporcionada) |
| Resto de voces | no disponible | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Los pesos ONNX ocupan aproximadamente 325 MB (78 MB + 247 MB) para los modulos principales; el reconocedor opcional ocupa 356 MB.
- GPU recomendadas: no aplica de forma obligatoria; el modelo esta disenado para CPU. No se especifican GPU recomendadas.
- Cabe en GPU de consumo: si, pero el diseno prioriza CPU. No se enumeran modelos de GPU concretos.
- Opciones de despliegue: ONNX Runtime mediante el paquete Python `seslen-tts`, con instalacion offline posible mediante la variable de entorno `SESLEN_TTS_MODEL` o la opcion `Seslen(klasor="...")`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seslen TTS | no disponible | no aplica (TTS) | UTMOS 3,08–4,01 segun voz | CC-BY-SA-4.0 | Hugging Face, paquete Python |
| VoxCPM2 (origen de los datos) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros TTS turcos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparativas con modelos TTS turcos o multilingues concretos. Los datos sobre VoxCPM2 se limitan a su uso como generador de las voces de entrenamiento.

## Limitaciones y advertencias
- Sesgos conocidos: las voces son diseñadas y sinteticas, no de personas reales; no se documentan sesgos especificos.
- Riesgo de alucinacion: no aplica como tal, pero el modelo puede producir pronunciaciones incorrectas en palabras fuera del dominio o en texto no normalizado.
- Limitaciones de contexto o idioma: solo turco. No se especifica la longitud maxima de texto por inferencia.
- Restricciones de licencia: CC-BY-SA-4.0 implica atribucion y compartir igual; para uso comercial debe revisarse el cumplimiento de las condiciones ShareAlike. El reconocedor opcional procede de un modelo Apache-2.0.
- Caveats para produccion: la model card no documenta benchmarks comparativos ni parametros exactos; la informacion de la model card original esta parcialmente truncada en la informacion disponible. No se especifican latencias ni throughput, por lo que el rendimiento en produccion debe medirse directamente.
- La model card indica que los pesos no han cambiado desde 0.3.0, mientras que las mejoras se han concentrado en el codigo del paquete; conviene fijar versiones para reproducibilidad.
- Los audio de muestra de la model card se cargan desde el repositorio de Hugging Face; no se garantiza su disponibilidad en entornos sin conexion.

## Enlaces
- Hugging Face: https://huggingface.co/seslen-tr/seslen-tts
- Repositorio del paquete Python: https://github.com/seslen-tr/seslen-tts
- Changelog: https://github.com/seslen-tr/seslen-tts/blob/main/CHANGELOG.md
- Modelo base del reconocedor opcional: `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` (Apache-2.0)
- Muestras de audio: https://huggingface.co/seslen-tr/seslen-tts/resolve/main/ornekler/ (archivos `ayse.wav`, `zeynep.wav`, `emre.wav`, `fatma.wav`, `hasan.wav`, `koca.wav`, `nehir.wav`, `ege.wav`, `serdar.wav`, `selin.wav`, `elif.wav`, `can.wav`, `ece.wav`, `pitircik.wav`, `firfir.wav`, `kara.wav`)
