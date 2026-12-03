# Xylolabs/gemma-4-E2B-it-MLX-8bit

## Resumen

Gemma 4 E2B IT MLX 8-bit es una cuantización de 8 bits del modelo multimodal google/gemma-4-E2B-it, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo base es la variante "E2B" de la familia Gemma 4 de Google, orientada a instrucciones (IT) y con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). Esta versión cuantizada emplea cuantización afín de 8 bits con grupos de 64 y escalas y normas en bfloat16, lo que reduce el peso del repositorio a 5,0 GB frente a los aproximadamente 9,3 GB que ocuparían los pesos en bfloat16.

El modelo cuenta con 4.628.569.379 parámetros totales según los safetensors publicados. La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de casi 4,6 mil millones de parámetros en hardware de consumo Apple (Mac con chip M-series) con una degradación de calidad muy contenida: la divergencia KL frente a BF16 es de 0,007957 en WikiText-2 y el acuerdo top-1 es del 96,74%, según los datos de la model card.

La licencia declarada es Apache 2.0, aunque la model card remite a la licencia del modelo base. Esta ficha se limita a los datos disponibles en la información proporcionada; los detalles sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base no están incluidos en la documentación consultada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; transformer multimodal imagen-texto, detalles no especificados) |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group 64), escalas y normas en bfloat16; existe variante MLX 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (la model card remite a la licencia de google/gemma-4-E2B-it) |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Los metadatos indican que se trata de un modelo multimodal de tipo image-text-to-text de la familia Gemma 4, en su variante E2B orientada a instrucciones. El pipeline declarado es image-text-to-text, lo que confirma capacidad de entrada de imagen junto con texto.

El proceso de cuantización sí está documentado: se aplica cuantización afín de 8 bits con tamaño de grupo 64, manteniendo escalas y normas en bfloat16. El autor publica métricas de fidelidad frente a la versión BF16 (referencia google/gemma-4-E2B-it@4adf1574): divergencia KL de 0,007957 y acuerdo top-1 del 96,74% en WikiText-2; KL de 0,006385 y top-1 del 98,22% en un conjunto de chat; y KL de 0,006573 y top-1 del 97,10% en un conjunto held-out. No se especifican en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional en modo instrucciones (variante IT).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Conversación multi-turno (tag conversational).
- Ejecución local en Apple Silicon mediante mlx-lm, con comandos de generación y chat.
- Cuantización de 8 bits con alta fidelidad respecto a BF16 (acuerdo top-1 superior al 96% en las tres evaluaciones publicadas).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni detalles sobre cobertura multilingüe.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo multimodal de 4,6 mil millones de parámetros en un equipo Apple Silicon usando mlx-lm, sin depender de servicios en la nube, gracias al formato MLX y a los 5,0 GB del repositorio.
- Asistente conversacional de escritorio: usar mlx_lm.chat para mantener conversaciones multi-turno con el modelo en local, aprovechando el modo instrucciones y la fidelidad del 98,22% de acuerdo top-1 en el conjunto de chat.
- Descripción y análisis de imágenes: al ser un modelo image-text-to-text, puede emplearse para tareas de comprensión de imagen combinada con texto en aplicaciones locales de accesibilidad, catalogación o análisis documental.
- Prototipado rápido de aplicaciones multimodales: el formato MLX y la instalación mediante pip de mlx-lm permiten integrar el modelo en prototipos de macOS/iOS con un coste de infraestructura mínimo.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL y top-1 frente a BF16 y frente a su variante 4-bit, lo que permite usar este modelo como referencia para estudiar el impacto de la cuantización de 8 bits en tareas de texto y chat.
- Procesamiento por lotes en local: usar mlx_lm.generate para generar texto sobre lotes de prompts en un Mac, con un equilibrio entre calidad (8 bits) y tamaño (5,0 GB) adecuado para flujos de trabajo sin GPU dedicada.
- Educación e investigación: servir como modelo de referencia reproducible para experimentos de cuantización y evaluación de fidelidad en hardware de consumo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---|---|
| Tamano | 4,92 GB | 3,16 GB |
| WikiText-2 KL | 0,007957 | 0,064472 |
| WikiText-2 top-1 | 96,74% | 90,20% |
| Chat KL | 0,006385 | 0,049181 |
| Chat top-1 | 98,22% | 94,24% |
| Held-out KL | 0,006573 | 0,061667 |
| Held-out top-1 | 97,10% | 91,91% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/espacio estimado: el repositorio ocupa 5,0 GB; la model card indica 4,92 GB para los pesos MLX 8-bit. En Apple Silicon la memoria unificada debe cubrir los pesos más el estado de inferencia y el contexto.
- GPU recomendadas: hardware Apple Silicon (chips M-series) con memoria unificada suficiente; no se documenta soporte para GPU NVIDIA en esta versión MLX.
- GPU de consumo: al estar empaquetado para MLX, el objetivo son equipos Mac con memoria unificada; no se especifican requisitos mínimos de memoria por modelo de chip.
- Opciones de despliegue: mlx-lm (comandos mlx_lm.generate y mlx_lm.chat). No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-8bit | 4.628.569.379 | no disponible | safetensors MLX 8-bit | apache-2.0 | Hugging Face, 44 descargas |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | no disponible | no disponible | safetensors MLX 4-bit | no disponible | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | no disponible (la model card remite a ella) | Hugging Face |

La comparación se limita a las variantes y al modelo base citados en la información disponible; no se dispone de datos de benchmarks de tareas para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: acuerdo top-1 del 96,74% en WikiText-2 y del 97,10% en held-out frente a BF16; no es equivalente exacto al modelo original.
- El formato MLX limita la ejecución a entornos Apple Silicon con mlx-lm; no es portable directamente a ecosistemas CUDA o a motores como vLLM o llama.cpp.
- No se documentan los idiomas soportados, por lo que no puede garantizarse cobertura multilingüe.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de seguridad del modelo base en la documentación consultada.
- La licencia declarada es Apache 2.0, pero la model card remite a la licencia de google/gemma-4-E2B-it; conviene verificar los términos del modelo base antes de un uso comercial.
- El autor indica que los cambios respecto al modelo base se listan en el fichero NOTICE, que no se incluye en la información proporcionada.
- El repositorio tiene un volumen de descargas muy bajo (44) y ninguna valoración, por lo que la validación comunitaria es escasa.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no deben asumirse.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- CSV de precisión por tamaño: ./accuracy-by-size.csv (relativo al repositorio del modelo)
