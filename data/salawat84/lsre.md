# Salawat84/LSRE

## Resumen

LSRE (local software reverse engineering) es una aplicacion de escritorio para Windows x64 orientada al analisis estatico y dinamico de programas, binarios y archivos, ejecutada integramente en local. No es un modelo de lenguaje: el repositorio de Hugging Face `Salawat84/LSRE` distribuye una aplicacion compilada en Rust (build 0.4.0) junto con su interfaz grafica, no pesos de red neuronal. El proyecto lo desarrolla el usuario Salawat84 (repositorio GitHub `SalawatKoz/LSRE`) y se publica bajo licencia MIT.

La aplicacion resuelve el triaje y la inspeccion de artefactos sospechosos o desconocidos sin enviar datos a la nube: identifica el formato por firma (PE/ELF/Mach-O, APK/JAR/DEX, PDF, archivos comprimidos), extrae secciones, importaciones, exportaciones, firmas y callbacks TLS, y ofrece desensamblado y descompilacion mediante Ghidra en modo Deep. Ademas integra instrumentacion dinamica con Frida, analisis de telefonos via adb, reglas YARA-X y parsers Kaitai para formatos concretos.

Es relevante en el contexto de analisis de malware y auditoria de software porque combina en un solo binario autocontenido herramientas que habitualmente requieren cadenas de scripts dispares. La model card declara 323 herramientas integradas, aunque parte de ellas dependen de binarios externos instalados por el usuario (Ghidra, adb, JADX, Apktool, Frida, GDB/LLDB, mitmproxy, binwalk, unblob). El tamano del repositorio es de 0,1 GB y el artefacto principal es un archivo autoextraible de 7-Zip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (aplicacion de escritorio; no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | ru, en (interfaz y documentacion) |
| Licencia | MIT (interfaz basada en Craft Anything, MIT OR Apache-2.0) |
| Formato de pesos | no disponible (distribucion como ejecutable `lsre.exe` y archivo SFX `LSRE-0.4.0-windows-x64-sfx.exe`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: LSRE no es un modelo entrenado, sino una aplicacion nativa. El motor esta escrito en Rust y la interfaz grafica se construye sobre Craft Anything, un fork de UI con licencia MIT OR Apache-2.0 que usa egui y egui_kittest para pruebas de comportamiento. El binario `lsre.exe` solo importa 42 funciones de DLL del sistema Windows (`kernel32`, `user32`, `dwrite`, `dxgi`, `ole32`, `bcrypt`, `wintrust`, `ws2_32`, entre otras), sin dependencias de VC++ Redistributable, .NET, Java, Python ni Node.

La aplicacion incluye un componente de IA opcional: el chip "Pi" actua como supervisor de sesion y puede consultar una instancia local de Ollama en `127.0.0.1:11434`, o bien conectarse a proveedores externos (Gemini, OpenRouter) o a cualquier servidor con API compatible con OpenAI (LM Studio, Unsloth, DSH). No se documenta ningun modelo propio entrenado; el componente de IA es un cliente de modelos de terceros. La memoria local del analisis se almacena en SQLite con FTS5 y embeddings, y el grafo de relaciones se persiste en disco.

## Capacidades

- Triaje por firma de binarios PE, ELF y Mach-O, paquetes APK, JAR y DEX, documentos PDF y archivos comprimidos.
- Extraccion de secciones, importaciones con nombres, exportaciones, PDB, firma digital, cabecera Rich, callbacks TLS y overlay.
- Desensamblado y descompilacion mediante Ghidra en modo Deep, con grafo de llamadas, cadenas y referencias cruzadas (xrefs) y cache de proyectos.
- Instrumentacion dinamica con Frida: enumeracion de procesos y modulos, inyeccion de scripts en el proceso objetivo y soporte de adb para dispositivos Android.
- Deteccion con reglas YARA-X personalizadas y parsers Kaitai para png, sqlite3, gzip y pcap.
- Conversion de YAML a JSON sin ejecucion de etiquetas.
- Memoria local de hallazgos con busqueda FTS5, embeddings y grafo de relaciones.
- Flujo de proyecto guiado: descomposicion, construccion, verificacion y refinamiento con evidencias en cada paso.
- Integracion como servidor MCP para Claude Code, Gemini CLI, Codex, Cursor, VS Code y DSH mediante `craft-anything-cli.exe`.
- Interfaz en ruso e ingles; editor de maquetas FigCraft integrado para diseno de prototipos.

## Casos de uso

- Triaje rapido de muestras sospechosas: el analista arrastra un binario o archivo y obtiene en segundos el formato, las importaciones, la firma y los callbacks TLS, lo que permite clasificar la muestra antes de abrir herramientas mas pesadas.
- Analisis estatico de malware con Ghidra: el modo Deep lanza el desensamblador y descompilador sobre el binario, genera grafo de llamadas y cachea el proyecto para revisiones posteriores, todo sin salir de la interfaz.
- Analisis dinamico en Windows: mediante Frida se enumeran procesos y modulos, se inyecta un script en el proceso objetivo y se observa el comportamiento en ejecucion, util para confirmar hallazgos estaticos.
- Analisis de aplicaciones Android: con adb y las herramientas JADX y Apktool conectadas, el flujo permite inspeccionar APK, DEX y manifiestos, y ejecutar instrumentacion en el dispositivo.
- Auditoria de documentos y archivos comprimidos: los parsers Kaitai y el triaje por firma permiten inspeccionar PDF, png, sqlite3, gzip y pcap, y detectar contenido embebido u overlay.
- Deteccion con reglas propias: un equipo de respuesta a incidentes puede cargar reglas YARA-X y ejecutarlas sobre las muestras recogidas, manteniendo los datos en local.
- Integracion en flujos de agentes de codificacion: el binario CLI expone LSRE como servidor MCP, de modo que Claude Code, Cursor o VS Code pueden invocar las herramientas de analisis como parte de un pipeline automatizado.
- Gestion de conocimiento de analisis: la memoria local con FTS5 y embeddings permite buscar hallazgos previos, relacionar muestras y reutilizar conclusiones entre sesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta resultados de la bateria de pruebas del propio proyecto sobre Windows 11 x64 con Rust stable:

| Prueba | Resultado |
|---|---|
| `cargo check --workspace --all-targets` | 0 errores |
| `cargo build --release` | Finished |
| `cargo test -p craft-anything-ui-egui --test smoke` | 108 passed, 0 failed |
| `cargo test -p craft-anything-ui-egui --lib` | 111 passed, 1 ignored |
| `cargo test -p craft-anything-ai --lib` | 540 passed, 1 ignored |
| `lsre.exe --version` | craft-anything 0.4.0 |

## Requisitos de hardware

- Sistema operativo: Windows 10/11 x64 exclusivamente; no se distribuyen builds para Linux ni macOS.
- VRAM: no aplica para el nucleo de la aplicacion; con GPU se usa aceleracion grafica del renderizado, y sin GPU se puede forzar el renderizado por software con la variable `CRAFT_ANYTHING_RENDERER=software`.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU compatible con DXGI en Windows 11 deberia servir para el renderizado de la interfaz.
- Cabe en GPU de consumo: si, aunque el requisito real es de CPU y memoria del sistema; el repositorio ocupa 0,1 GB y el binario importa solo DLL del sistema.
- Despliegue: aplicacion de escritorio autocontenida; no requiere contenedores ni servidores de inferencia. Para el componente de IA opcional, se necesita Ollama en `127.0.0.1:11434` o un endpoint compatible con la API de OpenAI.
- Dependencias externas opcionales: JDK 21 y Ghidra para el modo Deep (la aplicacion puede descargarlos y verificar su suma de control), adb, JADX, Apktool, Frida, GDB/LLDB, mitmproxy, binwalk y unblob.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. LSRE no es un modelo de lenguaje y no se han proporcionado alternativas comparables en la informacion. Como referencia cualitativa del ecosistema de analisis local, podrian citarse suites como Ghidra, Cutter o Binary Ninja, pero no se dispone de datos de rendimiento del proyecto frente a ellas en la documentacion facilitada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni razonamiento propio; cualquier capacidad de ese tipo depende de proveedores externos configurados por el usuario.
- Plataforma unica: solo Windows 10/11 x64; no hay builds para Linux ni macOS.
- Funciones incompletas en esta version: las pestanas "Predproekt" y "Fabrika" no estan incluidas en la build 0.4.0.
- Pi sin Ollama funciona en modo reducido: solo contadores, registro y deteccion de repeticiones.
- Los motores externos (Ghidra, adb, JADX, Apktool, Frida, GDB/LLDB, mitmproxy, binwalk, unblob) no se incluyen en el archivo y debe instalarlos el usuario; `doctor` solo informa de lo que se ha detectado.
- El repositorio de Hugging Face no contiene pesos ni model card en el sentido habitual, por lo que las busquedas y filtros de la plataforma pueden clasificarlo de forma enganosa.
- Al ser una herramienta de analisis de software potencialmente malicioso, su uso debe limitarse a entornos controlados y con autorizacion; la ejecucion de muestras con Frida o adb conlleva riesgo para el sistema anfitrion.
- Licencia MIT para el codigo propio; la interfaz hereda MIT OR Apache-2.0 de Craft Anything, con textos completos en `LICENSE-MIT`, `LICENSE-APACHE` y `NOTICE`. No se documentan restricciones adicionales para uso comercial.
- No se han publicado resultados de benchmarks ni evaluaciones independientes de la aplicacion en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Salawat84/LSRE
- Repositorio GitHub: https://github.com/SalawatKoz/LSRE
- Release v0.4.0: https://github.com/SalawatKoz/LSRE/releases/tag/v0.4.0
- Proyecto base de la interfaz (Craft Anything): https://github.com/storytold/craft-anything
