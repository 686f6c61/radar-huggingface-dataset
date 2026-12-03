# yelderiny/whisper-base-ar-quran-onnx

## Resumen

Whisper-base-ar-quran ONNX es una distribucion del modelo de reconocimiento automatico del habla (ASR) Whisper en su variante base, afinada especificamente para transcribir recitacion del Coran en arabe. El modelo original fue desarrollado por Tarteel AI a partir de openai/whisper-base, entrenado sobre el conjunto de datos everyayah, y esta version concreta la publica el usuario yelderiny como una copia sin modificaciones de los pesos cuantizados a int8 exportados a ONNX, pensada para su uso con transformers.js en entornos JavaScript y WebAssembly.

El modelo resuelve el problema de la transcripcion fiable de audio coranico en arabe, un dominio con vocabulario, prosodia y pronunciacion muy especificos que los modelos Whisper genericos tienden a transcribir con errores. Al estar exportado a ONNX y cuantizado a int8, el modelo puede ejecutarse en el navegador o en Node.js sin necesidad de GPU ni de infraestructura Python, lo que lo hace relevante para aplicaciones web de estudio del Coran, memorizacion y verificacion de recitacion.

Arquitectura transformer encoder-decoder de tipo Whisper, con aproximadamente 74 millones de parametros (variante base), ventana de audio de 30 segundos y licencia Apache-2.0. El repositorio ocupa unos 0,1 GB e incluye unicamente los grafos ONNX int8 del encoder y del decoder, mas los ficheros de tokenizer y configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | no disponible (variante base de Whisper, aproximadamente 74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (encoder editado para aceptar ventanas mas cortas) |
| Tipos de cuantizacion | int8 (q8); se excluyen las variantes fp16 y q4 |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un Whisper base, es decir, un transformer encoder-decoder con atencion completa, disenado para ASR. Los pesos originales proceden de openai/whisper-base, que Tarteel AI afino sobre el dataset everyayah para especializarlo en recitacion coranica. La exportacion a ONNX int8 la realizo aaqibhabib, y el grafo del encoder fue editado por iqbalaesthetic/Basira para aceptar ventanas de audio inferiores a 30 segundos sin alterar los pesos. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

La innovacion principal de esta distribucion no esta en el entrenamiento sino en el empaquetado: la cuantizacion int8 reduce el encoder a 23 MB y el decoder a 79 MB, lo que permite inferencia en WebAssembly con transformers.js. La edicion del encoder para ventanas cortas evita el relleno forzado a 30 segundos, algo util en recitaciones por fragmentos (ayahs) de duracion variable.

## Capacidades

- Reconocimiento automatico del habla en arabe, especializado en recitacion coranica.
- Transcripcion de audio con ventanas inferiores a 30 segundos gracias a la edicion del encoder.
- Ejecucion en navegador y Node.js mediante transformers.js con backend WASM.
- Inferencia en CPU sin GPU, al estar cuantizado a int8.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al arabe; no cubre otros idiomas.
- No incluye vision, audio generativo ni modo thinking.
- Timestamps a nivel de palabra no funcionan por defecto: generation_config.json carece de alignment_heads y hay que anadirlos manualmente.

## Casos de uso

- Aplicacion web de memorizacion del Coran: el modelo transcribe en el navegador la recitacion del usuario y permite compararla con el texto esperado, sin enviar audio a un servidor, gracias a la inferencia WASM int8.
- Verificacion de recitacion en tiempo casi real: al aceptar ventanas cortas, se puede procesar cada ayah por separado y dar retroalimentacion inmediata sobre la pronunciacion.
- Herramientas de estudio offline: al ejecutarse en Node.js o en el navegador con transformers.js, permite transcribir grabaciones sin conexion ni dependencias Python.
- Integracion en extensiones o PWA educativas: el tamano reducido (unos 100 MB en total) facilita su empaquetado en aplicaciones cliente ligeras.
- Generacion de subtitulos o transcripciones de audio coranico para archivos y bibliotecas digitales, usando el pipeline de ASR de transformers.js.
- Prototipado rapido de funciones de voz en aplicaciones JavaScript: sirve como primer modelo de referencia antes de migrar a variantes mayores o a infraestructura con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo previsto (WASM/CPU); en GPU, los grafos int8 ocupan aproximadamente 102 MB, por lo que caben en cualquier GPU consumer.
- GPU recomendadas: no son necesarias; el modelo esta pensado para CPU via WebAssembly.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria, aunque el objetivo es la ejecucion en CPU.
- Opciones de despliegue: transformers.js con device "wasm" y dtype "q8"; tambien puede ejecutarse con ONNX Runtime en otros entornos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| yelderiny/whisper-base-ar-quran-onnx | aproximadamente 74 M (base) | 30 s (ventanas cortas admitidas) | arabe | Apache-2.0 | ONNX int8 |
| tarteel-ai/whisper-base-ar-quran | aproximadamente 74 M (base) | 30 s | arabe | Apache-2.0 | safetensors / PyTorch |
| openai/whisper-base | aproximadamente 74 M | 30 s | multilingue | MIT | PyTorch, ONNX |
| aaqibhabib/whisper-base-ar-quran-onnx | aproximadamente 74 M (base) | 30 s | arabe | Apache-2.0 | ONNX |

La diferencia frente al modelo original de Tarteel AI y frente a la exportacion de aaqibhabib es el empaquetado para transformers.js y la edicion del encoder para ventanas cortas; los pesos son los mismos. Frente a whisper-base de OpenAI, este modelo esta especializado en arabe coranico y pierde cobertura multilingue.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta afinado para recitacion coranica y puede degradarse con arabe conversacional u otros registros.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en silencios o audio ruidoso.
- Timestamps a nivel de palabra no disponibles por defecto; requieren parchear alignment_heads en generation_config.json.
- Solo soporta arabe; no es util para otros idiomas.
- Es una copia de terceros: el autor no ha modificado los pesos, pero la trazabilidad depende de las revisiones de los repositorios intermedios.
- Uso comercial permitido por Apache-2.0, aunque conviene revisar las condiciones de los datasets de origen (everyayah) si se redistribuye.
- Modelo pequeno (base): menor precision que variantes medium o large en audio con ruido o recitadores no vistos.
- No incluye las variantes fp16 ni q4, por lo que no hay alternativa de mayor precision en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yelderiny/whisper-base-ar-quran-onnx
- Modelo base: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-base
- Dataset de entrenamiento: https://huggingface.co/datasets/tarteel-ai/everyayah
- Exportacion ONNX de referencia: https://huggingface.co/aaqibhabib/whisper-base-ar-quran-onnx
- Repositorio Basira: https://huggingface.co/iqbalaesthetic/Basira
