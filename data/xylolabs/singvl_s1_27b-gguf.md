# Xylolabs/SingVL_S1_27B-GGUF

## Resumen

SingVL S1 27B GGUF es la versión cuantizada del modelo multimodal SingVL S1 27B, desarrollado originalmente por inclusionAI sobre la base de Qwen3.5-27B. Esta publicación, a cargo de Xylolabs, ofrece los pesos en formato GGUF para su ejecución con llama.cpp, incluyendo el proyector de visión en F16 y Q8_0, además de una importance matrix para las cuantizaciones. El modelo está pensado para tareas de decisión multimodal: responder preguntas con etiquetas candidatas sobre texto o JSON y hasta cuatro imágenes.

El modelo no es un generador de texto libre al uso, sino un "modelo de decisión" que puntúa opciones. Ofrece tres modos: Choice (selecciona una opción y devuelve probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea verdadera) y Score (puntúa la entrada en 2-10 niveles ordenados y devuelve la probabilidad de cada nivel y el nivel esperado). Emplea atención bidireccional completa y Gated DeltaNet causal para puntuar las etiquetas en la última posición de entrada.

Con 26.895.998.464 parámetros totales (aproximadamente 27B), licencia Apache 2.0 y un repositorio de 69,1 GB que incluye tres cuantizaciones (Q4_K_M, Q6_K y Q8_0), esta versión GGUF facilita el despliegue en hardware de consumo y estaciones de trabajo sin necesidad de infraestructura de centro de datos, manteniendo una alta fidelidad respecto al decodificador BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional completa y Gated DeltaNet (GDN) causal; base Qwen3.5-27B |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16K en RTX 4090/3090 con Q4_K_M; 32K en configuraciones con mayor memoria (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (decoder); proyector de visión en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); importance matrix (.imatrix) incluida |

## Arquitectura y entrenamiento

El modelo base SingVL S1 27B se construye sobre Qwen3.5-27B y añade un componente de visión que procesa hasta cuatro imágenes junto con texto o JSON. La arquitectura combina atención bidireccional completa con Gated DeltaNet (GDN) causal: cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada. Esta formulación convierte el modelo en un evaluador de opciones más que en un generador autoregresivo convencional.

La versión GGUF de Xylolabs cuantiza el decodificador y mantiene el proyector de visión en F16 (o Q8_0 como alternativa más ligera). Según la model card, se omite el componente MTP (multi-token prediction) y el Decision Index requiere el checkpoint original y su código de inferencia. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Evaluación multimodal de opciones: selecciona una etiqueta entre candidatas (modo Choice) y devuelve la probabilidad de cada una.
- Verificación de proposiciones sí/no (modo Noul): devuelve la probabilidad de que una afirmación sea verdadera.
- Puntuación ordinal (modo Score): clasifica la entrada en 2-10 niveles ordenados y devuelve la probabilidad por nivel y el nivel esperado.
- Procesamiento de hasta cuatro imágenes junto con texto o JSON en una misma consulta.
- Entrada estructurada: acepta preguntas sobre texto plano o JSON.
- Integración con llama.cpp mediante `llama-mtmd-cli` para entrada de imagen y `llama-cli` para texto.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, audio ni modo thinking explícito.

## Casos de uso

- Moderación de contenido con etiquetas: dado un texto o imagen y un conjunto de categorías de riesgo, el modo Choice devuelve la probabilidad de cada categoría, lo que permite umbrales calibrados en lugar de una clasificación dura.
- Verificación de afirmaciones en pipelines de datos: el modo Noul evalúa si una proposición extraída de un documento es verdadera según el contexto, útil para control de calidad de datasets y RAG.
- Evaluación automática de respuestas: el modo Score puntúa respuestas generadas por otros modelos en una escala ordinal de 2-10 niveles, sirviendo como juez en evaluación de LLMs.
- Clasificación de imágenes con justificación probabilística: con hasta cuatro imágenes por consulta y el proyector F16, se puede etiquetar contenido visual (por ejemplo, cribado de documentos escaneados) devolviendo distribución de probabilidad por clase.
- Enrutamiento de consultas en sistemas multi-modelo: el modo Choice decide a qué especialista derivar una petición según las etiquetas candidatas y sus probabilidades.
- Despliegue en estación de trabajo: con Q4_K_M (16,817 GB) más el proyector F16 (0,928 GB) cabe en una RTX 4090/3090 de 24 GB con contexto de 16K, lo que permite prototipar evaluación multimodal en local sin GPU de centro de datos.
- Análisis de formularios y JSON estructurado: al aceptar entradas JSON, el modelo puede puntuar campos o validar consistencia en flujos de extracción de datos.

