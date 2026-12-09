# southleft/altitude-a2ui-e2b-litertlm

## Resumen

Altitude A2UI E2B LiteRT-LM es un ajuste fino de google/gemma-4-E2B-it publicado por southleft, empaquetado en un unico fichero de 2,14 GiB en formato LiteRT-LM con cuantizacion int8. Su proposito es muy concreto: generar layouts en JSON para A2UI (el formato de interfaz generativa de Google) construidos exclusivamente con componentes del sistema de diseno Altitude, usando los nombres de etiqueta reales del catalogo (al-card, al-button, al-tabs). El modelo no emite codigo ejecutable; el host interpreta el JSON y renderiza con su propia libreria de componentes.

La relevancia del artefacto no esta en el modelo base, sino en el formato de despliegue: el mismo fichero corre integramente en una pestana de navegador sobre WebGPU, sin servidor ni clave de API, y tambien en Android y en la linea de comandos de LiteRT-LM. Es, por tanto, un ejemplo de inferencia on-device para tareas estructuradas y acotadas.

La model card es inusualmente honesta y documenta un hallazgo importante: el rendimiento del modelo depende criticamente del prompt. Con el catalogo completo (unos 2.750 tokens) acierta 240 de 250 peticiones held-out sin reparacion; con el catalogo compacto (unos 1.550 tokens) cae a 70 de 250. La compresion int8 elimina robustez que el prompt largo estaba cubriendo, y el autor lo advierte de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 4 E2B); empaquetado LiteRT-LM |
| Parametros totales | no disponible (modelo base Gemma 4 E2B; el autor no publica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el nombre del fichero, v32k); no confirmado en la model card |
| Tipos de cuantizacion | int8 (unico artefacto publicado, 2,14 GiB) |
| Idiomas soportados | no disponible (las peticiones de ejemplo son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm); no se publican safetensors ni GGUF |
| Tamano del repositorio | 2,3 GB |
| Modelo base | google/gemma-4-E2B-it |
| Backend de ejecucion | WebGPU (navegador), Android, CLI de LiteRT-LM |
| Muestreo recomendado | greedy (top_k=1) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer decoder-only de la familia Gemma 4 en su variante E2B, y se ajusta mediante fine-tuning supervisado para una unica tarea: mapear una peticion en lenguaje natural a un arbol JSON de layout A2UI restringido al catalogo de componentes Altitude. No hay indicios en la informacion disponible de RLHF, DPO ni de una fase de preferencias; el autor describe el proceso como fine-tuning y lo trunca en la model card proporcionada.

La innovacion tecnica relevante no esta en el entrenamiento sino en el empaquetado y en la metodologia de evaluacion. El artefacto se distribuye como fichero LiteRT-LM int8 que el runtime carga en el heap WASM del navegador (el autor indica que la ruta por defecto del runtime rechaza un .litertlm ordinario porque no puede hacer streaming ni de la seccion del tokenizer ni de un modelo prefill/decode estandar). El prompt se aplica manualmente porque la plantilla de chat del artefacto usa una construccion que el motor de plantillas del runtime no implementa; el repositorio incluye prompt-full.txt con el marcador `__REQUEST__` para reproducir exactamente las condiciones medidas.

El modelo se entreno sobre dos renderizaciones de su catalogo: una completa de unos 2.750 tokens y una compacta de unos 1.550. A plena precision ambas funcionan de forma casi identica (239 y 238 de 250). Tras la compresion int8 solo la completa mantiene el rendimiento, lo que sugiere que la cuantizacion reduce la robustez frente a variaciones de prompt.

## Capacidades

- Generacion de layouts A2UI en JSON valido a partir de una peticion en lenguaje natural en ingles.
- Uso restringido al catalogo Altitude: 53 de los 55 componentes disponibles; no inventa componentes con el prompt completo.
- Salida no ejecutable por diseno: el JSON referencia etiquetas reales y el host lo renderiza con su propia libreria.
- Cumplimiento estructural: arbol de layout sin ids duplicados, referencias colgantes ni nodos huerfanos en la mayoria de casos.
- Ejecucion on-device en navegador via WebGPU, en Android y en CLI de LiteRT-LM.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no documentadas; los ejemplos y la evaluacion son en ingles.

## Casos de uso

- Prototipado rapido de pantallas de producto: dado un brief en ingles ("a settings page for a smart thermostat with schedule and away mode"), el modelo devuelve un layout JSON que el equipo de frontend puede renderizar inmediatamente con la libreria Altitude, acelerando la exploracion de disenos sin escribir maquetacion a mano.
- Generacion de UI asistida en el navegador: al ejecutarse integramente en una pestana con WebGPU y unos 3 GB de memoria, permite ofrecer generacion de interfaces sin enviar datos del usuario a ningun servidor, lo que simplifica el cumplimiento de privacidad en herramientas internas.
- Herramientas de diseno para equipos con design system propio: el ajuste fino sobre un catalogo cerrado evita que el modelo invente componentes; sirve como plantilla metodologica para entrenar variantes sobre otros sistemas de diseno.
- Generacion de formularios y paginas de configuracion en aplicaciones Android: el mismo fichero corre en Android mediante LiteRT-LM, de modo que una app puede generar pantallas de ajustes dinamicas en el dispositivo.
- Evaluacion de pipelines de interfaz generativa: el repositorio incluye el prompt exacto y el conjunto de 250 peticiones held-out descrito, lo que permite reproducir la metrica de "sin reparacion necesaria" como test de regresion al cambiar de runtime o de cuantizacion.
- Demostraciones y docencia sobre inferencia on-device: con un unico fichero de 2,14 GiB y una API de tres lineas, es un caso practico para explicar cuantizacion, limites de memoria del navegador y sensibilidad al prompt.

