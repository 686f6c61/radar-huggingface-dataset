# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Qwen3.8-Flash-Next GSQ-RCO IQ3_S NInfer v3 es un artefacto de inferencia empaquetado por el usuario WaveCut (iamwavecut) para el motor NInfer, derivado de la cuantización GSQ-RCO IQ3_S publicada por ISTA-DASLab. El modelo subyacente, Qwen3.8-Flash-Next, es un mixto de expertos (MoE) de 125.000 millones de parametros totales con unos 6.000 millones activos por token, distribuidos en 48 capas con 512 expertos enrutados cada una, de los que se activan 10 por token. El artefacto empaqueta pesos, torre de visión, cabecera MTP y un drafter especulativo DFlash2 en un único fichero de 54,24 GiB.

El interés de esta ficha no está en el modelo base, sino en el formato: NInfer v3 es un contenedor propietario del motor homónimo que preserva los bloques ggml del GGUF original tensor a tensor (con la excepción de las proyecciones de hiperconexión, requantizadas de BF16 a Q8_0) y añade componentes que un GGUF estándar no transporta: la tabla n-gram, el drafter DFlash2 y la configuración del preprocesador de imagen y vídeo. Esto lo convierte en un artefacto de despliegue listo para servir con decodificación especulativa y visión, pero solo bajo la rama `master` de NInfer-all a partir del commit `5395ec30b`.

