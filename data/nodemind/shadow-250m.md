# NODEMIND/SHADOW-250M

## Resumen

SHADOW 250M Instruct es un modelo de lenguaje de 250 millones de parámetros entrenado desde cero por NODEMIND, un proyecto individual. Está diseñado para ejecutarse íntegramente en CPU de portátil con un despliegue de solo 60 MB (pesos más vocabulario) y un consumo de RAM de aproximadamente 80 MB, lo que lo sitúa en una categoría de eficiencia muy por debajo de los modelos pequeños habituales. Se entrenó sobre 30.000 millones de tokens de texto en inglés, seguidos de unos 700 millones de tokens de ajuste por instrucciones.

Su rasgo diferencial es un mecanismo de contexto offline: además de su ventana de atención de 2.048 tokens, el modelo puede consultar un archivo comprimido en disco de hasta 100 millones de tokens, sobre el que fue entrenado para recuperar información desde el primer paso. No razona sobre esos tokens, sino que localiza hechos y los devuelve. Esto lo hace relevante para escenarios de recuperación de datos a gran escala en hardware muy limitado, donde otros modelos requerirían GPUs y ventanas de contexto mucho mayores.

La arquitectura es un transformer decoder-only con 10 capas, hidden size 1536, GQA con 2 cabezas KV y embeddings atados, con pesos del cuerpo por debajo de 2 bits por parámetro. La licencia MIT y el runtime propio incluido (kernel AVX2/AVX-512) eliminan dependencias de frameworks como PyTorch o llama.cpp para el despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, GQA (24 cabezas de atención, 2 cabezas KV), SwiGLU, RoPE θ=10.000, RMSNorm con QK-Norm |
| Parámetros totales | 250M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de atención + archivo offline en disco de hasta 100M tokens |
| Tipos de cuantización | Pesos del cuerpo por debajo de 2 bits por peso (formato propietario .shdw); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | .shdw (52 MB) + vocabulario en fp131072.npy (8,4 MB); runtime binario propio, sin framework |
| Hidden size | 1536 |
| Capas | 10 |
| Dimensión de cabeza | 64 |
| Tamaño intermedio (SwiGLU) | 4224 |
| Tamaño de vocabulario | 131.072 (congelado, 0 parámetros entrenables) |
| Embeddings atados | Sí |
| Tamaño del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas con hidden size 1536, 24 cabezas de atención con GQA de 2 cabezas KV, dimensión de cabeza 64 y capa intermedia SwiGLU de 4224. Usa RoPE con theta 10.000, RMSNorm con epsilon 1e-6 incluyendo QK-Norm, y embeddings atados a una tabla de vocabulario congelada de 131.072 entradas. Los pesos del cuerpo se almacenan por debajo de 2 bits por peso, lo que explica que el despliegue completo ocupe solo 60 MB.

El entrenamiento partió de 30.000 millones de tokens de texto en inglés, seguido de aproximadamente 700 millones de tokens de ajuste por instrucciones. La innovación principal es el entrenamiento desde el primer paso para recuperar información de un archivo comprimido en disco de hasta 100 millones de tokens, con una caché KV de dos niveles gestionada por el kernel incluido. El autor indica explícitamente que, por limitaciones de presupuesto, el modelo no fue entrenado para razonar sobre los tokens del archivo: localiza hechos y los lee, pero no encadena inferencias sobre ellos. El runtime es un kernel de CPU propio con soporte AVX2/AVX-512 que no requiere ningún framework externo.

## Capacidades

- Generación de texto en inglés y conversación multi-turno en modo instruct/chat.
- Recuperación de hechos desde un archivo en disco de hasta 100 millones de tokens, con una ventana de atención de 2.048 tokens.
- Needle in a haystack con múltiples profundidades, needles con distractores similares, needles multi-clave, seguimiento de variables a dos saltos y hechos dispersos en historias con criterio de "el más reciente gana".
- Fact QA con seis tipos de tarea, incluyendo la opción de abstenerse cuando el hecho no está en el archivo.
- Fine-tuning en una sola GPU con exportación a un modelo de 52 MB para CPU (el autor lo demuestra convirtiéndolo en asistente pirata en 90 minutos con una GPU de portátil, sin cambios en los benchmarks).
- Panel de memoria en vivo mediante `--status` en el runtime incluido.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Recuperación de hechos en archivos masivos sobre hardware modesto: el modelo consulta un archivo de hasta 100 millones de tokens en disco y responde en 0,45 s de extremo a extremo a 100M, con 435 ms de recuperación por pregunta, sin necesidad de GPU.
- Asistente de chat en portátil o dispositivos de bajos recursos: con 402 tokens/s de decodificación en 8 hilos y unos 80 MB de RAM, puede ejecutarse en segundo plano junto a otras aplicaciones sin competir por memoria.
- Búsqueda documental con abstención: el Fact QA con abstención (0,83 de exact match a 100M tokens) permite construir un buscador que responda solo cuando el hecho está presente en el archivo, reduciendo respuestas inventadas.
- Auditoría y consulta de registros históricos: el seguimiento de variables a dos saltos y los hechos dispersos con criterio de "el más reciente gana" encajan con registros de dispositivos o eventos donde interesa el último valor registrado.
- Despliegue en entornos air-gapped: el runtime binario sin framework y los 60 MB de despliegue permiten distribuirlo en sistemas sin Python ni PyTorch, con el archivo de datos local en disco.
- Prototipado y docencia: la licencia MIT, el tamaño reducido y la guía de fine-tuning incluida permiten experimentar con entrenamiento y ajuste en una sola GPU de portátil.
- Filtrado y extracción en pipelines de datos: el modelo puede localizar y devolver campos concretos (por ejemplo, números de serie) desde archivos grandes a velocidad de CPU, integrándose en procesos por lotes.

