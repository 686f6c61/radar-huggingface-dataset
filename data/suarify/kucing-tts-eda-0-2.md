# Suarify/kucing-tts-eda-0.2

## Resumen
Eda es una voz femenina de la serie Kucing TTS, un sistema de text-to-speech (TTS) compacto para malayo desarrollado por Suarify. El modelo se distribuye como un unico fichero ONNX de 8,46 MB (8.461.467 bytes) con pesos cuantizados a int8 y constantes en fp16, lo que permite inferencia en el navegador (WebGPU o WASM) o en un solo hilo de CPU en Node.js y Python.

Su propuesta de valor es el despliegue en entornos con recursos minimos: el repositorio completo ocupa unos 8,7 MB, incluyendo el front end de G2P basado en reglas, configuracion y codigo de inferencia. El modelo forma parte de una arquitectura source-filter compacta para sintetizar voz en malayo, sin depender de un backend GPU ni de APIs externas.

Es relevante ahora por su enfoque de TTS local y ligero (8,46 MB, unos 7,9M de pesos) frente a modelos TTS difusion o de codigo abierto de mayor tamano. La version 0.2 mantiene los pesos de 0.1 e incorpora un grafo seguro para WebGPU: sin operaciones float64 y con limites de slice int64 acotados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decoder source-filter compacto para voz en malayo; front end de G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9M (7.795.388 pesos int8, contados desde el ONNX publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo TTS; el texto largo se trocea en chunks) |
| Tipos de cuantizacion | int8 en pesos, fp16 en constantes; bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8.461.467 bytes / 8,46 MB / 8,07 MiB) |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamano del repositorio | Aproximadamente 8,7 MB (repo declarado 0,0 GB) |
| Descargas / likes | 133 descargas, 0 likes (a 28-12-2026) |

## Arquitectura y entrenamiento
Eda emplea un decoder source-filter compacto orientado a sintesis de voz en malayo. El front end de texto es un G2P (grapheme-to-phoneme) basado en reglas propio del proyecto. El modelo se exporta a ONNX con pesos int8 y constantes fp16, y la version 0.2 introduce un grafo seguro para WebGPU: elimina operaciones float64 y acota los limites de slice de int64, manteniendo los pesos sin cambios respecto a 0.1.

La model card no proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, si se uso RLHF/DPO ni sobre tecnicas como decodificacion especulativa o attention lineal. La senal de velocidad se midio en el modelo Elena (mismo proyecto) y no de forma independiente para Eda.

## Capacidades
- Sintesis de voz (text-to-speech) en malayo con salida float32 a 24 kHz.
- Voz femenina de timbre suave y calido (edicion Eda) dentro de la serie Kucing TTS.
- Inferencia en el navegador mediante WebGPU o WASM.
- Inferencia en un solo hilo de CPU en Node.js y Python con ONNX Runtime.
- API en Python (`Kucing.from_pretrained("Suarify/kucing-tts-eda-0.2")`) y en JavaScript (`speak(...)` desde `@suarify/kucing-tts`).
- Troceado automatico de texto largo en chunks.
- No dispone de vision, audio de entrada, tool calling ni modo de razonamiento; no aplica a un modelo TTS.

