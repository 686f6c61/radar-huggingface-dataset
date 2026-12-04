# vashqu/ariadne-search-pack

## Resumen

ARIADNE search pack es un paquete de dos modelos empaquetados por el desarrollador vashqu para alimentar el sitio estatico ARIADNE, una herramienta que empareja descripciones de pacientes griegos con ensayos clinicos disponibles en Grecia. El paquete combina un modelo de traduccion griego-ingles (Helsinki-NLP/opus-mt-tc-big-el-en) y un codificador de consultas biomedicas (ncbi/MedCPT-Query-Encoder), ambos convertidos a ONNX de 8 bits para ejecutarse en el navegador mediante Transformers.js y WebAssembly.

El objetivo es permitir que el visitante escriba una descripcion de su condicion en griego y obtenga coincidencias con ensayos clinicos sin que ningun dato salga de su dispositivo: todo el procesamiento ocurre localmente en el navegador. El pack resuelve el problema de la barrera linguistica y de la busqueda semantica en el dominio biomedico en un contexto de privacidad estricta, algo relevante para aplicaciones sanitarias donde el envio de datos personales a servidores externos plantea problemas de cumplimiento.

No se trata de un modelo entrenado desde cero, sino de una distribucion reproducible de dos modelos existentes, con pesos cuantizados a 8 bits, verificacion por SHA-256 y un script de reconstruccion determinista. El repositorio ocupa 0,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos independientes: transformer seq2seq (traduccion, base opus-mt-tc-big) y encoder tipo BERT (codificador de consultas biomedicas, MedCPT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX de 8 bits (int8) para ambos modelos |
| Idiomas soportados | griego (el) y ingles (en) |
| Licencia | cc-by-4.0-and-public-domain (CC-BY-4.0 para el traductor, dominio publico para MedCPT) |
| Formato de pesos | ONNX (dentro de un pack para Transformers.js) |

## Arquitectura y entrenamiento

El paquete agrupa dos componentes con funciones distintas. El primero es Helsinki-NLP/opus-mt-tc-big-el-en, un modelo de traduccion automatica neuronal de la familia OPUS-MT (arquitectura transformer encoder-decoder) especializado en el par griego-ingles, tomado en la revision a69108562775c6727edf3540346f9d8900b73634. El segundo es ncbi/MedCPT-Query-Encoder, un encoder biomedico basado en transformers disenado para generar representaciones densas de consultas en el dominio clinico, tomado en la revision d83a36cc6b8e3a5c5e9d9d6ba156808c1643dcbc.

El autor no entrena ningun modelo nuevo: la aportacion consiste en la conversion a ONNX int8, el empaquetado para Transformers.js, la fijacion de revisiones y la verificacion de integridad. El script pages/pack.py del repositorio ARIADNE reconstruye cada fichero byte a byte desde los checkpoints originales en un entorno fijado, y pages/search_pack.json registra tamano y SHA-256 de cada archivo, que el sitio comprueba tras la descarga. No se documentan en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens ni tecnicas de alineacion (RLHF/DPO) de los modelos base.

## Capacidades

- Traduccion automatica de texto griego a ingles (modelo opus-mt-tc-big-el-en).
- Generacion de embeddings de consultas en el dominio biomedico y de ensayos clinicos (MedCPT-Query-Encoder).
- Busqueda semantica por similitud entre la descripcion traducida del paciente y el corpus de ensayos clinicos.
- Ejecucion integra en el navegador del visitante mediante Transformers.js y WebAssembly, sin envio de datos a servidores.
- Verificacion de integridad de los ficheros descargados mediante SHA-256.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito; sus capacidades se limitan a traduccion y recuperacion semantica.

## Casos de uso

- Emparejamiento de pacientes con ensayos clinicos: el visitante describe su condicion en griego, el traductor la pasa a ingles y el encoder genera un embedding que se compara con el corpus de ensayos en Grecia para devolver los mas afines.
- Aplicacion sanitaria con privacidad estricta: al ejecutarse en el navegador, permite ofrecer busqueda de ensayos sin transmitir datos personales, lo que facilita el cumplimiento de normativas de proteccion de datos.
- Portal estatico sin backend: el pack encaja en sitios alojados en GitHub Pages o CDN, ya que no requiere servidor de inferencia ni GPU en el lado del servicio.
- Prototipado de buscadores biomedicos multilingues: sirve como base para experimentar con recuperacion semantica griego-ingles en dominios clinicos con coste de infraestructura nulo.
- Investigacion sobre traduccion en el dominio medico: el par de modelos permite estudiar como afecta la traduccion automatica a la calidad de la recuperacion de informacion clinica.
- Educacion y divulgacion para pacientes griegos: permite explorar ensayos disponibles en su idioma sin conocimientos de ingles ni registro previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en el navegador del cliente: no requiere GPU dedicada; se ejecuta en CPU mediante WebAssembly con Transformers.js.
- Tamano total del pack: 0,4 GB, que el visitante debe descargar y cachear; conviene disponer de conexion estable.
- Memoria: los pesos int8 reducen la huella, pero el consumo concreto en el navegador no esta documentado en la informacion disponible.
- Despliegue: orientado a navegador (Transformers.js + ONNX Runtime Web); para uso en servidor habria que adaptar los ficheros ONNX a otros runtimes, no documentado por el autor.
- Latencia y throughput: no disponibles; dependen del dispositivo del visitante y del navegador.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| ARIADNE search pack (este) | Pack traduccion + encoder biomedico | el, en | ONNX int8 | CC-BY-4.0 + dominio publico | Si (Transformers.js) |
| Helsinki-NLP/opus-mt-tc-big-el-en (original) | Traduccion seq2seq | el, en | safetensors/PyTorch | CC-BY-4.0 | No de forma nativa |
| ncbi/MedCPT-Query-Encoder (original) | Encoder biomedico | en | PyTorch | Dominio publico | No de forma nativa |

Frente a los modelos originales, el pack anade cuantizacion int8, empaquetado para navegador y verificacion de integridad, a costa de una posible perdida de precision por la cuantizacion, no cuantificada en la informacion disponible.

## Limitaciones y advertencias

- Herramienta de investigacion, no dispositivo medico: el propio autor advierte que las traducciones y los resultados de busqueda pueden contener errores.
- La cuantizacion a 8 bits puede degradar la calidad de la traduccion y de los embeddings respecto a los checkpoints originales; no se documenta el impacto.
- Cobertura limitada a griego e ingles; no admite otros idiomas.
- Depende de la calidad del corpus de ensayos clinicos indexado; la relevancia de los resultados no esta garantizada.
- Requiere que el navegador soporte WebAssembly y disponga de recursos suficientes para cargar 0,4 GB de pesos.
- Licencias mixtas: el traductor es CC-BY-4.0 (requiere atribucion) y el encoder es dominio publico por ser obra del Gobierno de EE. UU.; conviene revisar LICENSE.md antes de un uso comercial.
- Riesgo de alucinacion o de traduccion erronea de terminos clinicos, con posibles consecuencias si el usuario interpreta los resultados como consejo medico.

## Enlaces

- Repositorio del pack: https://huggingface.co/vashqu/ariadne-search-pack
- Repositorio del sitio ARIADNE: https://github.com/vashqu/ariadne
- Modelo base de traduccion: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-el-en
- Modelo base del encoder: https://huggingface.co/ncbi/MedCPT-Query-Encoder
