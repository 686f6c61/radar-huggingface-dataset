# Snapkitty/sovereign-harness

## Resumen

`Snapkitty/sovereign-harness` es un repositorio publicado en Hugging Face por el usuario Snapkitty que, segun su model card, no contiene un modelo de lenguaje entrenado sino un punto de entrada unificado ("harness") para un stack de herramientas de IA soberana denominado SnapKitty. El repositorio empaqueta scripts de instalacion para macOS, Linux, WSL, Windows e iOS, una interfaz web que funciona en el navegador y una CLI (`sk`) que orquesta diez repositorios del mismo autor.

El componente de generacion de texto no es propio: el instalador descarga Nemotron a traves de Ollama como backend local, con WebLLM como alternativa en el navegador. El resto del stack incluye piezas heterogeneas como un compilador XML, una puerta de identidad en Prolog, un kernel constitucional, un gate de corpus en Datalog, un asistente de demostraciones en Lean, un modelo de lenguaje Kneser-Ney y una cadena de integridad WORM con SHA-256.

Por su naturaleza, no es comparable a un modelo fundacional: no se publican pesos, arquitectura, numero de parametros ni contexto. Su relevancia es limitada y circunscrita al ecosistema del autor; se documenta aqui como ficha tecnica del artefacto tal como aparece en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un harness de instalacion y orquestacion, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (con licencia comercial propietaria opcional de Snapkitty Collective LLC) |
| Formato de pesos | no disponible (no se publican pesos; el backend LLM es Nemotron via Ollama o WebLLM) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El artefacto es un conjunto de scripts y modulos JavaScript que configuran un entorno local: el instalador comprueba Node.js, Git y Ollama, clona e instala `snapkitty-shell`, descarga Nemotron mediante Ollama en segundo plano y abre la interfaz web. La interfaz se compone de modulos como `src/plasma_gate.mjs` (siete principios, ocho prohibiciones y ERE-5), `src/worm.mjs` (cadena WORM con SHA-256 sobre localStorage) y `src/quantum.mjs` (entropia ANU QRNG con respaldo CSPRNG).

No se documenta ningun proceso de entrenamiento, dataset, numero de tokens, RLHF, DPO ni innovacion de inferencia. El stack referenciado incluye diez repositorios auxiliares (`sovereign-xml-compiler`, `claudes-harness`, `snapkitty-nemotron-harness`, `sovereign-transformer`, `lean-llm-starter`, `systemic-intelligence`, `pocketlearn`, `sovlm`, `sovereign-forge`, `cartographer-agent`), pero sus detalles tecnicos no se describen en la informacion disponible.

## Capacidades

- Instalacion automatizada multiplataforma mediante scripts de shell y PowerShell.
- Interfaz web que funciona en el navegador y queda operativa sin conexion tras la primera carga.
- CLI `sk` con subcomandos como `sk help`, `sk run git.status` y `sk worm`.
- Registro de integridad tipo WORM con hashes SHA-256 almacenados en localStorage.
- Generacion de texto delegada a Nemotron via Ollama en local, con WebLLM como respaldo en navegador.
- Generacion de entropia cuantica mediante ANU QRNG con respaldo CSPRNG.
- Orquestacion de un stack de diez repositorios auxiliares del mismo autor.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni soporte multilingue del propio artefacto.

## Casos de uso

- Puesta en marcha de un entorno local de LLM: el script de instalacion comprueba dependencias, descarga Nemotron via Ollama y abre la interfaz, lo que reduce la configuracion manual en equipos de desarrollo.
- Prototipado de interfaces de chat sin servidor: la UI web funciona en el navegador tras la primera carga, adecuada para demos en entornos con conectividad intermitente.
- Auditoria de integridad de registros: la cadena WORM con SHA-256 en localStorage permite verificar que una secuencia de eventos no se ha alterado en un contexto de pruebas.
- Automatizacion de tareas de desarrollo via CLI: `sk run git.status` y comandos similares permiten lanzar operaciones desde una unica interfaz de linea de comandos.
- Evaluacion de stacks de IA "soberana": util para investigadores que quieran inspeccionar el diseno de un stack que combina Prolog, Datalog, Lean y un LLM local.
- Experimentacion con entropia cuantica en aplicaciones web: el modulo `quantum.mjs` con ANU QRNG y respaldo CSPRNG sirve para prototipos que requieran fuentes de aleatoriedad.
- Despliegue en iOS/iPadOS: la instalacion mediante Safari y "Add to Home Screen" o Swift Playgrounds permite probar la interfaz en dispositivos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el harness; depende del modelo Nemotron que se descargue via Ollama, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Ollama (backend local), WebLLM (respaldo en navegador), scripts de instalacion para macOS, Linux, WSL, Windows PowerShell e iOS.
- Latencia y throughput estimados: no disponible.
- Dependencias de software: Node.js, Git y Ollama.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje y no se identifican alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No se publican pesos, arquitectura ni datos de entrenamiento: no es posible evaluar calidad, sesgos ni rendimiento del componente de generacion de texto.
- El backend LLM (Nemotron via Ollama) tiene sus propias limitaciones, no documentadas en esta ficha.
- La licencia AGPL-3.0 impone obligaciones de compartir codigo fuente y de red; el uso comercial propietario requiere una licencia aparte de Snapkitty Collective LLC.
- El instalador ejecuta scripts remotos via `curl | bash` e `iwr | iex`, lo que introduce riesgo de seguridad si no se audita el contenido antes de ejecutarlo.
- El almacenamiento de la cadena WORM en localStorage del navegador es local al cliente y no constituye una garantia de integridad frente a un atacante con acceso al dispositivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- No se documentan idiomas soportados ni cobertura multilingue.
- La fecha de creacion (2026-09-03) y actualizacion (2026-10-07) aparecen en el futuro respecto a la fecha habitual de consulta; conviene verificar la consistencia de los metadatos.
- No hay evidencia de benchmarks, evaluaciones independientes ni revision por pares.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-harness
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-harness
- GitHub Pages: https://snapkittywest.github.io/sovereign-harness/
- Instalacion iOS: https://snapkittywest.github.io/sovereign-harness/install-ios.html
- snapkitty-shell: https://github.com/SNAPKITTYWEST/snapkitty-shell
- DNA Visualizer: https://snapkittywest.github.io/dna-visualizer/
- Git Command Center: https://snapkittywest.github.io/git-command-center/
- Contacto para licencia comercial: A.parr@belespritdaccord.uk
