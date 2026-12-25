# Tarkanozel/TurkTokenizer

## Resumen

TurkTokenizer es un tokenizador morfologico para turco desarrollado por Tarkan Özel (usuario Tarkanozel). A diferencia de un tokenizador BPE puro, descompone las palabras turcas en raiz y sufijos segun su funcion sintactica en la oracion, codifica las analisis que puede resolver con confianza mediante identificadores morfologicos y recurre a BPE en los casos dudosos. La version publicada en esta ficha es la 0.2.0-rc.2, distribuida como binario portable para Windows x64 escrito en Rust.

El proyecto resuelve un problema concreto del procesamiento del turco: la aglutinacion y la armonia vocal generan una cantidad muy alta de formas superficiales por raiz, lo que fragmenta la cobertura de los tokenizadores BPE convencionales. TurkTokenizer mantiene la capacidad de reconstruir el texto original byte a byte desde la secuencia de identificadores, incluyendo espacios y puntuacion, algo relevante para tareas donde la fidelidad de la decodificacion importa, como el entrenamiento de modelos de lenguaje o la evaluacion de la tokenizacion.

La version RC2 conserva los 345.127 identificadores de tokens de la fase P21 y anade una mejora en la precision de las decisiones morfologicas: sobre los conjuntos DEV y P225 las aceptaciones correctas pasan de 22.021 a 22.259 y las incorrectas bajan de 388 a 150. El proyecto no es un modelo de lenguaje, sino un componente de preprocesado; no ofrece integracion con `AutoTokenizer` de Transformers y se usa mediante su propia interfaz de linea de comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador hibrido: analizador morfologico (raiz y sufijos) con respaldo de BPE a nivel de byte |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el analisis operaria por palabra y oracion) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Propia denominada turktokenizer-rc2; el codigo original del proyecto esta bajo Apache-2.0, con componentes de datos bajo CC BY-SA y CC BY-NC-SA recogidos en THIRD_PARTY_NOTICES |
| Formato de pesos | No aplica; se distribuye un binario portable para Windows x64 en Rust junto a los directorios `bin`, `data` y `models` |
| Tamano del repositorio | 0,0 GB (el paquete principal para Windows x64 ocupa 30,44 MiB) |
| Tamano de vocabulario | 345.127 identificadores de token (conservados desde P21) |
| Plataforma soportada | Windows x64 (ejecutable Rust; funciona sin conexion y sin Python ni compilador) |
| Integracion con Transformers | No; no existe soporte de `AutoTokenizer` |

## Arquitectura y entrenamiento

Sobre la arquitectura de procesamiento, el usuario de la informacion proporcionada no describe una red neuronal, sino un sistema de tokenizacion compuesto por tres modulo se denominados A1, A3 y A2. A1 genera las posibles secuencias de raiz y sufijos para una palabra; A3 las ordena usando el contexto de la oracion; y A2 acepta la solucion seleccionada o deja la codificacion en manos del componente BPE. En la version RC2 los tres selectores y sus decisiones asociadas se han unificado en un unico paquete Rust con 21 pasos de contexto.

El componente no morfologico es un BPE basado en bytes, con el que se cubren las partes donde la descomposicion morfologica no es fiable. El proyecto declara que toda la secuencia de identificadores permite recuperar el texto original exacto, incluidos espacios y signos de puntuacion, lo que verifica comparando la salida de `encode` y `decode` sobre la misma frase.

La calidad reportada por el autor se mide sobre los conjuntos DEV y P225, reutilizados durante el desarrollo: en RC2 hay 22.259 aceptaciones correctas (frente a 22.021 en RC1), 150 incorrectas (frente a 388), 1.297 con etiqueta de referencia ambigua, 4.634 que vuelven a BPE y 110 posiciones divididas. El propio autor advierte que, al reutilizar esos dos conjuntos durante el desarrollo, la tabla mide la evolucion entre versiones y no el rendimiento sobre texto nuevo; para medir el exito en textos nuevos se necesita una evaluacion independiente. En la auditoria de instalacion limpia, 2.497 frases produjeron decisiones y 99.675 identificadores identicos a los de la referencia en Rust sobre la misma maquina Windows.

