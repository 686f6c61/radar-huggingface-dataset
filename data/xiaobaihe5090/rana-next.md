# Xiaobaihe5090/rana-next

## Resumen

Rana-Next es un sistema de deteccion automatica de onsets musicales orientado a la creacion de chartas para juegos de ritmo. Lo desarrolla el usuario Xiaobaihe5090 y se distribuye como pesos PyTorch en formato safetensors junto con una aplicacion de escritorio multiplataforma (Windows, macOS Apple Silicon y Linux) que permite arrastrar una cancion, escuchar una preescucha con percusion superpuesta y exportar los puntos detectados a MIDI, JSON o formatos como Bestdori.

El modelo resuelve un problema concreto de music information retrieval: dada una pista de audio, predecir las marcas de tiempo donde colocar notas jugables. La version Preview 3 (denominada CT-24) predice timestamps continuos que pueden caer entre las lineas de la rejilla de BPM, con un control de densidad de relleno ajustable (valores 20, 55 y 90 generaron 149, 488 y 620 notas sobre un fragmento de unos 104 segundos). La version Preview 2.1 (R33) mantiene el sistema clasico de rejilla de beat y un control de dificultad de 0 a 100.

Su relevancia actual es de nicho pero practica: automatiza una tarea manual costosa para la comunidad de juegos de ritmo, funciona en local y sin conexion tras la instalacion, y separa la inferencia en etapas (BPM, separacion de pistas, CQT y prediccion de onsets) con tiempos medidos de aproximadamente 85 segundos en la primera pasada sobre Apple Silicon/MPS y 7-10 segundos en pasadas con cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | 42.905.403 (metadatos del Hub para los pesos raiz, Preview 1 / R20) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (etiquetas de idioma del modelo); la entrada principal es audio |
| Licencia | Apache 2.0 para codigo y pesos propios; componentes y pesos de terceros bajo sus propias licencias |
| Formato de pesos | safetensors (libreria PyTorch) |

Datos adicionales de distribucion: el repositorio ocupa 5.2 GB; el instalador de escritorio pesa entre 234 MB (Linux, fuente) y 592 MB (Windows x64); los plugins de modelo firmados pesan 233 MB (Preview 3, CT-24) y 173 MB (Preview 2.1, R33); los pesos de terceros se descargan aparte, unos 2.15 GB, y se recomienda reservar al menos 6 GB de espacio.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red neuronal: no se indica si es un transformer, una CNN sobre espectrogramas, un modelo hibrido ni el numero de capas o dimensiones. Los metadatos del Hub reportan 42.905.403 parametros para los pesos de la raiz del repositorio, que corresponden a Preview 1 (R20), mientras que las versiones actuales (Preview 3 / CT-24 y Preview 2.1 / R33) se distribuyen como plugins de escritorio firmados cuyos recuentos de parametros no aparecen publicados.

El pipeline observable es de varias etapas: estimacion de BPM, separacion de pistas (voz, bateria, guitarra y otras), calculo de CQT (constant-Q transform) y prediccion de onsets. La version CT-24 predice tiempos continuos de onset, mientras que la R33 usa una rejilla de beat con control de dificultad. No se especifican volumen de tokens o horas de audio de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor indica que la aplicacion no incluye en el instalador los pesos de separacion de terceros ni los pesos de Beat This!, que se descargan desde los repositorios de origen.

## Capacidades

- Deteccion de onsets musicales sobre audio: genera marcas de tiempo de notas a partir de una cancion.
- Prediccion de timestamps continuos (Preview 3, CT-24), permitiendo notas fuera de la rejilla de BPM.
- Control de densidad de notas mediante un parametro de relleno (probado con 20, 55 y 90).
- Guiado opcional por rejilla de beat, que puede desactivarse si la deteccion de BPM se desvia.
- Sistema clasico de dificultad 0-100 con rejilla de beat (Preview 2.1, R33).
- Separacion por instrumentos o voces: seleccion individual de bateria, voz, guitarra u otras pistas.
- Estimacion de BPM, utilizada aun cuando el modo Preview 3 no use rejilla para predecir.
- Exportacion de resultados a MIDI, JSON y formatos de juego de ritmo como Bestdori.
- Preescucha con percusion superpuesta para validar las notas antes de exportar.
- Ejecucion local y sin conexion tras la instalacion; la cancion no sale del equipo.
- Idiomas declarados zh y en en la documentacion e interfaz.