## Benchmarks y rendimiento

Evaluacion del autor sobre 250 peticiones held-out, puntuadas por el guardrail de Altitude. Un aprobado significa salida valida sin ninguna reparacion.

| Configuracion | Prompt | Aciertos a la primera | Salida valida | Componentes inventados |
|---|---|---|---|---|
| Este fichero (int8, LiteRT-LM/WebGPU) | catalogo completo | 240 / 250 (96,0%) | 250 / 250 | ninguno |
| Este fichero (int8) | catalogo compacto | 70 / 250 (28,0%) | 213 / 250 | 3,2% de respuestas |
| Mismo modelo, plena precision, servidor | catalogo completo | 239 / 250 | 250 / 250 | ninguno |
| Mismo modelo, plena precision, servidor | catalogo compacto | 238 / 250 | 250 / 250 | ninguno |
| Gemma 4 E2B sin entrenar | catalogo completo | 0 / 250 | 207 / 250 | 4,0% de respuestas |

Latencia medida por el autor: mediana de 35 s por peticion en un Apple M1 con 16 GB. No se publican cifras de throughput ni de MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- Memoria de navegador: aproximadamente 3 GB; el fichero se coloca en el heap WASM en lugar de streamearse.
- WebGPU obligatorio. Funciona en un portatil actual; el autor indica explicitamente que no funciona en el navegador de un telefono.
- GPU de referencia en la evaluacion: Apple M1 con 16 GB (mediana de 35 s por peticion).
- VRAM en GPU dedicada: no disponible; no se publican medidas para A100, H100 ni RTX 4090.
- Despliegue: runtime LiteRT-LM (API de Python con `litert_lm.Engine`, backend GPU), Android y CLI de LiteRT-LM. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario .litertlm.
- Recomendacion operativa del autor: hacer streaming de la salida, ya que 35 s de espera sin feedback dejan la pagina aparentemente congelada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Altitude A2UI E2B (este) | no disponible (base E2B) | 32k (segun nombre de fichero) | Generacion de layouts A2UI/Altitude | Apache 2.0 | LiteRT-LM int8 |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo generalista instruction-tuned | Gemma (terminos propios) | safetensors y derivados |
| Gemma 4 E2B sin entrenar (linea base del autor) | no disponible | no disponible | Generalista, sin ajuste a A2UI | Gemma (terminos propios) | varios |

La comparacion con modelos generalistas de la misma talla no es directa: este artefacto solo es competitivo en su tarea acotada y no se han publicado resultados en benchmarks generales. No se dispone de informacion sobre otros ajustes finos de A2UI comparables.

## Limitaciones y advertencias

- Sensibilidad extrema al prompt: el 96,0% solo es valido con el catalogo completo de unos 2.750 tokens envuelto en la plantilla exacta del repositorio. Con el catalogo compacto baja al 28,0%. Acortar, reordenar, traducir o recortar el catalogo invalida la metrica sin aviso, produciendo salidas sutilmente erroneas.
- Deriva de identificadores: dos tercios de los fallos con el prompt compacto consisten en nombrar nodos en el arbol de hijos y luego crearlos con identificadores distintos y mas cortos; una decima parte de las respuestas no es JSON parseable.
- Fallos residuales incluso en el mejor caso: los 10 fallos sobre 250 son de contabilidad (contenido repetido, referencia padre duplicada, un id reutilizado), no de desconocimiento del sistema de diseno.
- La cuantizacion int8 reduce robustez frente a variaciones de prompt; el autor descarta que la causa sea el recorte de vocabulario o el prompt compacto por separado, y afirma que el mecanismo no esta establecido.
- Idioma: no hay evidencia de soporte multilingue; la evaluacion y los ejemplos son en ingles.
- Ambito cerrado: el modelo solo genera layouts A2UI con componentes Altitude; fuera de esa tarea no hay datos de calidad.
- Latencia alta para uso interactivo (35 s de mediana en M1); requiere streaming y no es apto para navegador movil.
- Licencia Apache 2.0 sobre el ajuste, pero el modelo base Gemma 4 E2B-it tiene terminos propios que deben revisarse antes de uso comercial.
- Riesgo de alucinacion estructural en prompts alterados, incluidos componentes inexistentes (3,2% de respuestas con el catalogo compacto).
- No se publican datos de sesgos; al ser un modelo de generacion de UI acotada, el riesgo principal es de correccion estructural, no de contenido sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/southleft/altitude-a2ui-e2b-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio A2UI: https://github.com/google/A2UI
- Sistema de diseno Altitude: https://github.com/southleft/altitude