El origen conceptual del proyecto es el articulo "Bilim Dili Turkce" de Tarkan Özel, fechado el 16.12.2015. La evolucion documentada menciona P21, donde se fijaron las identidades de raiz y sufijos; P119, centrado en la eficiencia del motor Rust; y RC2, que fusiona los selectores en un unico paquete.

## Capacidades

- Descomposicion morfologica del turco: separa raiz, sufijos de plural, posesivos y casos segun la funcion de la palabra en la oracion, con ejemplos explicitos de desambiguacion como la palabra "bolumu" (posesivo frente a acusativo).
- Codificacion determinista de raices y sufijos: emite identificadores especificos para las analisis. que superan los criterios de confianza.
- Respaldo BPE a nivel de byte: cubre lo que la morfologia no resuelve con garantias, incluidos acronimos, extranjerismos y errores tipograficos.
- Reconstruccion reversible exacta: `encode` y `decode` devuelven el texto original, incluidos espacios y puntuacion.
- Analisis de la ruta de codificacion por rango, mediante el comando `analyze`, que muestra si cada tramo se ha codificado como `MORPH` o como `BPE`.
- Interfaz de linea de comandos con salida JSON: comandos `encode`, `decode`, `analyze` y la verificacion `--verify`.
- Ejecucion offline: el paquete incluye ejecutable, datos y modelos, sin dependencias de Python ni compilador de Rust.
- Capacidades de generacion de texto, razonamiento, codigo, vision, tool calling y agentes: no disponibles; no es un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: el tokenizador reduce el numero de segmentos necesarios para representar formas aglutinadas y mantiene informacion morfologica explicita en la secuencia de identificadores, lo que puede servir para estudiar la calidad de la segmentacion frente a un BPE estandar.
- Trazabilidad de la decodificacion: al garantizar la recuperacion byte a byte del texto, el tokenizador es util para distintas etapas de entrenamiento o conversion de corpus donde se necesita reconstruir exactamente la entrada original a partir de los identificadores.
- Analisis sintactico ligero en tuberias de PLN para turco: la desambiguacion de sufijos segun el contexto de la oracion (por ejemplo, distinguir posesivo de acusativo) alimenta sistemas de etiquetado, lematizacion o indexacion sin tener que instalar un analizador morfologico completo aparte.
- Evaluacion y auditoria de tokenizadores: el comando `analyze` permite inspeccionar, rango a rango, si una palabra se ha codificado como `MORPH` o ha caido a `BPE`, util para diagnosticar donde falla el sistema en un corpus propio.
- Preprocesado de corpus en entornos Windows sin gestor de entornos: el paquete ZIP portable se puede ejecutar en una maquina Windows x64 sin Python ni Rust instalados y sin conexion, con lo que encaja en entornos de investigación con una estacion de trabajo aislada.
- Validacion de integridad de la instalacion: el script `--verify` y la comprobacion de SHA-256 del ZIP permiten confirmar antes de tratar datos que el binario y los recursos coinciden con la version publicada.
- Comparacion de estrategias de tokenizacion: el conjunto de pruebas reportado (22.259 aceptaciones correctas y 4.634 retornos a BPE sobre 28.450 posiciones) permite comparar a nivel de posicion y no solo a nivel de fragmentos agregados.

## Benchmarks y rendimiento

La informacion publicada incluye un estudio comparativo entre versiones del propio tokenizador sobre los conjuntos DEV y P225. No hay puntos de referencia. comparativos frente a otros tokenizadores (por ejemplo, BPE generico o SentencePiece) ni frente a modelos de lenguaje.

| Conjunto DEV y P225 web | RC1 | RC2 |
|---|---|---|
| Aceptacion correcta | 22.021 | 22.259 |
| Aceptacion incorrecta | 388 | 150 |
| Aceptacion con etiqueta de referencia ambigua | 1.297 | 1.297 |
| Retorno a BPE | 4.634 | 4.634 |
| Posicion dividida | 110 | 110 |