## Casos de uso

- Creacion de chartas para juegos de ritmo: el flujo principal del proyecto, donde el usuario carga una cancion, ajusta la densidad y exporta MIDI o JSON para continuar el diseno de la charta en su herramienta habitual.
- Validacion rapida de arreglos musicales: al generar una preescucha con percusion superpuesta, un productor puede comprobar si los acentos detectados coinciden con la intencion ritmica original.
- Extraccion de eventos ritmicos para analisis posterior: la exportacion a JSON permite alimentar pipelines propios de analisis de tempo y estructura, por ejemplo en estudios de musicologia computacional.
- Generacion de plantillas base con el modo de dificultad R33: util para equipos que necesitan un punto de partida estandarizado en 0-100 y despues editan manualmente.
- Trabajo aislado de onsets por instrumento: la separacion de pistas permite generar notas solo de bateria o solo de voz, util en chartas tematicas o ejercicios de entrenamiento auditivo.
- Prototipado asistido en entornos con GPU de consumo: los tiempos medidos (7-10 segundos con cache en Apple Silicon/MPS) permiten iterar rapidamente sobre varios ajustes de densidad.
- Uso offline en equipos sin conexion: la aplicacion funciona en local tras la instalacion, lo que resulta adecuado para talleres, aulas o pruebas en portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta un dato de rendimiento de inferencia (no de calidad): sobre un fragmento de unos 104 segundos de "Hibana", en Apple Silicon/MPS, la primera ejecucion de BPM y separacion tarda unos 85 segundos, el calculo de CQT unos 2.35 segundos, y con cache ya generada la pasada con R33 dificultad 50 tarda unos 7 segundos y CT-24 con relleno 55 unos 10 segundos, incluida la generacion de preescucha, MIDI y JSON.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la aplicacion se ha probado con MPS en Apple Silicon y dispone de un script de CUDA para Windows NVIDIA.
- GPU recomendadas: no disponibles; se menciona instalacion de aceleracion CUDA en Windows x64 para usuarios NVIDIA.
- GPU de consumo: el diseno funciona en Apple Silicon (MPS) y en tarjetas NVIDIA; no se especifican modelos concretos como RTX 4090.
- Espacio en disco: al menos 6 GB recomendados, ademas de los aproximadamente 2.15 GB de pesos de terceros descargados aparte.
- Opciones de despliegue: aplicacion de escritorio empaquetada (Windows x64, macOS arm64, Linux desde fuentes) y ejecucion directa con Python 3.11, PyTorch y requirements.txt en Linux; el ejemplo Python de la raiz corresponde a Preview 1 (R20).
- Requisito de version: Python 3.11 para el arranque desde fuentes.
- Rendimiento estimado: 85 segundos en primera pasada y 7-10 segundos con cache, medidos en Apple Silicon/MPS sobre un fragmento de unos 104 segundos.
- Componentes opcionales: FFmpeg puede instalarse durante la configuracion inicial; los pesos de separacion y de Beat This! no se incluyen en el instalador y se descargan de sus repositorios.
- Red: en redes restringidas se ofrece un mirror de Hugging Face (HF_ENDPOINT) y un procedimiento de instalacion offline con carpeta imports.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rana-Next Preview 3 (CT-24) | no disponible | Onsets continuos + guiado de beat opcional | MIDI, JSON, formatos de juego | Apache 2.0 (propios) | Plugin de escritorio en este repositorio |
| Rana-Next Preview 2.1 (R33) | no disponible | Rejilla de beat + dificultad 0-100 | MIDI, JSON, formatos de juego | Apache 2.0 (propios) | Plugin de escritorio en este repositorio |
| Rana-Next Preview 1 (R20) | 42.905.403 | Pesos raiz con ejemplo Python | MIDI, JSON | Apache 2.0 (propios) | Pesos y ejemplo en la raiz del repositorio |
| Beat This! | no disponible | Deteccion de beat de terceros | no disponible | no disponible (licencia propia) | Dependencia externa que el usuario descarga |
| Modelos de separacion de pistas externos | no disponible | Separacion por instrumentos | pistas de audio | no disponible (licencia propia) | Dependencias externas que el usuario descarga |

