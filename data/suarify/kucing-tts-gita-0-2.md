# Suarify/kucing-tts-gita-0.2

## Resumen
Kucing TTS: Gita es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, disenado como una voz femenina suave y suave dentro de la serie Kucing TTS. Se trata de un modelo compacto: el peso principal en formato ONNX cuantizado ocupa 8,46 MB (8,07 MiB) y contiene aproximadamente 7,9 millones de pesos int8, lo que lo hace apto para ejecucion en un navegador (WebGPU o WASM) o en un unico hilo de CPU en Node.js y Python mediante ONNX Runtime.

El modelo utiliza un decodificador compacto de tipo source-filter para sintesis de voz en malayo, con un front-end de texto basado en reglas (G2P, grapheme-to-phoneme). Su utilidad practica reside en su extremadamente bajo requirimiento de recursos: puede integrarse en entornos edge, aplicaciones web y pipelines ligeros sin necesidad de GPU dedicada, con velocidades reportadas de aproximadamente 24 veces tiempo real en un hilo de CPU y 4,4 veces en navegador sobre WASM. La version 0.2 corrige el grafo para compatibilidad con WebGPU (sin operaciones float64 y con limites de slice int64 acotados) manteniendo los pesos de la version 0.1.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto para sintesis de voz (TTS), exportado a ONNX; front-end G2P basado en reglas |
| Parametros totales | ~7,9 M (7.795.388 pesos int8 contados en el archivo ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto largo se trocea en chunks) |
| Tipos de cuantizacion | int8 para los pesos, fp16 para las constantes; bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8.461.467 bytes / 8,46 MB / 8,07 MiB); repo completo ~8,7 MB con G2P, config y codigo de inferencia |

## Arquitectura y entrenamiento
El modelo se describe como un decodificador compacto source-filter para voz en malayo. El front-end de texto emplea un G2P basado en reglas del proyecto, con correcciones especificas para palabras como "setengah" (sin /h/ final) y para el termino code-switched en ingles "confirmed" (pronunciado como "kohn-firm"). La salida de audio es float32 a 24 kHz, tal como se muestra en el ejemplo de uso en Python.

No se proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de alineamiento o refuerzo (RLHF/DPO). Tampoco se detalla el proceso de entrenamiento ni los metodos de preprocesado. La version 0.2 introduce cambios en el grafo ONNX para compatibilidad con WebGPU: elimina operaciones float64 y acota los limites de slice int64, sin modificar los pesos respecto a la version 0.1.

## Capacidades
- Sintesis de voz (text-to-speech) en malayo a 24 kHz con salida float32.
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en Node.js y Python sobre un unico hilo de CPU con ONNX Runtime.
- Front-end G2P integrado basado en reglas para malayo, con correcciones para palabras especificas y prestamos del ingles.
- Empaquetado compacto: un archivo ONNX por voz.
- No se reportan capacidades de clonacion de voz, control de prosodia, emocion, vision, audio understanding ni tool calling.

## Casos de uso
- Integracion web sin backend: el modelo puede ejecutarse directamente en el navegador del usuario mediante WebGPU o WASM para locuciones de interfaz, avisos o lectura de contenido, evitando llamadas a servidores externos y reduciendo la latencia percibida.
- Aplicaciones edge en Node.js: un unico archivo ONNX de 8,46 MB y ejecucion en un hilo de CPU permiten incrustar sintesis de voz en herramientas CLI, bots o servicios ligeros sin GPU.
- Generacion de audio en Python para prototipos: el snippet de uso con `Kucing.from_pretrained(...)` permite generar audio float32 a 24 kHz en entornos de investigacion o pruebas de concepto.
- Audiolibros o lectura de texto en malayo: con fragmentacion de texto largo en chunks, el modelo puede narrar documentos o articulos en malayo a ~24x tiempo real en CPU.
- Accesibilidad en aplicaciones locales: lectura en voz alta de notificaciones, mensajes o interfaces en malayo para usuarios con discapacidad visual, ejecutandose sin depender de servicios en la nube.
- Sistemas de informacion publica en malasia: anuncios, avisos o contenidos institucionales en malayo generados offline en dispositivos de bajo consumo, con la advertencia de que la calidad no es de estudio y debe escucharse antes de publicar.
- Pruebas de pipelines TTS multi-voz (serie Kucing): al compartir arquitectura y formato con otras voces de la serie (por ejemplo, Elena), sirve para evaluar integracion de multiples voces en un mismo runtime ONNX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (CER, UTMOS ni test de escucha humana) en la informacion disponible. El autor indica explicitamente que no se ha medido CER para Gita y que la calidad debe considerarse no verificada.

| Metrica | Resultado | Contexto |
|---|---|---|
| Velocidad CPU (1 hilo, ONNX Runtime) | ~24x tiempo real | Medido sobre Elena, no cronometrado por voz |
| Velocidad navegador (WASM) | ~4,4x tiempo real | Medido sobre Elena, no cronometrado por voz |
| Velocidad WebGPU | No disponible | — |
| CER | No disponible (no medido) | — |
| UTMOS | No disponible (no medido) | — |
| Test de escucha humana | No disponible (no medido) | — |

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en CPU; en GPU/navegador, el consumo es minimo dado el tamano de 8,46 MB del archivo ONNX (~7,9 M pesos int8), pero no se publican cifras de VRAM.
- GPU recomendadas: no disponibles; el modelo no esta pensado para GPU dedicada. Se menciona soporte en navegador via WebGPU y WASM.
- Cabe en consumer GPU: si, en cualquier GPU moderna con soporte WebGPU, aunque no es su escenario principal; el modelo esta disenado para CPU de un hilo.
- Opciones de despliegue: ONNX Runtime en Python, Node.js, navegador (WebGPU o WASM). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~24x tiempo real en un hilo de CPU y ~4,4x en WASM en navegador (medidas sobre Elena, no por voz). No se publican cifras de latencia absoluta.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada. La referencia mas cercana es la propia serie Kucing TTS (por ejemplo, la voz Elena, usada para las mediciones de velocidad), pero no se publican especificaciones comparativas detalladas por voz.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS: Gita 0.2 | ~7,9 M | No aplica | No disponible (CER no medido) | Apache 2.0 | ONNX en Hugging Face |
| Elena (Kucing TTS) | No disponible | No aplica | Referencia de velocidad (~24x CPU, ~4,4x WASM) | No disponible en la informacion | No disponible |
| Otros modelos TTS malayo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Calidad no verificada: no se ha medido CER, UTMOS ni test de escucha humana; el autor recomienda escuchar antes de publicar.
- No es calidad de estudio: el propio autor lo declara explicitamente.
- Errores de pronunciacion en nombres propios, acronimos y prestamos del ingles debido al G2P basado en reglas.
- No hay puntuacion publicada para code-switching (malayo-ingles).
- El texto largo se trocea en chunks, lo que puede alterar el ritmo de la locucion.
- Solo malayo (ms): no se reporta soporte para otros idiomas.
- Es voz sintetica: el autor pide indicar explicitamente que el habla es sintetica cuando se use.
- Licencia Apache 2.0, pero con clausula de ausencia de garantia: el modelo y sus salidas se entregan "AS IS", sin garantia de ningun tipo, expresa o implicita, y Suarify no asume responsabilidad por su uso.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa en TTS, pero se han de asumir errores de pronunciacion en casos no cubiertos por las reglas.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kucing-tts-gita-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