Tres precisiones importantes sobre esa tabla: los dos conjuntos se reutilizaron durante el desarrollo, por lo que los numeros miden la variacion entre versiones y no el rendimiento sobre datos nuevos; el autor remite a una evaluacion independiente para ese caso; y los puntos totales de comparacion son 28.450, coherentes con las sumas de ambas columnas.

En la auditoria de instalacion limpia se indica que 2.497 frases produjeron decisiones y 99.675 identificadores identicos a la referencia en Rust sobre la misma maquina Windows.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros de modelos de lenguaje, lo cual es esperable porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo de lenguaje y no se ejecuta en GPU.
- Aceleracion: no se describe aceleracion por GPU ni por otro acelerador en la informacion disponible; el motor publicado es Rust para Windows x64 y se distribuye como ejecutable portable.
- Sistema operativo: Windows x64, segun el paquete v0.2.0-rc.2. No se mencionan builds para Linux, macOS, ARM ni WebAssembly.
- Espacio de disco: el paquete descargable ocupa 30,44 MiB; el directorio raiz de datos (`data`) y (`models`) se mantiene junto a `bin`.
- Dependencias de entorno: no requiere Python ni compilador de Rust; funciona sin conexion.
- Despliegue: interfaz de linea de comandos (`bin/turktokenizer.exe`) con subcomandos `encode`, `decode`, `analyze` y `--verify`; no se describe servidor HTTP, integracion con vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de componente.
- Latencia y throughput: no disponible; la informacion publicada no incluye medidas de velocidad sobre documentos.
- Existe un directorio `native/src/engine` en el repositorio de Rust con el codigo fuente del motor, aunque la distribucion proporcionada no esta pensada para compilar.

## Comparativa con modelos similares

La informacion proporcionada no permite aportar cifras de otros tokenizadores turcos. La tabla siguiente recoge esa carencia de forma explicita.

| Criterio | TurkTokenizer v0.2.0-rc.2 | BPE generico de un LLM multilingue | SentencePiece con modelo morfologico | Analizador morfologico turco clasico |
|---|---|---|---|---|
| Tipo | Tokenizador morfologico con respaldo BPE en byte | Tokenizador BPE subword | Tokenizador subword con normalizacion configurable | Analisis morfologico sin codificacion de tokenizador |
| Parametros | no disponible | no disponible | no disponible | no disponible |
| Longitud de contexto | no disponible | no disponible | no disponible | no disponible |
| Tamano de vocabulario | 345.127 identificadores | no disponible | no disponible | no disponible |
| Reversibilidad exacta | Si, verificada en el ejemplo `encode`/`decode` | Depende del implementador | Depende de la configuracion de normalizacion | No aplica |
| Licencia | turktokenizer-rc2; codigo Apache-2.0 con componentes CC BY-SA y CC BY-NC-SA | no disponible | no disponible | no disponible |
| Plataforma | Windows x64 portable | no disponible | no disponible | no disponible |

No se proporcionan datos de comparacion con tokenizadores concretos de modelos como Llama, Mistral o Gemma porque la informacion disponible no los incluye.

## Limitaciones y advertencias

