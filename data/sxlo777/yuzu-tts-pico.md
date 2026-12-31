# Sxlo777/Yuzu-TTS-Pico

## Resumen
Yuzu-TTS Pico es un modelo de sintesis de voz (text-to-speech) en ingles, de un solo hablante, disenado para ejecutarse de forma totalmente offline sobre CPU. Lo desarrolla el autor independiente Sxlo777 y deriva de Yuzu-TTS Mini mediante un proceso de compresion agresiva: poda de unidades ocultas, cuantizacion a distintas precisiones, correcciones de bajo rango y representacion dispersa de las conexiones.

Su rasgo diferencial es el tamano: una aplicacion Python autocontenida de 497.835 bytes que incluye la voz, la red de pronunciacion (grafo a fonemas), la interfaz de linea de comandos y un reproductor de escritorio. Entre ambos componentes suma 970.868 parametros (880.512 de la voz y 90.356 del modelo de pronunciacion) y genera audio mono a 24 kHz.

Es relevante porque demuestra que una voz neural inteligible cabe en menos de 500 KB y funciona en un solo hilo de CPU a 38,0x tiempo real, lo que abre la puerta a TTS embebido, sin red y sin GPU en entornos con restricciones severas de memoria y almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz con proyecciones dispersas y ramas de bajo rango; red de pronunciacion (grafo a fonemas) separada |
| Parametros totales | 970.868 (880.512 de la voz + 90.356 de pronunciacion) |
| Parametros activos | No disponible (no es un modelo MoE, aunque el autor indica que solo se almacenan las conexiones activas de 42 proyecciones) |
| Longitud de contexto | No disponible (entrada de texto por frase; no aplica ventana de contexto) |
| Tipos de cuantizacion | Cuantizacion de pesos a varias precisiones y pesos dispersos; no se detallan los formatos concretos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Peso embebido dentro del archivo `Yuzu-Pico.pyz` (archivo Python importable); Pesos en float32 (~3,52 MB en memoria) + ~0,87 MB de indices dispersos. No se indica GGUF ni safetensors |

## Arquitectura y entrenamiento
Pico parte de la voz original de Yuzu-TTS Mini, entrenada con 8 horas y 58 minutos de lectura en voz alta de una sola persona, con objetivos derivados de grabaciones reales. El entrenamiento de Mini se completo en una sola RTX 2070 de 8 GB: alrededor de 1 hora y 57 minutos para los checkpoints seleccionados y 4 horas y 21 minutos en total para las tres ejecuciones registradas, sin contar preparacion de datos ni compresion.

La arquitectura de Pico resulta de un experimento de compresion sobre Mini: se podaron unidades ocultas, se cuantizaron pesos a distintas precisiones y se ajustaron correcciones a partir de las respuestas internas del modelo original. Despues se sustituyeron las matrices densas por conexiones dispersas con ramas de bajo rango independientes (42 proyecciones, de las cuales 14 incorporan correcciones de bajo rango de tamano reducido). Tanto los pesos de conexion como los factores de correccion cuentan en el recuento de parametros. El autor no documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades
- Sintesis de voz en ingles, de un solo hablante, con salida de audio mono a 24 kHz.
- Conversion de texto a fonemas mediante una red de pronunciacion propia y un diccionario integrado.
- Funcionamiento completamente offline, sin conexion a internet ni descarga en tiempo de ejecucion.
- Inferencia en CPU sobre un solo hilo, con un objetivo de rendimiento de tiempo real.
- Reproduccion directa de los modos "estandar" (disperso) y `--exact` (matrices densas temporales para reproducir el orden de calculo de una compilacion interna anterior).
- Uso como modulo Python importable (`from yuzu_tts import YuzuPico`), ademas de interfaz de linea de comandos y reproductor de escritorio con Tk.
- No se mencionan soporte de tool calling, agentes, vision, audio bidireccional ni capacidades multilingues.

## Casos de uso
- Sistemas embebidos y dispositivos con muy poca memoria: el modelo completo ocupa menos de 500 KB en disco y unos 4,4 MB en memoria (pesos float32 mas indices dispersos), por lo que puede integrarse en firmware, routers, equipos industriales o dispositivos IoT que lean mensajes cortos sin GPU ni conectividad.
- Lectura de narraciones y audiolibros en local: con una sola frase por llamada y una calidad automatica medida de 3.810 UTMOS en 148 prompts ingleses, es adecuado para narrar texto corto en aplicaciones de escritorio que no quieren depender de la nube.
- Accesibilidad y lectores de pantalla: el modo offline y su bajo consumo de CPU permiten vocalizar avisos del sistema, notificaciones o mensajes de interfaz en equipos antiguos o sin aceleracion por hardware.
- Automatizacion de pruebas y doblaje de desarrollo: al generar audio en 493 ms de mediana para 24,72 segundos de voz (38,0x tiempo real en un hilo de Ryzen 7 5700X), es viable generar lotes de avisos o marcadores de audio en pipelines de CI sin GPU dedicada.
- Prototipado rapido de asistentes de voz: la importacion como modulo Python y la interfaz de reproductor permiten iterar sobre frases de ejemplo y exportar WAV antes de decidir si se necesita un modelo mayor.
- Educacion y desarrollo de juguetes o aplicaciones independientes: al ser Apache 2.0 y ejecutarse sin internet, puede distribuirse dentro de aplicaciones de escritorio para que el usuario escuche frases de ejemplo sin telemetria ni costes de API.

