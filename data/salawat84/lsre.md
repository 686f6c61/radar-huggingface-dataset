# Salawat84/LSRE

## Resumen

R-over 0.6.1 (ID `Salawat84/LSRE`) es una distribucion portable para Windows x64 de una aplicacion de escritorio enfocada a la inspeccion de programas y archivos, publicada por Salawat84. No es un modelo generativo: el repositorio contiene binarios compilados en Rust (`R-over.exe`, `craft-anything-cli.exe`, `craft-anything-web.exe`), herramientas externas empaquetadas y un unico conjunto de pesos de embeddings, `all-MiniLM-L6-v2`.

La aplicacion se presenta como un fork de Craft Anything 0.6.1 que permite ver de que estan compuestos ejecutables y aplicaciones, que hacen y con que se comunican, sin enviar archivos a la nube ni requerir cuenta. Incluye una interfaz grafica en egui con 323 herramientas y un cliente de linea de comandos con servidor MCP.

Su relevancia practica radica en el enfoque local y portable: empaqueta motores de analisis estatico y dinamico (adb 37.0.1, Apktool 3.0.3, JADX 1.5.6, Vineflower 1.12.0, Rizin 0.9.1 y Frida 17.24.3 con Python 3.14) y suministra las sumas SHA-256 para verificar la integridad de la distribucion. El repositorio ocupa 1,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo generativo; es una aplicacion de escritorio en Rust con interfaz egui que integra motores de analisis y un modelo de embeddings (`all-MiniLM-L6-v2`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | MIT (heredada del proyecto base Craft Anything: MIT OR Apache-2.0) |
| Formato de pesos | Pesos de embeddings `all-MiniLM-L6-v2` empaquetados en `CraftAnythingData/embeddings/all-MiniLM-L6-v2`; distribucion en ZIP portable (`R-over-0.6.1-windows-x64.zip`) con sumas SHA-256 |

## Arquitectura y entrenamiento

No existe un entrenamiento propio documentado. El repositorio distribuye una build portable de una aplicacion Rust (stable, toolchain GNU para Windows) con tres componentes ejecutables: `R-over.exe` (GUI en egui), `craft-anything-cli.exe` (CLI y servidor MCP) y `craft-anything-web.exe`. Las verificaciones declaradas en la model card se ejecutaron en Windows 11 x64 con los comandos `cargo +stable-x86_64-pc-windows-gnu metadata --no-deps` y `cargo +stable-x86_64-pc-windows-gnu build --release` para los tres crates (`craft-anything`, `craft-anything-cli`, `craft-anything-web`).

El componente de aprendizaje automatico es un modelo de embeddings textuales de terceros, `all-MiniLM-L6-v2`, incluido con el proposito de ejecutarse en CPU. El resto de la pila son motores de analisis de aplicaciones: adb 37.0.1, Apktool 3.0.3, JADX 1.5.6, Vineflower 1.12.0, una version compacta de Rizin 0.9.1 y Frida 17.24.3 con Python 3.14 y frida-tools. Ghidra, JDK, Chromium y mitmproxy son dependencias externas opcionales que se localizan en el sistema. Hidra y YARA-X no estan integrados en la version 0.6.1 y tampoco se incluyen en el archivo.

## Capacidades

- Analisis de ejecutables y aplicaciones: despliegue de herramientas de decompilacion y desensamblado (JADX, Apktool, Vineflower, Rizin) sobre binarios y paquetes Android.
- Analisis dinamico con Frida: localizacion de dispositivos mediante `frida-devices-find` (la verificacion publicada detecta 3 dispositivos) y ejecucion de instrumentacion.
- Interfaz grafica con 323 herramientas disponibles desde la aplicacion de escritorio.
- Modo CLI y servidor MCP: los comandos `--deep capabilities`, `--deep frida-devices-find` y `--format json` permiten integrar la aplicacion en flujos programaticos.
- Interoperabilidad MCP: el subcomando `mcp` expone las herramientas a clientes compatibles con Model Context Protocol.
- Generacion de embeddings de texto en CPU con `all-MiniLM-L6-v2` para tareas de busqueda y similitud semantica internas.
- Ejecucion portable sin cuenta ni conexion a la nube: configuracion, registros y motores se guardan en `CraftAnythingData` junto al ejecutable (modo `portable.txt`).

## Casos de uso

- Auditoria de paquetes Android: descompilar un APK con Apktool y JADX para revisar permisos, componentes exportados y manifiesto, con la ventaja de que todo el analisis ocurre en local sin subir el binario a servicios externos.
- Ingenieria inversa de aplicaciones de escritorio o moviles: desensamblado de clases y metodos con Vineflower y Rizin desde la interfaz o la CLI, util para investigacion de seguridad y cumplimiento.
- Analisis dinamico en dispositivos de prueba: deteccion de dispositivos conectados por Frida y trazado de llamadas en tiempo de ejecucion para estudiar el comportamiento real de una aplicacion en un entorno controlado.
- Automatizacion en pipelines de seguridad: invocar `craft-anything-cli.exe --deep capabilities --format json` desde scripts para obtener un inventario JSON de motores disponibles y decidir que comprobaciones ejecutar.
- Integracion con agentes mediante MCP: exponer las 323 herramientas al servidor MCP para que un asistente de codigo o un agente de analisis pueda lanzar comprobaciones de forma programatica y correlacionar resultados.
- Busqueda semantica en informes de analisis: usar los embeddings de `all-MiniLM-L6-v2` en CPU para indexar hallazgos y recuperar informes similares sin depender de servicios externos.
- Evaluacion de software en maquinas aisladas: la build portable en ZIP con sumas SHA-256 permite desplegar la herramienta en estaciones sin acceso a Internet y verificar la integridad del binario antes de ejecutarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas verificaciones documentadas son comprobaciones funcionales de la build: `R-over.exe --version` devuelve `craft-anything 0.6.1`; `craft-anything-cli.exe --deep capabilities --format json` confirma la deteccion de los motores adb, jadx, apktool, frida, rizin y vineflower; y `craft-anything-cli.exe --deep frida-devices-find --format json` devuelve 3 dispositivos.

## Requisitos de hardware

- VRAM: no aplica. El unico componente de inferencia es un modelo de embeddings pensado para CPU (`all-MiniLM-L6-v2`).
- GPU: no se especifica ninguna GPU recomendada ni requerida.
- CPU y memoria: no disponibles; la model card no publica minimos de CPU ni de RAM.
- Almacenamiento: el repositorio ocupa 1,2 GB; el archivo ZIP incluye los binarios, las licencias, los motores portables y los pesos de embeddings.
- Sistema operativo: Windows x64 (verificado en Windows 11 x64). No se declara soporte para Linux ni macOS.
- Despliegue: distribucion portable en ZIP, sin instalador, con configuracion y motores en `CraftAnythingData` junto al ejecutable. Opciones de ejecucion: interfaz grafica (`R-over.exe`), CLI (`craft-anything-cli.exe`) y servidor web (`craft-anything-web.exe`).
- Latencia y throughput: no disponibles.
- Dependencias externas opcionales presentes en el sistema: Ghidra, JDK, Chromium y mitmproxy.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje publicable como ficha de pesos, sino una aplicacion de escritorio empaquetada, por lo que no existe una categoria de modelos comparables con parametros, contexto o benchmarks equiparables. Como referencia interna, el unico modelo de pesos incluido es `all-MiniLM-L6-v2`, un modelo de embeddings de terceros de proposito general sobre el que esta ficha no documenta datos propios.

| Criterio | R-over 0.6.1 | Modelo de embeddings incluido (`all-MiniLM-L6-v2`) | Alternativas de la misma categoria |
|---|---|---|---|
| Naturaleza | Aplicacion de escritorio (Rust/GUI) | Modelo de embeddings de texto | No disponible |
| Licencia | MIT | No documentada en la model card | No disponible |
| Idiomas | ru, en | No documentado | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Plataforma | Windows x64 | CPU | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no debe evaluarse como LLM ni asignarsele capacidades de razonamiento, generacion de codigo o tool calling propias de un modelo de lenguaje. Los tags y la descripcion apuntan a una aplicacion de analisis de software.
- Plataforma limitada: solo Windows x64; no hay builds para Linux ni macOS.
- Cobertura linguistica reducida: la interfaz y la documentacion se declaran en ruso e ingles; no se anuncia castellano.
- Herramientas no integradas: Hidra y YARA-X no estan conectados en el codigo de la 0.6.1 ni incluidos en el archivo, por lo que no deben presuponerse capacidades de deteccion de reglas YARA o de analisis con Hidra.
- Dependencias opcionales: Ghidra, JDK, Chromium y mitmproxy deben existir en el sistema; sin ellos algunas funciones no estaran disponibles.
- Verificacion de integridad imprescindible: el paquete se distribuye como ZIP ejecutable; la model card exige comprobar las sumas SHA-256 con `SHA256SUMS.txt` antes de ejecutar los .exe.
- Frida y adb implican instrumentacion de dispositivos y aplicaciones: su uso debe limitarse a equipos y software propios o con autorizacion explicita.
- Actividad del repositorio muy baja: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni historial de versiones en la informacion disponible; conviene tratar la build como no auditada por terceros.
- Licencia: MIT en la raiz, con componentes heredados de Craft Anything bajo MIT OR Apache-2.0; deben conservarse `LICENSE-MIT`, `LICENSE-APACHE` y `NOTICE` en cualquier redistribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Salawat84/LSRE
- Proyecto base Craft Anything: https://github.com/storytold/craft-anything
- Documentacion de egui (interfaz grafica): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible
