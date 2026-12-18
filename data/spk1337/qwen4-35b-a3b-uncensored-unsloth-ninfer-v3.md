# SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3

## Resumen

Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3 es una distribucion cuantizada y "abliterada" del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario SPK1337 sobre el checkpoint intermedio synthetic0x/Qwen4-35B-A3B-Heretic, que aplica la tecnica Heretic V2 DenseOnly para eliminar los mecanismos de rechazo del modelo original. La cuantizacion corre a cargo de Unsloth en formato dinamico (UD-IQ3_S y UD-IQ4_XS).

El modelo no se distribuye en GGUF ni en safetensors, sino en ficheros nativos `.ninfer` pensados para el runtime NInfer, desarrollado por el mismo autor y orientado a GPUs Ada Lovelace (SM89, RTX 4090). Incorpora decodificacion especulativa mediante MTP nativo y DFlash2 en Q8_0, soporte de vision y una tabla Engram compartida que extiende el contexto efectivo. Segun la model card, se han medido 204.800 posiciones de contexto y un rendimiento de 8.669,8 tok/s en prefill y 531,3 tok/s en decode sobre una RTX 4090.

Su relevancia radica en ofrecer un stack completo de inferencia local para codigo agentico y razonamiento de contexto largo en hardware de consumo, con API compatible con OpenAI, aunque con fuertes ataduras al runtime propietario y sin datos publicados de evaluacion de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP nativo y tabla Engram |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 204.800 posiciones medidas en RTX 4090 |
| Tipos de cuantizacion | UD-IQ3_S, UD-IQ4_XS (dinamica de Unsloth); MTP en Q5_K o Q8_0; DFlash2 en Q8_0; Engram en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` nativo (no GGUF ni safetensors) |
| Tamano del repositorio | 160,9 GB |
| Modelo base | synthetic0x/Qwen4-35B-A3B-Heretic |
| Runtime | NInfer v0.1.20 (Windows y Linux, CUDA 13.4) |
| Vision | Incluida en todas las variantes |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. Sobre ese checkpoint se aplica el ajuste Heretic V2 DenseOnly, una tecnica de "abliteration" que modifica los pesos densos para suprimir comportamientos de rechazo; el resultado se fusiona en los pesos, sin necesidad de LoRA separado.

La distribucion anade tres componentes tecnicos: MTP nativo (multi-token prediction) para decodificacion especulativa, DFlash2 en Q8_0 como mecanismo adicional de aceleracion y una tabla Engram compartida que actua como memoria de n-gramas para ampliar el contexto efectivo. La cuantizacion es dinamica de Unsloth, con precision mixta por tensor en lugar de un ancho de bits uniforme. En una prueba de perplejidad sobre un corpus rapido, IQ4_XS obtiene 5,3573 frente a 5,4397 de IQ3_S (aproximadamente un 1,5 % mejor), dato que el autor presenta como orientativo y no como garantia de mayor tasa de acierto en codigo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contexto largo, con hasta 204.800 posiciones medidas.
- Programacion y codigo agentico, con etiquetas del modelo orientadas a qwen-code y agentic-coding.
- Uso de herramientas (tool calling / function calling) mediante API compatible con OpenAI.
- Flujos de agente y razonamiento multi-paso.
- Vision: todas las variantes incluyen soporte de imagenes.
- Decodificacion especulativa con MTP nativo y DFlash2 para acelerar la generacion.
- Modo "uncensored" por la fusion Heretic V2, que reduce los rechazos del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en un IDE o en un CLI tipo qwen-code exponiendo la API compatible con OpenAI del runtime NInfer, con 200K de contexto para mantener ficheros y trazas de error en la misma ventana.
- Agentes autonomos de edicion de codigo: gracias al tool calling y al razonamiento multi-paso, puede planificar cambios, ejecutar comandos y corregir errores en bucles largos sin salir de la GPU local.
- Revision de repositorios completos: la ventana de 204.800 posiciones permite cargar varios ficheros y un historial de commits para tareas de auditoria o refactorizacion.
- Analisis de documentacion tecnica con imagenes: el soporte de vision habilita la lectura de diagramas de arquitectura, capturas de errores o tablas escaneadas junto al texto.
- Generacion de codigo en pipelines de CI/CD: el runtime puede levantarse como servidor local en Windows o Linux y atender peticiones de linting, generacion de tests o resumen de diffs.
- Investigacion sobre alineacion y seguridad: la variante abliterada permite estudiar el comportamiento de un MoE de 35B sin filtros de rechazo, util para analisis de sesgos y robustez.
- Prototipado offline en estaciones de trabajo con una sola RTX 4090: el perfil recomendado (UD-IQ4_XS con Engram IQ4_NL) cabe en 33,48 GB de almacenamiento y esta disenado para inferencia local sin cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son de rendimiento del runtime y de perplejidad:

| Metrica | Valor | Contexto |
|---|---|---|
| Prefill a 200K | 8.669,8 tok/s | Mediana, RTX 4090, NInfer v0.1.20, Windows CUDA 13.4 |
| Decode a 200K | 531,3 tok/s | Mediana, mismo entorno |
| Perplejidad IQ4_XS | 5,3573 | Corpus rapido de evaluacion |
| Perplejidad IQ3_S | 5,4397 | Corpus rapido de evaluacion |

El autor advierte que la cifra de throughput procede de una carga fija de C++/CUDA con DFlash2 y lookup de contexto, y no representa el rendimiento garantizado en cargas agenticas reales.

## Requisitos de hardware

- VRAM estimada: no se publica un desglose de VRAM; los tamanos indicados son de disco en GB decimales. El perfil recomendado ocupa 21,96 GB de pesos mas 11,52 GB de tabla Engram IQ4_NL (33,48 GB en disco), y la tabla Engram Q8_0 anade 10,24 GB de almacenamiento y una demanda de RAM aproximadamente equivalente cuando esta residente.
- GPU objetivo: NVIDIA Ada Lovelace SM89, en concreto RTX 4090. Los tags mencionan sm89 y ada-lovelace; no se indica soporte para A100, H100 ni otras generaciones.
- GPU de consumo: si, el modelo esta disenado explicitamente para RTX 4090; no hay datos de compatibilidad con GPUs de menor VRAM.
- Despliegue: runtime NInfer (v0.1.20 o superior) en Windows y Linux con CUDA 13.4, con servidor compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.ninfer` no es compatible con ellos.
- Latencia y throughput: 8.669,8 tok/s de prefill y 531,3 tok/s de decode a 200K de contexto en RTX 4090, segun la medicion del autor.
- No requiere desbloqueo de GPU: la model card indica que las GPUs estandar mantienen las rutas de kernel normales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3 | 35B totales / ~3B activos | 204.800 posiciones medidas | `.ninfer` nativo | Apache 2.0 | Hugging Face, runtime NInfer |
| synthetic0x/Qwen4-35B-A3B-Heretic (modelo base) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Hugging Face |
| WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3 | Tabla Engram (no es un modelo completo) | No aplica | `.ninfer` | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Al ser una variante "abliterada" mediante Heretic V2, el modelo elimina los mecanismos de rechazo del original; en produccion puede generar contenido que el modelo base bloquearia, con los riesgos legales y reputacionales que ello implica.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual ni de tasa de alucinacion; el autor solo aporta perplejidad sobre un corpus rapido.
- El formato `.ninfer` ata el modelo al runtime NInfer; no es portable a llama.cpp, vLLM, Ollama ni Transformers sin conversion, y no se documenta ninguna.
- La model card no detalla los datos de entrenamiento ni el proceso de alineacion, lo que dificulta evaluar sesgos y comportamiento en dominios sensibles.
- Los idiomas soportados no estan declarados; no se puede asumir un rendimiento multilingue equivalente al del Qwen original.
- Las cifras de throughput corresponden a una carga sintetica fija con DFlash2 y lookup de contexto, no a cargas agenticas reales; el rendimiento en produccion puede ser inferior.
- La tabla Engram Q8_0 anade 10,24 GB de RAM residente; en equipos con memoria limitada puede provocar presion de memoria.
- La sustitucion de la tabla Engram por la version de WaveCut puede disparar una advertencia de compatibilidad, ya que una geometria y constantes de hash identicas no garantizan valores cuantizados iguales.
- El modelo se actualizo por ultima vez el 17 de diciembre de 2026 y depende de una version concreta del runtime (v0.1.20); versiones futuras de NInfer podrian cambiar la compatibilidad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de calidad y de documentacion sobre el dataset de entrenamiento limita las garantias para entornos regulados.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repositorio del runtime NInfer: https://github.com/spk-c/ninfer-all-rtx4090
- Ultima release estable: https://github.com/spk-c/ninfer-all-rtx4090/releases/latest
- Web del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Guia de instalacion: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Benchmarks completos: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/performance/rtx4090-v020-qwen4-q8-device-2026-12-08.md
- Tabla Engram de WaveCut: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3/tree/92204f96be61cf515011bebe002f70685f4e0f5c
