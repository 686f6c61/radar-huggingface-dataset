# OptimaMT/th-en

## Resumen

OptimaMT/th-en es una reexportación optimizada del modelo de traducción automática Xenova/opus-mt-th-en, que a su vez deriva del modelo OPUS-MT de la Universidad de Helsinki. Se trata de un modelo MarianMT encoder-decoder especializado en traducción de tailandés a inglés, distribuido en formato ONNX y empaquetado para su uso con Transformers.js. La modificación principal consiste en reconstruir únicamente el decodificador fusionado cuantizado (`decoder_model_merged_quantized.onnx`) para aprovechar el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`), que según el autor ofrece entre 2,3 y 2,5 veces más velocidad y aproximadamente la mitad de memoria en comparación con la configuración por defecto.

El modelo mantiene exactamente los mismos pesos y produce las mismas traducciones que el original, con un BLEU de 18,44 y un chrF de 47,77 sobre el conjunto FLORES-200 devtest (1.012 frases, decodificación greedy). Su relevancia radica en que reduce el consumo de memoria de 524 a 280 MiB en Linux (un 47 % menos) y de 501 a 260 MiB en Windows (un 48 % menos) tras la carga, manteniendo la fidelidad de salida. Está pensado para aplicaciones de traducción en el navegador o en escritorio con recursos limitados.

Con un tamaño de repositorio de 0,1 GB y un vocabulario de 62.307 tokens, este modelo forma parte de una colección más amplia de 51 pares de idiomas bajo el paraguas OptimaMT, y ya se utiliza en producción en la aplicación OpenCircle, un traductor de pantalla de escritorio para Windows y Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8); decodificador fusionado cuantizado |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js); pesos originales en safetensors en el modelo base |
| Vocabulario | 62.307 tokens |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Xenova/opus-mt-th-en (revision 7f0406b972f7) |
| Modelo original | Helsinki-NLP/opus-mt-th-en |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal. Esta familia de modelos fue desarrollada por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS, y se entrena sobre corpus paralelos multilingües extraídos de la colección OPUS. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original de Helsinki-NLP y no se detallan en la model card de esta reexportación.

La innovación técnica de esta versión concreta no reside en el entrenamiento, sino en la optimización del grafo ONNX: se ha reconstruido el decodificador fusionado cuantizado moviendo la proyección de salida fuera de sus dos ramas, lo que constituye un cambio exclusivamente de grafo. Combinado con el modo rápido de ONNX Runtime (`disable_quant_qdq = 1`), se consigue una reducción de memoria de entre el 47 % y el 48 % en la primera carga y de entre el 16 % y el 22 % adicional respecto a los valores por defecto de ONNX Runtime. El resto de archivos del repositorio son idénticos byte a byte al original.

## Capacidades

- Traducción de texto de tailandés a inglés, con salida fiel al modelo OPUS-MT original.
- Generación de texto seq2seq mediante pipeline de traducción en Transformers.js.
- Ejecución en navegador y en entornos Node.js gracias al formato ONNX y a la librería transformers.js.
- Inferencia en CPU con ONNX Runtime (probado con 4 hilos).
- Integración en aplicaciones de escritorio (usado en producción en OpenCircle para Windows y Linux).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No dispone de capacidades de visión ni audio.
- Cobertura lingüística limitada exclusivamente al par tailandés-inglés.

## Casos de uso

- Traducción de pantalla en escritorio: el modelo se integra en aplicaciones como OpenCircle para traducir texto en pantalla del tailandés al inglés en tiempo real, aprovechando su bajo consumo de memoria (280 MiB en Linux) y su velocidad mejorada.
- Traducción en el navegador sin servidor: al ejecutarse con Transformers.js y ONNX, permite traducir contenido tailandés directamente en el cliente, sin enviar datos a un servidor externo, lo que resulta útil para privacidad y para reducir latencia.
- Procesamiento de documentación técnica: traducción de manuales, guías o documentación de producto escritos en tailandés al inglés para equipos internacionales, con la ventaja de que el modelo cabe en entornos con recursos limitados.
- Atención al cliente multilingüe: traducción de mensajes entrantes en tailandés a inglés para su enrutamiento o análisis por parte de agentes que no dominan el idioma, en un pipeline ligero que puede ejecutarse en CPU.
- Extracción de información de corpus tailandeses: preprocesamiento de textos tailandeses traduciéndolos al inglés antes de aplicar modelos de análisis, clasificación o búsqueda semántica que funcionan mejor en inglés.
- Aplicaciones móviles o de borde: despliegue en dispositivos con memoria limitada gracias a la reducción de huella de memoria y a la compatibilidad con ONNX Runtime, sin necesidad de GPU.
- Traducción por lotes en pipelines de datos: procesamiento de grandes volúmenes de frases tailandesas en servidores CPU, donde la mejora de velocidad de 2,3 a 2,5 veces reduce el tiempo total de procesamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| BLEU (FLORES-200 devtest) | 18,44 | 1.012 frases, greedy |
| chrF (FLORES-200 devtest) | 47,77 | 1.012 frases, greedy |
| Memoria tras carga (Linux, modo rapido) | 280 MiB (desde 524 MiB, -47 %) | ONNX Runtime 1.31.1, CPU, 4 hilos |
| Memoria tras carga (Windows, modo rapido) | 260 MiB (desde 501 MiB, -48 %) | ONNX Runtime 1.31.1, CPU, 4 hilos, VM |
| Memoria tras carga (Linux, por defecto) | 219 MiB (desde 280 MiB, -22 %) | ONNX Runtime por defecto |
| Memoria tras carga (Windows, por defecto) | 167 MiB (desde 199 MiB, -16 %) | ONNX Runtime por defecto |
| Fidelidad de tokens | Identica al original | Confirmado por el autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo especializado en traducción y no de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecución en CPU con ONNX Runtime.
- Memoria RAM necesaria: aproximadamente 260-280 MiB tras la carga en modo rápido, o 167-219 MiB con la configuración por defecto de ONNX Runtime.
- GPU recomendadas: no se requieren; el modelo está optimizado para CPU. No se documentan requisitos de GPU.
- Cabe en cualquier GPU de consumo, aunque no es necesario usarla; también funciona en dispositivos de bajos recursos.
- Opciones de despliegue: Transformers.js (JavaScript), ONNX Runtime (Python mediante `translate.py` con onnxruntime, sentencepiece y numpy), y cualquier entorno compatible con ONNX.
- Latencia y throughput: no se proporcionan cifras absolutas de latencia o throughput; el autor indica una mejora de 2,3 a 2,5 veces en velocidad respecto a la configuración por defecto, medida con ONNX Runtime 1.31.1 en CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Memoria tras carga |
|---|---|---|---|---|---|---|
| OptimaMT/th-en | no disponible | no disponible | th, en | CC BY 4.0 | ONNX | 280 MiB (Linux, modo rapido) |
| Xenova/opus-mt-th-en | no disponible | no disponible | th, en | CC BY 4.0 | ONNX | 524 MiB (Linux, modo rapido) |
| Helsinki-NLP/opus-mt-th-en | no disponible | no disponible | th, en | CC BY 4.0 | safetensors | no disponible |

La comparación principal es con el modelo del que deriva: OptimaMT/th-en ofrece las mismas traducciones y pesos que Xenova/opus-mt-th-en, pero con una reducción de memoria de aproximadamente el 47 % en Linux y el 48 % en Windows, y una mejora de velocidad de 2,3 a 2,5 veces. Frente al modelo original de Helsinki-NLP, la diferencia es el formato (ONNX frente a safetensors) y las optimizaciones de grafo. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de OPUS-MT, puede heredar sesgos presentes en los corpus paralelos de OPUS.
- Riesgo de alucinación: como todo modelo de traducción neuronal, puede generar traducciones plausibles pero incorrectas en frases ambiguas, poco frecuentes o con terminología especializada.
- Limitaciones de idioma: solo cubre el par tailandés-inglés; no soporta otros idiomas ni traducción inversa.
- Limitaciones de contexto: no se especifica la longitud máxima de contexto; el modelo original MarianMT suele estar limitado a secuencias relativamente cortas, por lo que frases o documentos muy largos pueden requerir segmentación.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar a los autores originales (Universidad de Helsinki) y respetar los términos de la licencia.
- Caveat para producción: la optimización depende de la opción `disable_quant_qdq = 1` de ONNX Runtime; sin ella, las mejoras de memoria y velocidad no se aplican. La fidelidad de tokens está confirmada por el autor, pero conviene validar en el pipeline propio.
- Solo se ha reconstruido el decodificador fusionado cuantizado; el resto de archivos son idénticos al original, por lo que cualquier limitación del modelo base se mantiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/th-en
- Modelo base (Xenova/opus-mt-th-en): https://huggingface.co/Xenova/opus-mt-th-en
- Modelo original (Helsinki-NLP/opus-mt-th-en): https://huggingface.co/Helsinki-NLP/opus-mt-th-en
- Repositorio OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Colección de los 51 pares de idiomas: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Aplicación OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Informe metodológico (REPORT.md): https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