## Benchmarks y rendimiento

| Metrica | Valor | Detalle |
|---|---|---|
| UTMOS medio | 3.810 | Modo disperso estandar sobre 148 prompts en ingles |
| WER (Whisper tiny.en) | 1.07% | 15 ediciones de palabra en 1.408 palabras |
| Velocidad | 38,0x tiempo real | Mediana de 5 ejecuciones en caliente, un hilo de Ryzen 7 5700X, 72 frases; excluye carga y escritura |
| Latencia | 493 ms | Mediana de 5 ejecuciones en caliente para 24,72 s de voz en un hilo de Ryzen 7 5700X |

Los anteriores valores son estimaciones automaticas del autor sobre un conjunto de 148 frases (36 nuevas y 112 heredadas de experimentos previos). El modo `--exact` reproducion byte a byte los WAV de referencia de una compilacion interna anterior en el PC de pruebas, aunque el autor advierte que los resultados pueden variar segun el sistema. No hay comparativas publicadas con otros modelos TTS en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU: disenado explicitamente para ejecutarse en un solo hilo de CPU; el autor mide sobre un Ryzen 7 5700X.
- VRAM: no aplica; no requiere GPU. El uso de memoria en RAM incluye unos 3,52 MB de pesos en float32, unos 0,87 MB de indices dispersos y el estado del propio interprete de Python y PyTorch.
- GPU recomendadas: no disponibles; el modelo no esta pensado para GPU, aunque puede ejecutarse sobre PyTorch en cualquier dispositivo compatible con Torch (el autor no publica cifras de GPU).
- Cabe en cualquier equipo moderno de escritorio, portatil o placa embebida con Python 3.12; no requiere GPU de consumo.
- Opciones de despliegue: script Python (`.pyz`), modulo Python importable con `torch>=2.6` y `numpy>=1.26`, interfaz de linea de comandos y reproductor de escritorio con Tk. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 493 ms para 24,72 s de voz y 38,0x tiempo real en un hilo de Ryzen 7 5700X, en mediana de cinco ejecuciones en caliente.

## Comparativa con modelos similares
No disponibles: la informacion proporcionada no incluye comparativas con otros modelos TTS de la misma categoria. Como referencia interna, la unica alternativa documentada es el propio modelo base Yuzu-TTS Mini, del que Pico es una version comprimida y cuantizada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuzu-TTS Pico | 970.868 | No disponible | 3.810 UTMOS, 1,07% WER, 38,0x tiempo real en CPU | Apache 2.0 | Peso dentro de un `.pyz` en Hugging Face y GitHub |
| Yuzu-TTS Mini (modelo base) | No disponible | No disponible | No disponible en la informacion dada | No disponible | GitHub / Hugging Face segun el autor |

## Limitaciones y advertencias
- Solo sintetiza ingles y una unica voz; no admite seleccion de hablante ni otros idiomas.
- Sin ventana de contexto: es un TTS por frase, pensado para entradas cortas; no se documenta manejo de textos largos ni de prosodia a nivel de parrafo mas alla de lo que el propio autor anade en el demo.
- La calidad se ha medido con estimaciones automaticas (UTMOS y WER de Whisper tiny.en), no con evaluaciones humanas.
- El rendimiento y la reproducion bit a bit pueden variar entre sistemas; el modo `--exact` solo se verifico byte a byte en el PC de pruebas del autor.
- Se trata de un repositorio con 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validacion externa de la comunidad; conviene probarlo antes de uso productivo.
- La licencia Apache 2.0 permite uso comercial, pero no consta documentacion sobre sesgos de voz, datos de entrenamiento con derechos de terceros ni consideraciones eticas mas alla de la licencia.
- El archivo `.pyz` embebe codigo Python; ejecutarlo implica confiar en el autor, ya que el modelo se distribuye como ejecutable y no solo como pesos.
- Requiere Python 3.12 y versiones concretas de dependencias (`torch>=2.6`, `numpy>=1.26`); no se documentan versiones anteriores ni rutas alternativas de despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico
- Demo gratuita en Hugging Face Spaces: https://huggingface.co/spaces/Sxlo777/Yuzu-TTS-Pico
- Descarga directa de `Yuzu-Pico.pyz`: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/resolve/main/Yuzu-Pico.pyz?download=true
- Codigo fuente en GitHub: https://github.com/skins-777/Yuzu-TTS-Pico
- Nota tecnica en PDF: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/resolve/main/research/Yuzu-TTS-Pico.pdf
- Metodo y limitaciones: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/blob/main/research/Method.md
- Tiempos de entrenamiento de Mini: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/blob/main/research/mini-timing.json
- Resultados por frase: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/blob/main/research/pairs.csv
- Video con subtitulos: https://github.com/skins-777/Yuzu-TTS-Pico/releases/download/v1.0.0/Yuzu-TTS-Pico.mp4
- Reproduccion del demo: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/blob/main/research/demo.py
- Modelo base Yuzu-TTS Mini: https://github.com/skins-777/Yuzu-TTS-Mini
- Muestras de audio: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/resolve/main/samples/demo.wav
- Muestra de conversacion: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/resolve/main/samples/conversation.wav
- Muestra de narracion: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/resolve/main/samples/narration.wav
- Muestra offline: https://huggingface.co/Sxlo777/Yuzu-TTS-Pico/resolve/main/samples/offline.wav
