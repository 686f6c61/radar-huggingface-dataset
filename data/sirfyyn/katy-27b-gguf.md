# sirfyyn/Katy-27B-GGUF

## Resumen

Katy-27B-GGUF es una cuantización en formato GGUF del modelo ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario sirfyyn. Se trata de una derivación de la familia Qwen3.8 orientada a tareas multimodales (image-text-to-text), con un tamaño nominal de 27B parámetros y una ventana de contexto que el autor declara de hasta 262144 tokens en su configuración de producción. El autor distribuye tres cuantizaciones (IQ4_XS, IQ3_S e IQ2_S) generadas con importancia matrix, además de un cabezal de borrador especulativo DFlash2 (no obra del autor, sino conversión del release de z-lab) y un codificador de visión en BF16.

El modelo resuelve el problema de ejecutar localmente un modelo multimodal de gran tamaño en una única GPU de consumo profesional (el autor lo prueba en una RTX PRO 4500 Blackwell de 32 GB). La relevancia actual reside en la combinación de decodificación especulativa (DFlash2 + ngram-mod) con cuantización agresiva, que según las mediciones del autor multiplica por más de 2,5 el throughput de decodificación respecto a la inferencia sin especulación.

Es importante señalar que la model card es fundamentalmente una ficha de cuantización: describe los ficheros, el proceso de calibración y las mediciones de velocidad y divergencia KL, pero no documenta el entrenamiento del modelo base ni publica benchmarks de capacidades (MMLU, HumanEval, GSM8K). Los parámetros totales declarados en safetensors (1.924.404.480) no concuerdan con el tamaño nominal de 27B, lo que sugiere un posible error en los metadatos de Hugging Face o una discrepancia entre el nombre comercial y el recuento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.8; no se detalla en la model card |
| Parametros totales | 1.924.404.480 (safetensors declarado); el nombre comercial indica 27B, discrepancia no aclarada |
| Parametros activos | no disponible |
| Longitud de contexto | 262144 tokens (configuracion de produccion del autor) |
| Tipos de cuantizacion | IQ4_XS, IQ3_S, IQ2_S (con importance matrix); cabezal DFlash2 en Q8_0; mmproj en BF16 |
| Idiomas soportados | no disponible (la calibracion incluye piezas multilingues y aleman, pero no se declara lista de idiomas) |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Swift-1.5-Qwen3.8-27b ni su proceso de entrenamiento: no se indican número de tokens, composición del dataset, ni si hubo RLHF o DPO. Por la nomenclatura y el pipeline declarado (image-text-to-text) se infiere un transformer multimodal con torre de visión, pero no hay confirmación explícita en la información disponible.

Lo que sí está documentado es el proceso de cuantización. El autor generó una importance matrix a partir de 250 documentos (unos 264k tokens) sin datos privados, combinando el corpus público AtomicChat/calib-corpora con piezas de chat en alemán de su propia colección. La mezcla por tokens es: código 60k, multilingüe 42k, chat alemán 40k, razonamiento 37k, agéntico 32k, barrido de vocabulario 22k, gráficos 17k y datos estructurados 16k. La innovación técnica destacable es la inclusión de un cabezal de borrador especulativo DFlash2 (pesos originales de z-lab/Qwen3.8-27B-DFlash2, Apache-2.0, convertidos a GGUF y cuantizados a Q8_0 sin modificar los tensores) que se combina con búsqueda n-gram (ngram-mod) para acelerar la decodificación.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag "conversational" y el pipeline image-text-to-text.
- Entrada de imágenes: el codificador de visión mmproj-katy-BF16.gguf permite pasar imágenes con el flag `-mm` en llama.cpp.
- Decodificación especulativa con cabezal DFlash2 y n-gram lookup, que acelera la generación cuando la salida repite texto ya presente en el contexto.
- Cuantización con importance matrix que preserva la calidad en los formatos IQ4_XS, IQ3_S e IQ2_S.
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue como servicio.
- Soporte de tool calling, agentes, matemáticas o modo thinking: no documentado en la información disponible.

## Casos de uso

- Inferencia multimodal local en una sola GPU: el modelo permite procesar imágenes y texto en una estación de trabajo con 32 GB de VRAM usando IQ4_XS (14,26 GiB) más el mmproj en BF16 (931 MB), adecuado para prototipado de asistentes visuales sin depender de la nube.
- Aceleración de generación en producción con decodificación especulativa: el perfil de producción del autor (DFlash2 + ngram-mod, n-min 8, n-max 32, n-match 16) alcanza 127,3 tok/s frente a 46,6 tok/s sin especulación en la RTX PRO 4500, útil en tareas de salida repetitiva o con mucho contexto reutilizado.
- Despliegue con contexto largo: la configuración de 262144 tokens con KV en q8_0 permite resumir o consultar documentos extensos y conversaciones largas en una sola pasada.
- Prototipado de asistentes conversacionales en alemán y multilingüe: la importance matrix incluye explícitamente chat alemán y datos multilingües, lo que reduce la degradación en esos idiomas respecto a una calibración genérica.
- Evaluación de cuantizaciones para pipelines de CI: los ficheros IQ3_S e IQ2_S permiten probar el equilibrio calidad/memoria con divergencia KL medida (0,1804 y 0,4919 en el texto de referencia Python) antes de fijar la cuantización definitiva.
- Investigación sobre decodificación especulativa: el repositorio incluye el cabezal DFlash2 y el binario FLE con el que el autor reprodujo sus mediciones, lo que facilita replicar los experimentos de throughput en hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de velocidad y de divergencia KL de las cuantizaciones.

