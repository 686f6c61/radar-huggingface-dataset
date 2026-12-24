# SeoulStreamingStation/KLM-X-Trainer

## Resumen

KLM-X-Trainer no es un modelo de lenguaje, sino un repositorio de distribución de la herramienta de escritorio KLM Trainer (versión 1.65.1), un entrenador de voz cantada desarrollado por Seoul Streaming Station AI Lab (propietario: Seung Hyun Han). El repositorio (98,8 GB) contiene instaladores de Windows, notebooks de Colab, guías en cuatro idiomas (inglés, coreano, japonés y chino simplificado), modelos preentrenados y documentación técnica de SEREN, su arquitectura de conversión de voz.

SEREN es el modelo de conversión de voz cantada que convierte una interpretación vocal en la voz de un cantante elegido tratando de preservar pronunciación, melodía y dinámica. La documentación lo compara con RVC-V2 e incluye notas de investigación de 29 páginas sobre seguimiento de notas agudas y limitaciones de conversión.

La relevancia actual del repositorio reside en que la build pública 1.65.1 pausa el uso de LEXA-FX9E mientras se investigan informes de variaciones de volumen; se recomienda LEXA-FX8E para nuevos proyectos SEREN. El modelo de conversión entregado en 1.65.1 combina SEREN 1.6, LEXA-FX8E, KLM-AURA Direct, KLM_Vela + RMS y NSF-HiFi-GAN, con modelos preentrenados a 32 kHz y 40 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de conversion de voz cantada: SEREN 1.6 + LEXA-FX8E + KLM-AURA Direct + KLM_Vela + RMS + NSF-HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Documentacion en ingles, coreano, japones y chino simplificado; monitor de pronunciacion con estimaciones para coreano y japones (LEXA-FX8E) |
| Licencia | cc-by-2.0 |
| Formato de pesos | No especificado; el repositorio incluye pesos preentrenados (32 kHz y 40 kHz), instalador .exe de Windows y plugin para Applio |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura de transformer de lenguaje. La documentacion tecnica describe SEREN como un sistema de conversion de voz a voz para canto que deforma el timbre vocal hacia la voz objetivo manteniendo pronunciacion, melodia y dinamica. En la version 1.65.1 el pipeline integra SEREN 1.6, el componente LEXA-FX8E (con monitor de pronunciacion) y los modulos KLM-AURA Direct, KLM_Vela con RMS y vocoder NSF-HiFi-GAN. Los modelos preentrenados se ofrecen en 32 kHz y 40 kHz.

El proceso de entrenamiento incluye extraccion de caracteristicas, revision de calidad, control de tono e intensidad vocal y un estimador de distribucion de sonidos para coreano, japones e ingles. La version 1.63.6 añadio la opcion FineTune Source con Custom Model en Training para cargar un par generador (G) y discriminador (D) compatible de HiFi-GAN a 32 kHz. Tambien ofrece "Save Best Weights" (exportacion de un unico checkpoint de inferencia segun metricas de epocas completadas) y "Fast Training" que activa cache de GPU y aumenta el uso de VRAM. No se documento el numero de tokens ni la composicion del dataset de entrenamiento.

## Capacidades

- Conversion de voz cantada (voice-to-voice) preservando pronunciacion, melodia y dinamica.
- Modelos preentrenados en dos frecuencias de muestreo: 32 kHz y 40 kHz.
- Plugin para Applio (ecosistema RVC).
- Monitor de pronunciacion con estimaciones para coreano y japones en el generador y en el audio resultante (LEXA-FX8E).
- Estimador de distribucion de sonidos para coreano, japones e ingles tras la extraccion y revision de calidad.
- Entrenamiento custom: carga de generador (G) y discriminador (D) HiFi-GAN 32 kHz en FineTune Source -> Custom Model.
- Exportacion de un unico checkpoint de inferencia "Best Weights" segun metricas de epocas completadas.
- Modo "Music Cover": gestiona la conversion de canciones completas; conserva el checkpoint seleccionado por take para que un nuevo Best durante el entrenamiento no interrumpa una conversion en curso.
- Funcion de recorte de audio seleccionado sobre la forma de onda con clic derecho.
- Ejecucion en Windows (instalador .exe) y en Google Colab (notebook .ipynb).
- Advertencia: KLM-X esta bloqueado en el cliente publico.

## Casos de uso

