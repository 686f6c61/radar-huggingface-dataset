# Raphy0218/YouTube-Video-Downloader

## Resumen

YouTube Video Downloader es una aplicación de escritorio para Windows, acompañada de extensiones para Chrome y Firefox, destinada a gestionar y descargar contenido multimedia de YouTube sobre el que el usuario tenga derechos de uso. No se trata de un modelo de inteligencia artificial ni de pesos entrenados: el repositorio de Hugging Face (0,1 GB, sin descargas ni likes en el momento de la consulta) se utiliza como canal de distribución de los binarios empaquetados de la versión 1.2.1, y el código fuente se aloja en GitHub bajo licencia GPL-3.0-or-later.

El proyecto está diseñado por Raphy0218 y Muse AI, y creado por Muse AI. Su propuesta diferencial es la integración navegador–escritorio: las extensiones permiten enviar un vídeo desde el navegador a la aplicación de escritorio con un solo clic, que luego se encarga de la cola de descargas, la agrupación por canal o lista de reproducción y la gestión de cookies de cuenta para uso local. La interfaz está traducida a 48 idiomas con detección automática del idioma del sistema.

La relevancia de la ficha es acotada: no hay arquitectura, parámetros, contexto ni capacidades de lenguaje que evaluar. Lo que sí interesa a un desarrollador es el estado de empaquetado (Rust, Windows, extensiones de navegador), la madurez de la release 1.2.1 y las limitaciones declaradas de renderizado multilingüe, que condicionan su uso en entornos con idiomas de escritura compleja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion de escritorio (Rust) con extensiones de navegador; no es un modelo de IA |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | 48 idiomas de interfaz con deteccion automatica del idioma del sistema |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | No aplica; se distribuyen archivos ZIP con la aplicacion de Windows y las extensiones de Chrome y Firefox |

## Arquitectura y entrenamiento

No existe una arquitectura de red neuronal ni un proceso de entrenamiento que describir. El proyecto es una aplicación de escritorio escrita en Rust para Windows, con un motor de interfaz propio y extensiones para Chrome y Firefox que actúan como puente hacia la aplicación local. El repositorio de Hugging Face actúa únicamente como espejo de distribución de los artefactos de la versión 1.2.1: `YouTube-Video-Downloader-Windows-Github-v1.2.1.zip`, `YouTube-Video-Downloader-Chrome-Github-v1.2.1.zip` y `YouTube-Video-Downloader-Firefox-Github-v1.2.1.zip`.

La evolución reciente se centra en la interfaz y en la gestión de descargas. La versión 1.2.0 introdujo un rediseño de la GUI con barra lateral categorizada, insignias de recuento, pantalla de descargas basada en tarjetas, barra de acciones fija inferior y cambio de tema claro/oscuro. La versión 1.1.2 añadió inicio de sesión mediante cookies para uso local, descarga de listas de reproducción con adquisición periódica, agrupación en carpetas por canal y por lista, soporte de Shorts y directos, reintento anónimo automático y una corrección de rendimiento para colas grandes. La versión 1.2.1 no añade funcionalidades: corrige el renderizado de texto multilingüe, con prioridad de fuentes por idioma de visualización, reordenación de derecha a izquierda y unión de letras árabes en la capa de visualización para árabe, urdu, persa, pastún y hebreo; se verificaron mediante capturas las 48 lenguas en las pantallas de ajustes y descargas.

## Capacidades

- Descarga de vídeo y audio de YouTube sobre contenido para el que el usuario tenga derechos.
- Gestión de colas de descarga con corrección de rendimiento específica para colas grandes.
- Descarga de listas de reproducción y adquisición periódica de las mismas.
- Agrupación automática en carpetas por canal y por lista de reproducción.
- Soporte de YouTube Shorts y de transmisiones en directo.
- Inicio de sesión mediante cookies de cuenta, restringido a uso local.
- Reintento anónimo automático ante fallos de descarga.
- Extensión de Chrome y extensión de Firefox para envío de un solo clic del vídeo al escritorio.
- Interfaz en 48 idiomas con detección automática del idioma del sistema y cambio de tema claro/oscuro.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.

## Casos de uso

