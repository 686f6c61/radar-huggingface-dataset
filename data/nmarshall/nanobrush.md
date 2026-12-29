# nmarshall/nanobrush

## Resumen

Nanobrush no es un modelo de lenguaje ni una red neuronal: es un repositorio de Hugging Face publicado por el usuario nmarshall que contiene un proyecto de ingeniería de software en Rust y Bevy. Según su model card, su propósito es preservar las referencias originales de Microbrush (archivos, documentación y binarios históricos) y desarrollar un editor nativo para macOS y Linux con renderizado PBR y, opcionalmente, iluminación Solari.

El repositorio incluye librerías de formatos y geometría, una CLI de conversión y un editor experimental. Los flujos del editor y el renderizado por GPU se han probado en macOS con Metal; el soporte en tiempo de ejecución para Linux y la compatibilidad completa con las referencias siguen pendientes.

Su relevancia no está en el entrenamiento de IA, sino en la preservación de software y en la reimplementación nativa de una herramienta de modelado. El tamaño del repositorio en Hugging Face es de 0,0 GB, y los archivos grandes se gestionan mediante punteros Git LFS y Xet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (no es un modelo de IA; proyecto de software en Rust/Bevy) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles (documentación en inglés) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio Git con Git LFS y Xet para assets) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El proyecto se organiza como un espacio de trabajo de Rust con crates propios, entre ellos `crates/mb3-dat`, que implementa lectores y escritores acotados y sin dependencias para dos versiones recuperadas de archivos DAT. El editor se construye sobre Bevy, un motor de juego y renderizado en Rust, e incluye renderizado PBR y soporte opcional de iluminación Solari.

La parte de investigación del repositorio reproduce evidencias del convertidor gestionado de Microbrush mediante Mono e ILSpy, con 101 sondas controladas, y verifica la compatibilidad de rangos de bytes en 58 salidas DAT capturadas. Todo se orquesta con Nix, incluyendo hooks de pre-commit y pre-push que validan el almacenamiento y los filtros LFS/Xet.

## Capacidades

- Preservación de referencias originales de Microbrush: archivos ZIP sin modificar, documentación histórica, manifiestos, sumas de verificación e inventarios con hashes.
- Extracción segura y verificable de archivos: `unpack-references` comprueba hashes y CRC, rechaza miembros inseguros, escribe de forma atómica y no sobrescribe archivos modificados.
- Editor nativo experimental para macOS y Linux con renderizado PBR y luz Solari opcional.
- Modelado por parches y por rejilla, con tutoriales y documentación de flujos de importación, exportación y recuperación.
- CLI de conversión con reproducción del convertidor gestionado y 101 sondas controladas.
- Códec Rust para archivos DAT de dos versiones, con lectores y escritores acotados y pruebas de ida y vuelta byte a byte en 58 salidas capturadas.
- Inspección segura de archivos DAT mediante `inspect-mb3dat`.
- Mapas de fuentes estáticos respaldados por Xet y regenerables mediante `map-references`.
- Gestión de compilaciones temporales mediante scripts de limpieza con comprobaciones de seguridad.

## Casos de uso

