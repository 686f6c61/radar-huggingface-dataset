# vamskrish/shamverse-streaming-av-native

## Resumen

ShamVerse Continuum | Native Streaming Vision + Voice es un repositorio de investigacion publicado por el usuario vamskrish bajo la marca "ShamVerse Continuum", orientado a percepcion audiovisual en streaming de forma causal y recurrente. El proyecto se presenta como un piloto de investigacion construido desde cero (tag `from-scratch`) con PyTorch, y no como un modelo generativo de proposito general: su objetivo declarado es procesar video pantalla/camara y audio junto con un objetivo de tarea, y emitir propuestas de accion validadas, recibos de herramientas, artefactos y voz opcional.

El estado actual del repositorio es experimental y parcial. El autor indica explicitamente que no existen pesos entrenados nuevos, ni dialogo general, ni captura en vivo desde dispositivo, ni calidad de decodificador de voz, ni ejecucion de herramientas, ni afirmaciones de rendimiento verificadas. El intento de benchmark nativo de diciembre de 2026 fallo durante la ingesta en Kaggle (T4 x2): solo 4 de 19 archivos candidatos se decodificaron y los otros 15 recibieron HTTP 429 de Wikimedia, por lo que la puerta de fuentes independientes detuvo el experimento antes del entrenamiento.

La relevancia de este repositorio es, por tanto, metodologica mas que de producto: documenta componentes medidos de forma aislada (control temporal determinista, un perceptron aprendido de 478.747 parametros y una integracion MCP real con 72 ticks perceptivos) y deja constancia de resultados negativos de ingesta. El tamano del repositorio es de 0.0 GB y no se declara pipeline, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Percepcion audiovisual causal y recurrente (piloto de investigacion); no se detalla la arquitectura interna |
| Parametros totales | 478.747 parametros entrenables en el componente de percepcion aprendida (incluye decodificador de forma de onda de frase fija) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`.pt`: `learned-av-pilot.pt`); libreria `pytorch` |

## Arquitectura y entrenamiento

El autor describe el piloto como un sistema de percepcion audiovisual en streaming con caracter causal y recurrente, disenado para consumir video (pantalla o camara), audio y un objetivo de tarea, y producir propuestas de accion validadas, recibos de herramientas, artefactos, voz opcional y continuacion adaptada. El material disponible no especifica la arquitectura concreta (tipo de bloque, atencion, estado recurrente, numero de capas ni dimensiones), por lo que este dato queda como no disponible.

El entrenamiento previsto para la version nativa de diciembre de 2026 debia usar grabaciones independientes de fauna, agua y ferrocarril, junto con un subconjunto de Google Speech Commands v0.02 (licencia CC BY 4.0) con hablantes disjuntos, mezclado en marcas temporales y relaciones senal-ruido definidas. El protocolo mediria reconocimiento finito de escena y de las clases none/stop/go/other, recall de "stop", falsas alarmas, latencia posterior a la palabra e invarianza exacta de prefijo. Este entrenamiento no llego a ejecutarse: la ingesta fallo en Kaggle v1 sobre T4 x2 tras 47 segundos, con 4 de 19 archivos decodificados y 15 rechazados por HTTP 429 de Wikimedia, y la puerta de fuentes independientes detuvo el experimento antes del entrenamiento. No existe por tanto checkpoint nuevo, ni metrica de precision, latencia o calidad de modelo para esa ejecucion.

Como innovaciones tecnicas documentadas y medidas de forma separada figuran: un componente de control temporal determinista con replay, interrupciones simuladas y comprobaciones de frames obsoletos y plazos virtuales; un componente de percepcion aprendida de 478.747 parametros entrenado en una Tesla T4 con 240/240 de acierto en un holdout sintetico controlado; y una integracion MCP real con servidor JSON-RPC por stdio, 72 ticks perceptivos secuenciales y tres escrituras/lecturas verificadas en una linea temporal en memoria desechable, con 15/15 comprobaciones de control que deniegan acciones no aprobadas, obsoletas, interrumpidas y duplicadas.

## Capacidades

