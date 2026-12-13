# Snapkitty/gitworld

## Resumen

GitWorld es un proyecto publicado en Hugging Face bajo el identificador `Snapkitty/gitworld` que, a pesar de su alojamiento en la plataforma, no es un modelo de inteligencia artificial sino una aplicación web estática: un juego de navegador en el que un repositorio simulado (`SNAPKITTYWEST / pax-coder`) se representa como una ciudad ciberpunk recorrible. Los edificios y archivos simbolizan el código, los commits son eventos de construcción, las issues se convierten en misiones y los pull requests en puertas, con tres agentes de swarm como cuadrilla de obra. El desarrollo corre a cargo de Snapkitty (Snapkitty Collective LLC), según se desprende de la model card y del repositorio fuente en GitHub.

El artefacto no contiene pesos, tokenizador, configuración de arquitectura ni pipeline de inferencia: el tamaño del repositorio es de 0,0 GB y no se declara ningún pipeline. La build se genera con `npm test` y `npm run build`, sin backend, sin API en tiempo de ejecución y sin dependencias de CDN, y se sirve como sitio estático en GitHub Pages. El código fuente está escrito en TypeScript compatible con navegador (`src/main.ts`) para que el empaquetado sin dependencias lo copie directamente a `dist/main.js`.

Su relevancia, por tanto, no es la de un modelo de lenguaje sino la de una pieza de software de visualización de repositorios y un ejemplo de empaquetado estático de experiencias interactivas. Cualquier evaluación como modelo de IA debe concluir que la información disponible no permite caracterizarlo como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; aplicación web estática en TypeScript/JavaScript) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la interfaz del juego está en inglés según la model card) |
| Licencia | AGPL-3.0, con licencia comercial propietaria alternativa de Snapkitty Collective LLC |
| Formato de pesos | no disponible (artefacto de build estático: `dist/main.js`, `dist/index.html` y recursos de vídeo/imagen) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay transformer, MoE, SSM ni proceso de entrenamiento con tokens, RLHF o DPO. La arquitectura del proyecto es una aplicación de navegador sin backend ni API en tiempo de ejecución, construida con un pipeline de npm (`npm test`, `npm run build`) que copia `src/main.ts` a `dist/main.js` y empaqueta recursos locales: el vídeo de apertura `3099.mp4` y cuatro placas de escena de "Neon Reflections", depositados en `dist/phase2-unreal/ReferenceSource/`.

La lógica de juego se organiza en torno a distritos inspeccionables que representan partes del repositorio simulado, un terminal tipo teléfono y ocho herramientas equipables. La model card advierte que todos los valores del repositorio son simulados y están etiquetados como tales en la interfaz. No se documentan innovaciones de inferencia (decodificación especulativa, atención lineal, etc.) porque no hay inferencia implicada.

## Capacidades

- Ejecución de un juego de exploración en primera persona en el navegador con controles de teclado (WASD o flechas para caminar, Enter/E para inspeccionar el distrito más cercano, T para abrir el terminal, 1–8 para equipar herramientas, Esc para cerrar superposiciones).
- Soporte de controles táctiles (flechas en pantalla) para pantallas pequeñas.
- Visualización metafórica de un repositorio: edificios y archivos como código, commits como eventos de construcción, issues como misiones y pull requests como puertas.
- Presencia de tres agentes de swarm como cuadrilla de construcción dentro de la simulación.
- Funcionamiento completamente offline tras la build: sin backend, sin API en tiempo de ejecución y sin CDN.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión artificial, tool calling, function calling, razonamiento multi-paso ni capacidades multilingües propias de un modelo de lenguaje.

## Casos de uso

- Demostración educativa de visualización de repositorios: usar la ciudad como metáfora para explicar a nuevos contribuidores la relación entre archivos, commits, issues y pull requests de un proyecto real, sustituyendo el repositorio simulado por datos propios.
- Material de formación en desarrollo de software: recorrer los distritos para ilustrar el ciclo de vida de una contribución (issue como misión, pull request como puerta) en talleres o clases.
- Ejemplo de referencia para empaquetado estático sin dependencias: estudiar el pipeline `npm test` / `npm run build` y la copia directa de `src/main.ts` a `dist/main.js` como patrón para publicar aplicaciones en GitHub Pages sin backend.
- Prototipo de interfaz de exploración 3D para portales internos de ingeniería: reutilizar los controles y el sistema de inspección de distritos como base de un visor navegable de documentación técnica.
- Pieza de portafolio o demo de marca: desplegar el juego en GitHub Pages como escaparate de las capacidades de visualización interactiva de un estudio o colectivo.
- Base para experiencias interactivas con controles táctiles: adaptar el manejo con flechas en pantalla a quioscos o dispositivos móviles en eventos y ferias.
- Evaluación de licenciamiento dual: emplear el proyecto como caso práctico para comparar las obligaciones de la AGPL-3.0 (incluida la cláusula de uso en red) frente a la licencia comercial propietaria ofrecida por Snapkitty Collective LLC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni inferencia de modelo.
- GPU recomendadas: no aplica; el requisito es un navegador moderno con soporte de reproducción de vídeo y renderizado de la escena.
- Cabe en cualquier equipo de consumo capaz de ejecutar un navegador; no requiere GPU dedicada según la información disponible.
- Opciones de despliegue: servidor de archivos estático sobre el contenido de `dist/` (por ejemplo, GitHub Pages, tal como hace el proyecto), o apertura local de `dist/index.html` desde un visor de archivos estático.
- Latencia y throughput: no disponibles; dependen del navegador y del hardware del cliente, no del proyecto.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos de IA comparables, y el artefacto no es un modelo de lenguaje, por lo que una comparación por parámetros, contexto o rendimiento de inferencia carece de sentido.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no procesa lenguaje natural ni admite tool calling; cualquier uso esperado como modelo fundacional no está soportado.
- Todos los valores del repositorio mostrados en la interfaz son simulados y están etiquetados como tales; no deben interpretarse como datos reales del repositorio `SNAPKITTYWEST / pax-coder`.
- La licencia AGPL-3.0 impone obligaciones de compartición del código fuente, incluida la cláusula de uso en red; para uso comercial sin esas obligaciones es necesario adquirir la licencia propietaria de Snapkitty Collective LLC.
- El repositorio en Hugging Face tiene 0,0 GB y 0 descargas, sin pipeline declarado; no hay evidencia de mantenimiento activo más allá de la actualización registrada el 2026-10-07.
- La model card no declara idiomas soportados; la interfaz descrita está en inglés.
- No se documentan sesgos, riesgos de alucinación ni límites de contexto porque no hay modelo de lenguaje implicado; el riesgo principal es de confusión sobre la naturaleza del artefacto.
- Dependencia de recursos locales (vídeo de apertura y placas de escena) que deben copiarse correctamente durante la build; una build incompleta rompería la experiencia.
- El contacto para licencia comercial figura en la model card como una dirección de correo; verificar su vigencia antes de iniciar cualquier trámite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/gitworld
- Repositorio fuente en GitHub: https://github.com/SNAPKITTYWEST/gitworld
- Juego en GitHub Pages: https://snapkittywest.github.io/gitworld/
- Licencia AGPL-3.0 (referenciada en la model card): [LICENSE](LICENSE)
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk?subject=Commercial%20license:%20gitworld
