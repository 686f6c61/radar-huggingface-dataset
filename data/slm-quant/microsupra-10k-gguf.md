# SLM-Quant/MicroSupra-10k-GGUF

## Resumen
MicroSupra-10k-GGUF es un repositorio de cuantizaciones GGUF del modelo base SupraLabs/MicroSupra-10k, publicado por SLM-Quant. Su propósito es ofrecer versiones comprimidas del modelo original listas para ejecutarse con llama.cpp y con ecosistemas compatibles (llama-cpp-python, Ollama, servidores compatibles con endpoints), reduciendo los requisitos de memoria y facilitando el despliegue en CPU o GPU con hardware modesto.

El paquete incluye tres variantes de cuantización: Q4_K_M, Q5_K_M y Q8_0, que abarcan desde la mayor compresión hasta la mayor fidelidad respecto a los pesos originales. La información disponible no detalla la arquitectura, el número de parámetros ni la longitud de contexto del modelo base, por lo que estos datos deben consultarse en la ficha del modelo original de SupraLabs.

La relevancia de esta publicación radica en que permite ejecutar el modelo en entornos donde instalar PyTorch y Transformers no es viable, con métricas de rendimiento medidas en CPU con llama-bench que muestran una velocidad de generación de entre 14 815 y 15 987 tokens por segundo en un Xeon de 2,20 GHz con dos hilos, y de preprocesamiento de prompt de entre 102 306 y 191 405 tokens por segundo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se hereda del modelo base SupraLabs/MicroSupra-10k) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (algunos tensores pueden usar un tipo distinto al indicado en el nombre; ver `quant_manifest.json`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo original no incluidos en este repositorio) |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura, los datos de entrenamiento ni las técnicas de alineación del modelo base SupraLabs/MicroSupra-10k en la información proporcionada. Este repositorio es exclusivamente una conversión a formato GGUF para llama.cpp, realizada con el pre-tokenizador `gpt-2` de llama.cpp; el autor indica que los IDs de tokenizador coincidieron con Hugging Face en las entradas de prueba, aunque no es una garantía para todas las entradas posibles.

Las cuantizaciones siguen el esquema estándar de llama.cpp: Q4_K_M y Q5_K_M emplean cuantización de bloques tipo K-quant con mezcla de precisiones, y Q8_0 utiliza cuantización de 8 bits por bloque. No se han publicado detalles sobre innovaciones técnicas adicionales de la conversión ni sobre el proceso de cuantización más allá de la tabla de tamaños y velocidades incluida en la model card.

## Capacidades
- Generación de texto autocompletiva mediante llama.cpp y llama-cpp-python.
- Ejecución en CPU sin necesidad de GPU (velocidades medidas en Xeon con dos hilos).
- Compatibilidad con la API de endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de los modos de inferencia estándar de llama.cpp: completado y chat según la plantilla que herede el modelo base.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.

## Casos de uso
- Integración en aplicaciones de autocompletado local: usando `llama-completion` con el archivo Q4_K_M se puede servir un endpoint de generación de texto en un servidor sin GPU, aprovechando la velocidad de prompt de 187 814 tokens/s medida en CPU.
- Prototipado rápido en portátiles y equipos de desarrollo: llama-cpp-python permite cargar el modelo con `Llama.from_pretrained` y generar texto con pocas líneas de código, sin instalar el stack completo de PyTorch.
- Despliegue en entornos con memoria limitada: la variante Q4_K_M es la más pequeña de las tres y la adecuada cuando el requisito principal es minimizar el consumo de disco y RAM.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres niveles de precisión para medir el impacto de la cuantización en la calidad de salida frente al modelo base original.
- Servidores de inferencia compatibles con la API de endpoints: el tag `endpoints_compatible` permite integrar el modelo en infraestructuras que consumen el formato estándar de Hugging Face.
- Investigación sobre modelos pequeños y eficiencia: al tratarse de una familia "Micro" (10k) con licencia MIT, es adecuado para experimentos académicos sobre cuantización y despliegue de bajo coste.
- Integración en pipelines de generación offline: mediante llama.cpp se puede incrustar el modelo en herramientas CLI o scripts de procesamiento por lotes donde no haya conectividad ni acceso a APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor incluye únicamente métricas de velocidad con `llama-bench` en CPU (Intel Xeon a 2,20 GHz, 2 hilos):

| Archivo | Cuantizacion | Tamano | Generacion (tokens/s) | Prompt (tokens/s) |
|---|---|---|---|---|
| MicroSupra-10k-Q4_K_M.gguf | Q4_K_M | 0.0 MB | 15424.3 | 187814.8 |
| MicroSupra-10k-Q5_K_M.gguf | Q5_K_M | 0.0 MB | 15987.4 | 191405.2 |
| MicroSupra-10k-Q8_0.gguf | Q8_0 | 0.0 MB | 14815.2 | 102306.3 |

Nota: los tamanos figuran como 0.0 MB en la model card; estas cifras de velocidad no miden la calidad de la salida y variarán según el hardware.

## Requisitos de hardware
- VRAM estimada: no disponible; no se puede inferir a partir del tamaño de pesos porque el recuento de parámetros no está verificado y los archivos figuran con tamaño 0.0 MB.
- GPU recomendadas: no disponibles. El autor solo publica mediciones en CPU.
- Cabe en GPU de consumo: no se puede confirmar con los datos disponibles.
- Opciones de despliegue: llama.cpp (`llama-completion`), llama-cpp-python, y servidores compatibles con endpoints de Hugging Face. Otros entornos como vLLM, TGI u Ollama no están confirmados en la información proporcionada.
- Latencia y throughput: 14 815 a 15 987 tokens/s de generación y 102 306 a 191 405 tokens/s de prompt, medidos en CPU Xeon a 2,20 GHz con dos hilos. En GPU los valores serán previsiblemente superiores, pero no se han publicado.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento del modelo base que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias
- La model card advierte explícitamente de que las cifras de velocidad no miden la calidad de salida; no deben usarse como indicador de rendimiento funcional.
- Algunos tensores pueden usar un tipo de cuantización distinto al indicado en el nombre del archivo; conviene revisar `quant_manifest.json` antes de asumir el nivel de precisión efectivo.
- La conversión de tokenizador usa el pre-tokenizador `gpt-2` de llama.cpp; el autor indica que los IDs coincidieron solo en las entradas de prueba, no en todos los casos posibles, lo que puede provocar discrepancias con el modelo original.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni idiomas soportados del modelo base en esta información.
- La licencia MIT permite uso comercial, pero cualquier restricción adicional del modelo base SupraLabs/MicroSupra-10k debe verificarse en su ficha original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de su funcionamiento en producción.
- Los tamanos de archivo aparecen como 0.0 MB, lo que impide dimensionar correctamente el almacenamiento necesario; conviene descargar y verificar los archivos antes de desplegar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SLM-Quant/MicroSupra-10k-GGUF
- Modelo base: https://huggingface.co/SupraLabs/MicroSupra-10k
- Gráfico de tamaño y velocidad: https://huggingface.co/SLM-Quant/MicroSupra-10k-GGUF/resolve/main/size_vs_speed.png
- llama.cpp: https://github.com/ggml-org/llama.cpp (no enlazado en la model card; referencia del formato GGUF)