- Procesamiento de entrada audiovisual en streaming: video de pantalla o camara y audio, con un objetivo de tarea como entrada adicional.
- Control temporal determinista: replay de secuencias, interrupciones simuladas y rechazo de frames obsoletos.
- Percepcion aprendida limitada: clasificacion en un holdout sintetico controlado de 240/240 con 478.747 parametros; incluye un decodificador de forma de onda de frase fija.
- Integracion con servidor MCP (Model Context Protocol) mediante JSON-RPC por stdio, con acciones verificadas y comprobaciones de seguridad sobre acciones no aprobadas, obsoletas, interrumpidas y duplicadas.
- Contrato de servicio en modo replay acotado (`serve_contract.py`, `replay-schema.json`), con diez pruebas de validacion de peticiones superadas independientemente de PyTorch.
- No disponible: razonamiento general, dialogo abierto, ejecucion de herramientas en entorno real, captura en dispositivo en vivo, calidad de decodificador de voz y agentes aprendidos de proposito general.
- No disponible: capacidades multilingues, tool calling generico y modo de razonamiento extendido.

## Casos de uso

- Investigacion reproducible en percepcion audiovisual en streaming: el repositorio aporta protocolo, esquema de peticiones y pruebas de validacion, de modo que un grupo de investigacion puede reproducir el contrato de replay y comparar componentes de control temporal frente a medidas deterministas.
- Validacion de seguridad de acciones en agentes con MCP: la integracion con servidor JSON-RPC por stdio y las 15 comprobaciones de control permiten usar el proyecto como banco de pruebas para politicas que deben denegar acciones no aprobadas, obsoletas, interrumpidas o duplicadas antes de conectar un agente a sistemas reales.
- Estudio de invarianza de prefijo en sistemas en streaming: el protocolo mide invarianza exacta de prefijo y latencia posterior a la palabra, util para evaluar si un modelo causal produce la misma decision cuando cambia el punto de corte de la secuencia.
- Diseno de benchmarks con fuentes disjuntas: el caso documentado de fallo de ingesta (4/19 archivos, 15 rechazos HTTP 429) sirve como referencia metodologica sobre puertas de fuente independiente y trazabilidad de licencias en benchmarks de audio y video.
- Prototipado de deteccion de palabras clave en audio con dataset controlado: el subconjunto de Google Speech Commands v0.02 con hablantes disjuntos esta previsto para medir recall de "stop" y falsas alarmas, lo que resulta aplicable a evaluaciones de activadores en entornos simulados.
- Integracion en pipelines de investigacion en Kaggle: los notebooks de entrenamiento y referencia incluidos permiten ejecutar los experimentos de forma aislada, aunque el propio autor advierte de que el intento sobre T4 x2 no llego a entrenar.
- Referencia para auditoria de afirmaciones tecnicas: el repositorio separa explicitamente lo medido de lo no verificado, lo que lo convierte en un ejemplo util para revision de claims en publicaciones de modelos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos medidos que el autor reporta son de componentes aislados y de protocolo, no de un modelo generativo evaluado en tareas estandar:

| Componente | Resultado reportado | Condiciones |
|---|---|---|
| Percepcion aprendida | 240/240 en holdout sintetico controlado; 478.747 parametros entrenables | Una Tesla T4; frases fijas |
| Control temporal | Replay determinista, interrupciones simuladas y comprobaciones de plazos virtuales superadas | Sin latencia fisica medida ni disponibilidad real de 24 horas |
| Integracion MCP | 72 ticks perceptivos, 3 escrituras/lecturas verificadas, 15/15 comprobaciones de control | Controlador determinista con servidor MCP por stdio; sin acciones externas de navegador o escritorio |
| Validacion de contrato offline | 10 pruebas de validacion de peticiones superadas | Independiente de PyTorch |
| Ingesta nativa v1 (diciembre 2026) | Terminada a los 47 segundos; 4/19 archivos decodificados; 15 con HTTP 429 de Wikimedia | Kaggle, T4 x2; sin entrenamiento ni checkpoint resultante |

