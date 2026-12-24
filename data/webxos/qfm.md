# webxos/qfm

## Resumen

QFM (Quantum Frequency Modulator) es un agente conversacional presentado por el usuario de Hugging Face `webxos` como una alternativa a las matrices de atencion de los transformers. En lugar de pesos neuronales entrenados, el sistema construye un corpus de evidencia local a partir de fuentes OSINT en lista blanca (Dictionary API, Datamuse, Wikipedia, DuckDuckGo), mapea las palabras de contenido sobre una retícula de frecuencias (80 Hz a 1600 Hz, forzada hasta 4800 Hz) y selecciona el siguiente token mediante un colapso espectral (DFT) sobre patrones de interferencia generados por osciladores de audio en tiempo real.

El proyecto se distribuye como un unico archivo HTML instalable como PWA, sin paso de compilacion, sin dependencias y con inferencia local tras la primera carga, apoyada en persistencia con IndexedDB. La model card lo posiciona como un "lattice agent" para tareas de recuperacion y generacion asistida con fuentes, y menciona un modo opcional de carrera PRE-LLM contra tres modelos gratuitos de Pollinations (OpenAI, Mistral y Llama).

Es relevante como experimento conceptual sobre mecanismos de seleccion de token no neuronales y como demostracion de un agente monofichero con interfaz audio-reactiva, pero no debe confundirse con un modelo de lenguaje entrenado: no publica pesos, parametros, dataset ni evaluaciones estandar. La version descrita en la model card es la v2.9.5 (16 de diciembre de 2026); el repositorio no registra descargas y cuenta con 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Retícula de interferencia de frecuencias con colapso espectral (DFT); alternativa declarada a la atencion, con predictor local de n-gramas/POS/resonancia y osciladores de audio |
| Parametros totales | No aplica (no se distribuyen pesos neuronales entrenados); `LATTICE_N = 256` como tamaño fijo de la retícula |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Ninguno: archivo HTML monofichero con PWA e IndexedDB; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El pipeline descrito en la model card parte de un pre-tokenizado x3 del prompt (solo palabras de contenido) con deteccion de intencion, seguido de un "OSINT fan" paralelo contra Dictionary API, Datamuse, Wikipedia y DuckDuckGo, con cache en IndexedDB. Opcionalmente se ejecuta una carrera PRE-LLM contra tres modelos gratuitos de Pollinations (OpenAI, Mistral y Llama). Despues, un predictor local combina unigramas, bigramas, trigramas, saltos, etiquetas POS, resonancia y conjuntos de tokens calientes o relacionados con el prompt.

La fase de generacion usa cuatro osciladores en tiempo real (Kick-off, Next-Token x3, Lattice y Superposition) que alimentan un acumulador de firma decreciente; un colapso espectral por DFT obtiene la frecuencia dominante, el centroide y la dispersion, y sesga la seleccion de token hacia el bin dominante. El resultado se valida contra las fuentes de evidencia mediante una puerta que compara la proporcion del prompt y la de evidencia con atribucion de fuente. El autor afirma que sustituye la matriz de atencion cuadratica por un campo de interferencia de tamano fijo, pero no publica datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que el sistema no se entrena con esos procedimientos en la informacion disponible. La model card enlaza un PDF de investigacion del autor con el desarrollo teorico.

## Capacidades

