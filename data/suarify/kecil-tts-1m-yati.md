# Suarify/kecil-tts-1m-yati

## Resumen

kecil-tts-1m-yati v2 es un modelo de sintesis de voz (text-to-speech) en malayo de Malasia, con una voz femenina sintetica denominada Yati. Lo desarrolla Suarify y se distribuye bajo licencia CC BY 4.0 a traves de Hugging Face, con un formato optimizado para `transformers.js` y ONNX. El modelo describe un presupuesto de aproximadamente 1 millon de parametros y genera audio mono a 24 kHz en float32.

La version v2 sustituye cuatro bloques acusticos por una red convolucional compacta cuantizada a INT8, con la temporizacion, el tono y el enfasis consonante (ajuste C 1.6) integrados directamente en el grafo. La inferencia requiere unicamente identificadores de fonemas y un valor de velocidad, lo que simplifica la integracion en entornos de navegador y aplicaciones offline. Es relevante para desarrolladores que necesitan una voz sintetica ligera en malayo con un peso de fichero inferior a 1 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional compacta, cuantizada a INT8 |
| Parametros totales | Aproximadamente 1 millon (segun el nombre del modelo; no se publica el desglose exacto) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS, la entrada se mide en tokens de fonemas) |
| Tipos de cuantizacion | INT8 (fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo de Malasia (`ms`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (compatible con `transformers.js`) |

Datos adicionales de inferencia:

| Parametro | Valor |
|---|---|
| Fichero de pesos | `onnx/model_quantized.onnx` (991.945 bytes) |
| Entradas | `input_ids` int64 [1, tokens] y `speed` float32 [1] |
| Salida | Onda mono a 24 kHz, float32 |
| SHA-256 | `813fc60117870bbc05a5038a83012229edc171faadc26815ce895b066367faf1` |
| Modelo base | `Suarify/kecil-tts-yati-v0.5.0` |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La model card indica que la v2 utiliza una red convolucional compacta cuantizada a INT8 que reemplaza cuatro bloques acusticos de la version anterior. La temporizacion, el tono y el enfasis consonante (configuracion C 1.6) estan incorporados en el propio grafo, de modo que en inferencia solo hay que proporcionar identificadores de fonemas (con un cero en cada extremo) y un valor de velocidad. El presupuesto del modelo excluye el frontend compartido y el runtime.

No se proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, ni sobre si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna mas alla de la descripcion de red convolucional compacta.

## Capacidades

- Sintesis de voz femenina en malayo de Malasia con la voz Yati.
- Generacion de audio a 24 kHz en formato mono float32.
- Control de velocidad mediante una entrada `speed` de tipo float32.
- Inferencia offline una vez descargado el modelo.
- Integracion nativa en navegador mediante `transformers.js`, con paquete npm `@suarify/kecil-tts-1m` que expone una funcion `speak`.
- Uso desde Python mediante el cargador Kecil (`kecil_tts.KecilTTS`).
- Entrada basada en identificadores de fonemas, pensada para un frontend de texto a fonemas malayo (frontend Kecil).
- No se declaran capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Avisos de voz en aplicaciones web: la voz se puede cargar y ejecutar en el navegador con `transformers.js` y el paquete npm, sin servidor, generando mensajes breves como saludos o instrucciones en malayo.
- Sistemas de atencion al cliente en malayo: el modelo puede generar respuestas habladas sinteticas para menus IVR o respuestas automaticas, con control de velocidad para adaptarse al ritmo del usuario.
- Aplicaciones moviles de accesibilidad: al ocupar 991.945 bytes y ejecutarse offline, es viable incrustar la voz en dispositivos con recursos limitados para lectura de texto en malayo.
- Anuncios en transporte o comercio local: permite generar avisos pregrabados (por ejemplo, llamadas a clientes o avisos de entrega) sin depender de locutores humanos, sujeto a la obligacion de declarar que la voz es sintetica.
- Prototipado de interfaces conversacionales: investigadores y desarrolladores pueden construir demos rapidas de asistentes de voz en malayo con una huella de memoria minima antes de escalar a modelos mayores.
- Generacion de contenido educativo y multimedia: el modelo puede narrar textos cortos en malayo para videos, cursos o guias, dado su bajo coste de despliegue y ejecucion offline.
- Pruebas de frontend TTS y fonemizacion: sirve como banco de pruebas para validar el frontend Kecil (con el estres desactivado, la r preservada, diptongos con glide y la a final) sobre una voz concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero de pesos cuantizado ocupa 991.945 bytes, por lo que cabe en practicamente cualquier dispositivo, incluidos navegadores y moviles.
- No se detalla el uso de VRAM; por el tamano del modelo se espera que la inferencia pueda ejecutarse en CPU.
- La model card no enumera GPU recomendadas concretas ni especifica modelos como A100, H100 o RTX 4090.
- Opciones de despliegue documentadas: `transformers.js` en navegador o Node.js, paquete npm `@suarify/kecil-tts-1m` y el cargador Python `kecil_tts`.
- No se indican cifras de latencia ni de throughput en la informacion disponible.
- La model card advierte de que el presupuesto del modelo excluye el frontend compartido y el runtime, por lo que el consumo total depende de esos componentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kecil-tts-1m-yati v2 | Aproximadamente 1 millon | No disponible | CC BY 4.0 | Hugging Face, npm, GitHub | Voz femenina en malayo, ONNX INT8, 24 kHz |
| kecil-tts-yati v0.5.0 (modelo base) | No disponible | No disponible | No disponible | Hugging Face | Version anterior; la v2 reemplaza cuatro bloques acusticos |
| 8 MB original voices (`suarify/kecil-tts-js`) | No disponible | No disponible | No disponible | GitHub | Voces originales de mayor tamano y sin cuantizar |
| Alternativas TTS en malayo de otros proveedores | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

No se dispone de datos comparativos de benchmarks frente a otros sistemas TTS en malayo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de voz sintetica en malayo de Malasia; la model card pide declarar que la voz es sintetica cuando se utilice.
- Se recomienda verificar de oido nombres propios, palabras en ingles y cantidades, ya que la pronunciacion de esos casos puede no ser fiable.
- Solo cubre el idioma `ms`; no se declaran capacidades multilingues.
- La licencia CC BY 4.0 permite uso comercial con atribucion; hay que consultar los ficheros NOTICE y LICENSE del repositorio.
- El modelo se entrega tal cual y sin garantias de ningun tipo, segun la propia model card.
- No hay informacion disponible sobre sesgos de la voz ni sobre la composicion del corpus de entrenamiento.
- La inferencia requiere el frontend Kecil correctamente configurado (estres desactivado, r preservada, diptongos con glide y a final); un frontend distinto puede degradar la salida.
- El presupuesto del modelo excluye el frontend compartido y el runtime, por lo que el coste real de despliegue no depende solo de los pesos.
- La version anterior permanece disponible en el arbol del repositorio para reproducibilidad, pero la v2 cambia el grafo de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-yati
- Version anterior (revision de reproducibilidad): https://huggingface.co/Suarify/kecil-tts-1m-yati/tree/f28300d81314bf5a9c0a8b31dc4e9d01612f99d3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo en GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js
