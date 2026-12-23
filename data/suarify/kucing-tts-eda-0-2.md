# Suarify/kucing-tts-eda-0.2

## Resumen

Kucing TTS: Eda es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado como parte de la serie Kucing TTS. Se trata de un modelo compacto de una sola voz femenina, descrito por el autor como "suave y cálida", empaquetado en un único fichero ONNX de 8,46 MB que puede ejecutarse en navegador (WebGPU o WASM) o en un solo hilo de CPU en Node.js y Python.

El modelo resuelve el problema de generar voz en malayo con un despliegue mínimo: el repositorio completo ocupa unos 8,7 MB e incluye el grafo de conversión grafema-fonema (G2P) basado en reglas, la configuración y el código de inferencia. Su relevancia radica en el tamaño (unos 7,9 millones de pesos en int8) y en la velocidad declarada: aproximadamente 24 veces tiempo real en un hilo de CPU con ONNX Runtime y 4,4 veces en navegador sobre WASM.

La arquitectura es un decodificador compacto de tipo fuente-filtro (source-filter) para habla malaya, con salida de audio float32 a 24 kHz. La versión 0.2 introduce un grafo seguro para WebGPU (sin operaciones float64 y con límites de slice int64 acotados), manteniendo los pesos de la versión 0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto source-filter para habla malaya |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de texto con troceado automático) |
| Tipos de cuantizacion | int8 en pesos, constantes fp16, bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8,46 MB) |

## Arquitectura y entrenamiento

El modelo emplea un decodificador compacto de tipo fuente-filtro (source-filter) orientado a habla malaya. El front-end de texto es un sistema G2P (grafema-fonema) basado en reglas desarrollado por el propio proyecto. El fichero de pesos publicado contiene 7.795.388 pesos en int8, con constantes en fp16 y bases DFT generadas, lo que da un total de 8.461.467 bytes (8,46 MB, 8,07 MiB). El repositorio completo, incluyendo G2P, configuración y código de inferencia, ocupa unos 8,7 MB.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras utilizadas, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. La versión 0.2 no modifica los pesos respecto a la 0.1: el cambio se limita a hacer el grafo seguro para WebGPU, eliminando operaciones float64 y acotando los límites de slice int64.

## Capacidades

- Síntesis de voz en malayo a partir de texto, con salida de audio float32 a 24 kHz.
- Voz única femenina ("Eda"), descrita como suave y cálida.
- Ejecución en navegador mediante WebGPU o WASM.
- Ejecución en Node.js y Python en un solo hilo de CPU con ONNX Runtime.
- Front-end G2P basado en reglas para la conversión de texto malayo a fonemas.
- Troceado automático de textos largos (puede alterar el ritmo de la locución).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de avisos y notificaciones en aplicaciones web: el modelo puede integrarse en el navegador vía WASM o WebGPU para leer mensajes en malayo sin depender de servicios en la nube, gracias a su tamaño de 8,46 MB y su velocidad de 4,4 veces tiempo real en WASM.
- Asistentes de voz embebidos en dispositivos con recursos limitados: al ejecutarse en un solo hilo de CPU a unas 24 veces tiempo real con ONNX Runtime, es adecuado para Raspberry Pi, routers o dispositivos IoT que necesiten locución en malayo.
- Accesibilidad en interfaces web: lectura en voz alta de contenido para usuarios con discapacidad visual en sitios en malayo, aprovechando la ejecución local en el navegador sin enviar texto a terceros.
- Generación de audiolibros o podcasts de bajo coste: para textos largos en malayo, el modelo trocea automáticamente la entrada y puede procesarse por lotes en CPU; conviene revisar el ritmo en los puntos de corte.
- Prototipado rápido de productos de voz: el paquete de 8,7 MB con G2P, configuración y código de inferencia permite poner en marcha una demo funcional en minutos con `Kucing.from_pretrained`.
- Locución de contenido educativo o informativo en malayo: para anuncios, tutoriales o resúmenes hablados donde no se requiera calidad de estudio y se acepte la naturaleza sintética de la voz.
- Pruebas de integración continua de pipelines de audio: el modelo puede usarse como generador determinista de audio en tests automatizados de aplicaciones de voz, dado su reducido tamaño y su ejecución en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha medido el CER (tasa de error de caracteres) para la voz Eda, ni UTMOS, ni pruebas de escucha humana. Los únicos datos de rendimiento publicados son de velocidad, medidos sobre la voz Elena y no cronometrados por separado para Eda:

| Metrica | Valor | Nota |
|---|---|---|
| Velocidad en CPU (ONNX Runtime) | ~24x tiempo real | Un solo hilo de CPU |
| Velocidad en navegador (WASM) | ~4,4x tiempo real | Medido sobre la voz Elena |
| CER | No disponible | No medido para Eda |
| UTMOS | No disponible | No medido |
| Prueba de escucha humana | No disponible | No realizada |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el modelo es tan pequeño (8,46 MB en int8) que la memoria necesaria es mínima, aunque no se publican cifras concretas.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU o en navegador con WebGPU.
- Cabe en cualquier GPU de consumo y en CPU de un solo hilo; no requiere acelerador dedicado.
- Opciones de despliegue: ONNX Runtime (Python y Node.js), navegador con WebGPU o WASM mediante `@suarify/kucing-tts`, y el paquete Python `kucing` (`Kucing.from_pretrained`).
- Latencia y throughput: aproximadamente 24 veces tiempo real en un hilo de CPU con ONNX Runtime y 4,4 veces en navegador sobre WASM (medido sobre la voz Elena).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS: Eda | ~7,9 M (int8) | No disponible | CER no medido; ~24x RT en CPU | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas de TTS en malayo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Calidad no verificada: el autor no ha medido CER, UTMOS ni realizado pruebas de escucha humana; recomienda escuchar el resultado antes de desplegarlo.
- No es calidad de estudio: la voz es sintética y compacta, con las limitaciones propias de un modelo de 7,9 millones de parámetros.
- Pronunciación de nombres propios, acrónimos y préstamos del inglés: el G2P basado en reglas puede equivocarse en estos casos.
- Sin puntuación publicada de code-switching (cambio de idioma): no se conoce su comportamiento con texto mixto malayo-inglés.
- El troceado de textos largos puede alterar el ritmo de la locución en los puntos de corte.
- Solo soporta malayo (ms); no hay soporte multilingüe documentado.
- Obligación de transparencia: el autor solicita indicar explícitamente que la voz es sintética cuando se utilice.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones indicadas en el fichero `NOTICE` del repositorio.
- Repositorio con 88 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-eda-0.2
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/Suarify/kucing-tts-web
- Paquete npm: `@suarify/kucing-tts`
- Paquete Python: `kucing`