Velocidad de decodificación en RTX PRO 4500 Blackwell 32 GB, 40 tareas mixtas, temperatura 0, contexto 262144, KV q8_0:

| Configuracion | decode tok/s |
|---|---|
| Sin especulacion | 46,6 |
| DFlash2 + ngram-mod | 116,6 |
| DFlash2 + ngram-mod, ng8 (n-min 8, n-max 32, n-match 16) | 127,3 |
| Solo las 20 tareas sin repeticion en la salida (con especulacion) | 79,5 (1,7x) |

Divergencia KL media frente a BF16 (menor es mejor):

| Cuantizacion | GiB | KLD Python | KLD Wikipedia DE | KLD Kubernetes DE |
|---|---|---|---|---|
| IQ4_XS (recomendada) | 14,26 | 0,0645 | 0,0127 | 0,0160 |
| IQ3_S | 11,74 | 0,1804 | 0,0388 | 0,0482 |
| IQ2_S | 9,14 | 0,4919 | 0,1682 | 0,2070 |

## Requisitos de hardware

- VRAM estimada: IQ4_XS 14,26 GiB, IQ3_S 11,74 GiB, IQ2_S 9,14 GiB; añadir 931 MB para el codificador de visión y la memoria del KV cache (q8_0) según la longitud de contexto.
- GPU recomendadas: el autor valida en una RTX PRO 4500 Blackwell de 32 GB; por tamaño, IQ4_XS debería caber en GPUs de 24 GB (RTX 4090, RTX 3090) con contexto moderado, aunque el autor no lo confirma.
- Cabe en GPU de consumo: IQ3_S e IQ2_S son las opciones para GPUs de 12-16 GB, con mayor pérdida de calidad medida por KLD.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `draft-dflash` y `ngram-mod`; el autor usa su fork FLE v1.1.0 con binarios Linux y Windows. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 46,6 tok/s sin especulación y hasta 127,3 tok/s con DFlash2 + ngram-mod en la configuración medida; la reproducción con el binario público dio 127,1-127,5 tok/s en cuatro pasadas ABAB con salidas idénticas token a token.
- El autor advierte que no ha medido qué tarjeta soporta cada fichero con cada longitud de contexto, por lo que no ofrece garantías al respecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Katy-27B-GGUF | 27B nominal (1.924.404.480 declarados) | 262144 | GGUF | swift-open-license-1.0 | Cuantizaciones IQ con imatrix y cabezal especulativo DFlash2 |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | 27B nominal | no disponible | safetensors | no disponible | Modelo original sin cuantizar; sin benchmarks publicados en esta ficha |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | safetensors/GGUF | Apache-2.0 | Cabezal de borrador especulativo, no un modelo completo |
| Kate-Qwen-27B-GGUF-SpedUp-Abliterated | 27B nominal | no disponible | GGUF | no disponible | Variante del mismo autor con la dirección de rechazo eliminada; benchmarks a la par de Katy según la model card |

No se dispone de datos de benchmarks de capacidades para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Discrepancia de tamaño: los metadatos de safetensors declaran 1.924.404.480 parámetros frente al nombre comercial de 27B; conviene verificar el recuento real antes de planificar el despliegue.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible.
- La licencia swift-open-license-1.0 está etiquetada como "other"; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- El autor no garantiza qué GPU soporta cada cuantización con cada longitud de contexto; las cifras de velocidad corresponden a un único hardware (RTX PRO 4500 Blackwell 32 GB).
- La aceleración con DFlash2 + ngram-mod depende de la repetición de texto en la salida: en tareas sin repetición la ganancia baja a 1,7x (79,5 tok/s).
- El autor no ha probado si el cabezal DFlash2 carga en el llama.cpp upstream; el soporte está validado con su fork FLE.
- IQ2_S presenta una divergencia KL alta (0,4919 en el texto Python), lo que implica degradación notable de calidad.
- El modelo es un proyecto privado publicado tal cual, sin garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/sirfyyn/Katy-27B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Cabezal DFlash2 original: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Variante Kate: https://huggingface.co/sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated
- Fork FLE (binarios): https://github.com/sirfyyn/FastLocalExperts/releases/tag/v1.1.0
- Dataset de calibracion: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Herramienta FLE Link: https://flelink.run
- Video "how Kate was made": https://youtu.be/Bye6WPpkxA4
- Video "Kate v2, the healed quant": https://youtu.be/C-rdeBlBsNo
- Video "why she writes 160 tok/s": https://youtu.be/6BXT-xaonhU
