# unsloth/Muse-Glimmer-1.5-30B-GGUF

## Resumen
Muse Glimmer 1.5-30B es un modelo multimodal de pesos abiertos desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso de unos 29,6B parámetros (27,85B según los metadatos del Hub) con un codificador de percepción ViT-G/14 de aproximadamente 1,8B parámetros, orientado a programación agéntica y ejecución local de agentes de IA. Acepta entrada de texto, imagen y vídeo, y produce salida de texto.

La versión 1.5 mantiene el tamaño de la 1.0 pero añade entrada de vídeo y una ventana de contexto de 1.048.576 tokens, además de razonamiento controlable en cuatro niveles (`low`, `medium`, `high`, `xhigh`, con `xhigh` por defecto). La ficha corresponde a la cuantización GGUF publicada por Unsloth, que convierte los pesos originales de Meta (incluidos los modelos QAT INT4 y NVFP4) a formatos dinámicos de 2 a 8 bits para inferencia local.

Su relevancia actual radica en que combina capacidades de agente (tool calling secuencial, trabajo sobre repositorios de código, ejecución de tests) con un contexto de más de un millón de tokens y requisitos de memoria que, en cuantización de 4 bits, rondan los 17 GB de RAM+VRAM, lo que permite ejecutarlo en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual); 27.854.794.240 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF dinámico Unsloth de 2, 3, 4, 6 y 8 bits; NVFP4; modelos QAT INT4 y NVFP4 de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de Unsloth); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de 52 capas con dimensión oculta de 6656, patrón de atención que repite [Local, Local, Local, Global], ventana deslizante de 2048 tokens, atención con compuertas (gated attention) y GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimensión de cabeza 128. La FFN es SwiGLU con dimensión intermedia de 19.968. La codificación posicional es RoPE con θ = 500.000, aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales).

El codificador de percepción es un ViT-G/14 de unos 1,8B parámetros, 50 capas, anchura 1536 y tamaño de parche 14, con un máximo de 4.096 tokens visuales por imagen. Los datos de entrenamiento proceden de fuentes públicas y de terceros multimodales, junto con información de productos y servicios de Meta, curada y enriquecida por Meta y sus proveedores. La fecha de corte de conocimiento es el 28 de febrero de 2026. No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento controlable en cuatro niveles (`low`, `medium`, `high`, `xhigh`), con `xhigh` como valor por defecto.
- Programación agéntica: trabaja sobre un repositorio de código, escribe correcciones y ejecuta tests. En Terminal-Bench 4.1, Meta reporta 34,9 para la 1.5 frente a 0,5 para la 1.0.
- Tool calling y function calling: planifica una tarea, invoca herramientas en secuencia y usa los resultados para decidir el siguiente paso, con trazas de razonamiento más cortas y menos pasos en tareas complejas según Meta.
- Razonamiento multi-paso y comportamiento de agente.
- Entrada multimodal: texto, imagen y vídeo (por ejemplo, una grabación de pantalla de un fallo junto al código para pedir un test que lo reproduzca).
- Contexto largo de más de un millón de tokens para mantener ficheros fuente, logs de tests y resultados de herramientas en la misma conversación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Corrección de bugs sobre repositorios completos: con 1.048.576 tokens de contexto, el modelo puede cargar varios ficheros fuente, logs de tests y resultados de herramientas en una sola conversación, localizar el fallo, proponer un parche y ejecutar la suite de tests mediante tool calling.
- Generación de tests de reproducción a partir de vídeo: se le entrega una grabación de pantalla del error junto con el código relevante y el modelo redacta un test que reproduce el problema, aprovechando el codificador ViT-G/14 con hasta 4.096 tokens visuales por imagen.
- Agentes de automatización de desarrollo en CI/CD: el modelo encadena llamadas a herramientas (lectura de ficheros, ejecución de comandos, consulta de resultados) y decide el siguiente paso según la salida, lo que encaja en pipelines que necesitan razonamiento multi-paso con trazas cortas.
- Asistente de análisis de documentación técnica extensa: el contexto de 1M+ tokens permite ingerir manuales, especificaciones y registros completos sin troceado agresivo, manteniendo coherencia entre secciones.
- Ejecución local en estación de trabajo con GPU de consumo: en cuantización de 4 bits (unos 17 GB de RAM+VRAM) puede correr en una RTX 5090 con Unsloth Desktop o llama.cpp, con 200-300 tokens/s reportados para el GGUF UD-Q4_K_XL en esa GPU.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable en local con cuantizaciones de 2 a 8 bits, permite procesar código y datos internos sin enviarlos a servicios externos.
- Automatización de soporte técnico con capturas o vídeo: la entrada de imagen y vídeo permite interpretar pantallas de error del usuario y responder con pasos concretos en una conversación multi-turno.

