# Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit

## Resumen

Llama-3.2-3B-Instruct-MLX-6bit es una conversión cuantizada en 6 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y distribuida en formato MLX, la librería de Apple Silicon. El modelo base es un LLM auto-regresivo de 3,21 mil millones de parámetros desarrollado por Meta, ajustado con SFT y RLHF para diálogo multilingüe, recuperación agéntica y resumen. El contexto nativo del modelo original es de 128k tokens, aunque la versión cuantizada oficial de Meta declara 8k.

Esta release resulta relevante porque ofrece una alternativa de inferencia local en hardware de Apple (Mac con chip M) con una pérdida de calidad muy reducida frente a la referencia BF16: 0,001929 de KL en WikiText-2 y un 97,65 % de acuerdo top-1, según los datos del autor. El tamaño del repositorio es de 2,8 GB, lo que lo hace viable en equipos de memoria unificada moderada.

El autor publica además fichas hermanas en 8-bit, 4-bit y 3-bit, permitiendo a los desarrolladores elegir el compromiso entre calidad y tamaño según el dispositivo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-regresivo con GQA y embeddings compartidos |
| Parametros totales | 3,21 mil millones (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128k en el modelo base; 8k en la versión cuantizada oficial de Meta |
| Tipos de cuantizacion | 6 bits (esta ficha); el autor ofrece también 8, 4 y 3 bits |
| Idiomas soportados | Oficialmente 8: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | Llama 3.2 Community License (uso comercial permitido con condiciones) |
| Formato de pesos | Safetensors apto para MLX |

## Arquitectura y entrenamiento

El modelo es una adaptación cuantizada en 6 bits del Llama 3.2 3B Instruct de Meta, un transformer auto-regresivo con Grouped-Query Attention (GQA) y embeddings compartidos entre entrada y salida, lo que reduce el número de parámetros y mejora la escalabilidad en inferencia. El modelo base se entrenó sobre hasta 9 billones de tokens de una mezcla de datos públicos en línea, con un corte de conocimiento en diciembre de 2023. Tras el preentrenamiento, Meta aplicó supervisión fina (SFT) y aprendizaje por refuerzo con retroalimentación humana (RLHF) para alinear el comportamiento hacia la ayuda y la seguridad.

La contribución de Xylolabs es la cuantización a 6 bits en formato MLX y la evaluación de la degradación resultante frente a la referencia BF16. Según sus mediciones, el modelo mantiene un 97,65 % de coincidencia top-1 en WikiText-2, un 97,80 % en conversación y un 96,71 % en un conjunto held-out, con divergencias KL del orden de 0,002, notablemente inferiores a las de la cuantización a 4 bits (KL de 0,038) y 3 bits (KL de 0,097). No se documentan innovaciones internas adicionales del proceso de cuantización, más allá de que esta se realizó a partir del checkpoint base meta-llama/Llama-3.2-3B-Instruct.

## Capacidades

- Generación de texto conversacional multi-turno en varios idiomas.
- Razonamiento y respuesta a instrucciones, con alineación por RLHF.
- Generación y asistencia de código (entrada y salida multilingüe de texto y código).
- Recuperación agéntica (RAG) y tareas de resumen, casos de uso para los que Meta optimizó explícitamente esta familia.
- Soporte multilingüe oficial en ocho idiomas, con entrenamiento en un conjunto más amplio.
- Inferencia local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con mlx-lm para diálogos privados sin salida a la nube, aprovechando el bajo tamaño (2,77 GB) de la variante de 6 bits.
- Resumen y extracción de información: gracias a la orientación de Meta hacia tareas de resumen y recuperación agéntica, puede procesar documentos y contextos moderados dentro de la ventana de 8k de la versión cuantizada.
- Prototipado de pipelines RAG en portátil: úsalo como generador final en aplicaciones de búsqueda aumentada antes de escalar a modelos mayores, con un coste de calidad de solo 0,002 de KL frente a BF16.
- Generación de código asistida en editor local: integrable con extensiones que hablen con MLX para autocompletado y explicación de fragmentos de código.
- Atención al cliente multilingüe en despliegues embebidos: soporta inglés, español, francés, alemán, italiano, portugués, hindi y tailandés para conversaciones multi-turno en dispositivos con memoria unificada.
- Educación y documentación técnica: redacción y revisión de textos en varios idiomas en entornos sin GPU convencional.
- Experimentación académica: referencia de cuantización reproducible con métricas KL y top-1 publicadas para comparar técnicas de cuantización en MLX.

## Benchmarks y rendimiento

Mediciones del autor frente a la referencia BF16 para las distintas cuantizaciones:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta) | 2,77 GB | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % |
| MLX 8-bit | 3,41 GB | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % |
| MLX 4-bit | 1,85 GB | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % |
| MLX 3-bit | 1,680 GB | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización concreta.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 3,5-4 GB para pesos e overhead en la variante de 6 bits (repo de 2,8 GB, pesos de 2,77 GB).
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores), ejecutado a través de MLX; no está pensado para GPU NVIDIA ni CUDA.
- Cabe en Macs consumer con 8 GB de memoria unificada o superior, con margen para la ventana de contexto.
- Despliegue: mlx-lm (comando mlx_lm.generate), o integración en aplicaciones Python que usen la librería MLX. No aplica vLLM, llama.cpp ni TGI al estar en formato MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct MLX 6-bit | 3,21B | 8k (cuantizado) | 97,65 % top-1 vs BF16 en WikiText-2 | Llama 3.2 Community | Hugging Face, MLX |
| Xylolabs Llama-3.2-3B-Instruct MLX 8-bit | 3,21B | 8k | 98,14 % top-1 vs BF16 | Llama 3.2 Community | Hugging Face, MLX |
| Xylolabs Llama-3.2-3B-Instruct MLX 4-bit | 3,21B | 8k | 90,15 % top-1 vs BF16 | Llama 3.2 Community | Hugging Face, MLX |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | Referencia | Llama 3.2 Community | Hugging Face |

No se dispone de comparaciones con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una degradación pequeña pero medible (KL de ~0,002) frente a BF16; para tareas sensibles a precisión conviene evaluar la variante 8-bit.
- La versión cuantizada oficial de Meta declara 8k de contexto frente a 128k del modelo base; no se especifica si esta conversión conserva la ventana completa, por lo que debe asumirse un límite reducido.
- Modelo estático con corte de conocimiento en diciembre de 2023; no incorpora información posterior.
- Riesgo de alucinación inherente a un modelo de 3B, mayor que en modelos de mayor escala.
- Licencia Llama 3.2 Community: permite uso comercial pero impone condiciones (política de uso aceptable, atribución "Built with Llama" y umbrales de usuarios para licencias adicionales).
- Sesgos conocidos del corpus de entrenamiento de Meta no cuantificados en la información disponible.
- Requiere hardware Apple Silicon; no es directamente portable a CUDA sin reconversión.
- El recuento de parámetros figura como no verificado en la metadata de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Llama Recipes: https://github.com/meta-llama/llama-recipes
- Referencias arXiv: arxiv:2204.05149, arxiv:2405.16406
