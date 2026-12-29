# Xylolabs/gemma-4-31B-it-tt-model

## Resumen
gemma-4-31B-it-tt-model es un paquete de despliegue publicado por Xylolabs (proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.) que permite ejecutar el modelo denso google/gemma-4-31B-it sobre aceleradores Tenstorrent Blackhole P300 con dos chips en paralelo de tensores (TP2). No contiene pesos propios: los carga desde el repositorio hermano Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix en formato bfp4, cuantizado de 4 bits adaptado al hardware Tensix.

El bundle incluye scripts de instalacion y un servidor HTTP compatible con la API de OpenAI montado sobre ttnn 0.83.0, tensix-runner y tensix-kernels, gestionado con tt-model-manager. Con un perfil configurado para un solo usuario (max_num_seqs 1) y 4.352 tokens de contexto por defecto, reporta 26,96 tok/s por usuario en decodificacion y un TTFT de 502,1 ms con ISL 512 y OSL 128 en una placa Blackhole p300c.

Su relevancia radica en que ofrece una alternativa a GPU para inferencia en produccion de un modelo de 31.000 millones de parametros denso sobre silicio Tenstorrent, algo poco habitual en el ecosistema open source, con licencia Apache-2.0 en scripts y pesos heredados del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-31B-it); empaquetado bfp4 con MLP packed para Tensix |
| Parametros totales | 31.000 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | bfp4 (formato block floating point de 4 bits para Tensix), con variante bfp4-mlp-packed |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y codigo del servidor); pesos heredados del upstream, Apache-2.0 |
| Formato de pesos | Pesos empaquetados para ttnn cargados desde Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix (bloque bfp4); no se almacenan copias en este repositorio |

## Arquitectura y entrenamiento
El modelo subyacente es google/gemma-4-31B-it, un transformer denso de 31.000 millones de parametros. Este repositorio no entrena ni ajusta nada: cuantiza y empaqueta los pesos en bfp4 para su ejecucion en los nucleos Tensix de Blackhole, con una variante especifica denominada bfp4-mlp-packed que reordena las capas MLP para el trazado de ejecucion en el dispositivo (32 de 32 capas en modo eager-vs-traced).

La pila de ejecucion combina tensix-runner y tensix-kernels (con commits fijados en install.sh) sobre ttnn 0.83.0, con decodificacion greedy en dispositivo por defecto y sin decodificacion especulativa (MTP desactivado). No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base en la documentacion proporcionada; por tanto, esos datos figuran como no disponibles.

## Capacidades
- Generacion de texto en entrada/salida (text in, text out): el bundle sirve exclusivamente el modelo de texto.
- Soporte de tool calling, verificado mediante el comando `tt-model check --tools`; en la revision del 2026-12-27 se incorporan resultados de herramientas en el formato propio del modelo y se conservan las etiquetas de herramienta en las respuestas.
- Razonamiento y generacion de codigo heredados de gemma-4-31B-it (instruccion ajustado, sufijo -it).
- Capacidades de agentes: el servidor expone una API compatible con OpenAI, lo que permite integracion directa con frameworks de agentes y coding agents.
- Capacidades multilingues: no disponibles en la informacion del repositorio (se heredan las del modelo base, sin detalle).
- Modo de pensamiento (etiquetas think) y vision: no disponibles en este bundle, que solo sirve el modelo de texto.

## Casos de uso
- Servicio de generacion de texto en produccion sobre infraestructura Tenstorrent: el bundle levanta un servidor compatible con OpenAI en el puerto 20000; un equipo con un QuietBox 2 o una placa P300 puede servir un modelo de 31.000 millones sin GPUs NVIDIA.
- Agentes de codigo automatizados: la compatibilidad con la API de OpenAI y el soporte de tool calling permiten conectar agentes (por ejemplo, asistentes de programacion en linea de comandos) a un endpoint local con 4.352 tokens de contexto.
- Procesos por lotes de un usuario (batch 1): con 26,96 tok/s en decodificacion, es adecuado para tareas asincronas como resumen de documentos, generacion de informes o clasificacion asistida donde no se requiera concurrencia alta.
- Laboratorios de investigacion y evaluacion de hardware: util como referencia reproducible (ISL 512, OSL 128, batch 1) para medir TTFT, prefill y decodificacion sobre Blackhole con cuantizacion bfp4.
- Prototipado de aplicaciones con cuantizacion de 4 bits: permite comparar la calidad de salida bfp4 frente a pesos en precision completa en una parte del flujo sin tocar infrastructura GPU.
- Pilotos de bajo consumo energetico: con una placa de dos chips Blackhole, representa una alternativa a despliegues a gran escala energetica; no obstante, la potencia y energia por token no estan publicadas en el repositorio.