En la informacion proporcionada no se describen modelos alternativos de codigo abierto con los que comparar metricas de deteccion de onsets.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero la prediccion puede generar notas erroneas o ruido; el propio autor recomienda ajustar el relleno y desactivar el guiado de beat cuando el BPM detectado se desvia.
- El parametro de relleno de Preview 3 no equivale a un porcentaje de notas retenidas; el numero 55 no significa conservar el 55 por ciento de los eventos.
- Los controles de dificultad (0-100) y de relleno pertenecen a versiones distintas y no son intercambiables.
- La primera ejecucion con CT-24 sobre caches antiguas requiere recalcular la separacion de pistas.
- Los paquetes nuevos para Windows y Linux no estaban verificados en equipo real segun la model card; solo macOS Apple Silicon tiene tiempos de referencia publicados.
- Los pesos raiz del repositorio corresponden a Preview 1 (R20): no deben confundirse con las versiones actuales distribuidas como plugins firmados.
- Los pesos de separacion y de Beat This! no se incluyen en el instalador y dependen de descargas externas; si GitHub o JKU no son accesibles, hay que usar el procedimiento offline.
- Licencia: el codigo y los pesos propios son Apache 2.0, pero los componentes y pesos de terceros quedan sujetos a sus propias licencias; es necesario revisar THIRD_PARTY_NOTICES.md antes de un uso comercial.
- Uso de canciones: el autor declara expresamente que el usuario debe emplear canciones sobre las que tenga derechos.
- Idiomas: la documentacion e interfaz estan en chino e ingles; no se garantiza soporte para otros idiomas.
- Tiempos de primera pasada elevados (85 segundos para un fragmento de 104 segundos en Apple Silicon) por la estimacion de BPM y la separacion de pistas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xiaobaihe5090/rana-next
- Guia de instalacion offline: https://huggingface.co/Xiaobaihe5090/rana-next/blob/main/installer/README.md
- Discusiones y reporte de incidencias: https://huggingface.co/Xiaobaihe5090/rana-next/discussions
- Notas de licencia de terceros: https://huggingface.co/Xiaobaihe5090/rana-next/blob/main/THIRD_PARTY_NOTICES.md
- Manifiesto de modelos firmados: https://huggingface.co/Xiaobaihe5090/rana-next/blob/main/models/index.json
- Archivos de escritorio y sumas de comprobacion: https://huggingface.co/Xiaobaihe5090/rana-next/tree/main/desktop
- Evaluaciones historicas y ejemplo Python de R20: https://huggingface.co/Xiaobaihe5090/rana-next/blob/main/docs/preview-2.md
- Instalador Windows x64: https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/desktop/rana-desktop-1.0-windows-x64.zip?download=true
- Instalador macOS Apple Silicon: https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/desktop/rana-desktop-1.0-macos-arm64.zip?download=true
- Paquete Linux (fuentes y pesos): https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/desktop/rana-desktop-1.0-linux-source.zip?download=true
- Actualizacion del escritorio 1.0.0: https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/desktop/rana-desktop-1.0.0-upgrade.zip?download=true
- Plugin Preview 3 (CT-24): https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/models/preview_3_ct24-1.0.0.zip?download=true
- Plugin Preview 2.1 (R33): https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/models/preview_2_1_r33-1.0.0.zip?download=true
- Plugin Preview 2 antiguo: https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/downloads/rana-next-preview_2-addon.zip?download=true
- Imagen de previsualizacion: https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/assets/fill.svg
