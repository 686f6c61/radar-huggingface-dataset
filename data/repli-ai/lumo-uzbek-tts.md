# repli-ai/lumo-uzbek-tts

## Resumen

Lumo es un modelo de síntesis de voz (text-to-speech) para uzbeko escrito en alfabeto latino, desarrollado por repli-ai. Se trata de un modelo muy pequeno, de 10,1 millones de parametros y unos 40 MB, entrenado desde cero (sin pesos preentrenados) sobre aproximadamente 45.700 enunciados sinteticos en uzbeko (unas 90 horas) en cuatro voces. Su propuesta es ofrecer TTS de calidad razonable para un idioma con poca cobertura en el ecosistema open source, ejecutable en una CPU convencional.

El modelo se construye sobre el codigo abierto tiny-voca (Apache-2.0) con un front end de texto especifico para uzbeko. Incorpora cuatro voces integradas (jasur, nilufar, madina y bekzod), dos masculinas y dos femeninas, todas sinteticas. Genera audio mono a 24 kHz y esta pensado para despliegues ligeros donde no hay GPU disponible.

Su relevancia actual radica en dos factores: la escasez de modelos TTS abiertos para uzbeko y el enfoque de eficiencia extrema (40 MB, inferencia en CPU), que lo hace viable en entornos embebidos, servidores modestos o aplicaciones de escritorio. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en tiny-voca (arquitectura TTS no detallada en la model card) |
| Parametros totales | 10,1 millones (aprox. 40 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uzbeko (alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`model/lumo.pt`) |
| Frecuencia de muestreo | 24 kHz, mono |
| Voces integradas | jasur (masculina), nilufar (femenina), madina (femenina), bekzod (masculina) |
| Entrenamiento | Desde cero, ~45.700 enunciados sinteticos (~90 horas) |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

Lumo se apoya en el codigo de tiny-voca, un proyecto open source bajo Apache-2.0 orientado a modelos TTS de muy bajo coste computacional. Sobre esa base, repli-ai anadio un front end de texto especifico para uzbeko en alfabeto latino. La model card no detalla la arquitectura interna (tipo de decoder, vocoder, representacion acustica), por lo que este dato queda como no disponible.

El entrenamiento se realizo desde cero, sin pesos preentrenados, sobre aproximadamente 45.700 enunciados sinteticos en uzbeko que suman unas 90 horas de audio en cuatro voces. Al ser datos sinteticos, las voces resultantes son etiquetas internas del modelo y no corresponden a grabaciones de personas reales. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion, ni la composicion exacta del corpus mas alla del numero de enunciados y horas.

## Capacidades

- Sintesis de voz en uzbeko (alfabeto latino) con salida mono a 24 kHz.
- Cuatro voces integradas seleccionables: jasur, nilufar, madina y bekzod.
- Control de velocidad mediante el parametro `--speed` (valores por debajo de 1 ralentizan la locucion).
- Normalizacion de numeros enteros al uzbeko hablado (por ejemplo, `120000` se convierte en "bir yuz yigirma ming").
- Ejecucion en CPU sin necesidad de GPU.
- Control de semilla (`--seed`) para reproducibilidad y de hilos (`--threads`) para ajuste de rendimiento.
- Procesamiento por lotes desde fichero de texto (`--text-file`).
- Filtro de postprocesado opcional (`--clean`) con reduccion de ruido, paso bajo a 7,5 kHz y de-essing suave mediante ffmpeg.
- No soporta cirilico, simbolos ni decimales: esos caracteres se sustituyen por una pausa.

## Casos de uso

- Locucion de avisos y respuestas en asistentes de voz para uzbeko: el modelo genera audio a 24 kHz en CPU, lo que permite integrarlo en un servidor modesto que responda a consultas de usuarios en tiempo de ejecucion sin GPU.
- Sistemas de atencion al cliente con IVR: las cuatro voces permiten alternar locutores sinteticos en menus telefonicos y mensajes de espera, con control de velocidad para adaptar la locucion a distintos contextos.
- Lectura de contenidos para accesibilidad: conversion de articulos o textos en uzbeko a audio para aplicaciones de lectura en voz alta, aprovechando la normalizacion automatica de numeros (precios, fechas, cantidades).
- Generacion de audiolibros o podcast de bajo coste: el procesamiento por lotes desde fichero de texto (`--text-file`) facilita sintetizar guiones largos por fragmentos y con una voz consistente.
- Prototipado y demos de productos de voz: al ocupar unos 40 MB y ejecutarse en CPU, se puede empaquetar en aplicaciones de escritorio o contenedores ligeros sin infraestructura de aceleracion.
- Anuncios y avisos automatizados en comercio electronico o logistica: mensajes de confirmacion de pedidos, estados de envio o recordatorios de cita, con la voz y velocidad configurables.
- Investigacion en TTS de bajos recursos: al estar entrenado desde cero y liberado con Apache-2.0, sirve como linea base reproducible para experimentos con uzbeko u otras lenguas de cobertura limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de velocidad medida en CPU, pero el contenido proporcionado se interrumpe antes de mostrar las cifras, por lo que no se pueden reproducir datos numericos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecucion en CPU.
- Huella en disco y memoria: aproximadamente 40 MB de pesos (repositorio de 0,1 GB en total con codigo y muestras).
- GPU recomendadas: no necesarias; el modelo no requiere aceleracion por GPU segun la model card.
- Ejecucion en GPU de consumo: posible en teoria al ser un modelo PyTorch, pero no es el escenario documentado.
- Opciones de despliegue: script `code/infer.py` incluido en el repositorio, con soporte de `--threads` para ajustar el paralelismo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: la model card menciona mediciones de velocidad en CPU caliente con torch 2.14.1, pero las cifras concretas no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Ejecucion en CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumo (repli-ai) | 10,1 M | uzbeko | Si, disenado para CPU | Apache-2.0 | Hugging Face |
| Modelos TTS multilingues de gran tamano (p. ej. familia XTTS) | Cientos de millones a miles de millones | Multilingue | Posible pero costoso | Varía segun modelo | Hugging Face / repositorios |
| Modelos TTS especificos de otras lenguas de bajos recursos | Variable | Una lengua | Depende del modelo | Variable | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparables con alternativas concretas para uzbeko, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo soporta uzbeko en alfabeto latino; el cirilico, los simbolos y los decimales no se procesan y se sustituyen por una pausa.
- Los numeros enteros se deletrean en uzbeko, pero los decimales no estan soportados.
- Las voces son sinteticas y entrenadas sobre audio generado; la calidad y naturalidad pueden ser inferiores a las de modelos TTS comerciales o de mayor tamano.
- Al estar entrenado sobre datos sinteticos, puede heredar artefactos o sesgos acusticos del generador usado para crear el corpus, aunque la model card no los detalla.
- No se documentan evaluaciones subjetivas (MOS) ni benchmarks objetivos, por lo que la calidad percibida no esta cuantificada.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras fuera del vocabulario o en nombres propios no cubiertos por el corpus.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar que el uso de las voces sinteticas cumple la normativa aplicable en su jurisdiccion.
- El filtro `--clean` requiere ffmpeg instalado en el PATH; sin el, debe omitirse.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/repli-ai/lumo-uzbek-tts
- Codigo base tiny-voca: https://github.com/n4ze3m/tiny-voca
- Muestras de audio: https://huggingface.co/repli-ai/lumo-uzbek-tts/tree/main/samples