- Artefacto en version candidata: la etiqueta 0.2.0-rc.2 indica release candidate; puede haber cambios en el formato de identificadores, en los comandos o en los datos antes de la version estable.
- Sin integracion con Transformers: el autor indica explicitamente que no existe soporte de `AutoTokenizer`; usarlo en una tuberia que espera un tokenizador de la libreria requiere un adaptador.
- Plataforma unica: solo se publica binario para Windows x64 en la informacion disponible; no hay builds para Linux ni macOS, que son los sistemas habituales en servidores de produccion.
- Metodologia de evaluacion limitada: los conjuntos DEV y P225 se reutilizaron durante el desarrollo; los resultados de la tabla no son una medida del rendimiento en texto nuevo y el propio autor pide una evaluacion independiente.
- Etiquetas ambiguas pendientes: 1.297 posiciones quedan con la etiqueta de referencia ambigua y 4.634 se delegan a BPE; en esas zonas el sistema no aporta la descomposicion morfologica.
- Vocabulario muy grande para un tokenizador especifico de un idioma: los 345.127 identificadores implican una matriz de embeddings mas grande que en los tokenizadores subword de vocabulario reducido, lo que afecta al presupuesto de parametros si se usa con un modelo de nueva construccion.
- Alcance linguistico: solo turco (etiqueta `tr`); no se documenta comportamiento sobre otros idiomas, ni sobre transliteraciones o texto conversacional.
- Riesgo de alucinacion: no aplica en sentido estricto al no ser un modelo generativo, pero si existe riesgo de analisis morfologico incorrecto en formas ambiguas; la tabla reporta 150 aceptaciones incorrectas sobre la evaluacion del autor.
- Licencia no estandar: el campo de licencia es `other` con nombre `turktokenizer-rc2`; el codigo es Apache-2.0, pero los recursos de datos y modelo pueden estar bajo CC BY-SA y CC BY-NC-SA. En particular, los componentes con clausula NC no permiten uso comercial sin revisar antes `THIRD_PARTY_NOTICES.md`.
- Ausencia de garantias de rendimiento en produccion: no hay cifras publicadas de throughput ni de latencia por documento, ni de memoria en ejecucion al procesar corpus grandes.
- Model card en turco e ingles parcial: la documentacion publicada esta redactada sobre todo en turco; los ejemplos de uso estan adaptados a PowerShell en Windows x64.
- Nivel de actividad del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica ecosistema de uso practicamente inexistente y ausencia de retroalimentacion externa verificada.

## Enlaces

- Hugging Face: https://huggingface.co/Tarkanozel/TurkTokenizer
- Repositorio GitHub del proyecto: https://github.com/ozelturktarkan/TurkTokenizer
- Notas de la version v0.2.0-rc.2: https://github.com/ozelturktarkan/TurkTokenizer/releases/tag/v0.2.0-rc.2
- Motor Rust (fuente): https://github.com/ozelturktarkan/TurkTokenizer/tree/main/experiments/p607_bagimsiz_rust_rc2/rc2/native/src/engine
- Ejemplos de proceso por lotes, JSON y compilacion: https://github.com/ozelturktarkan/TurkTokenizer/blob/main/experiments/p607_bagimsiz_rust_rc2/rc2/README.md
- Resultados de la auditoria de instalacion limpia: https://github.com/ozelturktarkan/TurkTokenizer/blob/main/experiments/p607_bagimsiz_rust_rc2/SONUC.md
- Historial de desarrollo: https://github.com/ozelturktarkan/TurkTokenizer/blob/main/docs/GELISIM.md
- Indice de experimentos: https://github.com/ozelturktarkan/TurkTokenizer/blob/main/experiments/README.md
- Articulo "Bilim Dili Turkce" (PDF): https://github.com/ozelturktarkan/TurkTokenizer/blob/main/docs/Bilim-Dili-Turkce-Tarkan-Ozel.pdf
- Licencia del codigo Apache-2.0: https://huggingface.co/Tarkanozel/TurkTokenizer/blob/main/LICENSE
- Avisos de terceros y condiciones CC BY-SA / CC BY-NC-SA: https://huggingface.co/Tarkanozel/TurkTokenizer/blob/main/THIRD_PARTY_NOTICES.md
- Descarga del binario Windows x64 (30,44 MiB): https://huggingface.co/Tarkanozel/TurkTokenizer/resolve/v0.2.0-rc.2/TurkTokenizer-v0.2.0-rc.2-windows-x64-rust.zip?download=true
- Suma de verificacion SHA-256 del paquete: https://huggingface.co/Tarkanozel/TurkTokenizer/resolve/v0.2.0-rc.2/TurkTokenizer-v0.2.0-rc.2-windows-x64-rust.zip.sha256?download=true
