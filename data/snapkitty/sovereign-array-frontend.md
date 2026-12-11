# Snapkitty/sovereign-array-frontend

## Resumen

El repositorio `Snapkitty/sovereign-array-frontend` no contiene un modelo de lenguaje entrenado, sino el front-end web de un proyecto denominado Sovereign Array Language, un lenguaje de arrays con especificación formal en Lean 4, kernel en C++20 y una implementación de referencia en JavaScript que se ejecuta en el navegador. El autor es Snapkitty (Ahmad Ali Parr) y el repositorio fuente original es `github.com/SNAPKITTYWEST/sovereign-array-frontend`. La model card lo etiqueta como `text-generation` y `custom`, pero el contenido descrito es un playground estático de HTML, CSS y JavaScript sin paso de compilación.

El proyecto plantea una semántica denotacional en la que un array se define como una función dependiente `Array I α = I → α`, con operaciones como `pmap₂` (Π-map), `broadcast` (pullback a lo largo de una proyección `π : J → I`), `softmax` (normalización como Π-map) y `nand_attention` (atención extraída a partir de la puerta NAND). Se presenta como una capa de vista sobre un sustrato formal verificado en Lean 4, con la afirmación de que no quedan `sorry` en las pruebas.

Es relevante únicamente como artefacto de ingeniería de software y experimentación con lenguajes de arrays y verificación formal, no como modelo de IA. No se han publicado pesos, datos de entrenamiento, benchmarks ni métricas de rendimiento en la información disponible, por lo que todas las filas de especificaciones de modelo quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un front-end HTML/CSS/JS; no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (según metadatos de Hugging Face) |
| Licencia | sovereign-source-license (Sovereign Source License v2.0, enlazada en el repositorio) |
| Formato de pesos | no disponible (no hay pesos; el contenido es código fuente JS/HTML/CSS) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento descrito. El proyecto se organiza en tres capas: una especificación en Lean 4 que modela arrays como funciones dependientes `Fin n → α` y demuestra propiedades como `broadcast_is_pullback` y `softmax_is_pmap` con `lake build`; un kernel en C++20 que implementa `Array<T>`, `pmap2`, `broadcast`, `softmax` y `nand_attention`, compilado con CMake y validado con `sovarr_test` (11 de 11 comprobaciones); y el front-end de este repositorio, que reproduce la misma semántica denotacional en el navegador mediante módulos ES.

La innovación técnica declarada es la identificación entre la semántica de arrays y una porción de la teoría de tipos dependientes, con la fusión de operaciones entendida como fusión de Π-maps (sin bucles en la denotación). El autor enumera explícitamente una lista de "conflaciones fatales" que el proyecto evita: no equiparar la sustitución `O(1)` de pruebas con un procedimiento de decisión `O(1)`, no usar Abjad o raíz digital como aritmética universal y no afirmar que la univalencia sustituye a SIMD sin un compilador intermedio (Lean → C → LLVM → SIMD). No se especifican volúmenes de datos, composición de datasets ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Ejecución en navegador de una implementación de referencia de operaciones de array (`SOVArray`, `broadcast`, `softmax`, `nand`) mediante módulos ES.
- Playground interactivo servido como sitio estático con `python -m http.server`, sin paso de compilación.
- Composición de kernels (`pmap₂`, `broadcast`, `softmax`, `nand_attention`) con fusión de Π-maps.
- Verificación formal asociada en Lean 4 con pruebas sin `sorry` declaradas.
- Kernel C++20 con suite de pruebas propia (11/11).
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponibles; no es un modelo generativo.

## Casos de uso

- Docencia de teoría de tipos dependientes: el playground permite manipular arrays como funciones `I → α` y observar la correspondencia con la especificación Lean 4, útil en cursos de verificación formal.
- Prototipado de kernels de array en el navegador: desarrolladores que quieran validar la semántica de `broadcast` o `softmax` antes de portar el código al kernel C++20 pueden usar la implementación JS como referencia.
- Demostración de propiedades algebraicas: la identificación de `broadcast` con un pullback y de `softmax` con un Π-map sirve como material para charlas o artículos sobre semántica denotacional.
- Integración en pipelines de documentación técnica: al ser HTML/CSS/JS estático, puede alojarse en cualquier servidor estático o CDN junto con la guía de uso en SVG.
- Base para experimentos de compilación Lean → C → LLVM → SIMD: el repositorio documenta esa ruta como la vía correcta para obtener rendimiento SIMD, por lo que sirve de punto de partida para quien quiera explorar esa cadena.
- Evaluación de licencias source-available: equipos jurídicos o de compliance pueden usar el proyecto como caso de estudio de la Sovereign Source License v2.0 antes de adoptar componentes del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada es la suite de pruebas del kernel C++20, con 11 de 11 comprobaciones superadas, que no constituye una evaluación de rendimiento.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos ni inferencia neuronal.
- GPU: no se requiere GPU; el front-end se ejecuta en cualquier navegador moderno con soporte de módulos ES.
- CPU: cualquier procesador capaz de ejecutar un navegador actual; el kernel C++20 requiere un compilador compatible con C++20 y CMake.
- Despliegue: servidor estático simple (`python -m http.server 8080`) o cualquier CDN; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría, dado que el artefacto no es un modelo de lenguaje sino un front-end para un lenguaje de arrays verificado.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto ni dispone de pesos, tokenizador o ventana de contexto; las etiquetas `text-generation` y `custom` de Hugging Face no se corresponden con el contenido descrito.
- La model card incluye afirmaciones no verificables de forma independiente, como "zero-sorry" o "11/11 passing", que solo pueden comprobarse ejecutando `lake build` y `sovarr_test` en los repositorios enlazados.
- El repositorio depende de otros dos repositorios (`sovereign-array` para la especificación Lean 4 y el kernel C++20) enlazados con rutas relativas; su disponibilidad y estado no se detallan.
- La licencia Sovereign Source License v2.0 es de tipo source-available, no una licencia de código abierto aprobada por la OSI; deben revisarse sus términos antes de cualquier uso comercial o redistribución.
- El único idioma declarado es inglés (`en`), y la documentación y la guía de uso están en ese idioma.
- No hay información sobre sesgos, alucinación o riesgos de producción porque no hay modelo generativo; cualquier evaluación en esos términos carece de sentido para este artefacto.
- El número de descargas y likes es cero en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/sovereign-array-frontend
- Repositorio fuente en GitHub: https://github.com/SNAPKITTYWEST/sovereign-array-frontend
- Licencia: https://huggingface.co/Snapkitty/sovereign-array-frontend/blob/main/LICENSE
- Repositorio de especificación y kernel (referenciado como `../sovereign-array`): no disponible como URL absoluta en la información proporcionada
- Guía de uso (SVG): `assets/usage.svg` dentro del repositorio, sin URL absoluta disponible
