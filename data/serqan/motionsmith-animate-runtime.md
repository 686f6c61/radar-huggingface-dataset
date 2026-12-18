# Serqan/MotionSmith-Animate-Runtime

## Resumen

MotionSmith Animate — Runtime Assets es un repositorio de distribucion de activos para el complemento MotionSmith Animate de Blender, desarrollado por Sertan Koç (OneManStudio / MotionSmith AI). No es un modelo de IA en si, sino un paquete que contiene el worker de generacion para Blender, un archivo de animaciones de arranque gratuitas (mocap) y metadatos de actualizacion (`latest.json`) que consume el boton "Check for Update" del complemento.

El repositorio esta separado del runtime compartido (`Serqan/MotionSmith-Runtime`) y del backend (`Serqan/MotionSmith-Surface-Backend`). El worker se ejecuta como proceso independiente sobre el Python del runtime compartido y no carga PyTorch dentro de Blender. El paquete ZIP del worker ocupa 30.511 bytes, mientras que el archivo de animaciones starter ocupa 229.944.045 bytes (aproximadamente 0,2 GB, coincidiendo con el tamano total del repo).

Su relevancia es acotada: se trata de un repositorio de distribucion de activos para un flujo de trabajo de animacion text-to-motion en Blender, no de un modelo con pesos publicados en este repositorio. Los modelos y dependencias reales residen en el runtime compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de activos, no de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Component-specific-terms (terminos por componente; ver seccion de licencias) |
| Formato de pesos | No disponible (ZIP de worker y ZIP de animaciones) |
| Tamano del repositorio | 0,2 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens ni tecnicas de alineacion (RLHF/DPO) en este repositorio. El contenido se limita a:

- `workers/`: paquete `MotionSmith-Blender-Worker-1.0.0.zip` (30.511 bytes) con el worker de generacion para Blender. Incluye los archivos `kimodo_worker.py`, `constraint_builder.py` y una variante derivada de NVIDIA llamada `motionsmith_kimodo_multiprompt.py` (Apache-2.0).
- `Animations/Mocap/`: archivo `Free_Starter_Animations.zip` (229.944.045 bytes) con animaciones de arranque gratuitas y notas de uso.
- `latest.json`: metadatos de actualizacion con esquema `schema`, `version`, `notes` y una URL HTTPS `download_page`.

El worker se instala en `<MSR>\Backend\scripts\blender\` mediante la opcion "Install Worker" del complemento. La opcion "Install Runtime" instala primero el runtime compartido y despues este worker. El worker corre como proceso separado sobre el Python del runtime compartido y no carga PyTorch dentro de Blender.

## Capacidades

- Distribucion del worker de generacion de animaciones para Blender (proceso separado sobre el runtime compartido).
- Incluye un paquete de animaciones mocap de arranque gratuito con categorias e instrucciones de importacion en Blender.
- Metadatos de actualizacion (`latest.json`) consultados manualmente por el complemento; no instala actualizaciones automaticamente.
- No incluye el complemento MotionSmith Animate en si; el ZIP del add-on no se publica en este repositorio.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes en este repositorio.

## Casos de uso

- Instalacion del worker de Blender en un flujo MotionSmith Animate: el complemento descarga e instala `MotionSmith-Blender-Worker-1.0.0.zip` en `<MSR>\Backend\scripts\blender\`, permitiendo que el runtime compartido ejecute la generacion de animaciones desde Blender como proceso separado.
- Importacion de animaciones mocap de arranque: el boton "Download Free Starter Animations" del complemento abre `Free_Starter_Animations.zip`, que contiene animaciones listas para importar en Blender segun las instrucciones del README del paquete.
- Actualizacion manual del complemento: `latest.json` expone `version`, `notes` y una `download_page` HTTPS que el complemento consulta solo a peticion del usuario, sin instalacion automatica.
- Compatibilidad con versiones antiguas del complemento: las rutas originales `blender/workers/`, `blender/Animations/` y `blender/latest.json` siguen disponibles en `Serqan/MotionSmith-Runtime` para add-ons antiguos.
- Verificacion de integridad de activos: los ZIP publicados incluyen hashes SHA-256 (`09e340fe...` para el worker y `c3590bb7...` para las animaciones) que permiten validar la descarga antes de instalar.
- Separacion de dependencias en pipelines de produccion: al mantener el worker y los activos Blender en un repositorio distinto del runtime compartido y del backend, se facilita la gestion de versiones y la auditoria de licencias por componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni GPU en la informacion disponible; este repositorio no contiene pesos de modelo.
- El worker no carga PyTorch dentro de Blender: se ejecuta como proceso separado sobre el Python del runtime compartido (`Serqan/MotionSmith-Runtime`), que es quien gestiona las dependencias Python/CUDA.
- El ZIP del worker (30.511 bytes) no es un runtime Python/CUDA completo; el runtime compartido y los archivos de modelo requeridos siguen siendo dependencias separadas.
- El paquete de animaciones ocupa aproximadamente 0,2 GB en disco.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, ni latencia o throughput estimados.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de IA con pesos publicados, sino un paquete de activos para Blender, por lo que no existen alternativas comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene el modelo ni los pesos: solo el worker de Blender, animaciones de arranque y metadatos de actualizacion. El runtime compartido (`Serqan/MotionSmith-Runtime`) y el backend (`Serqan/MotionSmith-Surface-Backend`) son dependencias separadas.
- El ZIP del worker no es un runtime Python/CUDA completo; requiere el runtime compartido y los archivos de modelo correspondientes.
- No se publica el ZIP del complemento MotionSmith Animate en este repositorio; la disponibilidad de activos de runtime no implica una nueva version del add-on.
- Licencias por componente: `kimodo_worker.py` y `constraint_builder.py` son copyright MotionSmith AI, todos los derechos reservados, y no estan cubiertos por la GPL del complemento de Blender. `motionsmith_kimodo_multiprompt.py` (derivado de NVIDIA) es Apache-2.0. El complemento de Blender tiene su propia licencia y no se incluye aqui.
- El archivo de animaciones starter se conserva de la distribucion existente y esta copia no anade una nueva concesion de licencia ni relicencia su contenido; deben respetarse los avisos y terminos originales de los activos.
- El runtime compartido y las dependencias de modelo conservan sus respectivas licencias de terceros.
- No hay informacion sobre sesgos, alucinacion, limitaciones de contexto o idioma, ya que no se trata de un modelo de lenguaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serqan/MotionSmith-Animate-Runtime
- Worker de Blender: https://huggingface.co/Serqan/MotionSmith-Animate-Runtime/resolve/main/workers/MotionSmith-Blender-Worker-1.0.0.zip?download=true
- Animaciones starter: https://huggingface.co/Serqan/MotionSmith-Animate-Runtime/resolve/main/Animations/Mocap/Free_Starter_Animations.zip?download=true
- Runtime compartido: https://huggingface.co/Serqan/MotionSmith-Runtime
- Backend Surface: https://huggingface.co/Serqan/MotionSmith-Surface-Backend
- Documentacion de MotionSmith Animate: https://motionsmithai.blogspot.com/p/motionsmith-animate.html
- Guia de instalacion: https://motionsmithai.blogspot.com/p/motionsmith-animate-install.html
- Documentacion de Blender: https://motionsmithai.blogspot.com/p/motionsmith-animate-docs.html
- Proyectos MotionSmith: https://motionsmithai.blogspot.com/
