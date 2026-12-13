# StefanoMancuso88/ISPOG_0.9.1

## Resumen

ISPOG (Is it Playable on Guitar?) es una herramienta de software, no un modelo de lenguaje, desarrollada por Stefano Mancuso y publicada en Hugging Face bajo el identificador `StefanoMancuso88/ISPOG_0.9.1`. Su función es analizar partituras en formato MusicXML y determinar si son interpretables en guitarra, asignando a cada nota una cuerda, un traste y un dedo de la mano izquierda, y coloreando las cabezas de nota según el resultado: verde para lo interpretable, naranja para lo difícil, rojo para lo imposible, púrpura para unísonos reatacados y negro para lo no analizado.

La herramienta está orientada a la informática musical, la musicología computacional y la composición asistida por ordenador. Lee archivos `.musicxml`, `.xml` y `.mxl` procedentes de cualquier programa de notación (MuseScore, Sibelius, Finale, Dorico, Guitar Pro), admite partituras multiparte y genera como salida la partitura coloreada junto con un informe de interpretabilidad en texto plano.

Es relevante en el contexto de la composición asistida porque resuelve un problema específico y costoso de automatizar: la digitación global de una parte guitarrística, eligiendo posiciones sobre el conjunto de la parte y no acorde a acorde, y gestionando notas simultáneas y notas mantenidas. La versión 0.9.1 es la primera alfa pública; la versión estable es la 1.0.0, con una beta 1.0.1 en pruebas, y desde la 1.0 existe un plugin para MuseScore Studio 4.6 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herramienta de análisis musical determinista, no es una red neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (la interfaz y la documentación están en inglés) |
| Licencia | GNU GPL v3.0 o posterior |
| Formato de pesos | no disponible (se distribuyen ejecutables y código fuente, no pesos: `.exe` para Windows, `.zip` para macOS arm64 y x86_64, `.zip` para plugin de MuseScore) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Entrada | MusicXML (`.musicxml`, `.xml`) y MusicXML comprimido (`.mxl`) |
| Salida | MusicXML coloreado (partitura completa o un archivo por parte) e informe `<nombre>_report.txt` |
| Afinaciones predefinidas | Standard, Drop D, Open G, From score (si el MusicXML aporta la afinación), Custom |
| Configuración | Afinación por parte (cuerda 1 primero, p. ej. `E4 B3 G3 D3 A2 E2`) y número de trastes |
| Plataformas | Windows 10/11; macOS Apple Silicon (M1 y posteriores); macOS Intel; plugin MuseScore Studio 4.6+ |
| Tamaño del repositorio | 0,4 GB |
| Requiere Python | No (ejecutables autocontenidos generados con PyInstaller) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura de red neuronal ni sobre entrenamiento, porque ISPOG no es un modelo entrenado: es un analizador algorítmico de partituras. La model card no documenta数据集 de entrenamiento, número de tokens, ni fases de RLHF o DPO, y estos conceptos no son aplicables.

El núcleo funcional descrito consiste en un motor de búsqueda de posiciones de cuerda y traste para cada nota, que resuelve simultáneamente las notas que suenan a la vez y las notas mantenidas, y que optimiza la digitación sobre la parte completa en lugar de acorde por acorde. Asigna a cada nota cuerda, traste y dedo de la mano izquierda, y conserva la asignación de las notas mantenidas. Incorpora reglas musicológicas explícitas: los unísonos entre voces se interpretan como una sola nota escrita dos veces salvo que la partitura los marque como dos (números de cuerda distintos, grafía distinta como E4/F♭4, o digitaciones distintas en ambas voces); las notas ocultas se ignoran; las notas no analizables (armónicos, microtonos, notas de aviso) se marcan en negro. La clasificación de dificultad incluye casos como cejilla con meñique, extensiones amplias y dedos cruzados.

La implementación se distribuye como aplicación de escritorio (Windows y macOS), versión web y plugin para MuseScore Studio. Los ejecutables se generan desde el repositorio de GitHub mediante su flujo de publicación y cada uno pasa `ISPOG --self-test` antes de publicarse. No hay innovaciones de decodificación especulativa, atención lineal ni técnicas de inferencia neuronal, al no tratarse de un modelo generativo.

