# Snapkitty/grisp-shadow-fleet

## Resumen

SnapKitty Grisp Shadow Fleet, publicado bajo el identificador `Snapkitty/grisp-shadow-fleet`, no es un modelo de lenguaje en el sentido convencional: es una simulación de vida 3D persistente que se ejecuta en el navegador, construida sobre Three.js y un motor de simulación determinista denominado UniverseCore. El autor, Snapkitty, lo distribuye a través de Hugging Face con la etiqueta `license:other` y una licencia propia llamada sovereign-source-license. El repositorio no contiene pesos de red neuronal, tokenizador ni configuración de transformers; su pipeline no está declarado.

El contenido del repositorio describe una estación orbital llamada Sovereign Station con 30 salas en 6 cubiertas, una economía funcional de 8 materias primas, 50 personajes no jugables con biografías canónicas, 12 agentes de IA con autoridad acotada y un libro mayor WORM basado en SHA-256 que sella cada evento social, comercio y misión. La simulación incluye paseos EVA por el casco, una nave pilotable y una luna, Nacre, donde aterrizar y explorar un asentamiento.

La relevancia de esta ficha es acotada: se trata de un artefacto de software interactivo, no de un modelo fundacional. No hay arquitectura de transformer, parámetros, contexto ni cuantizaciones que reportar. Cualquier evaluación como modelo de IA debe partir de esa premisa, y los apartados siguientes lo reflejan indicando "no disponible" donde no existe dato técnico verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; simulación 3D determinista sobre Three.js y UniverseCore |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la interfaz y el contenido canónico están en inglés) |
| Licencia | sovereign-source-license (etiquetada como `license:other`) |
| Formato de pesos | no disponible; el repositorio contiene código y activos de simulación, no safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio describe una pila de tres capas: Three.js como renderizador 3D completo (geometría de la estación, espacio orbital, región planetaria y personajes animados); UniverseCore como motor de simulación determinista con 13 subsistemas, bucle de tick de paso fijo y guardado/carga con checksum; y una cadena WORM de SHA-256 como libro mayor de solo anexado donde se sellan los eventos sociales de los NPC, comercios, misiones y acciones de construcción. Los NPC operan con un sistema de comportamiento por capas: necesidades que decaen según rasgos de personalidad OCEAN, horarios que avanzan por minuto de mundo y eventos sociales sellados en una cadena WORM por personaje.

No se documenta ningún proceso de entrenamiento: no hay número de tokens, composición de dataset, RLHF, DPO ni innovaciones de inferencia como decodificación especulativa o atención lineal. Los "agentes" (BOB, CARTO, ENKI, SENTINEL, FORGE, FLUX, NOVA, LEDGE y otros hasta 12) son custodios de dominio con autoridad acotada y comportamiento de reserva ante fallo, pero la model card no especifica si están respaldados por un LLM, por reglas deterministas o por una combinación de ambos. Esa ausencia es un dato relevante para cualquier evaluación técnica.

## Capacidades

- Simulación 3D interactiva en el navegador con control en primera persona (WASD y ratón).
- Navegación por 30 salas funcionales en 6 cubiertas, con puertas, ascensor y puntos de interacción nombrados por sala.
- Diálogo con 50 NPC canónicos, cada uno con biografía, personalidad, horario, memorias y pesos de reacción.
- Interacción con 12 agentes de IA de dominio con autoridad delimitada y auditoría de tareas fuera de alcance.
- Economía viva con 8 materias primas (agua, nutrientes, oxígeno, aleación, medicina, combustible, circuitos, artefactos) y precios que se mueven con el comercio.
- Ciclo de esclusa, paseo EVA por el casco, embarque en la nave SKV Meridian, desatraque, vuelo y aterrizaje en la luna Nacre.
- Construcción de talleres mediante entrega de materiales y trabajo en proyecto.
- Consola de desarrollo accesible con la tecla de acento grave y comando `help`.
- Persistencia determinista con sellado WORM de eventos y guardado con checksum.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso genérico, visión por computador, audio ni modo de pensamiento.

