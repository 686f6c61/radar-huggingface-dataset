# webxos/qfm-v1

## Resumen

QFM v1 (Quantum Frequency Modulator) es un agente experimental publicado por webxos en Hugging Face que se presenta como alternativa a las matrices de atencion de los transformers. En lugar de pesos entrenados y calculo de atencion sobre embeddings, propone un flujo basado en pre-tokenizacion, consulta a fuentes OSINT permitidas (Dictionary API, Datamuse, Wikipedia, DuckDuckGo), un predictor local de n-gramas y un campo de interferencia de tamano fijo (`LATTICE_N = 256`) que guia la seleccion del siguiente token mediante un colapso espectral (DFT). Todo el sistema cabe en un unico fichero HTML que funciona como PWA sin build step y con soporte offline tras la primera carga.

Es un proyecto mas cercano a una propuesta conceptual e interactiva (con visualizacion audio-reactiva mediante cuatro osciladores Web Audio) que a un modelo de lenguajes al uso: el repositorio no distribuye pesos, ni tokenizer entrenado, ni datos de entrenamiento verificables. Las cifras de parametros, contexto y rendimiento no estan disponibles porque la arquitectura no se basa en una red neuronal con parametros entrenados en el sentido convencional.

Su relevancia ahora es acotada pero real como referencia de diseno para experimentos de inferencia local, agentes ligeros con evidencia externa y prototipos de "atención alternativa" sin GPU. Debe evaluarse como una demo tecnica con licencia MIT, no como sustituto de un LLM en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer: pipeline heuristico de pre-tokenizacion, predictor n-grama/POS/resonancia y campo de interferencia espectral de tamano fijo (LATTICE_N = 256) con colapso DFT |
| Parametros totales | No disponible (sin pesos entrenados publicados) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (ventana de prompt gestionada por el propio agente; sin cifra publicada) |
| Tipos de cuantizacion | No aplica / no disponible |
| Idiomas soportados | No disponible (las fuentes OSINT consultadas tienen cobertura multilingue parcial, pero el modelo no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | No aplica: distribucion como unico fichero HTML (PWA). Adjunta PDF de investigacion |

## Arquitectura y entrenamiento

El pipeline descrito en la model card tiene seis etapas: pre-tokenizacion del prompt con deteccion de intencion, fan-out en paralelo a fuentes OSINT permitidas (dictionaryapi.dev, Datamuse, Wikipedia, DuckDuckGo) con cache en IndexedDB, una "carrera" pre-LLM opcional contra tres modelos gratuitos via Pollinations (openai, mistral, llama), un predictor local de unigramas, bigramas, trigramas, skip-gramas, POS, resonancia y conjuntos calientes, un pase por cuatro osciladores (anchor, forzado x3, beat de lattice y superposicion) y un colapso espectral por DFT que determina la frecuencia dominante para sesgar la eleccion del siguiente token. La model card compara esta propuesta con un transformer clasico: las puntuaciones softmax de atencion se sustituyen por picos de interferencia de osciladores, y las proyecciones QKV por frecuencias derivadas de los embeddings.

No se documentan datos de entrenamiento, tokens consumidos, composicion de dataset, RLHF, DPO ni proceso de optimizacion alguno; el predictor n-grama se construye en tiempo de ejecucion a partir de la evidencia local. La innovacion reivindicada es el reemplazo de la matriz de atencion cuadratica por un campo de interferencia de tamano constante (256) con seguimiento continuo de espectro, junto con un "gate" de validacion que cruza el borrador contra las fuentes citadas y aplica ratios de prompt y evidencia con atribucion de origen. El proyecto incluye un PDF de compilacion de investigacion como soporte teorico.

## Capacidades

- Generacion de borradores de texto guiados por evidencia externa y predictor n-grama, no por un LLM entrenado.
- Recuperacion y atribucion de fuentes OSINT (diccionario, Datamuse, Wikipedia, DuckDuckGo) con cache persistente en IndexedDB.
- Deteccion de intencion y modo AUTO con deduplicacion entre ciclos y rescate por novedad espectral o parafraseo.
- Modo de dos pasadas ampliado y bucle espectral recursivo en modo AUTO segun el registro de cambios v2.9.5.
- Interfaz audio-reactiva con cuatro osciladores y medidor de volumen persistente, accesible via slider ARIA y teclado.
- Grafico de secuencia con linea temporal de tokens predichos y resaltado de picos.
- Panel de diagnostico "What-If" y panel RAW.
- Funcionamiento offline tras la primera carga (PWA, un solo fichero HTML).
- No se documentan capacidades de tool calling generico, ejecucion de codigo, vision ni audio-in/audio-out mas alla de la interfaz reactiva.

## Casos de uso

- Prototipado de interfaces generativas sin GPU: el agente corre integramente en navegador y sirve para validar ideas de alternativas a la atención antes de invertir en entrenamientos reales.
- Demostracion docente de mecanismos de atencion frente a interferencia espectral: la visualizacion de osciladores, lattice y colapso DFT permite explicar de forma tangible conceptos de representacion y seleccion de token.
- Exploracion OSINT asistida: el fan-out a diccionario, Datamuse, Wikipedia y DuckDuckGo con atribucion de fuentes encaja en tareas de enriquecimiento lexico o resumen preliminar con trazabilidad.
- Linea base en investigacion de arquitecturas hibridas: su predictor n-grama + resonancia + lattice ofrece un punto de partida sencillo para comparar frente a modelos neuronales pequenos.
- Aplicaciones locales con requisitos de privacidad: al no enviar datos salvo a las fuentes permitidas y con cache IndexedDB, puede usarse para organizar notas o consultas terminologicas en entornos restringidos.
- Generacion creativa "de refran" o ritmica: el modo creative-intent preserva estribillos ritmicos y puede servir para ejercicios poeticos donde no se requiere exactitud factual.
- Panel de diagnostico para desarrolladores: los modos two-pass, AUTO recursivo y What-If ayudan a inspeccionar como se eligio cada token en una ejecucion concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa de calidad, ni tamano de corpus de entrenamiento, ni latencia o throughput medidos.

## Requisitos de hardware

- VRAM: no aplica. No hay pesos ni inferencia GPU; el sistema es un fichero HTML con codigo JavaScript y Web Audio.
- GPU: innecesaria. Cualquier navegador moderno con Web Audio, IndexedDB y soporte PWA es suficiente.
- Consumer GPU: no aplica (tampoco hay requisito de GPU integrada).
- Despliegue: apertura directa del HTML en navegador, o instalacion como PWA. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF/safetensors.
- Latencia y throughput: no disponibles como metrica publicada; dependen de la latencia de red de las fuentes OSINT y de la cache en IndexedDB. La generacion local es sincrona y por n-gramas, pero no hay cifras.
- Dependencia de red: tras la primera carga funciona offline, pero la calidad de la evidencia OSINT se degrada sin conexion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| QFM v1 (webxos) | Agente heuristico/PWA con lattice espectral | Sin pesos | No disponible | MIT | HTML/PWA |
| Alternativa A: LLM pequeno estandar (p. ej. un modelo denso de 1-3B, GGUF) | Transformer con pesos | 1-3B (segun variante) | 4k-32k tipico | Segun variante | GGUF/safetensors |
| Alternativa B: Modelo de recuperacion + n-grama en navegador | Pipeline sin pesos | Sin pesos | No disponible | Variable | HTML/JS |
| Alternativa C: Agente LLM via API gratuita | Transformer remoto | No disponible | No disponible | Terminos del proveedor | API |

Nota: no se ha identificado en la informacion proporcionada ningun modelo comparable directo con el mismo enfoque de lattice espectral y colapso DFT; las filas A, B y C son categorias genericas de referencia para encuadrar el proyecto, no modelos concretos comparables. Los valores de esas filas se indican como rangos tipicos de la categoria y deben verificarse contra las fichas reales de cada modelo.

## Limitaciones y advertencias

- Sin pesos entrenados: el proyecto no ofrece un modelo de lenguajes en el sentido habitual; la calidad del texto depende de los n-gramas locales y de las fuentes OSINT consultadas.
- Riesgo de alucinacion y de derivas: aunque incorpora un gate de validacion con atribucion de fuentes y ratios de evidencia, la seleccion por frecuencia dominante puede producir borradores incoherentes o espurios.
- Cobertura idiomatica no documentada: la model card no declara idiomas soportados; el comportamiento fuera de los idiomas presentes en las fuentes OSINT no esta garantizado.
- Dependencia externa: las llamadas a dictionaryapi.dev, Datamuse, Wikipedia, DuckDuckGo y Pollinations introducen dependencia de terceros, limites de tasa y posibles cambios de terminos; el modo pre-LLM opcional envia el prompt a servicios remotos, con implicaciones de privacidad.
- Estado experimental: numero de descargas 0 y una unica reaccion en el momento de la consulta; el fichero se actualiza con frecuencia (ultima revision 2026-12-19) y los cambios pueden romper compatibilidad.
- Licencia MIT: permite uso comercial y modificaciones con atribucion; sin embargo, las fuentes externas consultadas pueden tener sus propias condiciones.
- No apto como sustituto de LLM en tareas que requieran razonamiento simbolico, matematica o programacion: no se documentan capacidades en estos dominios ni evaluaciones que las respalden.
- Requiere navegador con soporte Web Audio, IndexedDB y PWA; entornos como terminales o servidores sin interfaz no son soportados segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/webxos/qfm-v1
- PDF de investigacion: https://huggingface.co/webxos/qfm-v1/blob/main/QLM_QRHM_QFM_Research_Compilation_November_2026.pdf
- Licencia MIT: https://opensource.org/licenses/MIT
- Fuentes OSINT permitidas citadas en la model card: https://dictionaryapi.dev, https://www.datamuse.com, https://www.wikipedia.org, https://duckduckgo.com