## Capacidades

- Análisis de interpretabilidad guitarrística de partituras MusicXML, con asignación de cuerda, traste y dedo a cada nota.
- Coloreado de cabezas de nota según cinco categorías: interpretable (verde), difícil (naranja), imposible (rojo), interpretable solo como una nota por unísono reatacado mientras otra voz mantiene la nota (púrpura) y no analizado (negro).
- Digitación global de la parte, no acorde a acorde, con conservación de la digitación de notas mantenidas.
- Gestión de notas simultáneas y mantenidas, incluyendo la resolución de unísonos entre voces.
- Soporte de partituras multiparte, con detección automática de las partes de guitarra y posibilidad de analizar otras partes con la afinación indicada.
- Configuración de afinación por parte mediante presets (Standard, Drop D, Open G, From score, Custom) o afinación escrita manualmente, y ajuste del número de trastes.
- Generación de informe de problemas en orden de partitura, con motivo y digitación más cercana para cada punto problemático.
- Exportación de la partitura coloreada completa o separada por partes, con opción de añadir etiquetas a la partitura.
- Integración con MuseScore Studio 4.6+ mediante plugin, con análisis de la partitura completa o de compases seleccionados, selección de las notas de un problema en la partitura, borrado de colores y deshacer.
- Versión web sin instalación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Composición asistida para guitarra: un compositor escribe la parte en MuseScore o Dorico y ejecuta ISPOG para detectar pasajes imposibles o incómodos antes de entregar la partitura al intérprete, con la lista de problemas ordenada por compás y la digitación alternativa más cercana.
- Revisión editorial de partituras: una editorial analiza lotes de archivos MusicXML de su catálogo para identificar digitaciones problemáticas o notas mal escritas, y adjunta el informe `_report.txt` como anexo técnico de revisión.
- Investigación en musicología computacional: análisis sistemático de corpus de obras para guitarra con el fin de cuantificar la dificultad de digitación, comparar estilos o estudiar los límites históricos del instrumento, citando la versión concreta usada (la model card recomienda citar la 1.0.0 y conserva versiones anteriores en `archive/` para referencias).
- Docencia de guitarra: el profesor analiza los ejercicios o transcripciones de sus alumnos y usa el coloreado y el informe para señalar qué pasajes requieren cambio de posición, extensión amplia o cejilla con meñique.
- Transcripción y adaptación de obras: al trasladar una obra de otro instrumento a guitarra, se ajusta la afinación (Drop D, Open G, Custom) y el número de trastes para comprobar qué versión de la transcripción es viable, comparando resultados entre configuraciones.
- Verificación en flujos de notación dentro de MuseScore: el plugin permite analizar la partitura abierta sin exportar, seleccionar los compases problemáticos y revisar el resultado con deshacer, lo que encaja en un flujo de trabajo iterativo de edición.
- Preparación de materiales para intérpretes: generación de partituras coloreadas por parte (un archivo por parte) para ensayos, con etiquetas que indican la digitación propuesta.
- Analítica de catálogo y herramientas de terceros: al estar bajo GPL v3.0, el código puede integrarse en pipelines propios de procesamiento de MusicXML para validación automática de bibliotecas de partituras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas comparativas (precisión de digitación, tasa de falsos positivos de imposibilidad, tiempos de análisis) ni comparaciones cuantitativas con otras herramientas.

## Requisitos de hardware

- No requiere GPU: es una aplicación de escritorio y una herramienta web de análisis simbólico, no un modelo neuronal.
- Windows 10/11: ejecutable `.exe` sin instalación; no requiere Python.
- macOS Apple Silicon (M1 y posteriores): `ISPOG-<version>-macos-arm64.zip`, se descomprime y se mueve `ISPOG.app` a Aplicaciones.
- macOS Intel: `ISPOG-<version>-macos-x86_64.zip`.
- MuseScore Studio 4.6 o superior para el plugin; se descomprime en `Documents/MuseScore4/Plugins` y se activa desde Home → Plugins.
- Versión web en `https://ispog.onrender.com`, sin descarga; en el servidor gratuito el primer análisis tras una pausa puede tardar hasta un minuto.
- No se documentan latencia ni throughput de análisis. El plugin ofrece análisis de compases seleccionados como opción más rápida en partituras grandes.
- Los ejecutables no están firmados digitalmente: Windows SmartScreen y macOS Gatekeeper exigen una confirmación adicional en el primer arranque.
- El escáner de Hugging Face (Protect AI) puede marcar los `.zip` de macOS como no seguros; según la model card es un falso positivo por el empaquetado de PyInstaller, y se recomienda verificar el SHA-256 publicado en la página del archivo.

