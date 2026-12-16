# omne-earth/matumi

## Resumen

matumi es un paquete de artefactos compilados para navegador publicado por omne-earth bajo el identificador `omne-earth/matumi`. No es un modelo de lenguaje en el sentido habitual, sino un conjunto de ficheros que carga una pagina web para ejecutar un agente de mundo abierto: nucleos WebAssembly con su codigo JavaScript de pegamento, modelos de voz y reconocimiento de habla con sus runtimes, y avatares en glTF. El repositorio ocupa 0,4 GB y esta etiquetado con los tags webassembly, text-to-speech, speech-recognition, 3d y license:other.

Su relevancia practica radica en que demuestra un patron de despliegue completamente en cliente: sintesis de voz con Kokoro en int8, reconocimiento de voz con Parakeet Realtime EOU 120M en int8, renderizado con three.js sobre WebGPU y WebGL2 compilado a Rust, y modelado solido, terreno y naturaleza como modulos WebAssembly independientes. La pagina que consume estos ficheros y la logica de orquestacion residen en el repositorio matumi, no en este repositorio de artefactos.

Al tratarse de un contenedor de binarios y pesos ya compilados, las metricas tipicas de una ficha de modelo (parametros totales, longitud de contexto, benchmarks) no estan declaradas en la informacion disponible. Los datos tecnicos que si constan son los modelos subyacentes concretos, sus cuantizaciones y la licencia individual de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo unico: paquete de nucleos WebAssembly (Rust) y modelos de voz y reconocimiento de habla con sus runtimes |
| Parametros totales | No disponible como cifra agregada; el componente de reconocimiento de habla es Parakeet Realtime EOU 120M (120 millones de parametros) y la voz es Kokoro-82M |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 para los modelos de voz (Kokoro) y de reconocimiento de habla (Parakeet Realtime EOU 120M) |
| Idiomas soportados | No disponible |
| Licencia | Mixta, componente a componente: MIT y Apache-2.0 (threers), GPL-3.0-or-later (sculta), MIT (rootcause), Apache-2.0 (pesos de Kokoro), GPL-3.0 (espeak-ng), licencia de NVIDIA para Parakeet Realtime EOU 120M, MIT (avatares Rocketbox) y la licencia que indique el repositorio matumi para `cores/matumi` |
| Formato de pesos | WebAssembly con glue JavaScript para los nucleos; manifiestos JSON con tamano y SHA-256 para los modelos; glTF para los avatares |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de forma unitaria, sino un ensamblaje de piezas heterogeneas. Los nucleos son codigo Rust compilado a WebAssembly: `cores/matumi` implementa el motor del mundo, el cerebro del agente y los calculos de la pagina junto con su shim; `cores/threers` es el renderizador, three.js sobre WebGPU y WebGL2 escrito en Rust; `cores/sculta` aporta modelado solido para los objetos que el agente construye; y `cores/rootcause` cubre terreno y naturaleza, es decir, tierras, agua, cielos y vegetacion.

Los componentes de percepcion y comunicacion son modelos preentrenados de terceros empaquetados para ejecucion en navegador. En `models/mouth` reside la voz: pesos de Kokoro en int8, su nucleo de texto, el fonemizador espeak-ng y el runtime. En `models/ear` reside el oido: Parakeet Realtime EOU 120M en int8, su nucleo de dictado y su runtime. Los avatares son ficheros glTF procedentes de Rocketbox. No se documentan en la informacion disponible datos de entrenamiento, volumen de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, porque los modelos subyacentes se consumen tal cual y su entrenamiento corresponde a sus autores originales.

La innovacion destacable es de empaquetado y despliegue, no de arquitectura de red: cada nucleo incluye un fichero `SHA256SUMS` con los hashes de sus ficheros, y los manifiestos `mouth.json` y `ear.json` listan tamano y SHA-256 de cada pieza. El autor recomienda fijar un commit del repositorio al cargar desde el, de modo que los ficheros con los que se publico una pagina no cambien por debajo.

## Capacidades

- Sintesis de texto a voz en el navegador mediante Kokoro en int8, con fonemizacion previa a traves de espeak-ng.
- Reconocimiento de voz en tiempo real con deteccion de fin de turno (EOU) mediante Parakeet Realtime EOU 120M en int8.
- Renderizado 3D en cliente con three.js sobre WebGPU y WebGL2, compilado desde Rust a WebAssembly.
- Modelado solido para la creacion de objetos dentro del mundo.
- Simulacion de terreno y naturaleza: tierras, agua, cielos y vegetacion.
- Motor de mundo y logica de agente (el cerebro y los calculos de la pagina) en el nucleo `cores/matumi`.
- Avatares 3D en formato glTF procedentes de Rocketbox.
- Ejecucion integra en el navegador sin dependencia de servidor de inferencia, al estar todos los componentes compilados a WebAssembly o empaquetados con su runtime.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, tool calling ni agentes multi-paso fuera del comportamiento propio del agente matumi, que reside en su repositorio y no se describe aqui.

## Casos de uso