## Casos de uso

- Prototipado de mundos persistentes en el navegador: el repositorio sirve como referencia de arquitectura para combinar renderizado Three.js con un motor determinista de tick fijo y guardado verificable.
- Demostración de libros mayores de auditoría: la cadena WORM de SHA-256 aplicada a eventos de NPC, comercio y misiones es un ejemplo concreto de trazabilidad inmutable para sistemas multiagente.
- Diseño de agentes con autoridad acotada: los 12 custodios con permisos delimitados y auditoría de rechazos ilustran un patrón de gobierno de agentes aplicable a entornos empresariales.
- Simulación económica para docencia: el mercado con 8 materias primas, producción y consumo por hora de juego permite experimentar con dinámicas de oferta y demanda en un entorno controlado.
- Investigación sobre comportamiento de NPC: el sistema de necesidades OCEAN, horarios y memorias por personaje ofrece un banco de pruebas para estudiar coherencia de personalidad a lo largo del tiempo.
- Experiencias interactivas narrativas: la secuencia estación, esclusa, EVA, nave y luna demuestra un flujo de juego completo que puede reutilizarse como base para productos de ocio o formación.
- Evaluación de rendimiento web 3D: la geometría de estación, espacio orbital y región planetaria con streaming por proximidad es un caso práctico para medir carga y memoria en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos de modelo que cargar en GPU.
- GPU recomendadas: no disponible; el requisito real es un navegador con aceleración WebGL funcional.
- Compatibilidad con GPU de consumo: depende de la escena 3D y del navegador, no de memoria de modelo; no se publican cifras de rendimiento.
- Opciones de despliegue: servidor estático para los activos web (la demo se sirve en GitHub Pages) o ejecución local del bundle; no procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el motor declara un bucle de tick de paso fijo, pero no se publican valores de milisegundos por tick ni de fotogramas por segundo.

## Comparativa con modelos similares

| Criterio | Grisp Shadow Fleet | Modelo de lenguaje típico (referencia) | Motor de juego web típico (referencia) |
|---|---|---|---|
| Naturaleza | Simulación 3D determinista con agentes | Red neuronal con pesos | Aplicación interactiva |
| Parámetros | no disponible | Del orden de miles de millones | no aplica |
| Contexto | no disponible | Decenas de miles de tokens | no aplica |
| Licencia | sovereign-source-license | Apache 2.0, MIT u otras | Variable |
| Disponibilidad | Repositorio en Hugging Face y demo en GitHub Pages | Pesos descargables | Código o binario |

No se identifican en la información proporcionada modelos comparables de la misma categoría; la comparativa anterior solo sitúa el artefacto frente a categorías genéricas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generación de texto, razonamiento, código ni matemáticas fuera de la lógica programada en la simulación.
- La model card no especifica si los 12 agentes están respaldados por un LLM; asumir capacidades generativas sería infundado.
- La licencia sovereign-source-license es propia y no estándar; antes de cualquier uso comercial debe revisarse el archivo LICENSE enlazado, porque las condiciones de redistribución y explotación no se detallan en la información disponible.
- Los idiomas soportados no están declarados; el contenido canónico y la interfaz están en inglés.
- No hay datos de sesgos, tasas de alucinación ni evaluaciones de calidad, al no existir un modelo generativo subyacente documentado.
- El determinismo y el sellado WORM dependen de la implementación de UniverseCore; no se publican garantías formales ni auditorías externas de la cadena SHA-256.
- El rendimiento en navegador puede degradarse en equipos sin aceleración gráfica adecuada; no se publican requisitos mínimos.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/grisp-shadow-fleet
- Demo en vivo: https://snapkittywest.github.io/grisp-shadow-fleet/
- Licencia: https://huggingface.co/Snapkitty/grisp-shadow-fleet/blob/main/LICENSE
