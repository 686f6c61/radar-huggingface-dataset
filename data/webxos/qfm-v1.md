# webxos/qfm-v1

## Resumen

QFM (Quantum Frequency Modulator) es un artefacto experimental publicado por el usuario webxos en Hugging Face bajo licencia MIT. No es un modelo de lenguaje con pesos entrenados en el sentido convencional: se distribuye como un unico fichero HTML que implementa una PWA ejecutable en navegador, sin GPU ni matrices de atencion. El autor lo presenta como una alternativa a la arquitectura transformer, sustituyendo la atencion por un "lattice" de frecuencias y un mecanismo de colapso espectral (DFT) sobre osciladores de audio.

El sistema pre-tokeniza el prompt, consulta una lista cerrada de fuentes OSINT (Dictionary API, Datamuse, Wikipedia, DuckDuckGo y, opcionalmente, modelos gratuitos via Pollinations) y construye un corpus local de evidencia. A partir de ahi genera texto mediante un predictor de n-gramas, POS y resonancia, guiado por la frecuencia dominante de un campo de interferencia de tamano fijo (`LATTICE_N = 256`). No hay parametros entrenados, ni tokenizador BPE, ni contexto en tokens en el sentido habitual.

Su relevancia es limitada y de naturaleza conceptual: se trata de una demostracion creativa de interfaz audio-reactiva y de recuperacion aumentada, no de un modelo utilizable para tareas de generacion robusta. La model card incluye afirmaciones no verificadas ("first lattice agent") y no aporta evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de lattice de frecuencias con colapso espectral (DFT); sin transformer ni atencion |
| Parametros totales | no disponible (sin pesos entrenados; constante `EMB_DIM = 64` para embeddings de n-gramas de caracteres) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (campo de interferencia fijo `LATTICE_N = 256`) |
| Tipos de cuantizacion | no aplica (no hay pesos) |
| Idiomas soportados | no disponible (depende de las fuentes OSINT consultadas) |
| Licencia | MIT |
| Formato de pesos | HTML unico (PWA); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card no sigue el paradigma transformer. El pipeline consta de: pre-tokenizacion triple con deteccion de intencion, despliegue en paralelo contra fuentes OSINT permitidas, una "carrera PRE-LLM" opcional contra tres modelos gratuitos de Pollinations (openai, mistral, llama), un predictor local basado en unigramas, bigramas, trigramas, skip-gramas, POS, resonancia y conjuntos de tokens calientes, y finalmente una capa de osciladores (ancla, forzado x3, beat de lattice y superposicion) cuyo resultado se acumula en un vector de firma con decaimiento.

Sobre ese vector se aplica una DFT para obtener la frecuencia dominante, el centroide, la dispersion y estadisticas de pico; el bin dominante sesga la seleccion del siguiente token. El rango de frecuencias base va de 80 Hz a 1600 Hz, forzado hasta 4800 Hz. No se especifica numero de tokens de entrenamiento, composicion de dataset, ni procesos de RLHF o DPO, porque no existe entrenamiento de pesos: el comportamiento emerge de heuristicas y de la evidencia recuperada en tiempo de ejecucion. La innovacion declarada es el reemplazo de la matriz de atencion cuadratica por un campo de interferencia de tamano fijo.

## Capacidades

- Generacion de texto asistida por n-gramas y resonancia, limitada a borradores cortos.
- Recuperacion de evidencia desde fuentes OSINT en lista blanca (Dictionary API, Datamuse, Wikipedia, DuckDuckGo).
- Deteccion de intencion del prompt y validacion mediante puerta de ratio prompt/evidencia con atribucion de fuentes.
- Soporte de tool calling: no disponible en el sentido de function calling estructurado; la unica integracion externa es la consulta HTTP a las fuentes permitidas.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingues: no disponible; dependen de la cobertura de las fuentes consultadas.
- Capacidad especial: interfaz audio-reactiva con cuatro osciladores en tiempo real, grafo de secuencia y visualizacion de banda de frecuencia.
- Funcionamiento offline tras la primera carga mediante Service Worker e IndexedDB.

## Casos de uso

- Demostracion educativa de mecanicas alternativas a la atencion: util en charlas o talleres para ilustrar el colapso espectral y el campo de interferencia como sustituto conceptual de softmax.
- Prototipado de interfaces audio-reactivas: el fichero HTML sirve como base para experimentar con visualizacion de frecuencias y osciladores ligados a texto.
- Recuperacion aumentada ligera en navegador: consulta a Dictionary API, Datamuse y Wikipedia para enriquecer respuestas sobre definiciones o entidades, con cache en IndexedDB.
- Herramienta de exploracion OSINT en local: la lista blanca de fuentes y la puerta de validacion permiten construir borradores con atribucion, util para periodismo de verificacion a pequena escala.
- Aplicacion PWA offline de bajo coste: al no requerir GPU ni pesos, puede desplegarse en dispositivos moviles o entornos restringidos donde no cabe un modelo real.
- Experimentacion con prediccion de siguiente token basada en heuristicas: banco de pruebas para comparar n-gramas, POS y resonancia frente a modelos neuronales en tareas muy acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa, y al no existir pesos entrenados no es posible evaluarlo con los protocolos habituales.

## Requisitos de hardware

- VRAM estimada: 0 GB; no hay pesos ni inferencia en GPU.
- GPU recomendadas: ninguna; la ejecucion es en CPU del navegador.
- Cabe en cualquier GPU consumer y en cualquier dispositivo con navegador moderno (Chrome, Edge, Firefox, Safari).
- Despliegue: abrir el fichero `qfm.html` directamente o servirlo como PWA; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la latencia de las APIs OSINT y del coste de la DFT sobre 256 bins, que es despreciable frente a las llamadas de red.

## Comparativa con modelos similares

No disponible. QFM no es comparable con modelos de lenguaje con pesos (Llama, Mistral, Qwen u otros) porque no comparte paradigma, no tiene parametros entrenados ni contexto en tokens. Tampoco se conocen alternativas publicas equivalentes de "agente de lattice" con las que contrastarlo.

## Limitaciones y advertencias

- No es un modelo de lenguaje entrenado: la calidad del texto depende de heuristicas y de la evidencia recuperada, con coherencia limitada a borradores cortos.
- Riesgo elevado de alucinacion y de respuestas incoherentes en prompts abiertos o multi-turno.
- Dependencia de servicios externos (Dictionary API, Datamuse, Wikipedia, DuckDuckGo, Pollinations); si fallan o cambian sus terminos, el sistema se degrada.
- La "carrera PRE-LLM" delega en modelos de terceros via Pollinations, lo que introduce dependencia de un proveedor no controlado y posibles problemas de privacidad al enviar el prompt fuera del navegador.
- Afirmaciones de la model card no verificadas ("first lattice agent", "radical departure") sin evidencia experimental que las respalde.
- Idiomas y cobertura linguistica no documentados.
- Licencia MIT permite uso comercial del codigo, pero no se ofrece ninguna garantia sobre exactitud, sesgos o idoneidad para produccion.
- No apto para pipelines de produccion que requieran function calling estructurado, agentes multi-paso o contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webxos/qfm-v1
- PDF de compilacion de investigacion: https://huggingface.co/webxos/qfm-v1/blob/main/QLM_QRHM_QFM_Research_Compilation_November_2026.pdf
- Dictionary API: https://dictionaryapi.dev
- Datamuse: https://www.datamuse.com/api/
- Wikipedia: https://www.wikipedia.org
- DuckDuckGo: https://duckduckgo.com
- Pollinations: https://pollinations.ai
- Licencia MIT: https://opensource.org/licenses/MIT