- Preservación de software histórico: el repositorio conserva los ZIP originales, la documentación y los manifiestos con sumas SHA-256, lo que permite auditar y reproducir el contenido original sin ejecutar binarios antiguos.
- Reimplementación nativa de un editor de modelado: el editor en Rust/Bevy cubre creación, edición, guardado y reapertura de proyectos, con renderizado PBR e iluminación Solari opcional; resulta adecuado para equipos que quieren sustituir una herramienta heredada por código moderno.
- Conversión e interoperabilidad de formatos: la CLI y las librerías de formato permiten convertir entre el formato propietario y formatos abiertos, con pruebas de ida y vuelta para validar compatibilidad.
- Integración en flujos de trabajo de modelado por parches y rejillas: la documentación de modelado por parches y por rejilla y los atajos del editor sirven como referencia operativa para usuarios que migran desde Microbrush.
- Análisis forense de formatos binarios: `inspect-mb3dat` y `crates/mb3-dat` permiten inspeccionar y deserializar archivos DAT de dos versiones sin ejecutar el software original, útil para ingeniería inversa y verificación de contratos binarios.
- Migración de perfiles y plugins: la guía de migración de plugins facilita portar perfiles existentes de Microbrush al editor nativo.
- Auditoría de cadena de suministro de assets: los filtros LFS/Xet, los hooks y `assets-check` verifican que cada payload coincide con su puntero, lo que aporta trazabilidad en repositorios con binarios históricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no proporciona métricas de rendimiento del editor ni comparativas con otras herramientas de modelado; únicamente indica que el renderizado en GPU se ha probado en macOS Metal y que el entorno Linux está pendiente de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de IA).
- GPU recomendadas: no disponibles. El editor usa renderizado PBR con Bevy y se ha probado en macOS con Metal; no se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible. El model card solo menciona renderizado por GPU en macOS Metal.
- Opciones de despliegue: entorno de desarrollo con Nix (`nix develop`), compilación con Cargo y verificación con `nix build .#checks.aarch64-darwin.rust --no-link`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.
- Almacenamiento: los archivos grandes se transfieren mediante Git LFS y Xet; el repositorio en Hugging Face ocupa 0,0 GB porque los payloads no están hidratados por defecto.

## Comparativa con modelos similares

No disponible. Nanobrush no es un modelo de IA y no se han identificado en la información proporcionada proyectos comparables de preservación y reimplementación de Microbrush.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no es adecuado para generación de texto, razonamiento, código en el sentido de un LLM ni tareas de IA generativa.
- El estado de la plataforma Linux y la compatibilidad completa con las referencias originales siguen abiertos, según el propio model card.
- El editor es experimental; el conjunto de funcionalidades y la paridad con la referencia no están completos.
- La licencia no está disponible en Hugging Face; el model card indica que la preservación no concede una nueva licencia sobre el contenido original y que deben consultarse los términos registrados en el documento de hallazgos.
- La compatibilidad binaria verificada se limita a dos versiones DAT y a 58 salidas capturadas; no cubre todo el espacio de archivos posibles.
- Los binarios originales no se ejecutan en la configuración ni en la extracción, lo cual limita la validación frente al comportamiento real del software legado.
- Los archivos grandes requieren hidratación con `assets-fetch` y verificación con `assets-check`; desactivar los filtros LFS/Xet provoca pérdida de los payloads.
- La gestión de compilaciones temporales depende de firmas de caché de Cargo y bloqueos; ejecutar otras herramientas sin esos bloqueos puede interferir con la limpieza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nmarshall/nanobrush
- Lista de trabajo: `docs/TODO.md`
- Objetivos: `docs/GOALS.md`
- Hallazgos iniciales: `docs/FINDINGS.md`
- Matriz de cualificación de plataformas: `docs/PLATFORM_QUALIFICATION.md`
- Primer proyecto: `docs/FIRST_PROJECT.md`
- Flujos de archivo, importación, exportación y recuperación: `docs/FILE_WORKFLOWS.md`
- Modelado por parches: `docs/PATCH_MODELING.md`
- Modelado por rejilla: `docs/GRID_MODELING.md`
- Atajos del editor: `docs/EDITOR_SHORTCUTS.md`
- Migración de plugins: `docs/PLUGIN_MIGRATION.md`
- Validación del entorno: `docs/SETUP.md`
- Formatos: `docs/FORMATS.md`
- API del host: `docs/HOST_APIS.md`
- Plugins: `docs/PLUGINS.md`
- Dependencias: `docs/DEPENDENCIES.md`
- Registro de cobertura: `docs/parity.md`
- Investigación del convertidor: `docs/CONVERTER.md`
- Experimento E02: `docs/experiments/converter-2026-10-21.md`
- Contrato binario DAT: `docs/MB3_DAT.md`
- API, compatibilidad y límites del códec Rust DAT: `docs/RUST_DAT.md`
