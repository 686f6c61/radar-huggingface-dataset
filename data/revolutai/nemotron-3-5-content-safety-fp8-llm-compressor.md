# RevolutAI/Nemotron-3.5-Content-Safety-FP8-LLM-Compressor

## Resumen

Nemotron-3.5-Content-Safety-FP8-LLM-Compressor es una cuantizacion en FP8 del modelo nvidia/Nemotron-3.5-Content-Safety, producida de forma independiente por RevolutAI mediante la herramienta LLM Compressor 0.9.0.4. El modelo original, desarrollado por NVIDIA, es un modelo multimodal de moderacion de contenido (image-text-to-text) construido sobre la familia Gemma 3, con unos 4.970 millones de parametros. Esta version comprime las capas lineales del modelo de lenguaje a precision FP8 W8A8 manteniendo el cabezal de salida (lm_head) y la torre de vision SigLIP en su precision original.

El objetivo de esta derivada es reducir el espacio en disco (6,4 GiB) y mejorar el rendimiento de servicio en vLLM sin degradar de forma significativa la calidad de moderacion. Segun la model card, el checkpoint mantiene una ventana de contexto de hasta 128.000 tokens y soporta doce idiomas, lo que lo hace adecuado para pipelines de moderacion multilingue a gran escala.

La relevancia actual radica en que combina dos tendencias: modelos especializados de seguridad de contenido y tecnicas de cuantizacion FP8 listas para produccion con vLLM. No obstante, se trata de un checkpoint derivado no avalado por NVIDIA, con cero descargas y sin evaluaciones de terceros independientes, por lo que debe tratarse con cautela en entornos criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 3) con torre de vision SigLIP; capas lineales cuantizadas a FP8 |
| Parametros totales | 4.971.332.020 (aproximadamente 4,97 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 128.000 tokens (heredada del modelo fuente) |
| Tipos de cuantizacion | FP8_DYNAMIC W8A8: pesos estaticos simetricos por canal, activaciones dinamicas simetricas por token, KV cache estatico simetrico por tensor; lm_head y torre de vision sin cuantizar |
| Idiomas soportados | en, ar, de, es, fr, hi, ja, th, nl, it, ko, zh |
| Licencia | openmdw-license-agreement (OpenMDW 1.1) |
| Formato de pesos | safetensors con compressed-tensors 0.13.0 |

## Arquitectura y entrenamiento

El modelo fuente es un transformer multimodal de la familia Gemma 3, con una torre de vision SigLIP para el procesamiento de imagenes y un modelo de lenguaje para la generacion de texto. Esta derivada no reentrena el modelo: aplica cuantizacion post-entrenamiento con LLM Compressor, usando el esquema FP8_DYNAMIC sobre todas las capas lineales del modelo de lenguaje, excluyendo lm_head y la torre de vision (ignoradas mediante la expresion regular `re:model\.vision_tower.*`). Los pesos se almacenan con escalas estaticas simetricas por canal y las activaciones usan escalas dinamicas por token, de modo que la ruta W8A8 no requiere un corpus de calibracion de activaciones.

El unico corpus utilizado fue de 512 muestras de CNN/DailyMail con longitud de secuencia 512, empleadas exclusivamente para determinar las escalas estaticas por tensor del KV cache FP8. La exportacion se ejecuto en una NVIDIA H100 de 80 GB y el checkpoint no esta ligado a hardware especifico. Se eliminaron tensores de escala KV de vision no utilizados para compatibilidad con vLLM, sin modificar los tensores de pesos del modelo de lenguaje ni los valores de escala K/V de texto. No se dispone de informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Moderacion de contenido multimodal: clasificacion de conversaciones e imagenes en siete categorias de moderacion evaluadas conjuntamente en una sola peticion.
- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte multilingue en doce idiomas: ingles, arabe, aleman, espanol, frances, hindi, japones, tailandes, neerlandes, italiano, coreano y chino.
- Servicio compatible con vLLM y text-generation-inference, con soporte de prefix caching.
- Modo thinking desactivable en la generacion (la model card menciona thinking disabled en el benchmark).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion de comunidades y foros: el modelo puede clasificar conversaciones completas en siete categorias de moderacion en una sola peticion, aprovechando su contexto de hasta 128.000 tokens para evaluar hilos largos sin truncar.
- Filtrado de contenido en plataformas de mensajeria: con un throughput medido de hasta 28,56 peticiones por segundo a concurrencia 16 en una B300, es viable procesar volumenes altos de mensajes en tiempo real.
- Moderacion multimodal de imagenes subidas por usuarios: la torre de vision SigLIP, mantenida en precision original, permite evaluar imagenes junto con el texto asociado.
- Pipelines multilingues de seguridad: al cubrir doce idiomas, puede desplegarse como un unico modelo de moderacion para plataformas con audiencias internacionales, evitando mantener clasificadores por idioma.
- Servicio de bajo coste en produccion: la cuantizacion FP8 reduce el checkpoint a 6,4 GiB y mejora el throughput entre un 10 y un 23 por ciento frente al BF16 en el benchmark del autor, lo que rebaja el coste por peticion en infraestructura de inferencia.
- Evaluacion previa a publicacion de contenido generado: integrado en un pipeline de CI/CD de una plataforma UGC, el modelo puede marcar conversaciones o imagenes antes de que se publiquen, con latencia de decodificacion de 2,72 ms por token a concurrencia 1 en B300.
- Investigacion sobre cuantizacion: sirve como referencia reproducible de un flujo LLM Compressor con esquema FP8_DYNAMIC y KV cache FP8 para quienes estudian el equilibrio calidad/rendimiento en modelos de moderacion.

## Benchmarks y rendimiento

Los datos proceden de un benchmark propio del autor, de solo texto, ejecutado en una NVIDIA B300 SXM6 con vLLM 0.20.2, PyTorch 2.11.0+cu130, CUDA 13.0, limite de 131.072 tokens, maximo 64 secuencias y 90 por ciento de utilizacion de memoria GPU. No es un benchmark de NVIDIA ni sustituye a las evaluaciones publicadas del modelo fuente.

Calidad (interseccion de 10.269 pares binarios de conversacion/categoria; anotaciones de referencia generadas automaticamente con GPT-5.6, no ground truth humana multi-revisor):

| Despliegue | Precision | Recall | Micro-F1 | Accuracy | Balanced accuracy |
|---|---:|---:|---:|---:|---:|
| Fuente BF16 | 0,614 | 0,148 | 0,239 | 0,840 | 0,565 |
| Este checkpoint FP8 | 0,628 | 0,151 | 0,244 | 0,841 | 0,566 |

Rendimiento en streaming (500 prompts estratificados por longitud, temperatura 0, top-p 1, thinking desactivado, maximo 256 tokens de salida):

| Despliegue | Concurrencia | Exito | Peticiones/s | Tokens de prompt/s | TTFT P50 | TTFT P95 | Decodificacion P50 | Decodificacion P95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Fuente BF16 | 1 | 100/100 | 12,11 | 72.638 | 38,7 ms | 159,3 ms | 27,3 ms | 67,9 ms |
| FP8 | 1 | 100/100 | 13,26 | 79.502 | 37,6 ms | 136,5 ms | 23,5 ms | 54,0 ms |
| Fuente BF16 | 16 | 100/100 | 23,25 | 160.177 | 370,2 ms | 977,5 ms | 181,2 ms | 758,0 ms |
| FP8 | 16 | 100/100 | 28,56 | 196.797 | 285,6 ms | 781,0 ms | 162,3 ms | 440,0 ms |

El autor advierte que la diferencia de +0,005 en Micro-F1 es pequena y no debe interpretarse como mejora de calidad por la cuantizacion. La evaluacion no contiene ejemplos positivos de contenido sexual explicito y solo 13 ejemplos positivos de discurso de odio, por lo que esas categorias no son estimables o son inestables.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 6,4 GiB en disco; en vLLM con KV cache FP8 y contexto de 131.072 tokens el consumo real depende de la concurrencia y del limite de secuencias, pero el benchmark uso el 90 por ciento de los 275.040 MiB de una B300.
- GPU recomendadas: NVIDIA B300 (usada en el benchmark), NVIDIA H100 80 GB (usada para la exportacion). No hay datos de rendimiento en otras GPU.
- Cabe en GPU de consumo: no confirmado; el peso en FP8 (unos 6,4 GiB) sugiere que podria caber en GPU con 12-16 GB o mas, pero no hay mediciones publicadas y el soporte de FP8 en vLLM esta orientado a GPU de centro de datos (Ada Lovelace y Hopper o posteriores).
- Opciones de despliegue: vLLM (con `--kv-cache-dtype fp8`, version probada 0.20.2), text-generation-inference; llama.cpp y Ollama no estan mencionados como soportados.
- Latencia y throughput medidos en B300: 13,26 peticiones/s y TTFT P50 de 37,6 ms a concurrencia 1; 28,56 peticiones/s y TTFT P50 de 285,6 ms a concurrencia 16, con decodificacion de 2,72 ms/token a concurrencia 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (FP8) | 4,97 mil millones | 128.000 tokens | FP8 W8A8 | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Nemotron-3.5-Content-Safety (BF16) | 4,97 mil millones | 128.000 tokens | BF16 | OpenMDW 1.1 | Hugging Face, modelo fuente |
| Otros modelos de moderacion de la familia Nemotron | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks publicados de alternativas comparables en la informacion proporcionada. La unica comparacion directa disponible es con el modelo fuente BF16, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- Checkpoint derivado no oficial: NVIDIA desarrollo el modelo fuente pero no produjo ni avala esta cuantizacion; no debe presentarse como un modelo de NVIDIA.
- Evaluacion de calidad limitada: las anotaciones de referencia se generaron automaticamente con GPT-5.6 y no son ground truth humana multi-revisor; las categorias de contenido sexual explicito y discurso de odio no son estimables por falta de ejemplos positivos.
- Recall bajo en la evaluacion: 0,151 en el checkpoint FP8 sobre el conjunto evaluado, lo que implica que se escapan muchos casos positivos; no es adecuado como unico mecanismo de moderacion en entornos de alto riesgo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de moderacion, los errores se manifiestan como falsos positivos o falsos negativos.
- Limitaciones de idioma: aunque declara doce idiomas, no hay evaluaciones por idioma en la informacion proporcionada.
- Restricciones de licencia: OpenMDW 1.1; deben revisarse los terminos para uso comercial y la obligacion de atribucion al modelo fuente.
- Dependencia de hardware: el rendimiento FP8 esta medido solo en B300; en GPU sin soporte nativo de FP8 el rendimiento puede degradarse o requerir emulacion.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin validacion independiente de la comunidad.
- La compatibilidad con vLLM requirio eliminar tensores de escala KV de vision no utilizados; conviene verificar el comportamiento multimodal completo antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RevolutAI/Nemotron-3.5-Content-Safety-FP8-LLM-Compressor
- Modelo fuente: https://huggingface.co/nvidia/Nemotron-3.5-Content-Safety
- Licencia OpenMDW 1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- LLM Compressor: no disponible en la informacion proporcionada
- compressed-tensors: no disponible en la informacion proporcionada
- vLLM: no disponible en la informacion proporcionada
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada
