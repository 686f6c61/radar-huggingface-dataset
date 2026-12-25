# shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE

## Resumen

Qwen4-35B-A3B-Uncensored-TALKTOAICODE es una distribucion en formato GGUF de un modelo Qwen4 de 35B parametros con arquitectura MoE (35B totales, 3B activos segun el nombre), publicada por el usuario shafire sobre los pesos ya cuantizados y "uncensored" de AtomicChat. El paquete no modifica los pesos: lo unico propio es una plantilla de chat embebida orientada a flujos de asistente y agente, inspirada en los proyectos TalkToAI Code y Agent Zero.

El modelo base original es Qwen/Qwen4-35B-A3B, y esta edicion se presenta como una adaptacion de plantilla de ejecucion para generacion de texto local, asistencia de codigo e investigacion con llama.cpp o aplicaciones compatibles. La cuantizacion incluida es AD-IQ3_S, con un archivo principal de aproximadamente 31,09 GB (tambien disponible en dos particiones), y la licencia declarada es Apache 2.0.

Su relevancia actual es practica: permite ejecutar localmente un modelo MoE de gran tamano total con solo 3B parametros activos por token, usando una unica descarga en GGUF y un host compatible con plantillas de chat. Conviene tratar esta edicion como experimental, porque el autor indica que los pesos son los del modelo fuente, que las mejoras de rendimiento no estan demostradas y que la edicion empaquetada no se ha evaluado de extremo a extremo dentro de TalkToAI Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun el nombre del modelo y su modelo base Qwen4-35B-A3B; el autor remite a la documentacion upstream para detalles) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el nombre del modelo indica 35B. El propio autor advierte de que el inspector GGUF de Hugging Face puede mostrar un recuento distinto |
| Parametros activos | 3B activos segun el nombre del modelo (Qwen4-35B-A3B); no disponible como detalle verificado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AD-IQ3_S (imatrix), archivo de 31,09 GB; opciones de un solo archivo o dos particiones (00001-of-00002, 00002-of-00002) |
| Idiomas soportados | No disponible (el campo de idiomas esta vacio en el Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp |

Datos adicionales del repositorio: tamano total del repo 62,2 GB, 28.355 descargas, 4 likes, creado el 9 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. Modelo base declarado: AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (revision recompute-20261205, cuantizacion AD-IQ3_S), que a su vez deriva de Qwen/Qwen4-35B-A3B.

## Arquitectura y entrenamiento

La arquitectura es la del modelo Qwen4-35B-A3B, que la nomenclatura identifica como un modelo de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token. Esta edicion no cambia pesos ni entrena: es la cuantizacion AD-IQ3_S generada por AtomicChat (con matriz de importancia, imatrix) mas una plantilla de chat embebida que anade instrucciones de asistente y guia orientada a agentes inspirada en Agent Zero. El autor lo califica expresamente de adaptacion de plantilla de ejecucion, no de nuevo fine-tune.

No se proporcionan datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO, ni detalles sobre la tecnica de decodificacion o mecanismos de atencion. La model card menciona una "Quantum Key function" experimental como referencia dentro de la plantilla, pero aclara que esta release hace inferencia clasica y no ejecuta esa funcion ni realiza computacion cuantica ni declara mejoras de calidad medidas. Una comprobacion basica del modelo fuente con llama.cpp (una resta simple) es todo lo que se reporta como verificacion.

## Capacidades

- Generacion de texto conversacional en local mediante llama.cpp o aplicaciones compatibles con GGUF.
- Asistencia de codigo (etiqueta "coding" en la model card), sin evaluacion publicada de calidad en este paquete.
- Trabajo orientado a agentes: la plantilla embebida incluye instrucciones de asistente y guia estilo Agent Zero, pero la ejecucion de herramientas depende de un host compatible que las proporcione y controle; el modelo no ejecuta herramientas por si mismo.
- Investigacion y experimentacion local (etiquetas "research", "local-llm").
- Modo "uncensored" heredado del modelo fuente, con el matiz ya citado de que el comportamiento de rechazo no se ha evaluado de forma sistematica en esta release.
- Capacidad multilingue: no disponible.
- Capacidades de vision: no evaluadas de forma sistematica, segun el autor.
- Paradigma de expertos con 3B parametros activos, que reduce el coste por token frente a modelos densos equivalentes.

## Casos de uso

- Asistencia de codigo en local con privacidad de datos: los 31 GB de GGUF se cargan en llama.cpp o en un host compatible con la plantilla embebida; valido para completar y revisar codigo sin enviar el codigo a la nube. El autor recomienda revisar el codigo generado porque puede ser incorrecto o inseguro.
- Experimentacion con agentes y tool calling en investigacion: la plantilla de chat incluye guia de asistente/agente y el paper adjunto discute cuando un modelo local deberia dejar de llamar herramientas, con 14/20 casos superados en Windows y 15/20 en Kaggle. Es util como base de reproduccion para evaluar uso de herramientas en local.
- Prototipado de flujos Agent Zero / TalkToAI Code: desarrolladores que quieran probar el comportamiento de la plantilla de chat de estos proyectos pueden cargar el archivo GGUF de un solo bloque y lanzarlo desde el host adecuado, con la salvedad de que la integracion end-to-end no esta verificada por el autor.
- Descarga distribuida por BitTorrent en entornos con red limitada: el autor facilita torrents y magnet URIs (incluido en Academic Torrents), lo que permite obtener el GGUF sin depender unicamente del CDN del Hub, util en clusters academicos o laboratorios.
- Evaluacion de cuantizacion IQ3_S en modelos MoE grandes: para estudios que comparan cuantizaciones de bajo bit sobre arquitecturas MoE, la variante IQ3_S de 31 GB permite medir el impacto en calidad frente a otros niveles del mismo modelo base.
- Comparativa de plantillas de chat frente a los fine-tunes "Research": el paper adjunto compara esta release con dos fine-tunes Research, lo que sirve como caso de estudio metodologico de como evaluar cambios que solo afectan a la plantilla de chat.
- Reproduccion de resultados academicos: el repositorio ofrece contenido y artefactos para reproducir las puntuaciones del estudio en GitHub, adecuado para investigadores que necesitan validar resultados en su propia maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. Los unicos datos cuantitativos reportados provienen del paper adjunto "When should a local model stop calling tools?": la edicion Runtime de archivo unico paso 14 de 20 casos de uso de herramientas en Windows y 15 en Kaggle. El autor indica que el modelo fuente supero una prueba de humo con llama.cpp (una suma/resta sencilla), lo que no constituye un benchmark. La soporte de vision, el comportamiento de rechazo, el uso de herramientas, la velocidad y la calidad de razonamiento no se han evaluado de forma sistematica para esta release.

## Requisitos de hardware

- VRAM o memoria estimada: el archivo GGUF AD-IQ3_S ocupa 31,09 GB. En inferencia real se requiere memoria adicional a la del archivo por el contexto, offloading y configuracion de ejecucion. La particion en dos ficheros no reduce la memoria necesaria.
- GPU recomendadas: el modelo con 3B parametros activos y 31 GB de pesos es adecuado para GPU con 32 GB o mas (por ejemplo, A100 40GB o H100) si se quiere cargar todo en VRAM. En GPU consumer con 24 GB no cabe completamente en VRAM y obligaria a offloading de capas a CPU, con caida de rendimiento.
- Cabe en GPU consumer: parcialmente, con offloading; en RTX 4090 (24 GB) y similares no se carga completo. Requiere al menos 32 GB de memoria total entre VRAM y RAM rapida, y preferiblemente 48-64 GB de RAM si se usa descarga por capas.
- Opciones de despliegue: llama.cpp y su servidor de inferencia (llama-server) son la ruta indicada por el autor, con soporte para GGUF particionado; aplicaciones compatibles con GGUF y plantillas de chat; Ollama o TGI pueden usarse si soportan la arquitectura Qwen4 y la cuantizacion IQ3_S en la version instalada. La model card no certifica compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. No se publican medidas de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-TALKTOAICODE (esta release) | 35B totales / 3B activos segun nombre; 56,4B en metadatos Hub | No disponible | Tool cases 14/20 en Windows, 15/20 en Kaggle segun paper; sin benchmarks generales | Apache 2.0 | Hugging Face, 28.355 descargas, GGUF de 31,09 GB |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (fuente inmediata) | Mismos pesos que esta release | No disponible | Sin benchmarks publicados en la informacion disponible | Apache 2.0 (segun licencia declarada) | Hugging Face, revision recompute-20261205 |
| Qwen/Qwen4-35B-A3B (modelo base original) | 35B totales / 3B activos | No disponible en esta informacion | No disponible | No disponible en esta informacion | Hugging Face |
| Fine-tunes Research mencionados en el paper | No disponible | No disponible | Comparados en el paper frente a esta release | No disponible | GitHub ResearchForumOnline |

Los tres primeros son la misma cadena de derivacion: Qwen original, cuantizacion sin censura de AtomicChat y esta adaptacion de plantilla. La diferencia practica entre TALKTOAICODE y AtomicChat es solo la plantilla de chat y el empaquetado; no hay pesos distintos. Los fine-tunes "Research" del paper son la unica comparativa externa reportada por el autor, pero sus cifras no se desglosan en la informacion disponible.

## Limitaciones y advertencias

- No es un fine-tune: los pesos son identicos a los de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF y las posibles mejoras provienen solo de la plantilla de chat, sin evidencia de rendimiento.
- Estado experimental: el autor senala que el paquete exacto no se ha probado end-to-end dentro de TalkToAI Code y que la compatibilidad con herramientas puede variar por version del runtime.
- Comportamiento "uncensored": al heredar un modelo sin censura, el riesgo de contenido inapropiado o inseguro aumenta; el autor recomienda revisar el codigo y las acciones de herramientas generadas.
- Riesgo de alucinacion y calidad de razonamiento no evaluados; la unica prueba de humo fue una operacion aritmetica simple.
- Idiomas soportados no documentados; el campo de idiomas del Hub esta vacio.
- Contexto no documentado; los usos con ventanas largas no estan respaldados por datos.
- La "Quantum Key function" mencionada en la plantilla es una referencia documental, no se ejecuta y no implica computacion cuantica ni mejoras de calidad.
- Inconsistencia en parametros: el nombre indica 35B y los metadatos del Hub 56.376.690.560; el autor aclara que el inspector GGUF puede mostrar otro valor, pero no se documenta la arquitectura exacta en esta informacion.
- Licencia Apache 2.0 declarada, pero debe revisarse la licencia y terminos de origen del modelo base Qwen y del proyecto AtomicChat antes de uso comercial.
- Descarga: tanto el archivo unico como las dos particiones son el mismo modelo; descargar ambos duplica 31 GB innecesariamente.
- Vision, rechazo y velocidad no evaluados de forma sistematica en esta release.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE
- Modelo fuente GGUF (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Revision fijada del modelo fuente: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/recompute-20261205/gguf
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper "When should a local model stop calling tools?" (PDF): https://huggingface.co/shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE/resolve/main/talktoai-qwen4-paired-evaluation-1.0.pdf
- Paper en GitHub: https://github.com/ResearchForumOnline/research/blob/main/papers/talktoai-qwen4-paired-evaluation-1.0.md
- Artefactos para reproducir las puntuaciones: https://github.com/ResearchForumOnline/research/tree/main/artifacts/talktoai-qwen4-paired-evaluation-1.0
- TalkToAI Code: https://github.com/ResearchForumOnline/TalkToAi-Code
- AgentZERO: https://github.com/ResearchForumOnline/AgentZERO
- Quantum Key function (referencia en plantilla): https://github.com/ResearchForumOnline/AgentZERO/tree/2690116a1f6613ee5fb73ae01bd0ae2683321f8c/big_projects/quantum_key_solver
- Archivo GGUF unico: https://huggingface.co/shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE/resolve/7d8e17fac90eaf5d8a6220ea40a91641c824ef0b/Qwen4-35B-A3B-Uncensored-TALKTOAICODE-IQ3_S-1File-Runtime.gguf
- Torrent (archivo unico): https://huggingface.co/shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE/resolve/main/Qwen4-35B-A3B-Uncensored-TALKTOAICODE-IQ3_S-1File-Runtime.gguf.torrent?download=true
- Magnet URI: https://huggingface.co/shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE/raw/main/Qwen4-35B-A3B-Uncensored-TALKTOAICODE-IQ3_S-1File-Runtime.magnet.txt
- Ficha en Academic Torrents: https://academictorrents.com/details/d9cb8ab73b3f6cc4419851e17bd38b7aa286661b
