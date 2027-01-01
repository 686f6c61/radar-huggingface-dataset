# stanisaur/clasp-qt-source

## Resumen

`stanisaur/clasp-qt-source` no es un modelo de inteligencia artificial: es un repositorio de Hugging Face que distribuye el codigo fuente de Qt 6.11.1 y los archivos de reenlazado (relinking) necesarios para cumplir con la GNU Lesser General Public License version 3 en las aplicaciones moviles CLASP, desarrolladas por Fortune and Providence Ltd. La propia model card lo declara de forma explicita: "This is not a machine learning model."

El contenido se divide en dos bloques: un archivo ZIP con el codigo fuente sin modificar de Qt 6.11.1, cuatro parches propios para la compilacion en iPhone e instrucciones para compilar Qt en iPhone y Android; y un ZIP por cada version publicada en la App Store con los archivos objeto compilados, las bibliotecas Qt empleadas y las instrucciones para reenlazar la aplicacion con una version propia de Qt.

Su relevancia es puramente juridica y de cumplimiento: la LGPL v3 obliga a permitir que el usuario sustituya la biblioteca cubierta y depure esa sustitucion. El repositorio existe para satisfacer esa obligacion con Qt, mientras que la aplicacion CLASP en si no es de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (no es un modelo de IA; es un paquete de codigo fuente y archivos de reenlazado) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles |
| Licencia | Otra (`other`); el contenido de Qt se distribuye bajo GNU LGPL v3 (o las licencias indicadas en su fuente) |
| Formato de pesos | No aplica; el repositorio contiene archivos ZIP (`Qt-6.11.1-phone-source.zip` y `CLASP-<version>-ios-<build>-relink.zip`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado. El repositorio empaqueta el codigo fuente de Qt 6.11.1 tal cual lo publica su proyecto original, junto con cuatro parches propios del autor para la compilacion en iPhone, y archivos objeto de compilaciones concretas de la aplicacion CLASP.

La parte tecnica relevante es el flujo de reenlazado: para cada version de App Store se incluyen los archivos objeto del build, las bibliotecas Qt que utiliza y las instrucciones para enlazarlas con una version propia de Qt e instalar el resultado en un iPhone. El numero de version y de build de la aplicacion aparece en los ajustes de la propia app. Para la version Android, el autor indica que se soliciten los archivos de reenlazado por correo a support@fortuneandprovidence.co.uk indicando el numero de build, y se envian sin coste.

## Capacidades

- Distribucion del codigo fuente de Qt 6.11.1 sin modificar para las aplicaciones moviles CLASP.
- Cuatro parches propios para la compilacion de Qt en iPhone.
- Instrucciones de compilacion de Qt para iPhone y Android, con un `README.md` dentro del ZIP como punto de partida.
- Textos completos de las licencias LGPL v3 y GPL v3.
- Archivos objeto compilados y bibliotecas Qt de cada release de App Store, junto con instrucciones de reenlazado e instalacion en iPhone.
- Habilitacion del derecho a realizar ingenieria inversa sobre la aplicacion para depurar la sustitucion de Qt.
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Cumplimiento de la LGPL v3 en una aplicacion iOS propietaria: el desarrollador publica el codigo fuente de Qt y los archivos objeto para permitir la sustitucion de la biblioteca, tal como exige la licencia.
- Auditoria de una version concreta de Qt desplegada en produccion: a partir del numero de build visible en los ajustes de la app se localiza el ZIP de reenlazado correspondiente y se identifican las bibliotecas Qt exactas que contiene.
- Parcheo de seguridad de Qt en una app ya publicada: el usuario compila su propia version de Qt 6.11.1 con una correccion aplicada y reenlaza los archivos objeto proporcionados para probar esa sustitucion en un iPhone.
- Compilacion cruzada de Qt para iOS y Android: las instrucciones incluidas y los cuatro parches del autor sirven como base para reproducir el entorno de compilacion movil.
- Evaluacion de la trazabilidad de terceros en una app: el repositorio muestra de forma verificable que version de Qt y que parches se usan, lo que facilita revisiones de licencias en procesos de due diligence.
- Depuracion de una sustitucion de biblioteca: al permitirse la ingenieria inversa sobre la app para depurar el cambio de Qt, el equipo puede aislar si un fallo proviene de su compilacion de Qt o del codigo propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo de IA y no aplica ninguna metrica de evaluacion de modelos.

## Requisitos de hardware

- No aplica la estimacion de VRAM: no hay inferencia de un modelo.
- Para compilar Qt 6.11.1 en iPhone y Android se necesita un entorno de desarrollo movil (macOS con Xcode para iOS y el Android SDK/NDK para Android); no se especifican versiones minimas en la informacion disponible.
- El repositorio ocupa 0,2 GB, por lo que su almacenamiento es trivial en cualquier equipo.
- No hay GPU recomendadas ni opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, ya que no existe inferencia asociada.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible: no hay modelos de IA comparables porque el repositorio no es un modelo. Como referencia de categoria, la alternativa funcional seria el repositorio de codigo fuente oficial de Qt, que cumple la misma obligacion de publicacion de fuentes que el archivo `Qt-6.11.1-phone-source.zip` de este repositorio, pero sin los parches para iPhone ni los archivos de reenlazado especificos de CLASP.

## Limitaciones y advertencias

- No es un modelo de IA: la model card lo indica explicitamente y no debe tratarse como tal en pipelines de inferencia ni en catalogos de modelos.
- La aplicacion CLASP no es de codigo abierto; los archivos objeto se incluyen unicamente para permitir el reenlazado con una version modificada de Qt, conforme a la LGPL.
- El repositorio no cubre la version Android mediante descarga directa: los archivos de reenlazado deben solicitarse por correo electronico al autor.
- La licencia figura como `other`; cualquier reutilizacion del contenido de Qt queda sujeta a la LGPL v3 o a las licencias indicadas en su codigo fuente, no a una licencia permisiva.
- No se declaran idiomas soportados ni metadatos de pipeline, y el repositorio no registra descargas, lo que reduce la trazabilidad de su uso.
- El repositorio se creo y actualizo en diciembre de 2026; no hay informacion sobre mantenimiento futuro ni sobre versiones que se vayan publicando.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stanisaur/clasp-qt-source
- Contacto del autor para los archivos de reenlazado de Android: support@fortuneandprovidence.co.uk
