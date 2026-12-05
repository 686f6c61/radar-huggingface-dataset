# OptimaMT/uk-en

## Resumen

OptimaMT/uk-en es un modelo de traducción automática neuronal especializado en el par ucraniano-inglés, publicado por OptimaMT como parte de una colección de 51 pares de traducción. Se trata de una copia directa del modelo Xenova/opus-mt-uk-en (revisión b2ad6afa424a), que a su vez es una exportación a ONNX del modelo OPUS-MT de la Universidad de Helsinki. La modificación introducida por OptimaMT se limita al decodificador fusionado, que ha sido reconstruido para aprovechar el modo rápido de ONNX Runtime mediante la opción `disable_quant_qdq`, consiguiendo entre 2,3 y 2,5 veces más velocidad y aproximadamente la mitad de memoria en comparación con el original.

El modelo mantiene exactamente los mismos pesos y produce las mismas traducciones que el original, lo que lo convierte en un reemplazo directo sin pérdida de calidad. Está pensado para entornos de inferencia en CPU y para su uso en aplicaciones de escritorio, como demuestra su integración en OpenCircle, un traductor de pantalla para Windows y Linux.

Con un tamaño de repositorio de 0,1 GB y un vocabulario de 61.587 tokens, está optimizado para despliegues ligeros donde el consumo de memoria y la latencia son críticos, no para tareas de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8) con decodificador fusionado; opcion `disable_quant_qdq` |
| Idiomas soportados | ucraniano (uk), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js); incluye `decoder_model_merged_quantized.onnx` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática, heredada del proyecto OPUS-MT de la Universidad de Helsinki. La exportación a ONNX fue realizada originalmente por Xenova, y OptimaMT ha reconstruido únicamente el archivo `onnx/decoder_model_merged_quantized.onnx`, moviendo la proyección de salida del decodificador fuera de sus dos ramas (cambio exclusivamente en el grafo). El resto de archivos son idénticos byte a byte al original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable es la optimización del grafo ONNX para el modo rápido de ONNX Runtime, que reduce el consumo de memoria entre un 46 % y un 48 % en Linux y Windows respectivamente (de 520 a 279 MiB y de 495 a 257 MiB), manteniendo tokens de salida idénticos.

## Capacidades

- Traducción de texto de ucraniano a inglés con calidad validada en FLORES-200 (BLEU 27,11, chrF 55,26 en modo greedy).
- Generación de texto seq2seq mediante pipeline `translation` de transformers.js.
- Inferencia en CPU con ONNX Runtime, optimizada para bajo consumo de memoria.
- Ejecución en navegador y en Node.js a través de transformers.js.
- Uso en aplicaciones de escritorio mediante scripts en Python (onnxruntime, sentencepiece, numpy).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada exclusivamente al par uk-en.

## Casos de uso

- Traducción de pantalla en tiempo real: integrado en OpenCircle, traduce texto visible en la pantalla de Windows y Linux al inglés con bajo consumo de memoria (257-279 MiB), adecuado para ejecutarse en segundo plano sin afectar al rendimiento del sistema.
- Traducción de documentación técnica ucraniana: el modelo puede procesar textos largos por fragmentos y generar versiones en inglés para equipos de desarrollo, aprovechando su fidelidad validada en FLORES-200.
- Localización de interfaces de usuario: traducción de cadenas de texto de aplicaciones ucranianas al inglés dentro de pipelines de CI/CD, usando el script de Python o el pipeline de transformers.js.
- Atención al cliente en contextos bilingües: traducción de mensajes entrantes en ucraniano a inglés para agentes que no dominan el idioma, con latencia baja en CPU.
- Procesamiento por lotes de corpus: traducción masiva de conjuntos de datos ucranianos a inglés para investigación o análisis, ejecutable en servidores sin GPU.
- Traducción en el navegador: aplicaciones web que necesiten traducir contenido ucraniano sin enviar datos a un servidor, gracias al soporte de transformers.js y ONNX.
- Herramientas de accesibilidad: subtitulado o lectura de contenido ucraniano traducido al inglés en tiempo real en entornos de escritorio.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| FLORES-200 devtest (1.012 frases), BLEU | 27,11 |
| FLORES-200 devtest (1.012 frases), chrF | 55,26 |

Resultados obtenidos en modo greedy con ONNX Runtime 1.31.1, CPU, 4 hilos (Linux; Windows en máquina virtual). El modelo produce las mismas traducciones que Xenova/opus-mt-uk-en, por lo que los resultados coinciden con el original. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU.
- Memoria tras carga: 279 MiB en Linux y 257 MiB en Windows con `disable_quant_qdq = 1`; 218 MiB y 164 MiB con los valores por defecto de ONNX Runtime.
- GPU recomendadas: no necesarias; el modelo está optimizado para CPU.
- Cabe en cualquier equipo consumer: sí, con menos de 300 MiB de memoria.
- Opciones de despliegue: transformers.js (navegador y Node.js), ONNX Runtime con Python (onnxruntime, sentencepiece, numpy), script `translate.py` del repositorio.
- Latencia y throughput: el decodificador fusionado es entre 2,3 y 2,5 veces más rápido que el original según el autor; no se proporcionan cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OptimaMT/uk-en | no disponible | no disponible | uk-en | CC BY 4.0 | ONNX |
| Xenova/opus-mt-uk-en | no disponible | no disponible | uk-en | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-uk-en | no disponible | no disponible | uk-en | CC BY 4.0 | safetensors/PyTorch |

OptimaMT/uk-en se diferencia de Xenova/opus-mt-uk-en únicamente en la optimización del decodificador fusionado (menor memoria y mayor velocidad), manteniendo pesos y salidas idénticos. Respecto al original de Helsinki-NLP, añade el formato ONNX y las optimizaciones para transformers.js. No se dispone de datos de benchmarks comparativos con otros modelos de traducción en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar los pesos de OPUS-MT, puede reflejar sesgos presentes en los corpus de entrenamiento originales.
- Riesgo de alucinación: bajo en traducción literal, pero puede producir traducciones incorrectas en textos muy especializados, con jerga técnica o con estructuras gramaticales atípicas.
- Limitaciones de contexto: no se especifica la longitud máxima de contexto; el modelo está pensado para frases o párrafos cortos, no para documentos completos en una sola pasada.
- Limitaciones de idioma: solo soporta ucraniano e inglés; no traduce otros idiomas.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar a OptimaMT, Xenova y la Universidad de Helsinki.
- Caveat para producción: la optimización depende de la opción `disable_quant_qdq` de ONNX Runtime; sin ella, la ganancia de memoria se reduce al 22 % en Linux y al 16 % en Windows.
- No apto para tareas de razonamiento, generación creativa, código o matemáticas; es exclusivamente un modelo de traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/uk-en
- Modelo base (Xenova): https://huggingface.co/Xenova/opus-mt-uk-en
- Modelo original OPUS-MT (Helsinki-NLP): https://huggingface.co/Helsinki-NLP/opus-mt-uk-en
- Repositorio OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodológico (REPORT.md): https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Colección completa de 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Aplicación OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
