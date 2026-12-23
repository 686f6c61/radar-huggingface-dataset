# viliang/pitch-lab-models

## Resumen

`viliang/pitch-lab-models` no es un modelo de lenguaje generativo, sino un repositorio de distribucion que empaqueta copias sin modificar de tres artefactos ONNX empleados por una herramienta de transcripcion musical que se ejecuta en el navegador. El objetivo declarado por el autor es la reproducibilidad y la disponibilidad a largo plazo: evitar que la aplicacion dependa de que repositorios de terceros sigan en linea. Cada fichero es identico byte a byte a su revision de origen, con el SHA-256 documentado en la model card.

El contenido se reparte en dos funciones: separacion de voces mediante SCNet (exportacion ONNX en fp16, procedente de `Ryan5453/unblend`) y deteccion de pulsos musicales mediante Beat This! de CPJKU (junto con su banco de filtros mel, procedentes de `musetric/beat-this-onnx`). El repositorio ocupa aproximadamente 0,1 GB y se publica bajo una licencia mixta: el componente de separacion vocal se comparte con permiso del autor solo para uso no comercial, mientras que los artefactos de Beat This! son MIT.

Es relevante para desarrolladores que construyen pipelines de analisis musical en cliente (web, Electron, apps de escritorio) y necesitan inferencia ONNX ligera sin depender de servicios externos. No contiene pesos de modelos de lenguaje, no tiene ventana de contexto ni capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de audio exportadas a ONNX (SCNet para separacion de fuentes; Beat This! para seguimiento de pulsos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | FP16 en el export de SCNet (`scnet_small_fp16.onnx`); el resto no especificado |
| Idiomas soportados | no disponible (procesamiento de audio, independiente del idioma) |
| Licencia | Mixta: SCNet con permiso del autor solo para uso no comercial; Beat This! y banco mel bajo MIT |
| Formato de pesos | ONNX (`scnet_small_fp16.onnx`, `beat_this.onnx`) y binario de filtros mel (`mel-filterbank.bin`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: agrupa exportaciones ONNX ya existentes. SCNet es una arquitectura de separacion de fuentes musicales (habitualmente empleada para separar voz, bajo, bateria y otros instrumentos) que aqui se distribuye en su variante small en precision FP16, con un fichero de aproximadamente 0,1 GB en total de repo. Beat This! es un modelo de seguimiento de pulsos y tiempos fuertes desarrollado por CPJKU, distribuido con su banco de filtros mel precalculado (`mel-filterbank.bin`) para reproducir el preprocesado espectral de forma consistente.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion de los datasets, el uso de RLHF/DPO ni innovaciones tecnicas concretas de los modelos originales. La unica garantia tecnica verificable es la integridad de los ficheros: la model card incluye el SHA-256 de cada artefacto y la revision fijada (commit) del repositorio de origen, lo que permite auditar que no se han modificado los pesos.

## Capacidades

- Separacion de voces y fuentes musicales a partir de audio (SCNet, export ONNX FP16).
- Deteccion de pulsos (beats) y tiempos fuertes sobre pistas musicales (Beat This!).
- Preprocesado espectral reproducible mediante banco de filtros mel incluido.
- Ejecucion en navegador o en runtime ONNX (WebAssembly, WebGPU, ONNX Runtime) sin depender de servicios remotos.
- Inferencia offline: los tres ficheros son autocontenidos y no requieren descargas adicionales.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No dispone de capacidades multilingues en el sentido de modelos de lenguaje.

## Casos de uso

- Transcripcion musical en el navegador: una aplicacion web carga `scnet_small_fp16.onnx` y `beat_this.onnx` con ONNX Runtime Web para separar la pista vocal y extraer los pulsos antes de estimar notas, sin enviar el audio a un servidor.
- Herramientas de practica para musicos: separar la voz o la base instrumental de una cancion y alinear un metronomo con los pulsos detectados por Beat This! para estudiar una pieza.
- Edicion y remezcla ligera en cliente: generar stems aproximados de voz y acompanamiento en una app de escritorio (Electron, Tauri) usando el export FP16, adecuado para equipos sin GPU dedicada.
- Sincronizacion de visualizaciones y letras: usar la salida de deteccion de pulsos para animar interfaces, karaoke o graficos reactivos al ritmo con latencia local.
- Pipelines de analisis musical por lotes: procesar carpetas de audio en un servidor modesto con ONNX Runtime, extrayendo pulsos y separacion vocal como paso previo a un analisis de tonalidad o estructura.
- Reproducibilidad de investigacion: fijar los SHA-256 documentados para garantizar que experimentos de transcripcion musical partan exactamente de los mismos pesos y preprocesado.
- Distribucion offline en entornos restringidos: empaquetar la herramienta en un entorno sin acceso a Internet, evitando la dependencia de que los repositorios de origen sigan disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa unos 0,1 GB, por lo que la inferencia cabe holgadamente en memoria de CPU y en GPU de gama baja.
- GPU recomendadas: no se especifican; al ser modelos ONNX pequenos, cualquier GPU con soporte ONNX Runtime (o incluso CPU) es suficiente.
- Compatibilidad con GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna mediante ONNX Runtime con backend CUDA, DirectML o WebGPU; no hay datos oficiales de compatibilidad.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), ONNX Runtime Web (WebAssembly/WebGPU), ejecucion en navegador o en apps de escritorio empaquetadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `viliang/pitch-lab-models` | Paquete ONNX de audio (SCNet + Beat This!) | no disponible | no aplica | Mixta (no comercial en SCNet, MIT en Beat This!) | Hugging Face, 0 descargas |
| `Ryan5453/unblend` | Repositorio de separacion vocal (origen de SCNet ONNX) | no disponible | no aplica | Permiso del autor, no comercial | Hugging Face |
| `musetric/beat-this-onnx` | Export ONNX de Beat This! | no disponible | no aplica | MIT | Hugging Face |
| `CPJKU/beat_this` | Modelo original de seguimiento de pulsos | no disponible | no aplica | MIT | GitHub |

La diferencia principal frente a los repositorios de origen es que este paquete agrupa los tres artefactos con revisiones fijadas y hashes verificables, a costa de una licencia mixta que restringe el uso comercial del componente de separacion vocal.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts; cualquier evaluacion como LLM carece de sentido.
- La licencia del componente SCNet permite unicamente uso no comercial segun el permiso del autor; un uso comercial requeriria negociar con los titulares originales.
- La licencia global del repositorio aparece como "other"/"mixed", lo que exige revisar cada fichero por separado antes de redistribuirlo.
- El repositorio no documenta calidad de separacion, metricas (SDR, F-measure) ni condiciones de audio recomendadas (frecuencia de muestreo, duracion maxima).
- No se indican sesgos ni dominios musicales de entrenamiento; el rendimiento en generos poco representados o audio de baja calidad es desconocido.
- No hay informacion sobre latencia, consumo de memoria en tiempo de ejecucion ni requisitos minimos de navegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o soporte comunitario.
- No se especifican idiomas ni metadatos de pipeline; la ausencia de estos campos limita la integracion automatica en frameworks como `transformers`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/viliang/pitch-lab-models
- Origen de SCNet ONNX: https://huggingface.co/Ryan5453/unblend/tree/30b749fd691312b1e4b3f8fe79df0b51cde836cd
- Origen de Beat This! ONNX y banco mel: https://huggingface.co/musetric/beat-this-onnx/tree/4e971bd43753023e1bf961c34a0cb74985cfcb88
- Repositorio original de Beat This! (CPJKU): https://github.com/CPJKU/beat_this
