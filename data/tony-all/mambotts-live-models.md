# tony-all/MamboTTS-Live-Models

## Resumen

MamboTTS Live Models (v4 ONNX) es un conjunto de paquetes de modelos ONNX preexportados para MamboTTS Live, una aplicación de escritorio de síntesis de voz (TTS) en tiempo real escrita en Go puro y basada en ONNX Runtime con soporte CUDA, que no requiere Python. El repositorio lo publica el usuario tony-all y deriva de la arquitectura GPT-SoVITS, con un paquete compartido de modelos base y un paquete de voz concreto (Manbo).

El repositorio resuelve el problema del despliegue de TTS neuronal: en lugar de distribuir checkpoints y un entorno de entrenamiento, entrega dos archivos ZIP con los grafos ONNX ya exportados (Roberta, encoder SoVITS, HiFi-GAN, CFM por pasos y pesos GPT en FP16 deduplicados) más un `resource_manifest.json` que el instalador de la aplicación consume en el primer arranque. Tiene especial relevancia para desarrolladores que necesitan inferencia de voz local, sin dependencias de Python, sobre GPU CUDA.

El tamaño del repositorio es de 2,1 GB entre los dos paquetes (899,0 MB el compartido y 1063,3 MB el de la voz Manbo), con licencia MIT y soporte declarado de chino y inglés. No se publican datos de arquitectura interna, número de parámetros, contexto ni benchmarks, por lo que esas filas quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS (componentes exportados a ONNX: encoder SoVITS, HiFi-GAN, CFM por pasos y pesos GPT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS, no de texto autogenerativo) |
| Tipos de cuantizacion | FP16 en los pesos GPT (`gpt_weights.bin` deduplicado); el resto de grafos ONNX sin cuantizacion declarada |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX, empaquetado en ZIP; pesos GPT en binario FP16; manifiesto JSON (`resource_manifest.json`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo único sino un pipeline TTS neural derivado de GPT-SoVITS, separado en dos paquetes. El paquete compartido (`mambotts-shared-v4.zip`, 899,0 MB) incluye `roberta.onnx` para la codificacion del texto/prompt, `sovits_encp.onnx` como encoder de contenido de SoVITS, `hifigan.onnx` como vocoder, ademas de `vocab.txt`, `symbols_v2.json` y un directorio `lexicon/` con el lexico de pronunciacion. El paquete de voz (`mambotts-voice-manbo-v4.zip`, 1063,3 MB) contiene `cfm_step.onnx` (modelo de flujo condicional por pasos), los pesos GPT en FP16 deduplicado en `gpt_weights.bin`, los grafos de prefill y decodificacion `gpt_prefill.onnx` y `gpt_decode.onnx`, una carpeta `ref/` con audio de referencia y un `manifest.json`.

La separacion prefill/decode en el GPT es la innovacion operativa visible: permite reutilizar el calculo del prompt de referencia y ejecutar la parte autoregresiva incrementalmente, lo que encaja con el requisito de baja latencia de la aplicación. No se publican datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo fases de ajuste con RLHF o DPO, ni detalles de las innovaciones adicionales. Tampoco se indica el tamano del modelo base de GPT-SoVITS empleado ni la duracion de los audios de referencia.

## Capacidades

- Sintesis de voz (TTS) en tiempo real con voces concretas empaquetadas por voz (en este repositorio, la voz Manbo).
- Generacion condicionada por texto y por audio de referencia (`ref/`), segun el esquema de prompting de GPT-SoVITS.
- Soporte bilingue declarado: chino e ingles.
- Inferencia en Go puro sobre ONNX Runtime con backend CUDA, sin runtime de Python.
- Flujo de instalacion automatizado mediante `resource_manifest.json` en el primer arranque de MamboTTS Live.
- Mirror de descarga en ModelScope, Hugging Face y HF-Mirror para entornos con acceso restringido.
- No se declara soporte de tool calling, agentes, vision, audio de entrada distinto de la referencia o modo de razonamiento.

## Casos de uso

- Doblaje y locucion local en escritorio: la aplicación carga el paquete compartido y el de voz para generar locuciones en chino o ingles sin salida a la nube, util en entornos con requisitos de privacidad.
- Sistemas de asistencia por voz de baja latencia: la division en `gpt_prefill.onnx` y `gpt_decode.onnx` permite cachear el prefill del prompt de referencia y reducir el coste por turno en dialogos cortos.
- Generacion de audiolibros y narraciones largas: el coste de calculo por frase es repetible y el vocoder HiFi-GAN exportado a ONNX permite procesar lotes sin mantener un entorno Python.
- Pruebas automatizadas de interfaces de voz (IVR) en CI: al empaquetarse como ficheros ZIP con manifiesto y SHA-256, los tests pueden verificar integridad y cargar la voz de forma determinista.
- Distribucion de voces a terceros: al separar base compartida y voz, un desarrollador puede publicar nuevas voces sin duplicar los 899,0 MB del paquete compartido.
- Prototipado de productos TTS en Go: integracion directa en servicios escritos en Go mediante ONNX Runtime, evitando un microservicio Python adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de diseno, el pipeline carga grafos ONNX de 899,0 MB (compartido) y 1063,3 MB (voz) con pesos GPT en FP16; se recomienda al menos 4 GB de VRAM para cargar ambos paquetes en FP16 sin cuantizar.
- GPU recomendadas: NVIDIA con soporte CUDA, dado que la aplicacion usa ONNX Runtime CUDA como backend real-time; no se especifican modelos concretos.
- GPU de consumo: no se confirma compatibilidad con GPU integradas ni con tarjetas sin CUDA; la ejecucion real-time declarada apunta a GPU NVIDIA.
- Despliegue: la aplicacion oficial MamboTTS Live (Go + ONNX Runtime CUDA); no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: no disponible; solo se declara el objetivo de tiempo real.
- Almacenamiento: 2,1 GB de descarga mas el espacio de extraccion de ambos ZIP.

## Comparativa con modelos similares

| Modelo | Enfoque | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamboTTS Live Models (v4 ONNX) | Pipeline GPT-SoVITS en ONNX para app nativa Go | zh, en | ONNX + ZIP + manifiesto | MIT | Hugging Face, ModelScope, HF-Mirror |
| GPT-SoVITS | Proyecto base en Python para clonacion y TTS few-shot | zh, en (y otros segun configuracion) | PyTorch | MIT | GitHub y Hugging Face |
| Piper | TTS ligero en C++ orientado a CPU | multiples voces por idioma | ONNX | MIT/otras segun voz | GitHub y Hugging Face |
| F5-TTS | TTS de flujo de difusion en PyTorch | zh, en | PyTorch | MIT | GitHub y Hugging Face |

La comparativa es cualitativa porque no hay metricas publicadas para MamboTTS Live Models. Su diferenciacion frente a Piper es el pipeline con audio de referencia y GPT autoregresivo; frente a GPT-SoVITS, la ausencia de dependencias Python y el empaquetado con manifiesto verificable; frente a F5-TTS, la ausencia de difusion completa por muestra.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos linguisticos, de genero o de locutor en la voz incluida.
- Riesgo de alucinacion y de mala pronunciacion: un TTS condicionado por referencia puede inventar prosodia o audio no inteligible; no hay evaluaciones MOS ni de inteligibilidad publicadas.
- Cobertura linguistica limitada a chino e ingles; el `lexicon/` y `symbols_v2.json` estan orientados a esos idiomas y el rendimiento en castellano no esta verificado.
- Restricciones de licencia: el repositorio se declara MIT, pero los pesos derivados de GPT-SoVITS y el audio de referencia de la voz Manbo pueden tener condiciones propias que no se detallan; conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y se creo el mismo dia de la consulta: no hay validacion independiente de la integridad ni del funcionamiento real de los ZIP.
- Los hashes SHA-256 del README aparecen truncados, de modo que no sirven para verificacion manual.
- Dependencia estricta de la aplicacion MamboTTS Live y de ONNX Runtime CUDA: no se documenta el esquema de entrada/salida de los grafos ONNX, lo que dificulta reutilizarlos fuera de esa aplicacion.
- Es una unica voz publicada (Manbo) en un unico empaquetado v4; la escalabilidad a mas voces depende de disponer de nuevos paquetes con el mismo manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/tony-all/MamboTTS-Live-Models
- ModelScope: https://www.modelscope.cn/models/tony-all/MamboTTS-Live-Models
- HF-Mirror (CN): https://hf-mirror.com/tony-all/MamboTTS-Live-Models