## Casos de uso
- Aplicaciones web orientadas a malayo: el modelo corre en el navegador con WebGPU o WASM, lo que permite integrar lectura de texto sin backend y sin exponer la peticion a un servicio externo.
- Asistentes y lectura de pantalla en movil o escritorio: con ~24x tiempo real en un hilo de CPU (ONNX Runtime), es adecuado para narracion local de respuestas generadas por otro modelo en un dispositivo sin GPU.
- Servicio de narracion en Node.js: el paquete `@suarify/kucing-tts` permite generar WAV (`speak('...', { voice: 'eda' })`) dentro de un servidor ligero para leer notificaciones o resumenes.
- Herramientas de accesibilidad: sintetizar avisos y confirmaciones en interfaz en malayo con un coste de memoria muy bajo (modelo de ~8,5 MB), compatible con entornos en contenedores pequenos.
- Prototipado de IVR o menus telefonicos en malayo: generacion offline de locuciones con el front end de G2P incluido, ajustable en fases tempranas antes de pasar a un TTS de mayor calidad.
- Generacion de audio en lote en CPU: con ~24x tiempo real por hilo, se pueden sintetizar guiones cortos en pipelines de procesado batch sin depender de acelerador.
- Despliegue en entornos air-gapped: al distribuirse como un unico ONNX con licencia Apache 2.0 y sin llamadas de red, encaja en sistemas cerrados que requieren sintesis local en malayo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card indica explicitamente que no se ha medido CER para Eda y que no se ha publicado puntuacion por ese motivo; tampoco hay UTMOS ni prueba de escucha humana.

| Metric | Valor |
|---|---|
| CER | No medido; no publicado |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |
| Velocidad (CPU, 1 hilo, ONNX Runtime) | Aproximadamente 24x tiempo real (medido en Elena, no por voz) |
| Velocidad (navegador, WASM) | Aproximadamente 4,4x tiempo real |

## Requisitos de hardware
- VRAM estimada para inferencia: practicamente nula; el modelo es un fichero ONNX de 8,46 MB con pesos int8 y corre en CPU o en navegador (WebGPU/WASM).
- GPU recomendadas: no se requiere GPU dedicada. Para WebGPU basta una GPU compatible con el navegador; en CPU funciona en un solo hilo.
- Compatibilidad con GPU de consumo: si, cabe en cualquier equipo, incluso sin GPU dedicada, y consume ~8,5 MB de peso.
- Opciones de despliegue: ONNX Runtime en Python y Node.js, paquete `@suarify/kucing-tts`, navegador via WebGPU o WASM. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU con ONNX Runtime (medido en Elena) y aproximadamente 4,4x en navegador con WASM; no se ha medido por voz.

## Comparativa con modelos similares
No se han publicado comparativas frente a otros modelos TTS en la informacion disponible. Los datos propios de Eda (8,46 MB ONNX, ~7,9M de pesos int8, salida a 24 kHz, licencia Apache 2.0, uso en navegador/CPU) no se pueden contrastar con alternativas sin datos de la fuente.

| Modelo | Parametros | Contexto / idioma | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suarify kucing-tts-eda-0.2 | ~7,9M (int8) | No aplica; malayo (ms) | No medida | Apache 2.0 | ONNX, HF |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Calidad no verificada: no hay CER publicado, ni UTMOS, ni prueba de escucha humana; la model card recomienda escuchar el resultado antes de ponerlo en produccion.
- No es calidad de estudio: la voz tiene limitaciones propias de un modelo compacto source-filter.
- Pronunciacion de G2P basado en reglas: nombres, siglas y prestamos del ingles pueden pronunciarse de forma incorrecta; no hay puntuacion publicada de code-switching.
- Troceado de texto largo: puede alterar el ritmo de la locucion.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero la model card incluye un aviso de ausencia total de garantia (AS IS) y declara que Suarify no ofrece cobertura de responsabilidad por ningun uso.
- Uso de voz sintetica: la model card pide indicar explicitamente cuando se use voz sintetica.
- Sesgos y alucinacion: no hay datos publicados sobre sesgos; al ser TTS no genera texto, pero la calidad de la voz en entradas fuera de dominio malayo puede degradarse.
- Tamano aproximado de 0,0 GB reportado en el repo, con aproximadamente 8,7 MB reales segun la model card.
- Version 0.2: pesos identicos a 0.1; los cambios se limitan a compatibilidad de grafo en WebGPU.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-eda-0.2
- Demo en navegador (Space): https://huggingface.co/spaces/Suarify/kucing-tts-web
- Paquete JavaScript: `@suarify/kucing-tts`
- Terminos y atribucion: ficheros `LICENSE` y `NOTICE` del repositorio del modelo