- Covers de canciones (Music Cover): el flujo toma una pista vocal, aplica separacion STEM y ajusta la conversion en el mixer para que la cancion completa quede dentro de la linea de tiempo. SEREN permite cambiar la voz manteniendo pronunciacion y melodia.
- Produccion de demos vocales: cantantes que graban con su propia voz y quieren escuchar la toma con el timbre de otro cantante objetivo antes de decidir arreglos.
- Doblaje musical y localizacion: conversion de una interpretacion en un idioma a la voz de un cantante diferente con un estimador de distribucion de sonidos para coreano, japones e ingles.
- Creacion de banco de voces personalizadas: entrenamiento con FineTune Source -> Custom Model cargando G y D HiFi-GAN 32 kHz, y exportacion de un unico checkpoint de inferencia con Save Best Weights.
- Control de calidad de grabaciones: uso de la revision de calidad, el control de tono e intensidad y el monitor de pronunciacion LEXA-FX8E para detectar problemas antes de la conversion.
- Ajuste y seleccion de tomas: guardado de recortes de la forma de onda para revisar fragmentos concretos, y proteccion del Best checkpoint por take durante conversiones en curso.
- Prototipado en la nube: uso de la notebook de Colab para entrenar sin instalacion local en Windows, con rutas accesibles al runtime.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La documentacion de SEREN (29 paginas) compara cualitativamente con RVC-V2 y analiza seguimiento de notas agudas, sin cifras reproducibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el modo "Fast Training" incrementa el uso de VRAM al activar cache de GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: cliente de escritorio Windows (instalador KLM_Trainer_v_1_65_1.exe), notebook de Google Colab y plugin para Applio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia / tamano | Licencia | Disponibilidad | Relacion con este repo |
|---|---|---|---|---|---|
| SEREN 1.6 (KLM-X-Trainer) | Conversion de voz cantada | 32 kHz y 40 kHz | cc-by-2.0 | Hugging Face + Windows + Applio | Modelo objeto de la ficha |
| RVC-V2 | Conversion de voz | no disponible en la informacion | no disponible | Ecosistema RVC/Applio | Comparado con SEREN en la documentacion del repo; tambien seleccionable como flujo de entrenamiento |
| KLM-X | no disponible | no disponible | no disponible | Bloqueado en el cliente publico | Version anterior/alternativa citada en el changelog |
| LEXA-FX9E | Componente del pipeline | no disponible | cc-by-2.0 (repo) | Pausado en la build publica 1.65.1 | Variante de LEXA-FX8E con volumen en investigacion |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, matematicas, razonamiento ni tool calling.
- LEXA-FX9E permanece listado pero la build publica 1.65.1 pausa su descarga, extraccion, entrenamiento, conversion y el uso de pesos ya instalados mientras se investigan informes de cambios de volumen; se recomienda LEXA-FX8E.
- La estimacion de distribucion de pronunciacion es una aproximacion para orientar la mejora de las grabaciones, no una medida de calidad definitiva.
- Se recomienda verificar el audio a oido antes de elegir una toma: Save Best Weights selecciona por metricas de eficacia, no por escucha.
- En FineTune Source -> Custom Model, los archivos de exportacion de voz y los ficheros de indice no inicializan el entrenamiento; para un entrenamiento desde cero, los archivos G y D deben estar fuera de la carpeta de destino del proyecto.
- En Colab, las rutas introducidas deben ser accesibles para el runtime.
- El repositorio pesa 98,8 GB (instalador, pesos preentrenados, guias y plugin); se necesita espacio de disco acorde.
- Licencia cc-by-2.0: permite uso comercial con atribucion, pero hay que revisar los terminos de los modelos preentrenados y del plugin de Applio si se distribuye en produccion.
- Sesgos conocidos del modelo y el dataset de entrenamiento: no se han documentado en la informacion disponible.
- Los idiomas soportados por el modelo no estan declarados en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer
- Instalador Windows v1.65.1: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/releases/v1.65.1/KLM_Trainer_v_1_65_1.exe?download=true
- Releases y parches (GitHub): https://github.com/vmsystem/KLM-Trainer-Releases/releases/tag/v1.65.1
- Notebook de Colab: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Colab/KLM_Trainer_Colab.ipynb?download=true
- Tutorial en PDF (cuatro idiomas, 133 paginas): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/KLM_Trainer_1.63.5_Tutorial.pdf?download=true
- Guia rapida en ingles: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/KLM_Trainer_Guide_EN.txt?download=true
- Guia rapida en coreano: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/KLM_Trainer_Guide_KO.txt?download=true
- Arquitectura SEREN 1.6 (EN): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/SEREN/SEREN_Architecture_1.6_EN.pdf?download=true
- Arquitectura SEREN 1.6 (KO): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/SEREN/SEREN_Architecture_1.6_KO.pdf?download=true
- Arquitectura SEREN 1.6 (JA): https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/resolve/main/Guides/SEREN/SEREN_Architecture_1.6_JA.pdf?download=true
- Modelos preentrenados 32 kHz y 40 kHz: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/tree/main/Pretrained_Models
- Plugin para Applio: https://huggingface.co/SeoulStreamingStation/KLM-X-Trainer/tree/main/KLM_Seren_Applio_Plugin