La relevancia práctica es que permite ejecutar un MoE multimodal de 125.000 millones de parámetros con aproximadamente 3,50 bits por peso en GPUs de consumo y de estación de trabajo (RTX 3090, RTX 5090, RTX Pro 6000), a costa de atarse a un motor no estándar y a una licencia comunitaria de Qwen con restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 36 capas Gated DeltaNet + 12 capas de atención dispersa (QSA), con hiperconexiones y bloque MTP |
| Parámetros totales | 125.000 millones (según model card) |
| Parámetros activos | ~6.000 millones por token (10 de 512 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_S nominal (~3,50 bits/peso); mezcla por tensor: gate/up en IQ2_S, IQ3_XXS, IQ3_S e IQ4_XS; down en IQ4_NL y Q2_0; capas GDN/QSA en Q4_K–Q6_K e IQ4_XS; cabecera en Q6_K e IQ4_XS; router en BF16; hiperconexiones en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.ninfer` (contenedor propio de NInfer v3); el GGUF de origen es de ISTA-DASLab |
| Tamaño del fichero | 58.242.390.528 bytes (54,24 GiB) |
| Torre de visión | mmproj BF16 de 0,9 GB, 27 bloques de anchura 1152, fusión de parches 2×2 sobre 2560 |
| Drafter especulativo | DFlash2 de incoai en Q4_0 (339 MB), 5 capas de ventana deslizante de anchura 2560 |
| Tabla n-gram | Externa, publicada aparte (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3) |
| Motor requerido | NInfer-all, rama `master`, commit `5395ec30b` o posterior |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de secuencia: 36 capas de Gated DeltaNet (un modelo de estado recurrente con compuertas) y 12 capas de atención dispersa QSA, sobre un esqueleto MoE de 48 capas con 512 expertos enrutados y 10 activos por token, más expertos compartidos. Incorpora proyecciones de hiperconexión entre bloques y un bloque MTP (multi-token prediction) que habilita la decodificación especulativa. La torre de visión es la de Qwen3.5/3.6, con 27 bloques de anchura 1152 y fusión de parches 2×2 hacia la dimensión 2560 del modelo de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la documentación proporcionada. El artefacto no reentrena nada: es una conversión de los bloques ggml del GGUF GSQ-RCO IQ3_S, preservando cada bloque byte a byte salvo las proyecciones de hiperconexión (BF16 a Q8_0) y restaurando parámetros de control (normas, convolución, `A_log`, `dt_bias`) en BF16/FP32 según las convenciones del exportador de llama.cpp. La innovación técnica del paquete es la integración del drafter DFlash2, que redacta tokens candidatos a partir de los estados ocultos del propio modelo, y la tabla n-gram referenciada por hash SHA-256 (`dd55c289…6cc3`).

## Capacidades

- Generación de texto y razonamiento multi-turno sobre una ventana de contexto no especificada.
- Procesamiento de imagen y vídeo mediante la torre de visión incluida (pipeline `image-text-to-text`).
- Decodificación especulativa con el drafter DFlash2, activa por defecto salvo que se pase `--spec`.
- Predicción multi-token nativa mediante el bloque MTP.
- Salida estructurada (structured output) soportada por el motor NInfer.
- Reutilización de prefijo de prompt (prompt-prefix reuse) para conversaciones largas y cargas repetidas.
- Hasta ocho peticiones concurrentes por instancia según la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no documentado en la información disponible.

## Casos de uso

- Asistente multimodal en estación de trabajo: con 54,24 GiB de pesos y una torre de visión BF16 de 0,9 GB, cabe en una RTX Pro 6000 y permite consultas sobre imágenes y vídeo con contexto conversacional, usando la reutilización de prefijo para no reprocesar el historial.
- Servicio de chat con concurrencia moderada: NInfer admite hasta ocho peticiones simultáneas, adecuado para equipos pequeños o entornos internos donde no se justifica un clúster de GPUs de datacenter.
- Generación con salida estructurada: el motor soporta structured output, lo que permite extraer JSON validado de documentos o imágenes sin post-procesado frágil.
- Prototipado de agentes con razonamiento multi-paso: el bloque MTP y el drafter DFlash2 reducen la latencia por token, lo que hace viables bucles de agente con muchas llamadas cortas.
- Evaluación de cuantizaciones mixtas: al preservar los bloques ggml originales, el artefacto sirve para medir el impacto real de IQ2_S/IQ3_XXS en gate/up frente a IQ4_NL en down sobre la calidad final.
- Investigación en arquitecturas híbridas SSM-atención: las 36 capas Gated DeltaNet y 12 QSA permiten estudiar el comportamiento de modelos de estado recurrente a escala de 125.000 millones con hardware asequible.
- Despliegue en RTX 5090 o RTX 3090: con cuantización de ~3,50 bits/peso, el modelo entra en GPUs de consumo de gama alta, útil para demos locales y pruebas de integración antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 54,24 GiB; se necesita al menos esa cantidad más overhead de KV cache, buffers de computación y la tabla n-gram externa. Presupuesto realista: 60–70 GiB para contexto corto.
- GPU recomendadas: RTX Pro 6000 (96 GB) para el modelo completo con margen; RTX 5090 (32 GB) y RTX 3090 (24 GB) solo mediante reparto de expertos en host (host experts), modo que la model card menciona explícitamente.
- Cabe en GPU de consumo: parcialmente, con expertos en RAM del sistema; no cabe entero en una RTX 4090 ni en una RTX 3090.
- Opciones de despliegue: exclusivamente NInfer-all, rama `master`, commit `5395ec30b` o posterior. Las builds estándar de NInfer rechazan estos ficheros porque la familia de modelo y los formatos `gguf_*` solo existen en esa línea. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa con DFlash2 y el bloque MTP están pensados para reducirla, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO IQ3_S NInfer v3 | 125.000 M | ~6.000 M | no disponible | `.ninfer` | qwen-community-license-1.0 | NInfer-all (master) |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (origen) | 125.000 M | ~6.000 M | no disponible | GGUF | qwen-community-license-1.0 | llama.cpp y derivados |
| incoai/Qwen3.8-Flash-Next-DFlash2 | drafter (5 capas) | n/a | n/a | safetensors/GGUF | no disponible | varios |
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3 | tabla auxiliar | n/a | n/a | tabla n-gram | no disponible | NInfer-all |

La comparación relevante es frente al GGUF de origen: mismo modelo y misma cuantización nominal, pero el `.ninfer` añade visión, MTP, DFlash2 y tabla n-gram en un solo fichero, a cambio de perder portabilidad. Frente a otros MoE de tamaño similar no se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Compatibilidad rota: las builds estándar de NInfer rechazan el fichero; se requiere compilar `master` desde el commit `5395ec30b` o posterior. Cualquier actualización del motor puede invalidar el artefacto.
- Dependencia de un único mantenedor: NInfer-all lo mantiene iamwavecut, que declara financiar las GPUs de su bolsillo y busca patrocinio; riesgo de continuidad del proyecto.
- La tabla n-gram no está incluida: hay que descargarla por separado desde WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3 o una equivalente con las mismas constantes de hash y geometría.
- Licencia qwen-community-license-1.0: no es una licencia open source permisiva; impone condiciones al uso comercial que deben revisarse antes de producción.
- Cuantización agresiva: gate y up en IQ2_S en 20 capas y Q2_0 en 9 capas de down degradan la calidad frente al BF16; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingüe homogéneo sin evaluarlo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un MoE con cuantización mixta, el comportamiento puede variar de forma no uniforme entre dominios.
- Contexto máximo no especificado: planificar despliegues con ventanas largas exige medirlo empíricamente.
- Tool calling no documentado: si se necesita function calling, hay que verificar el soporte real en el motor antes de diseñar la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla n-gram FP8 de Edge0: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Drafter DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0 (nazeshinjite): https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de soporte de tablas n-gram alternativas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