- Archivo de material propio: un creador que publica sus propios vídeos puede descargar su catálogo completo agrupado por canal, aprovechando la agrupación automática en carpetas y la adquisición periódica de listas de reproducción para mantener copias locales actualizadas.
- Descarga puntual desde el navegador: un usuario que localiza un vídeo con licencia de reutilización envía la URL a la aplicación con un clic desde la extensión de Chrome o Firefox, evitando copiar y pegar enlaces entre ventanas.
- Gestión de material formativo interno: un equipo de formación que publica cursos en listas de reproducción privadas usa el inicio de sesión por cookies para descargar el material al que tiene acceso y organizarlo por lista en el disco local.
- Captura de emisiones en directo para revisión posterior: el soporte de Live permite grabar una emisión propia y almacenarla localmente, con el reintento anónimo automático cubriendo cortes puntuales de conexión.
- Revisión de Shorts: el soporte específico de Shorts permite recopilar formatos cortos de un canal propio en una carpeta dedicada sin descargar el resto del catálogo.
- Flujo de trabajo en escritorio Windows con interfaz localizada: equipos en entornos multilingües (por ejemplo, con usuarios en ruso, griego, árabe o chino) pueden usar la aplicación en su idioma del sistema gracias a la detección automática y a las correcciones de la versión 1.2.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de lenguaje, no aplican métricas como MMLU, HumanEval o GSM8K. La model card únicamente reporta la corrección de una mejora de rendimiento para colas de descarga grandes en la versión 1.1.2, sin cifras concretas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, no es un modelo de IA y no requiere GPU.
- GPU recomendadas: no aplica.
- Equipo objetivo: escritorio con Windows, según la model card y la etiqueta `windows` del repositorio. No se especifican versiones mínimas de Windows ni de arquitectura de CPU.
- Extensiones: Chrome y Firefox en las versiones empaquetadas para la release 1.2.1.
- Opciones de despliegue: instalación local a partir del ZIP de Windows y carga de las extensiones en el navegador. No procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El tamaño de los artefactos empaquetados no se detalla; el repositorio completo ocupa 0,1 GB.
- Almacenamiento: adicional al de la aplicación, el necesario para los vídeos descargados, que depende por completo del contenido y de la resolución elegida.

## Comparativa con modelos similares

| Proyecto | Categoria | Licencia | Distribucion | Notas |
|---|---|---|---|---|
| YouTube Video Downloader (Raphy0218) | Descargador de escritorio con extensiones | GPL-3.0-or-later | Windows, Chrome, Firefox | 48 idiomas de interfaz, cookies locales, Shorts y Live, agrupacion por canal y lista |
| yt-dlp | Descargador por linea de comandos | Unlicense | Multiplataforma | Sin interfaz grafica ni extensiones; muy amplio en sitios soportados |
| Otras aplicaciones GUI de descarga | Descargador de escritorio | Variable | Multiplataforma | No disponible en la informacion proporcionada |

La comparación con modelos de IA no tiene sentido en este caso: la ficha describe una aplicación. Frente a yt-dlp, la diferencia principal es la experiencia de escritorio (interfaz gráfica, extensiones de navegador, cola visual), no la cobertura de protocolos ni de sitios, que la model card no detalla.

## Limitaciones y advertencias

- No es un modelo de lenguaje: cualquier expectativa de inferencia, contexto o parámetros carece de sentido en este repositorio.
- Repositorio sin tracción verificable: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia pública sobre su uso en producción.
- Licencia GPL-3.0-or-later: es copyleft, por lo que la redistribución o la integración en productos derivados obliga a liberar el código fuente bajo la misma licencia. Conviene revisarlo antes de un uso comercial o corporativo.
- Limitación declarada de renderizado: el motor de interfaz no soporta shaping OpenType complejo, de modo que las conjunciones y la posición de marcas vocálicas en idiomas índicos, tailandés y birmano se simplifican, y el diseño permanece alineado a la izquierda en idiomas de derecha a izquierda.
- El inicio de sesión por cookies está indicado para uso local; su uso en entornos compartidos o automatizados puede entrar en conflicto con los términos de servicio de la plataforma de origen.
- La aplicación está orientada a contenido sobre el que el usuario tenga derechos; el propio autor lo indica de forma explícita. El uso para descargar material protegido sin autorización queda fuera del ámbito previsto y puede vulnerar derechos de autor.
- No se documentan requisitos mínimos de sistema, político de actualizaciones ni firma de los binarios.
- La ficha no dispone de datos sobre seguridad, telemetría ni tratamiento de las cookies almacenadas.

## Enlaces

- Hugging Face: https://huggingface.co/Raphy0218/YouTube-Video-Downloader
- Código fuente en GitHub: https://github.com/Raphy0218/YouTube-Video-Downloader