## Benchmarks y rendimiento

Resultados del arnés propio del autor, zero-shot, acc_norm, conjuntos completos y scoring greedy:

| Benchmark | SHADOW 250M Instruct |
|---|---|
| PIQA | 0,60 |
| HellaSwag | 0,34 |
| ARC-Easy | 0,41 |
| ARC-Challenge | 0,24 |

Contexto largo, respondido desde el archivo en disco, retrieval k=16, exact match, archivos y hechos reservados fuera de todo entrenamiento:

| Tarea | 1M tokens | 10M tokens | 100M tokens |
|---|---|---|---|
| Needle in a haystack (5 profundidades) | 0,98 | 0,98 | 0,98 |
| Needle con distractores similares | 1,00 | 1,00 | no disponible |
| Needles multi-clave | 1,00 | 1,00 | no disponible |
| Seguimiento de variables a dos saltos | 1,00 | 1,00 | no disponible |
| Hechos dispersos en historias, el más reciente gana | 1,00 | 1,00 | no disponible |
| Fact QA, 6 tipos de tarea con abstención | 0,97 | 0,95 | 0,83 |

Calidad del modelo base en texto web en inglés no visto en entrenamiento (ventanas de 2.048 tokens): entropía cruzada 3,15 nats por token, perplejidad 23,3, 0,99 bits por byte.

Rendimiento medido en CPU de portátil con 8 núcleos físicos:

| Métrica | Valor |
|---|---|
| Decodificación, 8 hilos | 402 tokens/s |
| Decodificación, 4 / 2 / 1 hilos | 393 / 275 / 158 tokens/s |
| Prefill | 409 tokens/s |
| RAM durante el chat | ~80 MB |
| Construcción del índice del archivo | 2 s a 1M · 21 s a 10M · 3,2 min a 100M |
| Recuperación por pregunta | 37 ms a 10M · 435 ms a 100M |
| Pregunta al archivo, extremo a extremo | 0,45 s a 100M |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU.
- RAM: aproximadamente 80 MB durante el chat, más el espacio en disco del archivo (el índice se construye al cargar).
- GPU: no necesaria para inferencia. Para fine-tuning, el autor indica que basta una sola GPU; su demostración se hizo en una GPU de portátil en 90 minutos.
- CPU: kernel AVX2/AVX-512 incluido; 8 núcleos físicos dan 402 tokens/s, 1 hilo da 158 tokens/s.
- Despliegue: runtime propio incluido en `deployment/` con binarios para Windows y otros sistemas; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,45 s de extremo a extremo para una pregunta al archivo de 100M tokens; 37 ms de recuperación a 10M.
- Almacenamiento: 60 MB de despliegue (52 MB de pesos + 8,4 MB de vocabulario) más el archivo de datos en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Pesos en disco | Contexto | Licencia | Contexto offline en disco |
|---|---|---|---|---|---|
| SHADOW 250M Instruct | 250M | 60 MB (con vocabulario) | 2.048 tokens + archivo de 100M | MIT | Sí, hasta 100M tokens |
| GPT-2 | 124M | 548 MB | 1.024 tokens | MIT | No |
| SmolLM2-135M-Instruct | 135M | 269 MB | no disponible en la información | no disponible en la información | No |
| SmolLM2-360M-Instruct | 360M | 724 MB | no disponible en la información | no disponible en la información | No |
| Qwen2.5-0.5B-Instruct | 494M | 988 MB | no disponible en la información | no disponible en la información | No |

Los datos de tamaño de pesos de los modelos comparados provienen de la propia model card de SHADOW. No se dispone de comparación de rendimiento en benchmarks entre estos modelos y SHADOW en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta soporte multilingüe.
- La ventana de atención es de solo 2.048 tokens; el contexto largo depende del archivo en disco, no de la atención.
- El modelo no razona sobre los tokens del archivo: recupera hechos y los lee, pero no encadena inferencias sobre ellos, según indica el autor.
- Los benchmarks estándar son bajos (HellaSwag 0,34, ARC-Challenge 0,24), coherentes con un modelo de 250M parámetros; no es adecuado para tareas de razonamiento complejo.
- Riesgo de alucinación en generación libre: los ejemplos de la model card muestran respuestas incoherentes en poesía y explicaciones imprecisas (por ejemplo, la definición de fotosíntesis).
- El formato de pesos es propietario (.shdw) y requiere el runtime incluido; no hay conversión documentada a GGUF ni compatibilidad con ecosistemas estándar.
- El índice del archivo se construye al cargar y tarda 3,2 minutos a 100M tokens, lo que añade latencia de arranque en despliegues grandes.
- Los benchmarks son mediciones propias del autor con su arnés, sin comparación independiente ni con otros modelos en la misma página.
- La licencia MIT permite uso comercial, pero el modelo se distribuye con solo 8 descargas y 20 likes en el momento de la consulta, lo que limita la validación por la comunidad.
- No se documentan sesgos específicos ni datos de composición del corpus de entrenamiento más allá del idioma y el volumen.

## Enlaces

- Hugging Face: https://huggingface.co/NODEMIND/SHADOW-250M
- Guía de fine-tuning: https://huggingface.co/NODEMIND/SHADOW-250M/blob/main/finetune/FINETUNING.md
- Arnés de benchmarks: carpeta `benchmarks/` del repositorio
- Runtime y despliegue: carpeta `deployment/` del repositorio
