# SwordShadow/tarteeli-cohere-nano-onnx

## Resumen

Tarteeli cohere nano onnx es una distribucion ONNX del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, empaquetada por el usuario SwordShadow para su uso dentro de la aplicacion Android de memorizacion del Coran llamada tarteeli. No se trata de un modelo entrenado desde cero, sino de una conversion y cuantizacion del modelo base de Cohere Labs orientada a inferencia offline en dispositivos moviles.

El paquete incluye los grafos ONNX del codificador (encoder) y del decodificador (decoder) con cache de clave/valor, un grafo de inicializacion de cache, el frontend de extraccion de caracteristicas en formato float32 y el tokenizer. Segun la model card, el codificador esta cuantizado a 4 bits y el decodificador a INT8, partiendo del paquete previo de whisperian/cohere-transcribe-2.0-nano-onnx sin modificaciones.

Su relevancia es acotada: cubre un caso de uso muy concreto (comandos de voz offline en arabe dentro de una app Android) y no esta pensado como distribucion general del modelo. El repositorio pesa aproximadamente 0,5 GB y declara un unico idioma soportado, el arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR con cache de clave/valor (grafos ONNX separados: encoder, cache_init, decoder) |
| Parametros totales | no disponible (el modelo base es "nano"; el repo no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Codificador a 4 bits, decodificador a INT8 |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data), frontend.f32, tokenizer.json |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0-nano, un sistema de reconocimiento automatico del habla de tipo encoder-decoder. La distribucion aqui descrita no reentrena ni modifica los pesos: segun la model card, se limita a descomprimir el codificador de 4 bits y el decodificador INT8 del paquete whisperian/cohere-transcribe-2.0-nano-onnx, manteniendolos sin cambios. El grafo se organiza en tres etapas encadenadas: encoder, inicializacion de cache y decoder con cache de clave/valor, lo que permite decodificacion autoregresiva incremental sobre audio ya codificado.

El paquete incluye un fichero frontend.f32 que contiene la ventana de caracteristicas acusticas y un tokenizer.json con el vocabulario. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas del modelo original, ya que la model card no los detalla. La unica innovacion atribuible a esta distribucion es el empaquetado para ONNX Runtime con verificacion de integridad por tamano y MD5 de cada fichero.

## Capacidades

- Reconocimiento automatico del habla en arabe, orientado a comandos de voz offline.
- Ejecucion en dispositivo (on-device) mediante ONNX Runtime, sin necesidad de conexion a red tras la descarga inicial.
- Decodificacion autoregresiva con cache de clave/valor para reducir el coste computacional por token generado.
- Extraccion de caracteristicas acusticas integrada mediante el fichero frontend.f32.
- Verificacion de integridad de los ficheros descargados (tamano y MD5) antes de la inferencia.
- No se declaran capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Comandos de voz offline en una app Android: el modelo recibe audio del microfono, lo procesa con el frontend y devuelve la transcripcion para activar acciones de la aplicacion sin conexion, aprovechando que todos los grafos se ejecutan localmente con ONNX Runtime.
- Memorizacion y recitacion del Coran: la app tarteeli puede comparar la recitacion del usuario con el texto esperado mediante transcripcion en arabe, lo que encaja con el unico idioma declarado por el modelo.
- Asistentes de voz para entornos sin conectividad: al no requerir red tras la descarga inicial, es adecuado para escenarios de campo, aviacion o zonas con cobertura intermitente.
- Prototipado de ASR movil: sirve como referencia para equipos que quieran integrar un encoder-decoder cuantizado en Android con ONNX Runtime y validar latencia y consumo en dispositivos reales.
- Distribucion de modelos con integridad verificable: el esquema de comprobacion por MD5 y tamano puede reutilizarse en pipelines de actualizacion de modelos en produccion movil.
- Investigacion sobre cuantizacion en ASR: permite medir el impacto de un codificador a 4 bits y un decodificador INT8 frente a versiones de mayor precision en tareas de transcripcion en arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,5 GB, y el mayor fichero de pesos (encoder/model.onnx.data) ronda los 340 MB.
- El destino declarado es Android con ONNX Runtime, por lo que el requisito real es memoria RAM y almacenamiento del dispositivo movil, no VRAM de GPU de escritorio.
- GPU recomendadas: no aplica segun la model card; no se documenta despliegue en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente si por tamano, pero no hay datos de rendimiento ni de compatibilidad declarados.
- Opciones de despliegue: ONNX Runtime (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SwordShadow/tarteeli-cohere-nano-onnx | no disponible | no disponible | Arabe | Apache 2.0 | ONNX | Cuantizado 4 bits/INT8, orientado a Android |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | Apache 2.0 (segun model card) | no disponible | Modelo base original |
| whisperian/cohere-transcribe-2.0-nano-onnx | no disponible | no disponible | no disponible | no disponible | ONNX | Paquete ONNX de origen del que se parte |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo declara soporte de arabe; no se garantiza un comportamiento correcto en otros idiomas.
- Es una redistribucion cuantizada de un modelo de terceros; la calidad final depende del modelo base y del proceso de cuantizacion, no verificado en esta ficha.
- No hay benchmarks publicados, por lo que no puede evaluarse su precision frente al modelo original ni frente a alternativas.
- El caso de uso es muy especifico (comandos de voz en una app concreta); no esta pensado como distribucion general de ASR.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto; al ser un modelo ASR, el riesgo principal es la transcripcion erronea, especialmente con ruido de fondo o acentos no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE.md y las condiciones del modelo base y del paquete de origen antes de redistribuir.
- El repositorio no registra descargas ni likes, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SwordShadow/tarteeli-cohere-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Paquete ONNX de origen: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
