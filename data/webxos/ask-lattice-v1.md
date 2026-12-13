# webxos/ask-lattice-v1

## Resumen

Ask Lattice v1 (QFM, Quantum Field Machine) es un artefacto publicado por webXOS en Hugging Face bajo licencia MIT que, pese a su etiquetado como modelo, no es una red neuronal con pesos entrenados. Se trata de una aplicación de un solo archivo HTML que implementa un pipeline de agente cognitivo local-first ejecutado íntegramente en el navegador: tokeniza la consulta, enriquece términos con un diccionario, lanza consultas concurrentes a seis fuentes OSINT sin clave, recupera memoria de interacciones previas desde IndexedDB y compone una respuesta mediante un endpoint LLM opcional o un sintetizador local.

El autor lo presenta como una alternativa a la atención ("attention-alternative") y afirma alcanzar unos 200 tokens por segundo en navegador sin GPU ni matrices de atención, aunque no se aportan mediciones reproducibles ni definición operativa de esa métrica. La relevancia del proyecto reside en su ingeniería de robustez (circuit breakers por fuente, caché en dos capas con TTL por prefijo, deduplicación de peticiones en vuelo, bucle de renderizado a prueba de excepciones) más que en capacidades de modelado.

No hay parámetros, contexto, vocabulario ni corpus de entrenamiento: cualquier evaluación debe tratar el artefacto como software de orquestación en el cliente, no como un modelo de lenguaje. El repositorio registra cero descargas y un único "like" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de agente en JavaScript dentro de un único archivo HTML; sin red neuronal ni matrices de atención |
| Parametros totales | no disponible (no aplica; no se publican pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto de modelo; límite operativo de prompt de 400 caracteres y 12 tokens únicos no stopword |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Diccionario únicamente en inglés; resto de etapas sin declaración de idiomas |
| Licencia | MIT |
| Formato de pesos | no disponible; el artefacto es un archivo `.html` autocontenido |
| Autor | webxos |
| Fecha de creación | 2026-11-19 |
| Última actualización | 2026-11-19 |
| Dependencias externas | Cero dependencias JS; requiere `fetch`, `Promise`, `Map`/`Set`, `IndexedDB`, `requestAnimationFrame` y `AbortController` |
| Navegadores soportados | Chrome/Edge 88+, Firefox 85+, Safari 14+, Opera 74+ y equivalentes móviles |
| Almacenamiento | LRU en memoria (256 entradas) + IndexedDB (`qfm-store` → `kv`) |

## Arquitectura y entrenamiento

No existe entrenamiento. El sistema es un pipeline determinista de nueve etapas con comprobación de cancelación en cada frontera de `await`. La tokenización sanea el prompt (tope de 400 caracteres, máximo 12 tokens únicos no stopword); el enriquecimiento de diccionario resuelve palabras en bloques de cuatro con un presupuesto de 12 segundos y un mapa de deduplicación en vuelo; el abanico OSINT consulta en paralelo Semantic Scholar, OpenAlex, Stack Exchange, Wikipedia, DuckDuckGo y Open Library con timeouts por fuente, ranking por peso de fuente, decaimiento por posición y solapamiento con términos del prompt, y circuit breaker por fuente. La recuperación de engramas escanea el espacio de nombres `e:` buscando prompts con solapamiento de palabras ≥ 0,20. Las etapas LLM intentan primero un endpoint de solo sesión y, si falla, recurren a un sintetizador local que construye un plan y un ensayo a partir de los datos reales de la ejecución. El borrador se emite en streaming hacia un campo visual en canvas y la ejecución se persiste como engrama.

La innovación técnica real está en la gestión de fallos. El circuit breaker distingue fallos recuperables (errores HTTP, timeouts: 3 fallos → 45 s de enfriamiento) de `TypeError` de `fetch` por CORS o red inalcanzable, clasificado como `UNSUPPORTED` y fijado 10 minutos. Las lecturas de salud del breaker son puras y no reinician estado. El bucle de renderizado envuelve todo dibujo en `try/catch/finally` y reprograma `requestAnimationFrame` incondicionalmente, de modo que una excepción de dibujo no puede matar la visualización. Las notas de progreso y de fallo comparten línea con guarda de severidad: una nota de menor severidad nunca sobrescribe un fallo activo. Cada operación de IndexedDB está protegida con un plazo de 1,5 segundos.

La caché es de dos niveles con TTL por prefijo: engramas `e:` 30 días en ambas capas; `llm:` 3 días con tope dependiente de etapa; entradas positivas de diccionario `w:` 7 días en ambas capas; entradas negativas `w:` 5 minutos solo en IndexedDB y nunca promovidas al LRU. Las ejecuciones offline no escriben entradas `w:` y los aciertos truncados de la etapa `post` se rechazan.

## Capacidades

- Orquestación de consultas OSINT concurrentes contra seis fuentes sin clave de API, con ranking ponderado y circuit breaker por fuente.
- Enriquecimiento léxico en inglés mediante dictionaryapi.dev, con deduplicación de peticiones concurrentes para la misma palabra.
- Memoria de ejecuciones previas (engramas) con recuperación por solapamiento de palabras y TTL de 30 días.
- Composición de respuestas en dos modos: endpoint LLM opcional de solo sesión o sintetizador local que genera plan y ensayo a partir de los datos de la ejecución.
- Streaming de borrador hacia una visualización de campo tipo lattice y forma de onda reactiva a actividad.
- API JavaScript expuesta: `QFM.version`, `QFM.dumpState()`, `QFM.Pipeline.run(prompt)`, `QFM.Pipeline.cancel()`, `QFM.resolveWord(word)`, `QFM.rankedOsintFan(query)` y `QFM.getFanHealth()`.
- Cancelación cooperativa en cada frontera de `await`.
- Sin soporte declarado de tool calling, function calling, agentes multi-paso genéricos, visión, audio de entrada ni modo de razonamiento extendido.

## Casos de uso

- Investigación documental ligera en el navegador: un periodista o estudiante lanza una consulta y obtiene en una sola pantalla resultados agregados y rankeados de Semantic Scholar, OpenAlex, Wikipedia y Open Library, sin instalar nada ni gestionar claves de API.
- Despliegue en entornos con restricciones de instalación: al ser un HTML único sin dependencias, puede servirse desde un recurso estático compartido, un USB o una intranet, útil en equipos donde no se permite instalar software.
- Prototipado de interfaces de agente con memoria: el patrón de engramas en IndexedDB con TTL por prefijo sirve como referencia para construir recall de conversaciones previas en aplicaciones web sin backend.
- Demostración didáctica de tolerancia a fallos: los circuit breakers diferenciados, la deduplicación en vuelo y las guardas de severidad son un caso de estudio concreto para enseñar patrones de resiliencia en clientes web.
- Visualización reactiva de actividad: el campo lattice y la forma de onda pueden reutilizarse como componente de monitorización de pipelines asíncronos en tiempo real dentro de una página.
- Consulta offline con degradación controlada: si la red falla, el sintetizador local sigue produciendo un plan y un ensayo a partir de los datos disponibles, lo que permite demostraciones en ferias o aulas sin conectividad fiable.
- Base para experimentos de "atención alternativa": quien quiera contrastar empíricamente la afirmación de 200 tokens/s puede instrumentar `QFM.Pipeline.run` y medir latencias por etapa, aunque el artefacto no implementa un mecanismo de atención propiamente dicho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única cifra de rendimiento declarada por el autor es "alrededor de 200 tokens por segundo en un navegador", sin especificar hardware, navegador, longitud de salida, método de medición ni si incluye latencia de red de las fuentes OSINT. No se aportan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estandarizada, lo cual es coherente con la ausencia de pesos de modelo.

## Requisitos de hardware

- VRAM: no aplica; la inferencia ocurre en CPU del navegador y no hay pesos que cargar en memoria de GPU.
- GPU recomendadas: ninguna; el autor afirma explícitamente "No GPU".
- GPU de consumo: irrelevante para el funcionamiento; cualquier equipo con un navegador de la lista soportada es suficiente.
- Memoria del sistema: no especificada; depende del navegador y del tamaño de la caché LRU (256 entradas) y del almacenamiento IndexedDB.
- Opciones de despliegue: servir el archivo `ask-lattice-v1.html` desde cualquier servidor estático, CDN, intranet o sistema de archivos local; también existe una instancia alojada en agentowl.netlify.app. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor declara unos 200 tokens/s en navegador, sin metodología publicada. La latencia real estará dominada por las llamadas de red a las seis fuentes OSINT y por el endpoint LLM opcional; cada operación de IndexedDB está acotada a 1,5 segundos.
- Restricciones de red: las fuentes dependen de CORS; `arxiv` fue eliminado por falta de CORS (fix N-2) y los `TypeError` de `fetch` se clasifican como no soportados durante 10 minutos.

## Comparativa con modelos similares

| Aspecto | Ask Lattice v1 (QFM) | Modelo LLM pequeño cuantizado (p. ej. familia Llama/Qwen de 3-8B en GGUF) | Framework de agentes en navegador (p. ej. WebLLM) |
|---|---|---|---|
| Naturaleza | Pipeline JS de orquestación OSINT en un HTML | Red neuronal con pesos publicados | Runtime de inferencia de LLM en el navegador |
| Parámetros | No aplica | Miles de millones | Depende del modelo cargado |
| Contexto | 400 caracteres / 12 tokens de prompt | Miles de tokens | Depende del modelo |
| Pesos y cuantización | No hay | safetensors, GGUF, AWQ, etc. | GGUF/MLC según runtime |
| Ejecución | CPU del navegador, sin GPU | GPU o CPU según cuantización | WebGPU o WASM |
| Memoria persistente | Engramas en IndexedDB con TTL | No incluida | No incluida por defecto |
| Licencia | MIT | Variables (a menudo permisivas con condiciones) | Variables |
| Madurez y adopción | 0 descargas, 1 like | Ecosistema amplio y medido | Ecosistema en crecimiento con benchmarks públicos |

La comparación solo es válida en la categoría "asistente local en navegador". Frente a un LLM real, Ask Lattice no genera lenguaje por sí mismo: depende de un endpoint externo o de un sintetizador plantillado. Frente a runtimes como WebLLM, no ejecuta pesos en el dispositivo. No se dispone de datos para comparar rendimiento en tareas de razonamiento o código, porque el artefacto no las aborda.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no hay pesos, entrenamiento, tokenizador BPE ni evaluación de capacidades lingüísticas. Presentarlo como modelo en una comparativa técnica sería incorrecto.
- La afirmación de "200 tokens/s" y de "attention-alternative" carece de definición operativa y de metodología de medición publicada; debe tratarse como marketing hasta que se reproduzca.
- Límite de prompt de 400 caracteres y 12 tokens únicos no stopword, lo que restringe severamente cualquier consulta compleja.
- Diccionario solo en inglés; no hay declaración de idiomas soportados en el repositorio ni en la model card.
- Dependencia de CORS en las seis fuentes externas; fuentes caídas o sin CORS degradan la respuesta. `arxiv` ya fue retirado por este motivo.
- El endpoint LLM es de solo sesión y opcional; sin él, la calidad de la respuesta recae en un sintetizador local que compone plan y ensayo a partir de datos de ejecución, no de conocimiento paramétrico.
- IndexedDB no está disponible en navegación privada, lo que desactiva la memoria de engramas y parte de la caché.
- Riesgo de alucinación estructural: el sintetizador local puede presentar texto fluido sin respaldo en las fuentes recuperadas; conviene verificar las citas devueltas por el abanico OSINT.
- Sesgos: no evaluados ni documentados; el ranking por peso de fuente y solapamiento de términos puede sobrerrepresentar fuentes concretas.
- Licencia MIT permite uso comercial, pero las fuentes externas consultadas tienen sus propias condiciones de uso y atribución que el integrador debe respetar.
- Adopción prácticamente nula (0 descargas, 1 like) y sin issues ni auditoría de terceros; no hay evidencia de uso en producción.
- Las etiquetas del repositorio (`quantum-field-machine`, `cognitive-lattice`) no describen un formalismo cuántico ni un mecanismo cognitivo verificable; son nombres de producto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/webxos/ask-lattice-v1
- Archivo único del artefacto: https://huggingface.co/webxos/ask-lattice-v1/blob/main/ask-lattice-v1.html
- Demo alojada: https://agentowl.netlify.app/asklattice
- Página de la familia OWL: https://agentowl.netlify.app
- Sitio del autor webXOS: https://webxos.netlify.app
- Fuentes externas consultadas por el pipeline: dictionaryapi.dev, Semantic Scholar, OpenAlex, Stack Exchange, Wikipedia, DuckDuckGo y Open Library (sin enlaces directos publicados en la model card)
