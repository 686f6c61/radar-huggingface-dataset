# yunusemrejr/fixmint-ai-studio

## Resumen
Fixmint AI Studio es un paquete de modelos pequenos orientados a ejecucion local en el navegador mediante WebAssembly, desarrollado por el usuario de Hugging Face yunusemrejr (proyecto Fixmint). No es un unico modelo, sino una coleccion de seis politicas (Reef, Orbit, Desk, Note, Tint y Auto Light) mas un modelo de lenguaje causal opcional denominado Leaf, distribuidos en un repositorio de 0,1 GB con pesos, codigo de inferencia y pruebas.

El paquete resuelve tareas acotadas de procesamiento de texto e imagen sin servidor de inferencia: responde preguntas sobre un corpus curado de notas de campo (369 notas en Reef, 370 en Orbit), clasifica mensajes de soporte en seis colas, extrae acciones y decisiones de notas de reunion, aplica filtros de color sobre imagenes y elige curvas de luminancia. Leaf decodifica continuaciones restringidas al texto fuente y devuelve titulo, enlace de Wikipedia y parrafo literal.

Su relevancia actual reside en el enfoque: inferencia 100 % en dispositivo, sin API, sin cuentas y sin telemetria, con modelos del orden de decenas de unidades ocultas y matrices embebidas como constantes en WebAssembly. Es un caso de estudio de despliegue en navegador y de entrenamiento con datos sinteticos y contenido redactado a mano, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes dispersas con embeddings sumados (hashes de palabra, pares ordenados, trigramas y cuatrigramas de caracteres), dos etapas ReLU con anchos de 48 y 40 (topic/facet) y 32 y 20 (Desk/Note/Tint); scorer de clausulas 10 → 16 → 8 → 2; Leaf es un transformer causal |
| Parametros totales | No disponible (matrices exportadas como constantes con escalas float; tamano de repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; Note procesa cada linea por separado y Leaf no mantiene historial de chat |
| Tipos de cuantizacion | No disponible (matrices de bytes con signo y escalas float; el paquete WebAssembly se distribuye ya empaquetado) |
| Idiomas soportados | Ingles (entrada y salida unicamente) |
| Licencia | other / mit-and-cc-by-sa (MIT para el codigo y CC BY-SA para datos, segun el campo license_name) |
| Formato de pesos | WebAssembly (light.wasm), constantes embebidas y packs JSON; Leaf en assets locales del repositorio |

## Arquitectura y entrenamiento
Reef y Orbit combinan una red de topicos entrenada por separado, una red compartida de facetas de pregunta, un scorer neuronal de clausulas 10 → 16 → 8 → 2 y una coleccion estructurada de respuestas. Las entradas son hashes de palabra, pares ordenados y trigramas/cuatrigramas de caracteres con marcas de frontera, que alimentan una suma dispersa de embeddings, dos capas ReLU y una cabeza logit. Los modulos exportan sus matrices de bytes con signo como constantes embebidas con escalas float; el scorer usa matrices float pequenas en el pack JSON.

El entrenamiento del scorer se basa en clausulas relevantes e irrelevantes simuladas, con distractores que coinciden con el sujeto pero no con la pregunta. Las caracteristicas incluyen acuerdo de topico y faceta, solapamiento de pistas, indicador de peticion especifica, continuacion, recencia, roles de introduccion/detalle, brevedad y elaboracion. Los datos de entrenamiento son sinteticos y el contenido del mundo real esta redactado, no generado token a token. El corpus consta de 739 registros con 2.217 frases distintas en ingles, excluyendo puentes ficticios y prompts de entrenamiento; las cabeceras de sujeto citan paginas de referencia como NOAA, Smithsonian Ocean y NASA. Desk, Note y Tint reutilizan la misma familia de codificador disperso con etapas ocultas de 32 y 20 unidades y pesos independientes, supervisados con mensajes completos en ingles de `utterances.txt` y `phrasing.txt`. No se documenta RLHF ni DPO.

## Capacidades
- Clasificacion de texto y etiquetado de politicas en tareas cerradas (topicos, facetas, colas de soporte, acciones de reunion).
- Preguntas extractivas con respuesta anclada a un corpus curado: Reef (369 notas, 36 sujetos) y Orbit (370 notas, 36 sujetos, incluidos estrellas y eclipses).
- Clasificacion de mensajes de soporte en seis colas: bug, feature, billing, access, delivery y compliment, con puntuacion del mensaje completo y de la peticion posterior a un giro contrastivo.
- Extraccion de acciones, decisiones, riesgos, preguntas y reuniones de notas, con cabeza de cinco vias y abstencion.
- Procesamiento de imagen: puntuacion de once filtros mas Auto Light y abstencion, con votos de color independientes y comprobacion de negacion.
- Auto Light: eleccion entre cinco curvas de tono a partir de la distribucion de luminancia.
- Leaf: modelo de lenguaje causal que decodifica sobre continuaciones restringidas a la fuente y devuelve titulo, enlace de Wikipedia, seccion y parrafo literal.
- Ejecucion en navegador via WebAssembly, sin API de inferencia, sin cuentas ni analitica; no envia texto del usuario a un hub.
- No dispone de chat multi-turno, tool calling, function calling ni agentes multi-paso documentados.

## Casos de uso
- Atencion al cliente con triaje automatico: Desk puntua el mensaje completo y el segmento posterior al pivote ("Love the editor, but I was billed twice") y lo asigna a una de las seis colas, lo que permite enrutar tickets en el cliente sin enviar el texto a un servidor.
- Deteccion de quejas sobre facturacion en un formulario web: el clasificador corre en el navegador y marca la cola billing antes del envio, de modo que el usuario ve la categoria sugerida y el backend recibe la etiqueta.
- Resumen accionable de notas de reunion: Note procesa cada linea por separado y extrae acciones, decisiones, riesgos, preguntas y reuniones con abstencion, integrable en un editor de notas que marque los items pendientes.
- Guia de campo en una aplicacion educativa: Reef resuelve preguntas sobre animales y biodiversidad con notas curadas y enlaces a NOAA o Smithsonian Ocean, y admite seguimientos cortos que cambian de sujeto manteniendo la pregunta.
- Consulta astronomica basica: Orbit compara medidas entre mundos ("How long is a year on Mars?" y luego "What about Earth?"), util para fichas didacticas con advertencia de que no usa efemerides en vivo.
- Edicion de imagen en cliente: Tint evalua once filtros y Auto Light sobre el histograma de luminancia, aplica un solo filtro por imagen y respeta porcentajes explicitos y modificadores gentle/strong.
- Continuacion de texto anclada en una fuente en un entorno sin conectividad: Leaf en un worker de navegador genera continuaciones restringidas y devuelve el parrafo literal y su enlace, util para demos offline de un motor de lenguaje en WebAssembly.
- Verificacion reproducible de artefactos en CI: los scripts `test.mjs`, `evaluate.mjs`, `light-test.mjs`, `leaf-test.mjs` y `leaf-pairs.mjs` con `sha256sum -c SHA256SUMS` permiten comprobar integridad y comportamiento en Node 24 sin dependencias npm.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta cifras de MMLU, HumanEval, GSM8K ni metricas comparables; solo describe pruebas unitarias y de evaluacion propias (`evaluate.mjs`, `leaf-pairs.mjs`).

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica; la ejecucion objetivo es WebAssembly en navegador o Node 24, sin GPU dedicada.
- GPU recomendadas: no disponible; el paquete no documenta requisitos de GPU. La ejecucion depende de CPU y del motor WebAssembly del navegador.
- Cabe en consumer GPU: si, por omision de uso de GPU; el repositorio completo ocupa 0,1 GB, lo que permite cargarlo en un portatil convencional.
- Opciones de despliegue: Node 24 sin paquetes npm (scripts incluidos), navegador con WebAssembly, integracion de pagina mediante `t-ai-studio.js` y worker `leaf.js`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Leaf carga los assets locales en la primera consulta y los reutiliza despues; el resto de politicas no requiere Leaf.
- Requisito de licencia de navegador: las pruebas opcionales usan Chrome con Puppeteer Core; `browser.cjs` necesita un sitio Fixmint en ejecucion, no necesario para inferencia ni entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fixmint AI Studio | No disponible (repo 0,1 GB) | No disponible (Leaf sin historial; Note por linea) | Politicas pequenas WASM + LM causal restringido a fuente | mit-and-cc-by-sa | Hugging Face y ModelScope |
| Clasificador BERT base (referencia de la tarea) | 110 M | 512 tokens | Transformer encoder afinado | Apache 2.0 (tipica) | Hugging Face |
| Modelo causal ~1B en GGUF (referencia generica) | ~1 000 M | 2 048-8 192 tokens | Transformer decoder | Variable por familia | llama.cpp / Ollama |

No hay datos publicados para comparar rendimiento numerico con los modelos de referencia; las alternativas se listan solo por categoria y tamano. No disponible la comparativa frente a otros sistemas de agentes en navegador.

## Limitaciones y advertencias
- Solo admite ingles en entrada y salida; no hay soporte multilingue.
- Las respuestas de Reef y Orbit estan ancladas a un corpus finito de 369 y 370 notas: un topico correcto puede devolver un hecho adyacente en lugar de la respuesta exacta, y pueden confundirse especies relacionadas.
- Orbit no consulta efemerides en vivo, por lo que las medidas astronomicas son estaticas.
- Reef admite personajes ficticios mediante "puentes" escritos a mano en `bridges.txt`; no es un sistema de respuesta libre.
- Desk emite sugerencias de cola, no decisiones vinculantes; Note exige procesar cada linea por separado; Tint aplica una sola operacion por imagen.
- Auto Light puede leer mal siluetas o nieve al derivar la curva de la distribucion de luminancia.
- Leaf no mantiene historial de chat y restringe la decodificacion al texto fuente, por lo que no sirve como asistente conversacional.
- No se documentan mitigaciones de sesgo ni evaluaciones de alucinacion; el riesgo en Leaf es de continuaciones plausibles pero no veraces dentro del texto fuente.
- Licencia dual MIT y CC BY-SA: el uso comercial del codigo es posible bajo MIT, pero los datos y notas de campo bajo CC BY-SA obligan a compartir adaptaciones bajo la misma licencia; conviene revisar `LICENSE` antes de redistribuir.
- El estado de conversacion de Reef y Orbit no se guarda entre visitas y se descarta al cambiar de modelo; no hay persistencia.
- El proyecto no tiene descargas ni likes registrados en Hugging Face y fue creado en diciembre de 2026, por lo que el soporte de la comunidad es minimo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yunusemrejr/fixmint-ai-studio
- Demo AI Studio: https://fixmint.cc/ai-studio
- Demo Ask Leaf: https://fixmint.cc/ai-studio#leaf
- ModelScope: https://www.modelscope.ai/models/yunusemrejr/fixmint-ai-studio
- Documentacion de Auto Light: LIGHT.md (en el repositorio)
- Ficha y licencia de datos de Leaf: LEAF.md (en el repositorio)
- Referencias del corpus: https://oceanservice.noaa.gov/facts/sponge.html, https://ocean.si.edu/ocean-life, https://science.nasa.gov/solar-system/
- Papers citados en los tags: arXiv:1607.01759, arXiv:1607.04606, arXiv:2004.12832
