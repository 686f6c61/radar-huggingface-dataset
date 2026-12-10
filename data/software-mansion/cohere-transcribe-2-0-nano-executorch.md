# software-mansion/cohere-transcribe-2.0-nano-ExecuTorch

## Resumen

Cohere Transcribe 2.0 nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por CohereLabs. Esta ficha concreta corresponde a la exportacion realizada por Software Mansion para el runtime ExecuTorch, empaquetada como un programa `.pte` listo para ejecutarse en dispositivo (on-device) a traves de la libreria React Native ExecuTorch. El modelo base resuelve el problema de transcripcion de audio multilingue con marcas de tiempo a nivel de palabra, y su variante ExecuTorch lo orienta a aplicaciones moviles y de borde donde no se desea enviar audio a un servidor.

La exportacion incluye un unico programa con tres metodos (`encode`, `decode` y `align`) y emplea cuantizacion mixta XNNPACK de 8 bits (8da4w con cabecera, proyector y decodificador en 8da8w), lo que reduce el artefacto a unos 307 MiB. Soporta 14 idiomas, entre ellos espanol, ingles, frances, aleman, japones, coreano, chino, arabe y griego. Su relevancia actual radica en que permite transcripcion local, privada y sin conexion en un entorno movil con una calidad cercana al modelo en fp32.

La licencia es Apache 2.0, lo que facilita su integracion en productos comerciales. No obstante, la informacion disponible se limita a la model card de la exportacion; los detalles de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base Cohere Transcribe 2.0 nano; exportado a ExecuTorch) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio por pasada: 35 s) |
| Tipos de cuantizacion | 8da4w mixta (lineales en 8da4w, grupo 32; cabecera, proyector y decodificador en 8da8w) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (programa compilado para runtime ExecuTorch v1.6.0) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0 nano (tipo de transformer, numero de capas, dimensiones ocultas ni datos de entrenamiento). Lo que si se documenta es la estructura de la exportacion: un unico programa ExecuTorch con tres metodos diferenciados. `encode` procesa el audio de entrada, `decode` genera la transcripcion y `align` produce marcas de tiempo a nivel de palabra, apoyandose en un tokenizador de alineamiento especifico (`alignment_tokenizer.json`) que es identico al del modelo original.

La cuantizacion aplicada es mixta: el decodificador, el proyector y la cabecera de salida se mantienen en 8da8w (8 bits con activaciones de 8 bits), mientras que el resto de capas lineales usan 8da4w con tamano de grupo 32. Esta decision busca preservar la calidad de las partes mas sensibles del modelo (generacion y proyeccion) mientras se reduce el peso de las capas de mayor volumen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra mediante el metodo `align`, util para subtitulado y sincronizacion.
- Procesamiento por pasadas de hasta 35 segundos de audio por invocacion.
- Inferencia on-device sin conexion a red, a traves del runtime ExecuTorch.
- Integracion con React Native ExecuTorch para aplicaciones moviles multiplataforma.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling ni agentes; el modelo es exclusivamente ASR.

## Casos de uso

- Subtitulado automatico en aplicaciones moviles: usando los metodos `decode` y `align`, la app puede generar subtitulos con tiempos por palabra sin enviar el audio a un servidor, lo que reduce latencia y protege la privacidad del usuario.
- Notas de voz transcritas en local: una aplicacion de productividad puede convertir grabaciones de hasta 35 segundos por pasada en texto editable, encadenando pasadas para audios mas largos.
- Asistentes de voz en dispositivos de borde: al ejecutarse con ExecuTorch y cuantizacion de 8 bits, el modelo cabe en el almacenamiento de un movil moderno y permite dictado offline en 14 idiomas.
- Transcripcion de reuniones con marcas de tiempo: el metodo `align` facilita la busqueda dentro de la transcripcion y la generacion de capitulos o resumenes posteriores.
- Accesibilidad para personas con discapacidad auditiva: la transcripcion en tiempo (casi) real en dispositivo permite mostrar el habla como texto en conversaciones presenciales sin depender de conectividad.
- Aplicaciones de campo sin cobertura: tecnicos o investigadores que trabajan en entornos sin red pueden dictar observaciones y obtener transcripciones en el propio dispositivo.
- Cumplimiento normativo y privacidad: sectores como salud o legal pueden transcribir audio sensible sin que salga del dispositivo, apoyandose en la licencia Apache 2.0 para su integracion comercial.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible comparan la variante cuantizada con el modelo en fp32, midiendo WER (CER para coreano y japones) en modo limpio y con idioma especificado:

| Idioma | fp32 | Esta exportacion (8da4w mixta) |
|---|---|---|
| en | 11,3 | 11,1 |
| fr | 6,6 | 6,3 |
| de | 8,4 | 8,4 |
| ko | 5,1 | 5,6 |
| ja | 4,2 | 4,2 |

La degradacion es minima en la mayoria de idiomas; el caso mas desfavorable es coreano, con un aumento de 0,5 puntos en CER. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR, ni datos de WER para el resto de idiomas soportados.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto `.pte` pesa aproximadamente 307 MiB; el consumo en tiempo de ejecucion depende del backend y del audio procesado, pero es apto para dispositivos moviles de gama media-alta.
- GPU recomendadas: no aplica en el contexto de ExecuTorch; el backend es XNNPACK, orientado a CPU (ARM) en dispositivos moviles.
- Cabe en GPU de consumo: si, en terminos de tamano, aunque esta exportacion esta pensada para CPU movil; para escritorio se usaria el modelo base original.
- Opciones de despliegue: React Native ExecuTorch (via el registro de modelos de la libreria) o cualquier runtime ExecuTorch v1.6.0 compatible. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La ventana de 35 segundos por pasada condiciona el diseno de pipelines para audios largos.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas (por ejemplo, Whisper de OpenAI u otros modelos ASR de tamano nano). Se indica "no disponible" para parametros, contexto y rendimiento comparativo de terceros.

| Modelo | Parametros | Contexto/audio | Licencia | Formato on-device |
|---|---|---|---|---|
| Cohere Transcribe 2.0 nano (ExecuTorch) | no disponible | 35 s por pasada | Apache 2.0 | `.pte` (ExecuTorch) |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos del modelo base; se recomienda evaluar el WER por idioma y por acento antes de usarlo en produccion.
- Riesgo de alucinacion o de transcripciones erroneas en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- La ventana de 35 segundos por pasada obliga a segmentar audios largos, lo que puede introducir errores en las fronteras entre segmentos.
- La exportacion esta ligada a ExecuTorch v1.6.0; ExecuTorch no garantiza compatibilidad hacia adelante, por lo que runtimes mas antiguos pueden fallar al cargar el `.pte`.
- El metodo `align` requiere el tokenizador de alineamiento adicional (`alignment_tokenizer.json`); sin el no se obtienen marcas de tiempo.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano por si anaden restricciones adicionales.
- No se documentan capacidades de diarizacion, traduccion ni deteccion de idioma automatica; el idioma debe especificarse en la inferencia segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/cohere-transcribe-2.0-nano-ExecuTorch
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Libreria React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentacion de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Recetas de exportacion (exporter): https://github.com/software-mansion-labs/executorch-export-recipes/tree/main/exporter_models/cohere_transcribe