## Benchmarks y rendimiento
Rendimiento de inferencia publicado por el autor (un Blackhole p300c, 2 chips, TP2, batch 1, decodificacion trazada sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/u) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---|---|
| p300 | 512 | 128 | 1 | 502,1 | 1.021,8 | 26,96 | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- Hardware obligatorio: 2 chips Tenstorrent Blackhole en una unica placa P300 (paralelismo tensorial 1x2, TP2), en Linux x86_64, con TT-KMD >= 2.11. No se ejecuta en GPU NVIDIA/AMD ni en CPU.
- Memoria: el paquete usa pesos bfp4 y se carga desde el repositorio de pesos Tenstorrent-Tensix; no se detalla el requisito exacto de memoria por chip en la informacion disponible.
- Cabe en GPU consumer: no, el bundle es especifico de hardware Tenstorrent Blackhole.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`) con servidor HTTP compatible con OpenAI; SFPI 7.96.0 se instala automaticamente si el toolchain del host difiere. No se documentan vLLM nativo, llama.cpp, Ollama ni TGI para este bundle, aunque la etiqueta "vllm" aparece en los metadatos del repositorio.
- Exclusiones: una sola peticion concurrente (max_num_seqs 1), 4.352 tokens de contexto por defecto, decodificacion greedy en dispositivo.
- Latencia y throughput: TTFT 502,1 ms, prefill 1.021,8 tok/s y 26,96 tok/s por usuario en decodificacion con ISL 512 y OSL 128.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados para este bundle frente a otras implementaciones del mismo modelo en GPU; la comparativa manual seria la siguiente:

| Aspecto | gemma-4-31B-it-tt-model (Xylolabs, bfp4 en Blackhole) | Ejecucion de google/gemma-4-31B-it en GPU (referencia) | Variantes cuantizadas GGUF/AWQ del modelo base |
|---|---|---|---|
| Parametros | 31.000 millones (denso) | 31.000 millones (denso) | 31.000 millones (denso) |
| Contexto en el despliegue | 4.352 tokens por defecto | No disponible | No disponible |
| Precisión de pesos | bfp4 (4 bits, especifico Tensix) | No disponible | 4-8 bits segun cuantizacion |
| Hardware | 2 chips Blackhole P300 | GPUs NVIDIA/AMD | CPUs y GPUs consumer tipicamente |
| Concurrencia | 1 usuario | Variable segun servidor | Variable |
| Licencia | Apache-2.0 | Apache-2.0 (upstream) | No disponible |
| Rendimiento de calidad | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Hardware muy especifico: requiere 2 chips Blackhole en una placa P300, Linux x86_64 y TT-KMD >= 2.11; no es portable a otros aceleradores.
- Servicio monousuario: max_num_seqs 1 y decodificacion greedy fija, sin muestreo configurable en la documentacion.
- Contexto reducido en este bundle: 4.352 tokens por defecto, inferior al que puede soportar el modelo base en otros entornos.
- Sin vision ni audio: solo entrada y salida de texto.
- Cuantizacion bfp4: sin benchmarks de calidad publicados, el impacto frente a pesos en mayor precision no esta medido en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas para esta version cuantizada; se heredan los del modelo base, no detallados aqui.
- Idiomas: no se declara el conjunto de idiomas soportados en el repositorio.
- Licencia: scripts y servidor bajo Apache-2.0; los pesos se mantienen bajo la licencia upstream (Apache-2.0 segun el repositorio), pero debe verificarse en el modelo base antes de uso comercial.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Madurez: creado a finales de 2026 con 169 descargas y 0 likes; el changelog muestra correcciones recientes (2026-12-27) en el manejo de resultados de herramientas y errores, lo que sugiere iteracion activa y posibles cambios de comportamiento entre versiones.

## Enlaces
- Hugging Face del bundle: https://huggingface.co/Xylolabs/gemma-4-31B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Pesos cuantizados para Tenstorrent/Tensix: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-tt-model/
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (recursos de imagen y cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