- Generacion de texto orientada a recuperacion: redacta borradores coherentes a partir de evidencia obtenida de fuentes OSINT en lista blanca.
- Expansion de consultas: usa Datamuse para relaciones semanticas y Wikipedia para contexto enciclopedico.
- Prediccion de siguiente token basada en resonancia, bigramas, trigramas, POS y conjunto caliente.
- Diagnostico "What-If" siempre activo y medidores de acoplamiento espectral.
- Modo AUTO con deduplicacion entre ciclos y ramificacion espectral recursiva.
- Interfaz audio-reactiva con cuatro osciladores, forma de onda maestra y banda de frecuencia en vivo.
- Funcionamiento sin GPU, sin pesos y con soporte offline tras la primera carga (PWA).
- Persistencia local en IndexedDB de palabras, consultas y respuestas.
- No consta soporte de tool calling, function calling, agentes multi-paso, vision, audio de entrada ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Investigacion OSINT asistida: lanzar consultas sobre terminos concretos para construir un corpus local con Dictionary API, Wikipedia y DuckDuckGo, y obtener un borrador con atribucion de fuentes; la puerta de validacion comprueba la proporcion de evidencia frente al prompt.
- Herramienta docente de mecanismos de seleccion de token: mostrar en tiempo real como un colapso espectral DFT y cuatro osciladores sustituyen a softmax y a las proyecciones QKV en una demostracion interactiva.
- Demo de agentes monofichero: desplegar el HTML como PWA instalable en escritorio o movil para prototipar agentes locales sin backend ni dependencias de compilacion.
- Indicador audio-visual de espectro linguistico: emplear la interfaz con osciladores y forma de onda para visualizar la distribucion de frecuencias asignadas a palabras de contenido en instalaciones o demos.
- Cache y busqueda semantica ligera en cliente: usar Datamuse e IndexedDB para sugerir terminos relacionados y mantener un historico local de consultas que no sale del dispositivo.
- Comparativa experimental en investigacion: documentar diferencias de calidad frente a un LLM neuronal en tareas de expansion de consultas o resumen asistido por fuentes, comparando el borrador de QFM con las salidas del PRE-LLM de Pollinations.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; no existen pesos en el repositorio y la inferencia declarada es local en el navegador.
- GPU recomendadas: no disponible (el autor indica expresamente que no requiere GPU).
- Compatibilidad con GPU de consumo: irrelevante; el cuello de botella es la latencia de red hacia las APIs OSINT y Pollinations y el coste de las operaciones DFT sobre la retícula de 256 elementos.
- Opciones de despliegue: navegador moderno con soporte de PWA, IndexedDB y Web Audio; el archivo puede servirse como HTML estatico. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no se publican pesos.
- Latencia y throughput estimados: no disponibles; dependen de las peticiones a las fuentes OSINT en lista blanca y de la carga opcional del PRE-LLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webxos/qfm | No aplica (retícula de 256 bins) | No disponible | Sin benchmarks publicados | MIT | HTML monofichero en Hugging Face; 0 descargas y 1 like |
| Modelos locales tipo GGUF de cientos de millones de parametros | Cientos de millones | Segun variante | Evaluables con estandares | Variada | Disponibles en GGUF/Ollama |
| Modelos gratuitos de Pollinations (OpenAI, Mistral, Llama) | No disponible | No disponible | No disponible en esta fuente | No disponible | API externa usada como PRE-LLM opcional |

No se conocen alternativas equivalentes de tipo retícula de frecuencias en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje entrenado: no hay pesos, dataset ni parametros; la seleccion de token depende de n-gramas, POS y un colapso DFT, por lo que la calidad de generacion sera previsiblemente inferior a la de un transformer del mismo presupuesto.
- Dependencia de red: aunque el autor declare funcionamiento offline tras la primera carga, las capacidades de recuperacion requieren las APIs OSINT en lista blanca.
- Riesgo de alucinacion y de asociaciones no verificadas: la generacion basada en resonancia no garantiza fidelidad factual; la puerta de validacion compara proporciones, no verdad.
- Limitaciones de idioma no documentadas: la model card no especifica idiomas soportados; las APIs OSINT usadas tienen cobertura desigual fuera del ingles.
- Fuga de informacion potencial: las consultas se envian a terceros (Dictionary API, Datamuse, Wikipedia, DuckDuckGo y Pollinations), lo que debe tenerse en cuenta en entornos sensibles.
- Restricciones de licencia: MIT permite uso comercial, pero no cubre los terminos de servicio de las APIs de terceros ni el uso de los modelos de Pollinations.
- Caveats para produccion: no hay benchmarks, ni pruebas de carga, ni versionado de la retícula; el repositorio no recibe descargas y su estado de mantenimiento fuera del autor no esta acreditado. El PDF de investigacion esta alojado en otro repositorio (`webxos/qfm-v1`) y no se ha verificado su contenido.
- La model card menciona etiquetas think en la narrativa del proyecto; no se han encontrado referencias verificadas a un modo de razonamiento con esas etiquetas en las capacidades publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/webxos/qfm
- PDF de investigacion enlazado por el autor: https://huggingface.co/webxos/qfm-v1/blob/main/QLM_QRHM_QFM_Research_Compilation_November_2026.pdf
- Licencia MIT: https://opensource.org/licenses/MIT
- Fuentes OSINT en lista blanca citadas: https://dictionaryapi.dev, https://www.datamuse.com, https://www.wikipedia.org, https://duckduckgo.com
- API de modelos gratuitos citada como PRE-LLM: https://pollinations.ai
