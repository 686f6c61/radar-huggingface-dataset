# Suarify/kucing-tts-arif-0.2

## Resumen

Kucing TTS: Arif es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, distribuido como un unico fichero ONNX cuantizado de 8,46 MB (8,07 MiB). Forma parte de la serie Kucing TTS y se presenta como una voz masculina mas grave dentro de la coleccion, con un decodificador compacto de tipo source-filter disenado especificamente para habla en malayo. No es un modelo generativo de gran tamano: es un vocoder y decodificador de voz pensado para ejecutarse en entornos muy restringidos, como un navegador (WebGPU o WASM) o un unico hilo de CPU en Node.js o Python.

El modelo resuelve el problema de disponer de TTS en malayo con un coste computacional minimo y sin dependencias de GPU dedicada. Incluye un front end de G2P (grapheme-to-phoneme) basado en reglas para el malayo y genera audio float32 a 24 kHz. Su relevancia actual reside en su huella: alrededor de 7,9 millones de pesos int8 (7.795.388 pesos contados directamente del fichero ONNX) y un repositorio completo de unos 8,7 MB con G2P, configuracion y codigo de inferencia.

La version 0.2 mantiene los pesos de 0.1 sin cambios y solo modifica el grafo para hacerlo compatible con WebGPU (sin operaciones float64 y con limites de slice int64 acotados). No hay CER, UTMOS ni pruebas de escucha humana publicadas, por lo que la calidad debe considerarse no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto source-filter para sintesis de voz (no es un transformer de lenguaje) |
| Parametros totales | Aproximadamente 7,9 millones (7.795.388 pesos int8 contados del ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto largo se trocea en fragmentos, lo que puede alterar el ritmo) |
| Tipos de cuantizacion | Peso int8 con constantes fp16 en `onnx/model_quantized.onnx` |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un unico fichero por voz) |

## Arquitectura y entrenamiento

Arquitectura source-filter compacta que combina un front end de G2P basado en reglas para el malayo con un decodificador de voz. La frecuencia fundamental (F0) esta escalada x0,5 para situar la voz en el rango masculino natural. El grafo despacha a ONNX Runtime y, en la version 0.2, se ha saneado para WebGPU: sin operaciones float64 y con limites de slice int64 acotados. Los pesos son int8 con constantes fp16 y las bases DFT se generan en tiempo de ejecucion, lo que explica el reducido tamano del fichero.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, horas de audio, composicion del corpus ni sobre la existencia de fases de RLHF, DPO o ajuste fino con preferencias. El autor declara que es un modelo independiente de Suarify, con atribucion en el fichero `NOTICE` y terminos en `LICENSE`.

## Capacidades

- Sintesis de voz en malayo a partir de texto con un unico fichero ONNX por voz.
- Generacion de audio en float32 a 24 kHz.
- Ejecucion en navegador mediante WebGPU o WASM, y en Node.js o Python sobre un unico hilo de CPU.
- Front end de G2P basado en reglas para el malayo.
- Voz masculina grave gracias al escalado de F0 x0,5.
- Compatibilidad WebGPU garantizada en la version 0.2.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Avisos por voz en aplicaciones web en malayo: el modelo se ejecuta directamente en el navegador (WebGPU o WASM), por lo que se pueden leer mensajes o alertas sin enviar texto a un servidor ni depender de conexion.
- Asistentes de voz en el borde (edge): con 8,46 MB de modelo y 24x de tiempo real en un hilo de CPU, encaja en dispositivos con memoria limitada para anuncios hablados de un solo turno.
- Prototipos rapidos de TTS en malayo: el repositorio incluye G2P, configuracion y codigo de inferencia, lo que permite obtener audio en minutos sin infraestructura GPU.
- Generacion masiva de clips de audio para contenido educativo o noticiero: al ejecutarse a aproximadamente 24 veces tiempo real en CPU, es viable generar lotes de locuciones cortas en servidores sin GPU.
- Accesibilidad web: lectura de textos dinamicos en malayo dentro de una pagina o aplicacion, con la salvedad de que debe indicarse que la voz es sintetica.
- Aplicaciones offline en Node.js: sintesis en procesos backend sin llamadas a servicios externos, usando el paquete `@suarify/kucing-tts`.
- Doblaje o locucion de pruebas en pipelines de contenido: utiles como voz provisional en malayo antes de una locucion humana, siempre con la advertencia de calidad no verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (CER, UTMOS ni pruebas de escucha humana) para Arif; el autor indica explicitamente que no hay CER medido y que la calidad debe considerarse no verificada.

Datos de velocidad publicados (medidos sobre la voz Elena, no cronometrados por voz):

| Metrica | Valor |
|---|---|
| Velocidad en CPU (1 hilo, ONNX Runtime) | Aproximadamente 24x tiempo real |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real |
| CER en malayo | No disponible (no medido) |
| UTMOS | No disponible (no medido) |
| Prueba de escucha humana | No disponible (no medida) |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU. El fichero de pesos ocupa 8,46 MB (8,07 MiB).
- GPU recomendadas: no requiere GPU; opcionalmente cualquier GPU con soporte WebGPU para ejecucion en navegador.
- Caben en GPU de consumo: si, aunque no es necesario; el modelo esta pensado para CPU y navegador.
- Opciones de despliegue: ONNX Runtime en Python y Node.js (`kucing` / `@suarify/kucing-tts`), navegador con WebGPU o WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU con ONNX Runtime; aproximadamente 4,4x en WASM en navegador.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (TTS en malayo con formato ONNX compacto).

## Limitaciones y advertencias

- Calidad no verificada: no hay CER, UTMOS ni prueba de escucha humana publicados; el autor recomienda escuchar antes de desplegar.
- No es calidad de estudio.
- El G2P basado en reglas puede pronunciar mal nombres propios, siglas y prestamos del ingles; no hay puntuacion publicada de cambio de codigo (code-switching).
- El texto largo se trocea, lo que puede modificar el ritmo de la locucion.
- La salida es habla sintetica: debe indicarse explicitamente cuando se utilice.
- Sin garantia: el modelo y sus salidas se ofrecen AS IS, sin garantia de ningun tipo, expresa o implicita, y Suarify no asume responsabilidad por su uso.
- Licencia Apache 2.0, compatible con uso comercial, pero sujeta al aviso de ausencia de garantia anterior.
- No se dispone de informacion sobre sesgos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-arif-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
