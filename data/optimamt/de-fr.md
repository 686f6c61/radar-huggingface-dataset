# OptimaMT/de-fr

## Resumen

OptimaMT/de-fr es una reexportación optimizada del modelo de traducción automática alemán-francés Xenova/opus-mt-de-fr, que a su vez deriva del OPUS-MT de la Universidad de Helsinki. El autor, OptimaMT, redistribuye los mismos pesos con un decodificador fusionado reconstruido en ONNX, aplicando el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`) para reducir el consumo de memoria y acelerar la inferencia sin alterar la salida. Forma parte de una colección de 51 pares de idiomas publicados bajo el mismo esquema.

El modelo resuelve traducción automática neuronal unidireccional de alemán a francés en entornos de inferencia ligera, principalmente en el navegador mediante transformers.js o en CPU con ONNX Runtime. Su relevancia actual reside en que ofrece una alternativa de menor huella de memoria (hasta un 49 % menos en Windows) manteniendo tokens idénticos a la versión original, lo que lo hace adecuado para aplicaciones de escritorio y web donde los recursos son limitados.

La arquitectura es la del OPUS-MT original: un transformer encoder-decoder de tipo Marian con vocabulario de 61.153 tokens. El repositorio ocupa aproximadamente 0,1 GB y solo se reconstruye el fichero `onnx/decoder_model_merged_quantized.onnx`; el resto de ficheros son copias byte a byte del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8); decodificador fusionado con `disable_quant_qdq = 1` |
| Idiomas soportados | aleman (de), frances (fr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js) |
| Vocabulario | 61.153 tokens |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Xenova/opus-mt-de-fr (revision `e783da03d247`) |
| Libreria | transformers.js |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian del OPUS-MT original de Helsinki-NLP: un transformer encoder-decoder con atención multi-cabeza estándar, diseñado específicamente para traducción automática. No se dispone de información sobre el número exacto de capas, dimensión oculta o parámetros totales en la documentación proporcionada. El vocabulario compartido consta de 61.153 tokens y utiliza SentencePiece para la tokenización, según se deduce de las dependencias del script de Python (`sentencepiece`).

La modificación introducida por OptimaMT es exclusivamente a nivel de grafo ONNX: se reconstruye el decodificador fusionado moviendo la proyección de salida fuera de sus dos ramas, y se activa el modo rápido de ONNX Runtime mediante `disable_quant_qdq = 1`. No hay reentrenamiento ni ajuste fino; los pesos son idénticos al modelo base. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens utilizados ni si hubo técnicas de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Traducción automática unidireccional de alemán a francés.
- Generación de texto condicionada a la tarea de traducción (text2text).
- Inferencia en navegador mediante transformers.js con cuantización q8.
- Inferencia en CPU mediante ONNX Runtime y Python (script `translate.py` con onnxruntime, sentencepiece y numpy).
- Ejecución con bajo consumo de memoria: 277 MiB en Linux y 253 MiB en Windows tras la carga con `disable_quant_qdq = 1`.
- Salida idéntica en tokens a la versión original de Xenova/opus-mt-de-fr.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al par de-fr.

## Casos de uso

- Traducción de pantalla en tiempo real: el modelo se integra en OpenCircle, un traductor de pantalla de escritorio para Windows y Linux (desde v0.1.4), donde la baja huella de memoria (253-277 MiB) permite ejecutarlo en segundo plano sin penalizar el rendimiento del sistema.
- Traducción en el navegador sin servidor: mediante transformers.js con `dtype: "q8"`, se puede desplegar traducción de-fr del lado del cliente en aplicaciones web, eliminando la necesidad de enviar texto a un backend y preservando la privacidad.
- Procesamiento por lotes en CPU: el script `translate.py` basado en onnxruntime permite traducir corpus de documentos alemanes a francés en servidores sin GPU, con un throughput adecuado para volúmenes moderados.
- Localización de documentación técnica: traducción de manuales, README y documentación de productos del alemán al francés dentro de pipelines de CI/CD, aprovechando la licencia CC BY 4.0 para uso comercial.
- Traducción de correspondencia y correo electrónico: integración en clientes de correo o herramientas ofimáticas de escritorio para traducir mensajes entrantes en alemán a francés de forma local.
- Subtitulado y transcripción: combinado con un sistema ASR, el modelo puede traducir transcripciones en alemán a francés para generar subtítulos en aplicaciones de vídeo o reuniones.
- Aplicaciones de escritorio ligeras: cualquier herramienta Electron o Tauri que necesite traducción de-fr sin depender de APIs externas, gracias al formato ONNX y al soporte de transformers.js.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BLEU (FLORES-200 devtest, 1.012 frases, greedy) | 32,2 |
| chrF (FLORES-200 devtest, 1.012 frases, greedy) | 59,38 |
| Memoria tras carga, Linux (`disable_quant_qdq = 1`) | 516 → 277 MiB (-46 %) |
| Memoria tras carga, Windows (`disable_quant_qdq = 1`) | 493 → 253 MiB (-49 %) |
| Memoria tras carga, Linux (defaults ONNX Runtime) | 276 → 217 MiB (-22 %) |
| Memoria tras carga, Windows (defaults ONNX Runtime) | 194 → 166 MiB (-15 %) |
| Aceleracion del modo rápido | 2,3–2,5× |
| Tokens idénticos al original | si |

Medido con ONNX Runtime 1.31.1, CPU, 4 hilos (Linux; Windows en máquina virtual). Los resultados interactivos están disponibles en el Space OptimaMT/results.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (FLORES-200) | Licencia | Formato |
|---|---|---|---|---|---|
| OptimaMT/de-fr | no disponible | no disponible | 32,2 | CC BY 4.0 | ONNX |
| Xenova/opus-mt-de-fr | no disponible | no disponible | 32,2 (mismos tokens) | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-de-fr | no disponible | no disponible | no disponible en la informacion | CC BY 4.0 | safetensors/PyTorch |

La diferencia principal frente a Xenova/opus-mt-de-fr es el consumo de memoria y la velocidad: OptimaMT reduce la memoria entre un 46 % y un 49 % con `disable_quant_qdq = 1` y acelera la inferencia 2,3–2,5×, manteniendo exactamente los mismos tokens de salida. Frente al original de Helsinki-NLP, OptimaMT ofrece el formato ONNX listo para transformers.js y ONNX Runtime, mientras que el original está pensado para PyTorch.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de alemán a francés; no soporta la dirección inversa ni otros pares.
- No es un modelo generativo de propósito general: no razona, no genera código ni mantiene conversaciones.
- Riesgo de alucinación en traducción: como cualquier modelo NMT, puede producir traducciones fluidas pero incorrectas en frases ambiguas, terminología especializada o nombres propios.
- Sesgos heredados del corpus OPUS original: el modelo puede reflejar sesgos de género, culturales o de dominio presentes en los datos de entrenamiento, que no se detallan en la model card.
- Longitud de contexto no documentada: se desconoce el límite máximo de tokens de entrada; el modelo está diseñado para frases u oraciones, no para documentos completos en una sola pasada.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a la Universidad de Helsinki (pesos OPUS-MT) y a Xenova (exportación ONNX).
- Dependencia de ONNX Runtime: la aceleración de 2,3–2,5× requiere `disable_quant_qdq = 1`; con la configuración por defecto la mejora es menor (15–22 % de memoria).
- Solo se reconstruye `onnx/decoder_model_merged_quantized.onnx`; el resto de ficheros son copias del original, por lo que cualquier limitación del modelo base se mantiene intacta.
- No se han publicado datos sobre latencia absoluta ni throughput en tokens por segundo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/de-fr
- Colección OptimaMT (51 pares): https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Repositorio OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodológico (REPORT.md): https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- OpenCircle (traductor de pantalla): https://github.com/AmerAlreyahi/OpenCircle
- Modelo base Xenova/opus-mt-de-fr: https://huggingface.co/Xenova/opus-mt-de-fr
- OPUS-MT original (Helsinki-NLP): https://huggingface.co/Helsinki-NLP/opus-mt-de-fr
