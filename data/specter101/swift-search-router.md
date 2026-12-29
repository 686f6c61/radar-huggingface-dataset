# Specter101/swift-search-router

## Resumen

Swift Search Router es un clasificador de intencion de busqueda disenado para navegadores con IA. Dado un texto de consulta ya confirmado por el usuario, el modelo predice si conviene sugerir un asistente de IA o mantener la busqueda en la web. Lo distribuye el usuario Specter101 en Hugging Face como instantanea de un paquete nativo de Swift (repositorio manavo-o/swift-search-router), y no es una red neuronal profunda: es una regresion logistica dispersa con 2.886 pesos distintos de cero, cuantizados en centesimas de logit.

El problema que resuelve es concreto: en el omnibox de un navegador conviven busquedas web y peticiones que se benefician de un asistente. Un clasificador de este tipo permite decidir localmente, sin llamadas de red ni dependencias de Python, Transformers o endpoints de inferencia. Su huella de inferencia es de 34 KiB en tablas de consulta, lo que lo hace adecuado para ejecutarse dentro de la aplicacion y para respetar ajustes de privacidad opt-in.

Es relevante ahora por su enfoque de despliegue en el dispositivo ("on-device") y por su coste practicamente nulo: en evaluacion sintetica independiente reporta 57 ns por consulta en Apple M4 para ingles general y 124 ns en consultas con digitos. No contiene parametros de un transformer ni ventana de contexto classica; las entradas de mas de 2.048 bytes UTF-8 se clasifican por defecto como busqueda web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica dispersa con caracteristicas de palabra, pares, posicion y forma de la consulta; segundo pase para consultas con digitos |
| Parametros totales | 2.886 pesos distintos de cero (cuantizados en centesimas de logit) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entradas de mas de 2.048 bytes UTF-8 se clasifican por defecto como busqueda web |
| Tipos de cuantizacion | Pesos cuantizados en centesimas de un logit (sin especificar formato adicional) |
| Idiomas soportados | Ingles (en); otros idiomas no validados |
| Licencia | MIT |
| Formato de pesos | Codigo Swift generado (`IntentWeights.swift`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una regresion logistica dispersa entrenada con un trainer en Swift (`Training/train-search.swift`). Extrae caracteristicas de palabra, pares de palabras, posicion y forma de la consulta, y aplica una segunda pasada especifica para consultas con digitos, que anade una correccion aprendida para cantidades e identificadores. Existe un umbral de IA de +0,10; la API devuelve un booleano, no una probabilidad calibrada.

Los datos de entrenamiento son un corpus sintetico; la model card indica que los paneles de evaluacion se generaron de forma independiente al corpus de entrenamiento. No se detallan el numero de tokens ni la composicion exacta del dataset, ni se mencionan fases de RLHF, DPO o ajuste por preferencias. La reproducibilidad se apoya en una herramienta `make check` que regenera y compara los pesos, prueba la API y ejecuta los benchmarks de ambos paneles.

## Capacidades

- Clasificacion binaria de intencion de busqueda: sugiere asistente de IA o busqueda web.
- Deteccion de consultas con digitos mediante un pase de correccion especifico.
- Ejecucion local en el dispositivo con 34 KiB de tablas de consulta.
- Sin llamadas de red, sin dependencias de machine learning externas y sin recogida de consultas ni historial de navegacion.
- Integracion nativa en Swift mediante Swift Package Manager.
- Soporte de caracteristica de forma de consulta y posicion de terminos, sensible a prefijos y estructuras cortas.
- API booleana simple (`SearchIntent.predict`), adecuada para usarse como senal de preferencia en el navegador.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision, audio ni soporte multilingue validado.

## Casos de uso

- Omibox de navegador en el dispositivo: clasificar cada consulta confirmada antes de mostrar sugerencias, respetando un ajuste opt-in y una opcion manual de busqueda web; el coste de 57-124 ns por consulta permite ejecutarlo en el hilo de interfaz sin degradar la experiencia.
- Navegadores centrados en privacidad: el clasificador no hace llamadas de red ni depende de endpoints alojados, por lo que la decision de enrutar a IA se toma localmente y solo con el consentimiento del usuario.
- Filtrado previo en asistentes de IA: evitar enviar consultas que son claramente busquedas web (nombres propios, descargas, productos) al proveedor de IA, reduciendo coste y exposicion de datos.
- Cumplimiento normativo y auditoria: al ser codigo Swift abierto con licencia MIT y pesos generados reproducibles, un equipo puede revisar y versionar el comportamiento del enrutador en su propia aplicacion.
- Prototipado de funciones de "AI omnibox" en aplicaciones Apple: la API booleana y el ejemplo ejecutable de omnibox sirven para incorporar una senal de intencion en pocas lineas de Swift.
- Investigacion sobre enrutado de consultas: como linea base ligera para comparar clasificadores de intencion mas complejos en el mismo conjunto de consultas.

## Benchmarks y rendimiento

| Panel sintetico independiente | Aciertos | Web enviado a IA | IA enviado a web | Latencia en caliente |
|---|---:|---:|---:|---:|
| Ingles general (`Evaluation/general.tsv`) | 293/308 (95,13%) | 9 | 6 | 57 ns/consulta |
| Consultas con digitos (`Evaluation/numeric.tsv`) | 286/295 (96,95%) | 3 | 6 | 124 ns/consulta |

Las mediciones se realizaron con el clasificador publico en Apple M4, macOS, Swift 6.4.2 en modo release. Los tiempos son medianas de nueve medias por lote, cada una con 500 pasadas tras el calentamiento, y excluyen la politica del navegador, las llamadas de red y la carga de ficheros. No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo ocupa 34 KiB en tablas de consulta y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; las mediciones publicadas usan Apple M4 (CPU de Apple Silicon).
- GPU de consumo: cabe en cualquier dispositivo, incluidos portatiles y telefonos, al no depender de memoria grafica.
- Opciones de despliegue: paquete nativo de Swift (Swift Package Manager, libreria `SearchRouter`); no se soportan vLLM, llama.cpp, Ollama ni TGI porque no hay pesos en safetensors ni GGUF.
- Latencia y throughput: 57 ns por consulta en ingles general y 124 ns en consultas con digitos en Apple M4; el rendimiento puede variar segun hardware y carga.

## Comparativa con modelos similares

No disponible: no hay datos en la informacion proporcionada sobre clasificadores de intencion de busqueda comparables con parametros, contexto, rendimiento y licencia medidos en el mismo escenario.

## Limitaciones y advertencias

- El entrenamiento y los paneles de evaluacion son sinteticos; no se ha validado con trafico real de navegacion.
- Solo se ha validado el ingles; otros idiomas quedan sin soporte comprobado.
- Entradas de mas de 2.048 bytes UTF-8 se clasifican por defecto como busqueda web, lo que trunca consultas muy largas.
- La salida es booleana con un umbral de +0,10, no una probabilidad calibrada; no debe interpretarse como confianza.
- El benchmark mide solapamiento normalizado y admite parafrasis similares y etiquetas ambiguas; los errores de enrutado pueden darse en ambos sentidos (9 web a IA y 6 IA a web en el panel general).
- La prediccion es una preferencia, no consentimiento del usuario para enviar texto a un proveedor; debe mantenerse el enrutado automatico en opt-in y con anulacion manual.
- La API debe invocarse solo despues de resolver URL, comandos, marcadores y elecciones explicitas del usuario.
- Licencia MIT: permite uso comercial, reformulacion y redistribucion con atribucion y aviso de licencia; no se indican restricciones adicionales.
- La latencia publicada excluye la carga de ficheros y la politica del navegador, por lo que el coste real en produccion sera mayor.

## Enlaces

- Hugging Face: https://huggingface.co/Specter101/swift-search-router
- Repositorio GitHub: https://github.com/manavo-o/swift-search-router
- Instalacion con Swift Package Manager: https://github.com/manavo-o/swift-search-router#add-to-your-browser
- Etiqueta Swift v0.1.0: https://github.com/manavo-o/swift-search-router/tree/0.1.0
- Pesos del modelo: ./Sources/SearchRouter/IntentWeights.swift (en el repositorio)
- Ejemplo de omnibox ejecutable: https://github.com/manavo-o/swift-search-router/tree/main/Examples/Omnibox
- Guia de integracion en texto plano: ./llms.txt (en el repositorio)
- Guia de integracion y entrenamiento: ./SWIFT.md (en el repositorio)
- Panel de evaluacion general: ./Evaluation/general.tsv (en el repositorio)
- Panel de evaluacion numerico: ./Evaluation/numeric.tsv (en el repositorio)
- Licencia MIT: ./LICENSE (en el repositorio)
- Instantanea de codigo fuente (commit d9fd366): https://github.com/manavo-o/swift-search-router/commit/d9fd366978c3d52ace495930591eb2175a8f973d
- Citacion de software: https://github.com/manavo-o/swift-search-router/blob/main/CITATION.cff
- Integracion en RadianTweaks: https://github.com/super-original/RadianTweaks
