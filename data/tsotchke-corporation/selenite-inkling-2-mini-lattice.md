# Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice

## Resumen

Selenite-Inkling-2-Mini-Lattice es una compresion cuantizada del modelo multimodal `thinkingmachines/Inkling-2-Mini` (revision fijada `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`), un MoE multimodal con bucle (looped) de 26.4B parametros, publicado por Tsotchke Corporation. El paquete resultante ocupa 9.41 GB, un 82.2% (5.61x) menos que el equivalente uniforme en BF16 de 16 bits (52.777 GB) y un 51.8% (2.08x) menos que el fichero mixto original de 19.526 GB. Conserva intactos los 422 tensores de vision y los 3,072 expertos MoE.

La variante publicada en este repositorio es la build "P-only healed" con 14.99M tokens de ajuste posterior a la cuantizacion, que alcanza un KL de 0.019364 y un 95.67% de Top-1 en `raw_64k`, con una perplejidad de respuestas de 7.222 frente a 8.628 del profesor. Solo se reajustaron routers, normas, escalas y proyecciones de atencion/densas; los cuantizadores de los expertos y los pesos de vision no se modificaron.

Es relevante porque demuestra una via practica para ejecutar un MoE multimodal de 26.4B en GPU de consumo de 12 GB mediante cuantizacion native (TCVQ-256 y NVFP4), con un recorrido de inferencia en C++/CUDA/Metal (`georefine-llamacpp`) que mantiene los pesos bit-exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con bucle (looped MoE, `inkling2_loop`), vision encoder + decoder de texto |
| Parametros totales | 26.4B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la tabla de medicion de VRAM usa `-c 4096` como ejemplo de ejecucion) |
| Tipos de cuantizacion | TCVQ-256 (`GGML_TYPE_GEOREFINE_TCVQ256`), NVFP4, contenedor `GLC-UNI1` (`glcu`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `safetensors` + contenedor propietario `Selenite-Inkling-2-Mini-Lattice.glcu` (GLC-UNI1); variantes GGUF (`mmproj` incluido) en el repo hermano `Selenite-Inkling-2-Mini-Lattice-GGUF` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con bucle de 26.4B parametros, con 3,072 expertos y una torre de vision de 422 tensores. El repositorio empaqueta todo en un unico contenedor `GLC-UNI1` que se mapea en memoria (`mmap`) sin extraer shards a disco, con un script `modeling_selenite_inkling2.py` incluido para su carga en `transformers` (`5.28.0.dev0` o superior, con soporte `Inkling2Loop`).

El proceso de compresion aplica cuantizacion TCVQ-256 y NVFP4 sobre las capas del modelo, seguida de un "healing" P-only de 14.99M tokens que reajusta routers, normas, escalas y proyecciones de atencion y densas, dejando sin tocar los cuantizadores de expertos y los pesos de vision. No se detalla composicion del dataset de entrenamiento, uso de RLHF/DPO ni datos de preentrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (etiqueta de pipeline `image-text-to-text`, `conversational`).
- Comprension de imagen y texto combinados (VLM): describir elementos principales de una imagen, preguntas visuales.
- Razonamiento textual y matematicas basicas (ejemplo en la model card: "What is 17 * 23?").
- Modo texto sin torre de vision mediante `AutoModelForCausalLM` (ahorra ~0.63 GB de VRAM frente a la ruta VLM completa).
- Soporte de chat template multimodal con Jinja2 (`jinja2>=3.1.6` obligatorio).
- Capacidades de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (`language: en`).
- Capacidad especial: etiquetas think contempladas en el chat template (la model card menciona requisitos de `jinja2` para el chat template multimodal, sin detalle adicional).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno en ingles con soporte de imagen, ejecutable en una GPU de 12 GB con la ruta GGUF + `mmproj` (`--jinja`), lo que permite desplegar el asistente en infraestructura de bajo coste.
- Analisis de documentos e imagenes en produccion: extraccion de descripciones y respuestas sobre imagenes con `AutoModelForImageTextToText`, con 12.57 GB de VRAM medidos y una codificacion de imagen de 40 ms en `georefine-llamacpp`.
- Asistentes de escritorio o edge con GPU de consumo: el paquete de 9.41 GB cabe en GPU de 12 GB (pico `nvidia-smi` de 11.27 GiB con VLM completo), habilitando inferencia local sin servidores dedicados.
- Generacion de codigo y matematicas sencillas en pipelines internos: mediante la ruta text-only `AutoModelForCausalLM` (11.94 GB) y `do_sample=False` para salidas deterministas en tareas de control.
- Prototipado e investigacion de cuantizacion: el repo sirve como referencia de una cadena completa de compresion (TCVQ-256 + NVFP4 + healing) con metricas KL y Top-1 publicadas frente al profesor, util para validar pipelines de destilacion/compresion.
- Evaluacion comparativa de variantes de compresion: la coleccion ofrece builds PTQ, healed y de 10.3 GB, lo que permite al equipo medir el compromiso entre fidelidad (KL de 0.014509 a 0.022121), tamano (9.41 a 10.32 GB) y perplejidad de respuestas (7.222 a 9.026) para elegir el punto operativo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de compresion (no benchmarks estandar de MMLU, HumanEval o GSM8K, que no estan disponibles):

| Variante | Tamano | Tokens QAT | KL `raw_64k` | Top-1 | PPL `replies_64k` (T 8.628) |
|---|---:|---:|---:|---:|---:|
| Selenite-Inkling-2-Mini-Lattice (este repo) | 9.41 GB | 14.99M | 0.019364 | 95.67% | 7.222 |
| Selenite-Inkling-2-Mini-Lattice-PTQ | 9.42 GB | 0 | 0.022121 | 95.32% | 9.026 |
| Selenite-Inkling-2-Mini-Lattice-10.3GB | 10.30 GB | 14.99M | 0.014509 | 96.22% | 7.801 |
| Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ | 10.32 GB | 0 | 0.015763 | 96.03% | 8.965 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (medida) en ruta PyTorch `transformers`: 12.57 GB con VLM completo (carga en frio de 7.34 s en RTX PRO 6000) y 11.94 GB en modo texto (`AutoModelForCausalLM`, 6.14 s).
- VRAM estimada (medida) en ruta `georefine-llamacpp` GGUF: pico de 10.27 GiB (10,521 MiB) en texto con `-ngl 99 -c 4096` (9,814 MiB en ggml CUDA0) y 11.27 GiB (11,541 MiB) con `mmproj` para VLM.
- GPU recomendadas: 16 GB o superiores para la ruta `transformers` (A100, H100, L40S, RTX 4090/RTX PRO 6000); 12 GB o superiores para la ruta GGUF nativa (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Cabe en GPU de consumo de 12 GB con la ruta GGUF + `mmproj`; no cabe en GPU de 8 GB.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True` y `transformers>=5.28.0.dev0`), `georefine-llamacpp` (C++/CUDA/Metal, con soporte GGUF y `--jinja`), repositorio GGUF hermano con los 4 ficheros `.gguf` y `mmproj`.
- Latencia y throughput medida: 65.0 t/s de generacion en GGUF texto con `-ngl 99 -c 4096`; codificacion de imagen de 40 ms en ruta VLM; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Licencia | Idiomas | Notas |
|---|---|---:|---|---|---|
| Selenite-Inkling-2-Mini-Lattice | 26.4B (MoE, looped) | 9.41 GB | Apache-2.0 | en | 14.99M tokens de QAT, KL 0.019364 |
| thinkingmachines/Inkling-2-Mini (base, mixed-precision) | 26.4B (MoE, looped) | 19.526 GB | no disponible | no disponible | Referencia de fidelidad; 2.08x mayor |
| Selenite-Inkling-2-Mini-Lattice-PTQ | 26.4B (MoE, looped) | 9.42 GB | Apache-2.0 | en | Sin QAT, KL 0.022121 |
| Selenite-Inkling-2-Mini-Lattice-10.3GB | 26.4B (MoE, looped) | 10.30 GB | Apache-2.0 | en | Mayor fidelidad multimodal: KL 0.014509 |

No se dispone de modelos alternativos de otros autores en la informacion proporcionada para una comparativa externa.

## Limitaciones y advertencias

- Solo ingles: el modelo no esta entrenado ni evaluado para castellano, por lo que la calidad en otros idiomas es incierta.
- Riesgo de alucinacion: no documentado en la model card; como modelo conversacional y multimodal es aplicable la cautela habitual, y no se proporcionan evaluaciones de verdad factuales.
- Requiere codigo personalizado (`trust_remote_code=True` con `modeling_selenite_inkling2.py`) y `transformers>=5.28.0.dev0`, lo que limita su portabilidad frente a checkpoints estandar.
- Dependencia critica de `jinja2>=3.1.6`; versiones anteriores fallan en `apply_chat_template` multimodal.
- Licencia Apache-2.0: uso comercial permitido, pero la coleccion mantiene el copyright y los terminos de atencion del modelo base `thinkingmachines/Inkling-2-Mini`, cuyo licenciamiento no se detalla en la informacion disponible.
- La cuantizacion con "healing" se realizo solo en routers, normas, escalas y proyecciones de atencion/densas; los expertos MoE y la torre de vision no se ajustaron tras la cuantizacion, lo que puede introducir desviaciones menores en dominios muy distintos al de calibracion.
- El formato propietario `GLC-UNI1` y las rutas nativas (`georefine-llamacpp`, `TCVQ256`) requieren herramientas especificas del autor y no son compatibles con todos los servidores de inferencia (vLLM, TGI, Ollama no aparecen soportados en la informacion disponible).
- La longitud de contexto real no esta documentada; las mediciones usan `-c 4096` como configuracion de ejemplo.
- Las metricas de fidelidad publicadas (KL, Top-1, PPL) son internas del proceso de compresion y no sustituyen benchmarks task-level (MMLU, HumanEval, GSM8K), que no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`)
- Variante PTQ: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-PTQ
- Variante 10.3GB: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB
- Variante 10.3GB PTQ: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ
- Variante GGUF: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-GGUF
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