## Benchmarks y rendimiento

| Benchmark | Muse Glimmer 1.5-30B | Muse Glimmer 1.0-30B |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks adicionales. La única cifra de rendimiento de inferencia disponible es la reportada por Unsloth: 200-300 tokens/s con el GGUF UD-Q4_K_XL en una RTX 5090 mediante Unsloth Desktop.

## Requisitos de hardware
- Memoria estimada (RAM + VRAM, conversaciones cortas, según estimaciones basadas en Muse Glimmer 1.0): 2 bits 12-14 GB; 3 bits 14-15 GB; 4 bits 17 GB; 6 bits 20-22 GB; 8 bits 34 GB.
- En Mac se puede usar memoria unificada; en el resto de equipos se suma RAM y VRAM disponibles.
- GPU de consumo: la cuantización de 4 bits cabe en una RTX 5090 (17 GB estimados) y Unsloth reporta 200-300 tokens/s con UD-Q4_K_XL. Las cuantizaciones de 2 y 3 bits podrían caber en GPU de 16 GB, aunque la información disponible no lo confirma explícitamente.
- GPU de datacenter: no se especifican requisitos para A100, H100 u otras; la información solo menciona RTX 5090.
- Hay que reservar memoria adicional para la caché KV y el proyector visual cuando se usan imágenes o vídeo; si los pesos exceden la memoria disponible, el offloading a disco ralentiza la generación.
- Opciones de despliegue: Unsloth Desktop, llama.cpp y el ecosistema transformers (el repo declara la librería transformers y la etiqueta endpoints_compatible). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 200-300 tokens/s en RTX 5090 con UD-Q4_K_XL; no hay más datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse Glimmer 1.5-30B | ~29,6B denso | 1.048.576 | Apache 2.0 | Vídeo, tool calling, Terminal-Bench 4.1: 34,9 |
| Muse Glimmer 1.0-30B | ~29,6B denso | No disponible | Apache 2.0 | Sin vídeo; Terminal-Bench 4.1: 0,5 |
| Qwen4-35B-A3B | 35B (MoE) | No disponible | No disponible | Publicado por Unsloth en GGUF y FP8; sin datos de rendimiento en la información disponible |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | No disponible | Modelo image-text-to-text; sin datos de rendimiento en la información disponible |

La comparación con los modelos Qwen de Unsloth es solo nominal (tamaño y modalidad), ya que la información disponible no incluye sus benchmarks, contexto ni licencia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento incluye datos de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- Riesgo de alucinación: no se cuantifica; como modelo de propósito general con modo de razonamiento, conviene validar sus salidas en tareas críticas, especialmente en código ejecutado en producción.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento fuera del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos QAT de Meta en los que se basan las conversiones GGUF.
- Las estimaciones de memoria están calculadas a partir de Muse Glimmer 1.0 para conversaciones cortas; con contexto largo (hasta 1M tokens) la caché KV crece y puede superar ampliamente esas cifras.
- El offloading a disco cuando los pesos no caben en memoria degrada la velocidad de generación.
- El modo de razonamiento por defecto es `xhigh`, lo que incrementa el consumo de tokens y la latencia si no se ajusta.
- El tamaño del repo GGUF es de 354,9 GB, por lo que hay que descargar solo el fichero de cuantización necesario.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Configuración del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
- Guía de Muse Glimmer 1.5 de Unsloth: https://unsloth.ai/docs/models/muse-glimmer
- Documentación de GGUF dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth
- Web de Unsloth: https://unsloth.ai/
- Discord de Unsloth: https://discord.gg/unsloth
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ficheros GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/main