- Agente conversacional con voz en una pagina web: el paquete aporta el oido (Parakeet Realtime EOU 120M en int8) y la boca (Kokoro en int8) junto con sus runtimes, de modo que una pagina puede mantener un dialogo hablado sin enviar audio a un servidor, lo que reduce latencia y coste de infraestructura.
- Dictado y entrada por voz en formularios o interfaces web: el componente de reconocimiento con deteccion de fin de turno permite cerrar la captura de una frase cuando el usuario deja de hablar, sin pulsar un boton.
- Lectura en voz alta de contenido dinamico: Kokoro con fonemizador espeak-ng permite narrar texto generado en cliente, util para accesibilidad o para guias interactivas.
- Mundos 3D interactivos en el navegador: el renderizador threers sobre WebGPU y WebGL2, junto con rootcause para terreno y naturaleza, habilita escenas de mundo abierto sin plugin ni instalacion.
- Construccion de objetos dentro de la escena: el modulo sculta de modelado solido permite que el agente o el usuario creen geometria en tiempo de ejecucion, por ejemplo para un editor o un juego de construccion.
- Avatares personalizados: los glTF de Rocketbox se cargan directamente en la escena, lo que sirve para prototipos de presencia digital o simulaciones con personajes.
- Distribucion reproducible de un agente web: los `SHA256SUMS` por nucleo y los manifiestos con tamano y hash de `mouth.json` y `ear.json` permiten fijar un commit y verificar que los binarios servidos son exactamente los de una release, util en auditorias de cadena de suministro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de evaluacion de los modelos subyacentes ni metricas de latencia o throughput; para Kokoro-82M y Parakeet Realtime EOU 120M habria que consultar las model cards de sus autores originales.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual, ya que la inferencia ocurre en el navegador del cliente. El repositorio completo ocupa 0,4 GB en disco, y los modelos de voz y reconocimiento estan cuantizados a int8, lo que reduce la huella en memoria del dispositivo del usuario.
- GPU: el renderizado requiere un navegador con soporte de WebGPU o, en su defecto, WebGL2. No se especifican modelos de GPU concretos en la informacion disponible.
- GPU de consumo: al ejecutarse en cliente, el requisito real es el soporte de WebGPU o WebGL2 del navegador y del sistema operativo del usuario, no una GPU de datacenter.
- Opciones de despliegue: servido de ficheros estaticos (WebAssembly, JavaScript, JSON, glTF) desde un CDN o servidor web, fijando un commit del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de despliegue.
- Latencia y throughput: no disponibles. La cuantizacion int8 de ambos modelos y la ejecucion local en el navegador son los unicos indicios de rendimiento que constan.

## Comparativa con modelos similares

No disponible. matumi no es un modelo unico sino un paquete de artefactos de despliegue, por lo que no existe una categoria de comparacion directa. Como referencia de sus componentes, se pueden consultar las model cards originales de Kokoro-82M (hexgrad) y de Parakeet Realtime EOU 120M (NVIDIA), que son los modelos que el paquete empaqueta.

## Limitaciones y advertencias

- Licencia mixta y no trivial: cada componente conserva su propia licencia, con presencia de GPL-3.0-or-later en sculta y GPL-3.0 en espeak-ng, lo que impone obligaciones de copyleft sobre esas piezas y su distribucion. Los pesos de Parakeet se rigen por la licencia de NVIDIA, no por una licencia permisiva generica.
- La licencia de `cores/matumi` no se detalla en este repositorio: remite a lo que indique el repositorio matumi, por lo que hay que verificarla antes de un uso comercial.
- Al ser un contenedor de binarios precompilados, la auditabilidad del codigo depende de los repositorios de origen enlazados; los nucleos GPL tienen sus fuentes publicadas y disponibles bajo peticion.
- Dependencia fuerte del navegador: el renderizado exige WebGPU o WebGL2, de modo que entornos sin esos soportes quedan fuera.
- El comportamiento del agente (el cerebro y la logica de la pagina) no esta documentado en esta model card; sin el repositorio matumi no se puede evaluar su calidad, sus sesgos ni su robustez.
- No se declaran idiomas soportados, por lo que no se puede afirmar cobertura multilingue de la voz ni del reconocimiento.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible, al no haber benchmarks ni descripcion del comportamiento del agente.
- El autor advierte explicitamente de fijar un commit al cargar desde el repositorio, ya que de lo contrario los ficheros podrian cambiar bajo una pagina ya publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omne-earth/matumi
- Licencia y README del paquete: https://huggingface.co/omne-earth/matumi/blob/main/README.md
- Renderizador threers: https://github.com/eugenehp/threers
- Modelado solido sculta: https://github.com/wrong-nebula/sculta
- Terreno y naturaleza rootcause: https://github.com/wrong-nebula/rootcause
- Pesos de Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Fonemizador espeak-ng: https://github.com/espeak-ng/espeak-ng
- Avatares Rocketbox: https://github.com/microsoft/Microsoft-Rocketbox
- Repositorio matumi (fuente de la pagina y de `cores/matumi`): no disponible como URL en la informacion proporcionada
- Model card de Parakeet Realtime EOU 120M (NVIDIA): no disponible como URL en la informacion proporcionada
