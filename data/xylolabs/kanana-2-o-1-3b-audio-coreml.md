# Xylolabs/kanana-2-o-1.3b-audio-CoreML

## Resumen

`Xylolabs/kanana-2-o-1.3b-audio-CoreML` es la torre de audio de `kakaocorp/kanana-2-o-1.3b`, convertida y cuantizada para hacerse ejecutar en el Apple Neural Engine mediante Core ML. La publica Xylolabs como paquete de 118 MB (8 bits) que transforma hasta 30 segundos de voz hablada en coreano o ingles en los embeddings que consume el decodificador de texto original del modelo. La utilidad practica es separar la etapa que realmente necesita aceleracion hardware (el codificador de audio) del decodificador en PyTorch, permitiendo ASR local en Mac con muy baja latencia.

El paquete no es un modelo de generacion de texto autonomo: contiene unicamente el codificador de audio y el proyector que produce embeddings de 1.280 dimensiones cada 80 ms de audio. La transcripcion completa se obtiene encadenando esos embeddings al decodificador original de Kakao. Es relevante ahora porque demuestra que es viable ejecutar un componente de un VLM de audio en NPU doméstica con degradacion de precision minima (diferencias de CER/WER por debajo de 0,10 puntos en todos los conjuntos medidos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + proyector (torre de audio del VLM kanana-2-o-1.3b), convertido a Core ML |
| Parametros totales | No disponible (el paquete pesa 118 MB en int8; el modelo base tiene 1,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 3.000 tramas mel (30 segundos de audio) |
| Tipos de cuantizacion | Pesos int8, activaciones FP16 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (otra, con restricciones) |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc), libreria `coreml` |

## Arquitectura y entrenamiento

Se trata de un paquete derivado del VLM `kakaocorp/kanana-2-o-1.3b` que contiene exclusivamente la torre de audio (codificador de audio y proyector). Xylolabs convierte el modulo a Core ML con pesos int8 y activaciones FP16, lo que reduce el tamano del repositorio a aproximadamente 0,1 GB. La entrada esta fijada a una ventana de 3.000 tramas mel, equivalente a 30 segundos de audio. La salida son embeddings de 1.280 dimensiones por cada 80 ms de audio.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo original uso RLHF o DPO. El paquete publicado no incorpora entrenamiento adicional: es una cuantizacion y conversion del modelo base (relacion `base_model_relation: quantized`). La unica evaluacion documentada compara el rendimiento del codificador cuantizado frente al original en FP32 con el mismo decodificador de texto detras.

## Capacidades

- Extraccion de embeddings de audio a partir de voz en coreano o ingles.
- Reconocimiento automatico del habla (ASR) cuando se combina con el decodificador de texto original del modelo base.
- Procesamiento de clips de hasta 30 segundos por inferencia.
- Ejecucion en el Apple Neural Engine (NPU) de Apple Silicon mediante Core ML, ademas de decodificacion clasica en CPU/GPU.
- Aceleracion por hardware de la etapa mas costosa del pipeline, manteniendo el decodificador en PyTorch.
- Integracion con `coremltools`, `soundfile` y `soxr` para preprocesado de audio.

## Casos de uso

- Transcripcion local en Mac sin conexion: codificar el audio en el Neural Engine con este paquete y alimentar los embeddings a un decodificador PyTorch local, evitando enviar datos de voz a la nube.
- Subtitulado de videos en coreano o ingles: procesar clips en ventanas de 30 segundos y ensamblar las transcripciones, aprovechando los 44 ms por ventana en hardware Apple.
- Asistentes de voz integrados en aplicaciones macOS: usar el encoder como front-end de ASR en tiempo real y delegar la generacion de respuesta al LLM existente en la app.
- Herramientas de accesibilidad para personas con discapacidad auditiva: captura y conversion a texto en el dispositivo con baja latencia y sin dependencias externas.
- Pipelines de etiquetado de audio a escala en flotas de Mac: procesar lotes de grabaciones con throughput alto (el tiempo de arranque tras el primer uso es de unos 6 s) con coste marginal bajo.
- Investigacion de fusion audio-texto: extraer los embeddings de 1.280 dimensiones cada 80 ms y reutilizarlos para experimentos propios de recuperacion o clasificacion sobre audio.
- Pruebas de ASR comparativas entre cuantizacion int8 y FP32 original: el paquete incluye mediciones de CER/WER sobre FLEURS, Zeroth-Korean y LibriSpeech y sirve como referencia reproducible para estudios de precision.

## Benchmarks y rendimiento

| Conjunto de prueba | Medida | Original (FP32) | Paquete Core ML | Diferencia |
|---|---|---:|---:|---:|
| FLEURS coreano, 382 clips | CER | 4,31 % | 4,41 % | +0,10 [-0,01, +0,21] |
| Zeroth-Korean, 457 clips | CER | 5,49 % | 5,40 % | -0,09 [-0,18, -0,01] |
| FLEURS ingles, 647 clips | WER | 7,52 % | 7,47 % | -0,04 [-0,26, +0,17] |
| LibriSpeech test-clean, 2.611 clips | WER | 2,56 % | 2,54 % | -0,02 [-0,08, +0,03] |

Los 4.097 clips probados duran hasta 30 segundos. Entre corchetes se muestra el intervalo de confianza al 95 % de la diferencia en puntos. El paquete incluye ademas un archivo `BENCHMARKS.md` con detalles ampliados.

## Requisitos de hardware

- Apple Silicon con macOS 15 o superior es el requisito minimo documentado para la version Core ML con Neural Engine.
- VRAM estimada para inferencia: no disponible (no es un dato publicado; el paquete pesa 118 MB y se ejecuta en el Neural Engine en lugar de GPU dedicada).
- GPU recomendadas: Apple silicon (SoC con Neural Engine). No aplica a NVIDIA/AMD en esta version Core ML.
- Cabe en hardware consumidor: si, en cualquier Mac con Apple Silicon bajo macOS 15 o posterior.
- Opciones de despliegue: Core ML (`coremltools==9.0`) para el codificador; el decodificador de texto requiere `torch==2.14.0`, `transformers==5.22.2`, `accelerate` y descarga de 3,1 GB del modelo original.
- Latencia y throughput estimados: 44 ms por ventana de 30 segundos en un Mac mini M4; primer arranque ~17 s (preparacion de paquete en el Neural Engine), arranques posteriores ~6 s incluyendo Python.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs kanana-2-o-1.3b-audio-CoreML | Encoder de audio Core ML (torre de ASR) | 118 MB int8 | 30 s (3.000 tramas mel) | Kanana Open License | Hugging Face, local |
| kakaocorp/kanana-2-o-1.3b | VLM completo (encoder + decoder) | 1,3 B | No disponible | Kanana Open License | Hugging Face |
| Whisper (familia ASR) | ASR encoder-decoder | Varios tamanos | 30 s | MIT | Hugging Face, amplia adopcion |
| Conformer-coreano/ingles ASR | ASR dedicado | no disponible | no disponible | no disponible | no disponible |

La tabla muestra datos verificables de la informacion disponible. Las alternativas son la referencia original del propio paquete (el VLM completo de Kakao); no se dispone de datos comparativos publicados en la model card frente a modelos como Whisper u otros ASR.

## Limitaciones y advertencias

- Es solo un componente: no produce texto por si mismo; requiere el decodificador original de Kakao para transcripciones completas.
- Cobertura linguistica limitada a coreano e ingles.
- Ventana fija de 30 segundos: audios mas largos deben partirse y ensamblarse, lo que puede afectar a transcripciones continuas.
- Requiere Apple Silicon y macOS 15 o superior; no funciona en Linux ni en Windows con esta version.
- Licencia Kanana Open License con restricciones: el uso debe cumplir la ley y las Guidelines For Responsible AI de Kakao (seccion 2.2), la condicion se propaga con el modelo, y ofrecerlo via API, integracion de sistemas o en dispositivos requiere licencia aparte de Kakao (seccion 4).
- Al ser cuantizacion int8, existen pequenas variaciones de precision respecto al modelo FP32 original, dentro de los intervalos publicados.
- No se han publicado datos sobre sesgos, tasas de alucinacion del modelo original ni caracteristicas especificas de robustez frente a ruido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-audio-CoreML
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Licencia: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/blob/main/LICENSE
- Nota de atribucion: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-audio-CoreML/Notice.txt
- Guidelines For Responsible AI de Kakao: https://www.kakaocorp.com/page/detail/11462?lang=ENG
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta `uv`: https://docs.astral.sh/uv/