No hay cifras de MMLU, HumanEval, GSM8K ni de benchmarks audiovisuales estandar, y el autor indica expresamente que no existen resultados de precision, latencia o calidad de modelo para la ejecucion fallida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma concreta. El componente de percepcion entrenable es de 478.747 parametros, por lo que su huella en memoria es minima, pero no se publican requisitos de VRAM para el sistema completo.
- GPU empleadas en los experimentos: Tesla T4 (una unidad) para el piloto de percepcion aprendida; T4 x2 en Kaggle para el intento de benchmark nativo fallido.
- GPU recomendadas: no disponibles; el autor no publica recomendaciones de despliegue.
- Compatibilidad con GPU de consumo: no se indica, aunque el tamano del componente de percepcion entrena en una T4, lo que sugiere que cabe en GPUs de gama media sin cuantizacion, dato no verificado por el autor.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. Se ofrece un contrato de servicio en modo replay acotado (`serve_contract.py`), con la advertencia de que una cola de replay sin estado no es un transporte conversacional ni de streaming en vivo. El checkpoint se distribuye en formato PyTorch (`learned-av-pilot.pt`).
- Latencia y throughput: no disponibles. El autor indica explicitamente que no se ha medido latencia fisica ni disponibilidad real de 24 horas.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vamskrish/shamverse-streaming-av-native | Percepcion AV en streaming causal y recurrente, investigacion | 478.747 (componente de percepcion) | No disponible | Solo componentes aislados (240/240 en holdout sintetico) | No disponible | Repositorio HF, 0 descargas, 0 likes |
| vamskrish/shamverse-duplex-voice-native | Voz duplex | No disponible | No disponible | No disponible | No disponible | Separado del anterior, del mismo autor |
| vamskrish/shamverse-motion-sound-native | Analisis de movimiento y sonido | No disponible | No disponible | No disponible | No disponible | Separado del anterior, del mismo autor |

No se dispone de datos publicados de terceros para establecer una comparativa cuantitativa con modelos audiovisuales de proposito general, por lo que la alternativa queda como no disponible.

## Limitaciones y advertencias

- No existe modelo entrenado para la version nativa de diciembre de 2026: la ingesta fallo antes del entrenamiento y no hay checkpoint, metricas ni calidad de modelo nuevas.
- Las afirmaciones de rendimiento estan limitadas de forma explicita por el autor: sin dialogo general, sin captura en vivo desde dispositivo, sin ejecucion de herramientas, sin calidad de decodificador de voz y sin afirmaciones de rendimiento verificadas.
- El componente de percepcion aprendida es un decodificador de forma de onda de frase fija evaluado en un holdout sintetico controlado: no es razonamiento en dominio abierto ni TTS general.
- La integracion MCP corresponde a un controlador determinista, no a una politica de agente aprendida; no se han medido acciones reales de navegador o escritorio ni rendimiento en tiempo real de dispositivo.
- El contrato de servicio es de replay sin estado y acotado: no debe interpretarse como transporte conversacional ni como streaming en vivo.
- No hay licencia declarada en el repositorio, lo que impide conocer las condiciones de uso comercial y redistribucion.
- No se declaran idiomas soportados ni sesgos conocidos; tampoco hay evaluacion de alucinacion porque no hay componente generativo de texto documentado.
- La procedencia de los datos es un punto critico: 15 de 19 archivos candidatos fueron rechazados por HTTP 429 de Wikimedia, y el propio autor indica que el origen limitado por tasa no se reintentara ni se eludira.
- El repositorio tiene tamano de 0.0 GB y cero descargas y like, por lo que su madurez de produccion es inexistente; conviene tratarlo como material de investigacion en curso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-streaming-av-native
- Modelo relacionado (Duplex Voice): https://huggingface.co/vamskrish/shamverse-duplex-voice-native
- Modelo relacionado (Motion + Sound): https://huggingface.co/vamskrish/shamverse-motion-sound-native
- Notebook de Kaggle del intento de ingesta nativa (version 385877790): https://www.kaggle.com/code/vams2krish/shamverse-synchro-continuum-kaggle?scriptVersionId=385877790
- Log del intento de Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-synchro-continuum-kaggle/log?scriptVersionId=385877790
- Notebook de entrenamiento de percepcion aprendida en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-learned-av-kaggle
- Artefactos citados en la model card (relativos al repositorio): `NATIVE-AV-PENDING-RELEASE.md`, `experiment.py`, `ShamVerse_Synchro_Continuum_Kaggle.ipynb`, `source-license-manifest.json`, `serve_contract.py`, `replay-schema.json`, `test_contract.py`, `temporal-benchmark.json`, `LEARNED-AV-METRICS.json`, `ARCHITECTURE-CORRECTION.pdf`, `architecture-correction.tex`, `STREAMING-AGENT-MCP-REPRODUCTION.zip`, `STREAMING-AGENT-RESULTS.json`, `STREAMING-AV-MANUSCRIPT-v2.pdf`, `STREAMING-AV-OVERLEAF-v2.zip`, `learned-av-pilot.pt`, `ShamVerse_Learned_AV_Kaggle.ipynb`, `ShamVerse_Learned_AV_Demo.mp4`, `run-reference.ipynb`, `reference-run.json`
