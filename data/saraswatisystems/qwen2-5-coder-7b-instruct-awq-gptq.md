# saraswatisystems/Qwen2.5-Coder-7B-Instruct-AWQ-GPTQ

## Resumen

Qwen2.5-Coder-7B-Instruct-AWQ-GPTQ es una reproducción cuantizada a 4 bits de Qwen/Qwen2.5-Coder-7B-Instruct, publicada por Saraswati Systems LLP. La arquitectura, el entrenamiento y el tokenizador son de Alibaba Cloud; el trabajo de este repositorio se limita a la conversión de las capas lineales de los 28 bloques transformer a enteros de 4 bits mediante un cuantizador propio que combina escalado activation-aware al estilo AWQ con redondeo GPTQ.

El objetivo es ofrecer una alternativa al build oficial AWQ de Qwen con menos de 6 GB de pesos (5,57 GB en un único archivo safetensors), manteniendo el formato estándar AWQ (`quant_method: awq`, `version: gemm`, 4 bits, group size 128, con punto cero) para que los loaders compatibles con Qwen2.5-Coder-7B-Instruct-AWQ puedan cargarlo sin cambios en los nombres, tipos y formas de los tensores.

Es relevante ahora porque permite desplegar un modelo de generación de código de 7B en GPUs de consumo con cuantización de 4 bits mientras se evalúa su fidelidad frente al modelo base. No obstante, se trata de una publicación de investigación con poca validación y solo 42 descargas en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits AWQ/GPTQ (group size 128, con punto cero, `version: gemm`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo único de 5,57 GB; repo de 5,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura y el entrenamiento del Qwen2.5-Coder-7B-Instruct de Alibaba Cloud: un transformer decoder-only con 28 bloques. No se ha hecho ningún fine-tuning ni reentrenamiento. La contribución de Saraswati Systems se reduce a la cuantización: las capas lineales de los 28 bloques se convierten a enteros de 4 bits mediante un cuantizador propio que combina escalado de activaciones activation-aware (estilo AWQ) con redondeo GPTQ.

El resultado se serializa en el formato estándar AWQ, con nombres, tipos y formas de tensores idénticos a los del repositorio Qwen/Qwen2.5-Coder-7B-Instruct-AWQ, aunque con los tensores en un solo archivo en lugar de dos. No se dispone de información sobre los datos de calibración empleados, salvo que el autor indica que se obtuvieron de las particiones de validación de los mismos conjuntos que usó para calibrar y que ningún texto aparece en ambos conjuntos.

## Capacidades

- Generación de texto y código conversacional, con pipeline `text-generation`.
- El propietario declara capacidades orientadas a tareas de programación: el modelo base Qwen2.5-Coder-7B-Instruct está diseñado para generación y chat sobre código.
- La model card no enumera capacidades explícitas de tool calling, agentes, visión, audio ni modo de razonamiento; no se ha verificado ninguna de ellas en este repositorio.
- Idiomas: solo inglés según la metadata (`en`).
- Capacidad especial derivada de la cuantización: inferencia con pesos de 4 bits en el formato AWQ estándar.

## Casos de uso

- Autocompletado de código en IDE con recursos limitados: un modelo de 4 bits con pesos de 5,57 GB puede cargarse en GPUs de consumo de 8 GB en adelante, permitiendo autocompletado en C++, Java o Python sin servidores de inferencia dedicados (compatibilidad esperada por herencia del Qwen2.5-Coder base; no verificada en esta ficha).
- Evaluación de la calidad de cuantización en pipelines de investigación: el repositorio incluye mediciones de KL frente al modelo base, por lo que resulta útil como caso de estudio para comparar distintos esquemas de cuantización (AWQ propio frente al AWQ oficial de Qwen) sobre tareas de generación de código.
- Prototipado de asistentes de programación conversacionales: con pipeline `text-generation` y carga mediante `transformers` y `gptqmodel`, sirve para desarrollo local de chatbots de código sin necesidad de hardware de datacenter.
- Reproducción de resultados de paquetes de evaluación de código: los resultados de MBPP, MultiPL-E y HumanEval-X se midieron con un motor de inferencia propio, lo que permite a otros equipos reproducir el arnés y contrastar la cuantización sobre tareas tipo pass@1.
- Integración en servicios de generación de texto: la metadata indica `text-generation-inference` y `endpoints_compatible`, lo que permite desplegarlo en infraestructura compatible con TGI, aunque no hay pruebas publicadas con esos servidores (los datos de uso son solo con `transformers` y `gptqmodel`).
- Experimentación en entornos sin GPU: el autor probó la carga en CPU con `torch` 2.16.0 y `gptqmodel` 7.15.0, lo que lo hace utilizable para pruebas de formato de pesos o depuración de loaders AWQ en máquinas sin acelerador.

## Benchmarks y rendimiento

El autor publica resultados con su propio motor de inferencia y su propio ejecutor de tests (no con los arneses oficiales de MultiPL-E o HumanEval-X), por lo que no son comparables con cifras publicadas externas.

| Benchmark | Idioma | Este modelo | AWQ oficial | Base (sin cuantizar) |
|---|---|---|---|---|
| MBPP sanitized (pass@1, problemas resueltos/pedidos) | Python | 219/257 | 215/257 | 219/257 (una ejecución) |
| MultiPL-E mbpp-cpp | C++ | 272/397 | 260/397 | 266/397 (una ejecución) |
| MultiPL-E mbpp-java | Java | 242/331 | 244/331 | 244/331 (una ejecución) |
| HumanEval-X | Python | 144/164 | 143/164 | no ejecutado |
| HumanEval-X | C++ | 121/164 | 118/164 | no ejecutado |
| HumanEval-X | Java | 134/164 | 135/164 | no ejecutado |

Divergencia respecto al modelo base (medida sobre 2.048 posiciones en 64 conversaciones de código retenidas, 28.067 tokens):

| Métrica | Este modelo | AWQ oficial |
|---|---|---|
| KL media (nats) | 0,0104 | 0,0124 |
| KL mediana | 0,0008 | 0,0014 |
| Posición con mayor divergencia | 1,05 | 0,96 |
| Mismo token top-1 que el base | 97,8 % | 96,5 % |

Condiciones de las mediciones: una ejecución greedy por celda, temperatura 0, máximo 768 tokens nuevos, muestra única por problema. Las diferencias entre ambos builds de 4 bits no son estadísticamente significativas según el autor (el mayor valor, MBPP en C++, tiene p≈0,06 en un test de signos bilateral). El autor advierte además que la menor KL media no se traduce en mejores puntuaciones de tarea.

## Requisitos de hardware

- Pesos: archivo safetensors de 5,57 GB (repositorio de 5,6 GB) en cuantización de 4 bits.
- VRAM estimada para inferencia: no disponible en la información proporcionada; con pesos de 5,57 GB y KV cache, el consumo será mayor que el tamaño de los pesos, pero no se ha publicado una cifra exacta.
- GPU recomendadas: no disponible; el autor solo indica que las mediciones se hicieron en una sola GPU, sin especificar modelo.
- GPU de consumo: no disponible de forma explícita; por el tamaño de pesos es plausible en tarjetas de 8 GB o más, pero no está verificado en la información.
- Opciones de despliegue: probado con `transformers` 5.27.1, `accelerate` 1.16.0 y `gptqmodel` 7.15.0 (en transformers 5.x la ruta AWQ usa gptqmodel, que debe importarse antes de `from_pretrained`). La metadata incluye `text-generation-inference` y `endpoints_compatible`, pero no hay pruebas publicadas con esas integraciones.
- Se probó la carga en CPU con torch 2.16.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Estado de publicación |
|---|---|---|---|---|---|
| saraswatisystems/Qwen2.5-Coder-7B-Instruct-AWQ-GPTQ | no disponible | 4 bits AWQ/GPTQ, 1 archivo, 5,57 GB | no disponible | apache-2.0 | publicación de investigación, 42 descargas, 0 likes |
| Qwen/Qwen2.5-Coder-7B-Instruct-AWQ (oficial) | no disponible | 4 bits AWQ, 2 archivos | no disponible | apache-2.0 | build oficial de Qwen |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | no disponible | BF16 | no disponible | apache-2.0 | modelo original |

Rendimiento comparado según la tabla del autor: los dos builds de 4 bits empatan dentro del ruido estadístico en MBPP y HumanEval-X, y el build cuantizado por Saraswati Systems muestra una KL media ligeramente menor frente al base (0,0104 frente a 0,0124), con una divergencia máxima por posición algo mayor (1,05 frente a 0,96).

## Limitaciones y advertencias

- Publicación de investigación con poco testing: el propio autor la describe como un lanzamiento hobby con una cantidad pequeña de pruebas, y recomienda leer las advertencias antes de confiar en ella.
- Métricas no comparables: los benchmarks se midieron con prompt en formato chat, ejecutor de tests propio y sin el arnés oficial de MultiPL-E o HumanEval-X; el ejecutor no añade cabeceras de C++ omitidas por el modelo y dos problemas de C++ de HumanEval-X requieren Boost, que no estaba instalado. El conjunto Java de MultiPL-E se recortó a 331 problemas al excluir los 55 que dependen de `javatuples`.
- Ruido estadístico: una sola ejecución greedy por celda (salvo HumanEval-X de este modelo, repetida tres veces, y dos repeticiones de las celdas HumanEval-X oficiales). Las diferencias entre builds son de pocos problemas y no significativas.
- La menor KL media no implica mejor rendimiento en tareas.
- Idiomas: solo inglés declarado en la metadata; no hay evidencia de soporte multilingüe.
- Contexto máximo: no indicado en la información disponible.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas en la información disponible, pero el autor no documenta el origen del tokenizador ni del modelo base más allá de la licencia heredada.
- Sesgos y riesgo de alucinación: el repositorio no documenta sesgos ni evaluaciones de alucinación; no se han aportado datos sobre estos puntos.
- Sin fine-tuning ni revisión posterior: al ser una cuantización pura, cualquier sesgo o error del modelo base se hereda íntegramente.
- Integración con servidores: la compatibilidad esperada con loaders de AWQ (incluido TGI) se deduce del formato, pero no está verificada en la documentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saraswatisystems/Qwen2.5-Coder-7B-Instruct-AWQ-GPTQ
- Licencia: https://huggingface.co/saraswatisystems/Qwen2.5-Coder-7B-Instruct-AWQ-GPTQ/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Build AWQ oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-AWQ
- Paper referenciado en los tags (arXiv:2409.12186): https://arxiv.org/abs/2409.12186