## Benchmarks y rendimiento

La model card del cuantizador publica métricas de fidelidad respecto al decodificador BF16 (no benchmarks de tareas):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q4_K_M | 16,817 GB | 0,036781 | 94,407% | 0,020147 | 93,618% | 0,018942 | 95,343% | 2/2 |
| Q6_K | 22,083 GB | 0,011689 | 97,436% | 0,003349 | 97,775% | 0,002990 | 98,137% | 2/2 |
| Q8_0 | 28,596 GB | 0,007702 | 98,490% | 0,001606 | 98,716% | 0,001278 | 98,843% | 2/2 |

El modelo base publica además el Public Decision Index 0.3: panel de texto con índice 74,50 (140.178 peticiones completadas, 0 errores de inferencia) y panel de visión con índice 84,496 (12.210 peticiones, 0 errores). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 16,817 GB + proyector F16 0,928 GB (aproximadamente 17,7 GB); Q6_K 22,083 GB + 0,928 GB (aproximadamente 23 GB); Q8_0 28,596 GB + 0,928 GB (aproximadamente 29,5 GB).
- RTX 4090 / RTX 3090 (24 GB): Q4_K_M con contexto de 16K.
- RTX 5090 (32 GB): Q6_K con contexto de 32K.
- RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 con contexto de 32K.
- H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), GPU única de 141 GB, B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB): Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: sí, con Q4_K_M en 24 GB y Q6_K en 32 GB.
- Opciones de despliegue: llama.cpp b7990 o superior (`llama-cli` para texto, `llama-mtmd-cli` para imagen). No se documentan en la información disponible otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SingVL S1 27B GGUF (este) | 26,9B | 16K-32K según hardware | GGUF | Apache 2.0 | Modelo de decisión multimodal con modos Choice/Noul/Score |
| SingVL S1 27B (original) | 26,9B | no disponible | safetensors | Apache 2.0 | Requiere checkpoint e inferencia propios; incluye MTP y Decision Index |
| Qwen3.5-27B (base) | 27B | no disponible | no disponible | no disponible | Modelo base sobre el que se construye SingVL S1 |

No se dispone en la información proporcionada de benchmarks comparativos con alternativas de la misma categoría (modelos de decisión multimodal), por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El modelo es un evaluador de opciones, no un generador de texto libre: no debe esperarse salida conversacional abierta.
- El componente MTP se omite en esta cuantización y el Decision Index requiere el checkpoint original y su código de inferencia, por lo que las métricas del índice público no son reproducibles directamente con estos GGUF.
- Los idiomas soportados no están documentados; el rendimiento multilingüe es incierto.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al tratarse de un modelo de puntuación, el riesgo se traslada a la calibración de las probabilidades devueltas.
- El contexto máximo práctico depende de la VRAM: 16K en 24 GB y 32K en configuraciones mayores según la tabla del autor.
- Licencia Apache 2.0 permite uso comercial, pero se exige atribución y documentar modificaciones según el NOTICE.
- Requiere llama.cpp b7990 o superior; versiones anteriores pueden no soportar la entrada de imagen.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Model card del modelo base (pin): https://huggingface.co/inclusionAI/SingVL_S1_27B/blob/d8282123fdb9a345767477a676bd1e53faded594/README.md
- Código de inferencia del modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/d8282123fdb9a345767477a676bd1e53faded594/inference
- llama.cpp b7990: https://github.com/ggml-org/llama.cpp/releases/tag/b7990
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
