# TheStinger/Ilaria_VC

## Resumen

Ilaria VC es una aplicación de escritorio para Windows que implementa un voice changer (cambiador de voz) en tiempo real basado en RVC (Retrieval-based Voice Conversion). Lo desarrolla el usuario TheStinger y se distribuye como repositorio en Hugging Face con un tamaño de 3,9 GB. No se trata de un modelo de lenguaje ni de un modelo fundacional entrenado desde cero, sino de un runtime de inferencia que reutiliza los pesos base y los modelos de voz del proyecto hermano Ilaria RVC, cargándolos desde la carpeta `..\Ilaria-RVC\models\`.

El sistema está orientado a la conversión de voz de baja latencia en producción de audio en vivo: captura la señal del micrófono, la procesa con un pipeline de conversión de voz y la envía a un dispositivo de salida virtual (Virtual Audio Cable) para integrarse en Discord, OBS o juegos. La model card destaca dos ejes: calidad de estudio y velocidad extrema, con latencias declaradas de aproximadamente 11 a 16 ms por bloque sobre una RTX 4070.

La relevancia actual reside en que empaqueta en una única aplicación de escritorio nativa (PySide6) un conjunto de optimizaciones de inferencia poco habituales en proyectos RVC de código abierto: CUDA Graphs, precisión automática BF16/FP16, decodificación RMVPE íntegramente en GPU y un rack de efectos en C++ (Pedalboard). No se dispone de información sobre arquitectura de modelo, número de parámetros ni licencia en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RVC (Retrieval-based Voice Conversion) sobre ContentVec, con extractor de pitch RMVPE/FCPE y vocoder; no disponible el detalle de capas o dimensión |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; contexto de audio lookahead de hasta 3,5 s |
| Tipos de cuantización | no disponible; precisión de ejecución automática BF16 en GPU con Tensor Cores, FP16 en caso contrario |
| Idiomas soportados | no disponible (la interfaz y la documentación están en italiano) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el runtime carga modelos y ficheros `.index` desde `..\Ilaria-RVC\models\` |
| Tamaño del repositorio | 3,9 GB |
| Plataforma | Windows, aplicación de escritorio PySide6 (`Ilaria VC.exe`) |
| Dispositivo de audio | WASAPI a 48000 Hz, entrada de micrófono y salida a Virtual Audio Cable |

## Arquitectura y entrenamiento

La información disponible describe el pipeline de inferencia, no el entrenamiento. El sistema se apoya en ContentVec como extractor de representaciones de contenido, en RMVPE o FCPE para la estimación de pitch y en un synthesizer con vocoder para generar la señal convertida. Sobre esta base, el autor aplica un conjunto de optimizaciones de ejecución: CUDA Graphs sobre ContentVec, RMVPE y el synthesizer; fusión de weight-norm; slicing del vocoder con warm-up receptivo; y decodificación RMVPE completamente en GPU sin roundtrip a CPU.

El procesamiento de señal incluye Smart Sine con fase continua, contexto lookahead de hasta 3,5 s con contexto futuro real, Formant Shift ejecutado en GPU, Input Mic Pitch aplicado antes del bloque RVC, protección de consonantes, igualación de envolvente RMS, recuperación de índices FAISS con precisión GPU-exact y FFT SOLA centrado con ventanas equal-power. La cadena de reducción de ruido combina RNNoise (Sup 1), Deep Voice Focus (Sup 2) y un VAD neuronal, y se completa con un rack de efectos implementado en C++ mediante Pedalboard.

No se especifican en la documentación el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, lo cual es esperable al tratarse de un sistema de conversión de voz y no de un modelo generativo de texto.

## Capacidades

- Conversión de voz en tiempo real de una señal de micrófono a la voz de un modelo RVC preentrenado.
- Detección automática de los modelos de voz y ficheros `.index` presentes en `..\Ilaria-RVC\models\`.
- Control de pitch de entrada antes del bloque RVC (Input Mic Pitch) y Formant Shift en GPU.
- Reducción de ruido en dos etapas (RNNoise y Deep Voice Focus) más detección de actividad de voz neuronal.
- Protección de consonantes e igualación de envolvente RMS para preservar inteligibilidad y nivel.
- Monitorización local directa (Direct Local Monitor) hacia auriculares, además de salida a dispositivo virtual.
- Rack de efectos de audio en C++ (Pedalboard) integrado en la cadena.
- Interfaz de escritorio nativa con tema dark-lavender, sidebar animada, switches, sliders, cards y badges.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Streaming en directo con voz sintética: el usuario enruta la salida a Virtual Audio Cable y selecciona esa línea como micrófono en OBS, de modo que la voz convertida se mezcla con el resto de fuentes sin necesidad de posprocesado.
- Comunicación por voz en Discord y juegos: al exponer `Line 1 (Virtual Audio Cable)` como micrófono del sistema, la conversión se aplica de forma transparente a cualquier aplicación que capture audio de entrada.
- Producción de contenido pregrabado en vivo: la latencia declarada de 11 a 16 ms por bloque en RTX 4070 permite monitorizar la voz convertida mientras se habla, lo que resulta adecuado para narración o doblaje improvisado.
- Actuación en directo o roleplay: el Formant Shift en GPU y el control de pitch de entrada permiten ajustar el timbre del personaje sin salir de la aplicación.
- Pruebas de modelos de voz RVC: la detección automática de modelos e índices en la carpeta compartida con Ilaria RVC facilita comparar voces y ajustar parámetros sin reconfigurar rutas.
- Limpieza de señal de micrófono en entornos ruidosos: la cadena RNNoise más Deep Voice Focus y el VAD neuronal reducen ruido de fondo antes de la conversión, útil en habitaciones no tratadas acústicamente.
- Integración en cadenas de audio profesional: el rack de efectos Pedalboard en C++ permite aplicar procesado adicional sobre la voz convertida dentro de la misma aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado por el autor es una latencia de aproximadamente 11 a 16 ms por bloque sobre una RTX 4070, sin especificar el tamaño de bloque ni las condiciones exactas de medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,9 GB, pero no se detalla el consumo en ejecución.
- GPU recomendadas: el autor cita explícitamente una RTX 4070 como referencia de rendimiento; se beneficia de Tensor Cores para BF16 y de CUDA Graphs.
- Compatibilidad con GPU de consumo: sí, según la referencia a RTX 4070; no se documentan otros modelos concretos.
- Aceleración: CUDA obligatoria para las rutas optimizadas (CUDA Graphs, BF16/FP16, decodificación RMVPE en GPU).
- Opciones de despliegue: aplicación de escritorio Windows (`Ilaria VC.exe`, `Start Ilaria VC.bat` o `Start Ilaria VC (Logs).bat`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Configuración de audio: WASAPI a 48000 Hz, con Virtual Audio Cable como dispositivo de salida y entrada virtual del sistema.
- Latencia y throughput: aproximadamente 11 a 16 ms por bloque en RTX 4070 según el autor; no se proporciona throughput agregado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros voice changers RVC en tiempo real ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no puede confirmarse el uso comercial ni la redistribución de los pesos o del runtime.
- El sistema depende de los modelos de voz y ficheros `.index` del proyecto Ilaria RVC; sin esa carpeta, la aplicación no dispone de voces para convertir.
- Requiere Windows, GPU CUDA y la instalación manual de Virtual Audio Cable para el enrutado de audio; no se documenta soporte para Linux o macOS.
- La latencia declarada (11 a 16 ms por bloque) corresponde a una RTX 4070 y a las condiciones del autor; en GPUs inferiores puede degradarse hasta hacer inviable el uso en vivo.
- No se documentan sesgos, tasas de alucinación ni evaluación de calidad objetiva de la voz convertida; la calidad descrita es cualitativa y procede del propio autor.
- El uso de voces sintéticas o de personas reales plantea riesgos de suplantación y requiere consentimiento y cumplimiento normativo; la model card no incluye advertencias al respecto.
- No hay información sobre idiomas soportados, aunque la interfaz y la documentación están en italiano.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso ni validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheStinger/Ilaria_VC
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
