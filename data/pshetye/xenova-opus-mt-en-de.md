# pshetye/Xenova-opus-mt-en-de

## Resumen

Xenova-opus-mt-en-de es una réplica no modificada del modelo de traducción automática OPUS-MT inglés-alemán publicado originalmente por el proyecto Helsinki-NLP, en su versión convertida a ONNX y cuantizada por Xenova (Joshua Lochner) para su uso con Transformers.js. El repositorio lo mantiene el usuario pshetye como espejo dentro de la infraestructura de TinyBench.Tools, con el objetivo de garantizar la disponibilidad y la integridad de los ficheros mediante verificación SHA-256.

El modelo resuelve una tarea concreta: traducción de texto de inglés a alemán. Se basa en la arquitectura Marian NMT, un transformer encoder-decoder entrenado específicamente para traducción, no un modelo generativo de propósito general. Su relevancia actual radica en que es una opción ligera y desplegable en navegador o en entornos con recursos limitados gracias a los pesos ONNX cuantizados, que suman aproximadamente 106 MB entre encoder y decoder.

No se dispone de información sobre el número de parámetros totales, la longitud de contexto o los idiomas adicionales soportados más allá del par en-de implícito en el nombre. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX quantized (int8, según los ficheros `*_quantized.onnx`) |
| Idiomas soportados | inglés y alemán (par en-de, inferido del nombre del modelo) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`), tokenizer.json, config.json |

## Arquitectura y entrenamiento

La arquitectura es Marian NMT, un transformer encoder-decoder desarrollado por el equipo de Helsinki-NLP para traducción automática neuronal. El modelo original se entrenó sobre corpus paralelos multilingües del proyecto OPUS, aunque la model card de este espejo no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o fine-tuning adicional.

La innovación técnica relevante en esta réplica es la conversión a ONNX con cuantización, que reduce el tamaño de los pesos (49,4 MB el encoder y 56,7 MB el decoder) y permite ejecución en CPU o en navegador mediante Transformers.js. El decoder se distribuye como `decoder_model_merged_quantized.onnx`, lo que indica que los pasos de decodificación autoregresiva están fusionados en un único grafo ONNX para simplificar la inferencia. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Traducción de texto de inglés a alemán, tarea única para la que fue entrenado.
- Ejecución en navegador o en CPU mediante ONNX Runtime y Transformers.js, sin necesidad de GPU.
- Inferencia de baja latencia por el reducido tamaño de los pesos cuantizados.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al par en-de.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede traducir ficheros Markdown o cadenas de recursos de inglés a alemán como paso automatizado, gracias a su naturaleza determinista y su bajo coste de inferencia en CPU.
- Traducción en el navegador con Transformers.js: al estar en formato ONNX cuantizado, puede cargarse en una aplicación web para traducir contenido sin enviar datos a un servidor, lo que resulta adecuado por privacidad y por el tamaño reducido (unos 106 MB de pesos).
- Preprocesado multilingüe en investigación: útil para normalizar corpus o generar traducciones de referencia en experimentos de NLP donde no se requiere calidad de estado del arte.
- Traducción de interfaces de usuario: integración en sistemas de gestión de traducciones para generar borradores automáticos de cadenas en-de que luego revisa un traductor humano.
- Prototipado rápido de aplicaciones de traducción: al ser un modelo pequeño y de licencia permisiva, sirve para validar flujos de traducción antes de migrar a modelos mayores.
- Traducción de correos o mensajes en herramientas internas: su baja huella de memoria permite desplegarlo en contenedores pequeños o funciones serverless con requisitos mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoría de despliegues; el modelo está pensado para CPU. En GPU, los pesos cuantizados ocupan aproximadamente 106 MB, por lo que cabría en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1050, RTX 3060, etc.) puede ejecutarlo sobradamente.
- Cabe en cualquier GPU consumer y en CPU convencional.
- Opciones de despliegue: ONNX Runtime, Transformers.js, y potencialmente servidores compatibles con ONNX. No se documenta soporte para vLLM, llama.cpp ni TGI, que no están orientados a este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xenova-opus-mt-en-de (este) | Marian NMT | no disponible | CC-BY-4.0 | ONNX cuantizado | Hugging Face |
| Helsinki-NLP/opus-mt-en-de | Marian NMT | no disponible | CC-BY-4.0 | PyTorch (safetensors/bin) | Hugging Face |
| Xenova/opus-mt-en-de | Marian NMT | no disponible | CC-BY-4.0 | ONNX | Hugging Face |
| Facebook NLLB-200 (distilled 600M) | Transformer encoder-decoder | 512 tokens (aprox.) | CC-BY-NC-4.0 | PyTorch, ONNX | Hugging Face |

La diferencia principal frente al original de Helsinki-NLP es el formato: este espejo ofrece únicamente ONNX cuantizado, mientras que el original publica pesos PyTorch. Frente a NLLB, este modelo es mucho más pequeño y de licencia comercial permisiva, aunque cubre solo un par de idiomas.

## Limitaciones y advertencias

- Es un espejo no modificado; cualquier problema de calidad proviene del modelo original de Helsinki-NLP y de la conversión de Xenova.
- No se documentan sesgos específicos, pero los modelos de traducción entrenados con corpus OPUS pueden reflejar sesgos de género y culturales presentes en los datos.
- Riesgo de alucinación bajo en traducción, aunque puede producir traducciones literales o incorrectas en dominios especializados (jurídico, médico, técnico).
- Longitud de contexto no documentada; los modelos Marian suelen limitarse a secuencias de unos 512 tokens, pero este dato no está confirmado en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos y conservar el aviso de la carpeta `original/`.
- El repositorio no registra descargas ni likes, lo que puede indicar escasa validación por parte de la comunidad.
- No se especifican los idiomas soportados más allá del par en-de; no debe asumirse capacidad multilingüe adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pshetye/Xenova-opus-mt-en-de
- Modelo original replicado: https://huggingface.co/Xenova/opus-mt-en-de/tree/1ca130c44c4c5441ef16d48aae521a424ab644f7
- TinyBench.Tools: https://tinybench.tools
- Proyecto OPUS-MT (Helsinki-NLP): no disponible en la información proporcionada
