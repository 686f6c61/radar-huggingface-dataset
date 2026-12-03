# sirfyyn/Katy-27B-GGUF

## Resumen

Katy-27B-GGUF es una cuantización en formato GGUF del modelo ukisai/Swift-1.5-Qwen3.8-27b, un derivado de la familia Qwen3.8 con aproximadamente 27 mil millones de parámetros (el repositorio declara 1.924.404.480 parámetros en safetensors, dato que no concuerda con la nomenclatura comercial del modelo y que debe tratarse con cautela). La publica el usuario sirfyyn como proyecto privado, con el objetivo de poder ejecutar el modelo en local sobre una única GPU de consumo profesional (RTX PRO 4500 Blackwell de 32 GB) mediante llama.cpp.

El interés principal de esta ficha no está en el modelo base, sino en el trabajo de cuantización: incluye matrices de importancia (imatrix) calibradas con datos públicos, tres niveles de cuantización (IQ4_XS, IQ3_S e IQ2_S) con métricas de divergencia KL frente a BF16, y una cabeza de borrador especulativo (DFlash2) convertida a GGUF que multiplica por más de dos la velocidad de decodificación. Es, por tanto, un artefacto orientado a despliegue local eficiente más que un modelo nuevo.

La licencia es swift-open-license-1.0 (marcada como "other" en Hugging Face), lo que obliga a revisar los términos antes de cualquier uso comercial. El modelo se distribuye únicamente como pesos GGUF cuantizados y una cabeza de draft, sin pesos en precisión completa dentro de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8 (detalles no disponibles); incluye capa MTP y soporte de decodificación especulativa DFlash2 |
| Parametros totales | 1.924.404.480 según safetensors del repo (la nomenclatura del modelo indica 27B; discrepancia no aclarada por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (configuración usada por el autor con KV en q8_0) |
| Tipos de cuantizacion | IQ4_XS, IQ3_S, IQ2_S (con imatrix); cabeza de draft en Q8_0; MTP en Q8_0 para IQ2_S |
| Idiomas soportados | no disponible (la calibración incluye inglés, alemán, código y datos multilingües) |
| Licencia | swift-open-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-1.5-Qwen3.8-27b, un derivado de Qwen3.8. La información disponible no detalla la composición del dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO. Lo que sí documenta el autor de la cuantización es el proceso de calibración de la importance matrix: 250 documentos, aproximadamente 264.000 tokens, sin datos privados, con la siguiente mezcla por tokens: código 60k, multilingüe 42k, chat en alemán 40k, razonamiento 37k, agentic 32k, barrido de vocabulario 22k, gráficos 17k y datos estructurados 16k. Parte del material proviene del pool público AtomicChat/calib-corpora y de una colección propia de conversaciones en alemán.

La innovación técnica destacable es la integración de una cabeza de borrador especulativo DFlash2 (originalmente de z-lab/Qwen3.8-27B-DFlash2, licencia Apache-2.0), convertida a GGUF y cuantizada a Q8_0 por el autor, junto con decodificación especulativa basada en n-gramas (ngram-mod). El comando de referencia usa `--spec-type draft-dflash,ngram-mod` con parámetros n-min 8, n-max 32 y n-match 16. Según el autor, la cabeza DFlash2 en BF16 GGUF es bit-idéntica a los safetensors originales en sus 81 tensores.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento multi-paso y tareas de tipo agentic (la calibración incluye datos específicos de agentic y razonamiento).
- Generación de código (el corpus de calibración dedica 60k tokens a código; se evalúa con la referencia del lenguaje Python).
- Razonamiento matemático (evaluado con GSM8K en el informe de cuantización).
- Capacidades multilingües, con especial atención al alemán en la calibración.
- Decodificación especulativa mediante cabeza DFlash2 y búsqueda n-gram, que acelera la generación cuando la salida repite texto del contexto.
- Soporte de contexto largo (hasta 262.144 tokens en la configuración del autor).
- Tool calling / function calling: no disponible en la información proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Despliegue local en una sola GPU de 32 GB: el cuantizado IQ4_XS (14,26 GiB) cabe holgadamente en una RTX PRO 4500 Blackwell y permite servir el modelo con llama.cpp sin infraestructura en la nube.
- Asistente conversacional de contexto largo: con 262.144 tokens de ventana y KV en q8_0, es adecuado para sesiones multi-turno extensas o análisis de documentos largos en una sola pasada.
- Generación de código asistida: el sesgo de calibración hacia código y la evaluación con la referencia de Python lo hacen razonable para autocompletado y revisión en entornos de desarrollo local.
- Razonamiento matemático y resolución de problemas: los resultados en GSM8K (96,3/96,5 en IQ4_XS) lo sitúan como opción para tareas de cálculo y razonamiento cuantitativo.
- Procesamiento de documentación técnica en alemán: la calibración incluye artículos de Wikipedia y documentación de Kubernetes en alemán, lo que reduce la degradación por cuantización en ese dominio.
- Servicio de inferencia de alto throughput: con la cabeza DFlash2 y ngram-mod alcanza 127,3 tok/s en la configuración del autor, útil para aplicaciones interactivas que requieren baja latencia.
- Investigación en cuantización: los ficheros de imatrix y las métricas KL publicadas permiten reproducir y comparar metodologías de cuantización con importancia.

## Benchmarks y rendimiento

Métricas de calidad de la cuantización (divergencia KL media frente a BF16, menor es mejor):

| Cuantizacion | Tamano (GiB) | KLD Python | KLD Wikipedia DE | KLD Kubernetes DE |
|---|---|---|---|---|
| IQ4_XS | 14,26 | 0,0645 | 0,0127 | 0,0160 |
| IQ3_S | 11,74 | 0,1804 | 0,0388 | 0,0482 |
| IQ2_S | 9,14 | 0,4919 | 0,1682 | 0,2070 |

Coincidencia top-1 con BF16 (Python / Wikipedia DE / Kubernetes DE): IQ4_XS 92,5 / 95,9 / 95,0 %; IQ3_S 86,9 / 92,4 / 91,7 %; IQ2_S 75,9 / 84,5 / 82,9 %.

Evaluación en tareas públicas:

| Cuantizacion | ARC-Challenge (1172) | GSM8K (primeras 250) |
|---|---|---|
| IQ4_XS (run 1 / run 2) | 96,3 / 96,5 | no disponible en el extracto |

Rendimiento de decodificación (RTX PRO 4500 Blackwell 32 GB, 40 tareas mixtas, temperatura 0, contexto 262144, KV q8_0):

| Configuracion | tok/s |
|---|---|
| Sin especulación | 46,6 |
| DFlash2 + ngram-mod | 116,6 |
| DFlash2 + ngram-mod (ng8) | 127,3 |

En las 20 tareas sin repetición en la salida la ganancia es menor (79,5 tok/s, 1,7x). La reproducción con el binario público FLE v1.1.0 dio 127,1 / 127,5 / 127,5 / 127,45 tok/s con salidas idénticas token a token.

## Requisitos de hardware

- VRAM estimada: IQ4_XS ~14,26 GiB, IQ3_S ~11,74 GiB, IQ2_S ~9,14 GiB, más la cabeza de draft Q8_0 (~1,92 GiB) si se usa especulación, más la caché KV (q8_0) que crece con el contexto.
- GPU recomendadas: RTX PRO 4500 Blackwell 32 GB (medida por el autor); cualquier GPU con 16 GB o más para IQ4_XS sin contexto máximo; 12 GB para IQ3_S; 10 GB para IQ2_S.
- Cabe en GPU de consumo de gama alta (RTX 4090 24 GB, RTX 4080 16 GB) con IQ4_XS, aunque el contexto máximo de 262k requiere más memoria.
- Opciones de despliegue: llama.cpp (llama-server), fork FLE (FastLocalExperts) del autor con binarios Linux y Windows, y FLE Link para gestión de modelos. vLLM, TGI y Ollama no están documentados en la información disponible.
- Latencia y throughput: 46,6 tok/s sin especulación y hasta 127,3 tok/s con DFlash2 + ngram-mod en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Katy-27B-GGUF (IQ4_XS) | 27B (nominal) | 262.144 | swift-open-license-1.0 | GGUF | Cuantización con imatrix y draft DFlash2 |
| Kate-Qwen-27B-GGUF-SpedUp-Abliterated | 27B (nominal) | no disponible | no disponible | GGUF | Variante del mismo autor con dirección de rechazo eliminada; OR-Bench hard 88 → 1 de 100; 152,6 tok/s en una GPU de 32 GB |
| ukisai/Swift-1.5-Qwen3.8-27b | 27B (nominal) | no disponible | no disponible | safetensors | Modelo base sin cuantizar |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | Apache-2.0 | safetensors | Cabeza de draft especulativa, no un modelo completo |

## Limitaciones y advertencias

- La discrepancia entre el nombre "27B" y los 1.924.404.480 parámetros declarados en safetensors no está aclarada; conviene verificar el modelo base antes de asumir capacidades.
- El autor no ha medido qué combinación de fichero y contexto cabe en cada tarjeta, por lo que los requisitos de VRAM con contexto largo son estimaciones.
- La decodificación especulativa con DFlash2 solo se ha probado en el fork FLE del autor; no está confirmado que la cabeza cargue en llama.cpp upstream.
- La ganancia de ngram-mod depende de que la salida repita texto del contexto; en tareas sin repetición la aceleración cae a 1,7x.
- IQ2_S presenta una divergencia KL alta (0,4919 en Python) y solo el 75,9 % de coincidencia top-1, lo que indica degradación notable de calidad.
- Licencia swift-open-license-1.0: es necesario revisar los términos completos antes de uso comercial; no se detallan restricciones en la información disponible.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información proporcionada.
- La model card incluye enlaces y promociones a servicios externos (FLE Link) y afirmaciones de marketing; deben tratarse con escepticismo.
- El repositorio tiene solo 1 like y 2.935 descargas, lo que sugiere validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirfyyn/Katy-27B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Cabeza de draft original: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Variante Kate: https://huggingface.co/sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated
- Repositorio FLE (FastLocalExperts): https://github.com/sirfyyn/FastLocalExperts
- Release FLE v1.1.0: https://github.com/sirfyyn/FastLocalExperts/releases/tag/v1.1.0
- Dataset de calibración: https://huggingface.co/datasets/AtomicChat/calib-corpora
- FLE Link: https://flelink.run
- Vídeo "how Kate was made": https://youtu.be/Bye6WPpkxA4
- Vídeo "Kate v2, the healed quant": https://youtu.be/C-rdeBlBsNo
- Vídeo "why she writes 160 tok/s": https://youtu.be/6BXT-xaonhU
