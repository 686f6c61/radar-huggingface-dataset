# netprojects/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen
Muse-Glimmer-1.5-30B-MLX-4bit es una conversión a 4 bits en formato MLX de los pesos INT4 originales de Meta de Muse-Glimmer-1.5-30B, un modelo denso de 30B parámetros diseñado para programación y trabajo con agentes, con ventana de contexto de 1M tokens y nivel de esfuerzo de razonamiento ajustable. Lo publica el usuario netprojects en Hugging Face y está orientado a Macs con Apple Silicon, donde se ejecuta con la librería mlx y MLX-VLM.

El valor diferencial de este build concreto es que no recuantiza: decodifica los códigos de peso INT4 que Meta entrenó específicamente para uso a 4 bits (destilación con conciencia de cuantización) y los reempaqueta sin redondeos adicionales en el formato propio de MLX, con escalas almacenadas en bfloat16. Eso permite que ocupe 16,5 GB y quede más cerca del modelo de precisión completa (KL 0,133 frente a 0,142 de una conversión a 4 bits convencional) que una cuantización ingenua posterior.

Es relevante porque cubre la inferencia local en Apple Silicon de un modelo de 30B con visión y tool calling, y porque el autor documenta de forma cuantitativa el compromiso tamaño/fidelidad de 14 variantes, además de señalar una build superior (LayerFit TCQ, 16,2 GB, KL 0,061) que requiere `--trust-remote-code`. No obstante, las métricas de rendimiento disponibles son mayoritariamente del proceso de cuantización, no del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (la model card indica "dense model", sin detalle de bloques) |
| Parámetros totales | 30B (según el nombre del modelo y la model card; recuento no verificado) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 4 bits en MLX (fuente: INT4 de Meta entrenado con cuantización consciente); escalas en bfloat16; existen en la familia builds de 2, 2,5, 3, 3,5, 4, 4,5, 5, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`); el repo ocupa 16,5 GB; también hay GGUF para llama.cpp en un repositorio aparte |

## Arquitectura y entrenamiento
Se trata de un modelo transformer denso de 30B parámetros (no MoE), desarrollado por Meta, orientado a código y flujos de agentes, con espacio de razonamiento ajustable y una ventana de contexto de 1M tokens. El modelo base es `meta-models/Muse-Glimmer-1.5-30B-INT4`, y la model card menciona que Meta entrenó los pesos con destilación con conciencia de cuantización para uso directo a 4 bits, y desaconseja recuantizar a grupos más pequeños por la pérdida de precisión asociada.

Este repositorio no realiza entrenamiento ni ajuste: repaqueta los códigos de peso INT4 y de 8 bits de la publicación de Meta al formato de MLX sin volver a redondear, conservando las escalas en bfloat16. Es una cuantización exclusivamente de almacenamiento: los códigos son los mismos del modelo base. El autor proporciona métricas de fidelidad frente al modelo de precisión completa (porcentaje de mismo siguiente token y divergencia KL en respuestas propias del modelo y en documentos) y resultados de GSM8K (200 preguntas) para cada build. El pipeline declarado es `image-text-to-text` y soporta entrada de imagen mediante MLX-VLM.

## Capacidades
- Generación de texto y conversación multi-turno (`conversational`).
- Razonamiento con esfuerzo ajustable (la model card describe "reasoning effort adjustable").
- Programación y tareas de desarrollo, foco declarado del modelo.
- Flujos de agentes y razonamiento multi-paso.
- Tool calling / function calling (etiqueta `tool-calling`; la model card afirma que "tool calls work").
- Entrada de imagen (visión) en el pipeline `image-text-to-text`; las builds solo texto requieren el añadido de visión aparte para imágenes.
- Soporte multilingüe: no disponible (idiomas no declarados en la información).
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso
- Asistente de programación en local en Mac: uso en editors y terminales con contexto largo (hasta 1M tokens) para consultar repositorios completos sin enviar código a la nube, aprovechando la licencia Apache 2.0.
- Agente de automatización de tareas con tool calling: el modelo puede encadenar llamadas a herramientas (ejecutar comandos, consultar APIs) en MLX-VLM o mlx-lm, adecuado por su soporte explícito de function calling.
- Análisis de documentos extensos: procesar manuales, contratos o bases de código de cientos de miles de tokens gracias a la ventana de 1M, con evaluación de la fidelidad mediante las métricas KL publicadas para elegir build.
- Respuestas sobre capturas e imágenes: el pipeline `image-text-to-text` permite describir o consultar sobre imágenes en local; para esta build no se requiere añadido externo de visión.
- Prototipado de agentes en investigación: ejecutar razonamiento multi-paso con esfuerzo ajustable en un Mac de 32-64 GB sin infraestructura GPU dedicada, con builds alternativas de 2-8 bits según memoria.
- Integración en herramientas de productividad: clasificación, extracción y generación de contenido en aplicaciones macOS que usan MLX como backend, sin coste de API ni envío de datos.

## Benchmarks y rendimiento
Los únicos datos contenidos en la información disponible son métricas de fidelidad de la cuantización y de GSM8K (200 preguntas) del proceso de conversión, no del modelo base frente a terceros. No se han publicado resultados de MMLU, HumanEval u otros benchmarks estándar en esta ficha.

| Build (tamaño) | Mismo siguiente token (respuestas) | Mismo siguiente token (documentos) | KL (respuestas) | KL (documentos) | GSM8K (200) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit (33,4 GB) | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 4-bit LayerFit (17,4 GB) | 94,0 % | 88,4 % | 0,037 | 0,086 | 193/200 | 18,8 GB |
| **4-bit Meta INT4 (este build, 16,5 GB)** | **93,3 %** | **84,4 %** | **0,053** | **0,133** | **194/200** | **17,9 GB** |
| 4-bit LayerFit TCQ (16,2 GB) | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit (13,9 GB) | 88,2 % | 80,7 % | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 2-bit LayerFit TCQ (9,2 GB) | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |

Para comparar con el mismo build en relación calidad/tamaño, el 4-bit convencional de MLX ocupa 19,5 GB y tiene KL 0,142; este build consume 16,5 GB y se queda en KL 0,133. No hay datos de latencia ni de throughput.

## Requisitos de hardware
- VRAM/RAM unificada estimada: el repo pesa 16,5 GB; la memoria pico medida en las pruebas del autor es de 17,9 GB, por lo que se recomienda Mac con Apple Silicon de al menos 32 GB para margen de trabajo.
- Macs recomendados por el autor: 16 GB usa la build de 2 bits solo texto (7,5 GB, requiere `--trust-remote-code`); 24 GB usa 3 bits LayerFit (13,9 GB); 32 GB usa 4 bits LayerFit (17,4 GB); 36 GB usa 5 bits (20,9 GB); 48 GB usa 6 bits (24,3 GB); 64 GB o más usa 8 bits (33,4 GB).
- GPU dedicadas (A100, H100, RTX 4090): este build es específicamente MLX para Apple Silicon; no hay información sobre despliegue en CUDA.
- Opciones de despliegue: mlx/mlx-lm para texto y tool calls, MLX-VLM para imágenes; el autor publica GGUF para llama.cpp en otro repositorio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Punto clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit (estre build) | 30B denso (no verificado) | 1M | KL 0,133; 16,5 GB; vision + tool calling | Apache 2.0 | Hugging Face, MLX Apple Silicon |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit | 30B denso (no verificado) | 1M | Mejor fidelidad (KL 0,061), 16,2 GB; requiere `--trust-remote-code` | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B denso (no verificado) | 1M | KL 0,086, 17,4 GB; sin código personalizado | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-GGUF | 30B denso (no verificado) | 1M | Para llama.cpp | Apache 2.0 | Hugging Face |
| Modelos de terceros comparables | No disponible | No disponible | No se proporciona información sobre modelos de otras familias | No disponible | No disponible |

## Limitaciones y advertencias
- La model card indica explícitamente que esta build ha quedado superada por la LayerFit TCQ (más pequeña y con KL 0,061 frente a 0,133), o por la LayerFit sin código personalizado (17,4 GB, KL 0,086).
- Meta desaconseja recuantizar por debajo de los grupos de 4 bits, por la pérdida de precisión; cualquier re-compresión adicional del repositorio degradará la fidelidad.
- Las métricas de fidelidad son autoinformadas por el autor de la conversión y no son benchmarks independientes; el recuento de parámetros no está verificado.
- La ventana de 1M tokens está limitada de facto por la memoria disponible; con 16,5 GB de pesos en un Mac de 32 GB el contexto efectivo será mucho menor.
- Idiomas soportados no declarados: riesgo de rendimiento desigual fuera de los idiomas de entrenamiento, que no se documentan.
- Riesgo de alucinación inherente a modelos generativos; la model card no aporta evaluaciones de seguridad ni tasas de alucinación.
- Licencia Apache 2.0 permite uso comercial con atribución, pero no hay información sobre términos específicos del modelo base más allá de la licencia declarada.
- Solo se ha validado en Apple Silicon; no hay soporte probado en CUDA con estos pesos MLX.
- En las builds con TCQ el cargador requiere `--trust-remote-code`, lo que añade riesgo de ejecución de código; esta build no lo necesita.

## Enlaces
- Repositorio: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Build recomendada (LayerFit TCQ): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build LayerFit sin código personalizado: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Añadido de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Índice de builds para Mac: https://huggingface.co/netprojects
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
