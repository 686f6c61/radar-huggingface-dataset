# wolfiesch/Howl-Qwen4-35B-A3B-Q4

## Resumen

Howl-Qwen4-35B-A3B-Q4 es un paquete de pesos cuantizados en Q4 del modelo MoE Qwen4-35B-A3B, preparado por el desarrollador wolfiesch para el motor de inferencia Howl v0.1 preview, orientado a Apple silicon (Metal). No es un checkpoint de Transformers ni un GGUF: los ficheros bajo `weights/howl-model` son especificos de Howl, con pesos de expertos divididos, y se acompanan de un borrador DFlash2 convertido a Q4 con agrupacion de 64.

El repositorio no publica una ficha tecnica convencional del modelo, sino un protocolo de prueba reproducible: un script que descarga los pesos, construye un worker nativo y repite siete casos de chat publicos tres veces cada uno en un Mac fisico con exactamente 16 GB de memoria unificada, verificando coincidencia exacta con el texto de referencia, condiciones de parada, recuento de tokens, presion de memoria normal y cero uso de swap.

Su relevancia es acotada pero concreta: sirve para validar si un MoE de aproximadamente 35B parametros totales, cuantizado a Q4 y con decodificacion especulativa mediante borrador, puede ejecutarse en un equipo Apple silicon de 16 GB sin swap. El propio autor advierte que es una vista previa para desarrolladores y que todavia faltan resultados de Macs fisicos de 16 GB; la referencia de respuestas se genero en un M4 Pro de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de la familia Qwen4; pesos de expertos divididos en el pack Q4 de Howl |
| Parametros totales | 35B (segun la denominacion Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3B (segun la denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 para el modelo base; Q4 con agrupacion de 64 (group-64 Q4) para el borrador DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | pack especifico de Howl (`weights/howl-model`), no Transformers ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mixture of experts con unos 35B parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. El paquete de Howl convierte ese checkpoint a un Q4 con los pesos de expertos divididos, y anade un borrador DFlash2 de RadixArk convertido a group-64 Q4, que el motor emplea para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, porque la ficha del repositorio no documenta el entrenamiento del modelo base. La innovacion tecnica destacable del paquete es el propio formato: pesos preparados para un worker nativo en Metal, con verificacion de integridad por contenido del bundle fijado (pack `base-8efc6d13`, fuente `8af488993937906211de5c520815a81a4bc7a321`) y hashes de release publicados.

## Capacidades

- Generacion de texto conversacional: el protocolo de prueba ejecuta siete casos de chat publicos, repetidos tres veces cada uno.
- Razonamiento y codigo: no hay evaluacion publicada en este repositorio; las capacidades heredadas de Qwen4-35B-A3B no se detallan.
- Decodificacion especulativa: el pack incluye un borrador DFlash2 en Q4 group-64 para acelerar la generacion.
- Ejecucion local en Apple silicon: worker nativo compilado con Xcode command-line tools y Metal Toolchain.
- Monitorizacion de memoria: el test registra RSS pico del worker, contadores de presion de memoria, swap y swapouts.
- Metricas de generacion: tiempo hasta el primer texto visible, tiempo total y mayor hueco entre fragmentos visibles, por turno.
- Capacidades multilingues: no disponibles.
- Tool calling, agentes, vision y audio: no disponibles.

## Casos de uso

- Validacion de memoria en Mac de 16 GB: el proposito principal del repositorio es comprobar si un MoE de 35B en Q4 puede completar 21 peticiones (siete casos por tres repeticiones) sin presion de memoria ni swap en un equipo fisico con 16 GB de memoria unificada.
- Pruebas de reproducibilidad de inferencia: el script exige coincidencia exacta con el texto de referencia, las condiciones de parada y el recuento de tokens de un M4 Pro de 24 GB, lo que permite detectar divergencias numericas entre builds y versiones de Metal.
- Evaluacion de decodificacion especulativa: al incluir un borrador DFlash2 en Q4 group-64, el paquete sirve para medir el efecto del borrador sobre el tiempo hasta el primer token y el throughput en hardware Apple.
- Benchmarking de motores de inferencia locales: los JSON de resultados (familia de Mac, chip, memoria, version de macOS, hashes de release e intento, RSS pico, swap y tiempos por turno) permiten comparar Howl con otras alternativas en el mismo equipo.
- Desarrollo de motores para Apple silicon: el repositorio incluye el codigo fuente del worker y un archivo ejecutable `.pyz` con comprobacion previa de elegibilidad, util para quien integra o audita el motor.
- Auditoria de privacidad en pruebas comunitarias: el protocolo excluye usuario, hostname, numero de serie, rutas locales, marcas de tiempo, prompts, texto generado y logs, de modo que el fichero `share.json` puede compartirse con riesgo bajo de fuga de datos.
- Verificacion de integridad de pesos: los hashes de release y la verificacion por contenido del bundle permiten validar que los pesos descargados no han sido alterados antes de ejecutar el worker.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo define un criterio de aprobado o suspenso basado en coincidencia exacta con una referencia de texto, condiciones de parada, recuento de tokens, presion de memoria normal y cero swap; no incluye puntuaciones de MMLU, HumanEval, GSM8K ni similares. La referencia `chat.json` se genero en un M4 Pro de 24 GB y no constituye un resultado de 16 GB.

## Requisitos de hardware

- Memoria unificada: exactamente 16 GB en un Mac Apple silicon fisico, con macOS 15 o superior y sesion nativa de Terminal; el equipo debe estar enchufado, con la tapa abierta y el resto de aplicaciones cerradas.
- Espacio en disco: 32 GB para la descarga y al menos 45 GB libres en el SSD de destino tras instalar las herramientas de desarrollo, en una carpeta local fuera de iCloud Drive.
- Herramientas: Xcode command-line tools y Metal Toolchain, verificables con `xcrun -f metal` y `xcrun -f metallib`; se recomienda `hf` y Python 3.12.
- Tiempo de ejecucion: hasta 20 minutos para la verificacion y una hora para la generacion tras la compilacion, segun el autor.
- Estado del sistema: si el Monitor de Actividad muestra swap en uso, hay que reiniciar antes de empezar; el Mac debe permanecer inactivo durante la compilacion y la prueba.
- VRAM estimada en otras plataformas: no disponible; el paquete esta orientado a memoria unificada de Apple silicon y no se documenta despliegue en GPU dedicadas.
- Opciones de despliegue: worker nativo de Howl v0.1 preview compilado desde el codigo incluido; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el protocolo mide tiempo hasta el primer texto visible, tiempo total y mayor hueco entre fragmentos, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Howl-Qwen4-35B-A3B-Q4 | 35B totales, ~3B activos (MoE) | no disponible | sin benchmarks; solo test de memoria y reproducibilidad | apache-2.0 | Hugging Face, pack especifico de Howl |
| Qwen4-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible | no disponible en esta informacion | no disponible en esta informacion | Hugging Face (checkpoint base) |
| Qwen4-35B-A3B-Dflash2 | 35B totales, ~3B activos (MoE) | no disponible | no disponible en esta informacion | no disponible en esta informacion | Hugging Face (borrador DFlash2) |

Los dos modelos comparables son los propios checkpoints de origen, no alternativas independientes: Howl-Qwen4-35B-A3B-Q4 es una conversion Q4 de Qwen4-35B-A3B con el borrador DFlash2 empaquetado. No se dispone de datos de otros modelos de la misma categoria para una comparativa de rendimiento.

## Limitaciones y advertencias

- Vista previa para desarrolladores: el autor indica explicitamente que es un developer preview y que faltan resultados de Macs fisicos de 16 GB.
- Referencia no representativa: `chat.json` se genero en un M4 Pro de 24 GB, no en un equipo de 16 GB, y mide reproducibilidad y comportamiento de memoria, no calidad de codigo.
- Formato no estandar: los pesos bajo `weights/howl-model` no son un checkpoint de Transformers ni un GGUF, por lo que no se pueden cargar con las herramientas habituales.
- Requisitos estrictos de hardware: solo Apple silicon fisico con exactamente 16 GB, macOS 15 o superior, Metal Toolchain y espacio libre suficiente; no se documenta soporte para otras plataformas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; el test no mide calidad de las respuestas.
- Idiomas y contexto: no disponibles, por lo que no se puede confirmar cobertura multilingue ni longitud de ventana.
- Licencia: el paquete se declara apache-2.0, pero las licencias del modelo base y del borrador se distribuyen en ficheros separados (`target.LICENSE`, `draft.LICENSE`) que conviene revisar antes de uso comercial.
- Autoinforme: los resultados devueltos por los participantes son self-reports, sin verificacion independiente.
- Ejecucion de codigo de terceros: el propio repositorio pide revisar `run.py` y `report.py` antes de ejecutarlos; conviene auditar el archivo `.pyz` y el codigo fuente incluido.
- Privacidad: el protocolo excluye datos sensibles de `share.json`, pero el resto de ficheros, en especial logs y registros de instalacion, deben mantenerse privados.
- Descargas y likes: el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que refleja su caracter experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wolfiesch/Howl-Qwen4-35B-A3B-Q4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Aviso de conversion: https://huggingface.co/wolfiesch/Howl-Qwen4-35B-A3B-Q4/blob/1b7ed6cf61f7940e8f6251294959a9a4a84b0348/weights/howl-model/NOTICE
- Licencia del codigo de Howl: https://huggingface.co/wolfiesch/Howl-Qwen4-35B-A3B-Q4/blob/1b7ed6cf61f7940e8f6251294959a9a4a84b0348/LICENSE
- Hashes de release: https://huggingface.co/wolfiesch/Howl-Qwen4-35B-A3B-Q4/blob/1b7ed6cf61f7940e8f6251294959a9a4a84b0348/release.json
- Herramientas de Apple: https://developer.apple.com/documentation/xcode/downloading-and-installing-additional-xcode-components
- Cliente `hf`: https://formulae.brew.sh/formula/hf
- Python 3.12: https://formulae.brew.sh/formula/python@3.12