## Comparativa con modelos similares

No se dispone de información sobre herramientas comparables en la documentación proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de encuadre, se trata de una utilidad de dominio específico (análisis de digitación guitarrística sobre MusicXML) dentro del ecosistema de notación, no de un modelo de lenguaje; los criterios habituales de comparación (parámetros, contexto, benchmarks) no son aplicables.

| Criterio | ISPOG 0.9.1 | Alternativas |
|---|---|---|
| Tipo | Analizador simbólico de MusicXML | No disponible en la información proporcionada |
| Licencia | GPL v3.0 o posterior | No disponible |
| Plataformas | Windows, macOS, web, plugin MuseScore | No disponible |
| Entrada | MusicXML / MXL multiparte | No disponible |
| Salida | MusicXML coloreado + informe de texto | No disponible |

## Limitaciones y advertencias

- La versión 0.9.1 es la primera alfa pública; la model card recomienda usar la 1.0.0 estable para trabajo y citas. La 0.9.1 se moverá a `archive/0.9.1/` con la próxima versión estable.
- No analiza armónicos, microtonos ni notas de aviso: se marcan en negro como no analizados.
- El plugin de MuseScore no lee los números de cuerda ni las digitaciones escritas en las notas, ni el capo. Tampoco está claro que la aplicación de escritorio los use; la model card solo documenta la configuración de afinación y trastes.
- La detección de unísonos entre voces depende de heurísticas (números de cuerda, grafía, digitaciones); partituras con notación ambigua pueden producir clasificaciones púrpura incorrectas.
- Las notas ocultas se ignoran, lo que puede alterar el resultado en partituras con voces ocultas.
- La interfaz y la documentación están en inglés; no se declaran idiomas soportados en los metadatos de Hugging Face.
- Los ejecutables no están firmados digitalmente y el escáner de Hugging Face puede marcarlos como no seguros; conviene verificar el SHA-256 antes de ejecutarlos.
- La licencia GPL v3.0 o posterior impone obligaciones de copyleft si se integra o redistribuye el software en productos derivados; es compatible con uso comercial, pero exige liberar el código derivado bajo los mismos términos.
- La versión web se ejecuta en un servidor gratuito, con latencia inicial de hasta un minuto tras una pausa.
- No se han publicado benchmarks ni métricas de precisión, por lo que no hay evidencia cuantitativa de fiabilidad más allá del `--self-test` incluido en los ejecutables.
- El repositorio registra 0 descargas y 0 likes, sin comunidad ni validación externa documentada.

## Enlaces

- Hugging Face: https://huggingface.co/StefanoMancuso88/ISPOG_0.9.1
- Repositorio GitHub (código fuente, changelog, bug tracker): https://github.com/StefanoMancuso/ISPOG
- Changelog: https://github.com/StefanoMancuso/ISPOG/blob/main/CHANGELOG.md
- README del plugin de MuseScore: https://github.com/StefanoMancuso/ISPOG/blob/main/musescore/README.md
- Licencia: https://github.com/StefanoMancuso/ISPOG/blob/main/LICENSE
- Avisos de terceros: https://github.com/StefanoMancuso/ISPOG/blob/main/THIRD_PARTY_NOTICES.md
- Versión web: https://ispog.onrender.com
- Cita: Crecchi, Niccolò, y Stefano Mancuso. "Dealing with a Guitar's Historical Limit through Computer-Assisted Composition." En *Sounding the Posthuman: Proceedings of the 25th Colloquium on Music Informatics*.
