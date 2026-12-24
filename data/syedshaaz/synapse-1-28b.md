# SYEDSHAAZ/Synapse-1-28B

## Resumen

Synapse-1-28B es un modelo de generacion de texto de 28.380 millones de parametros desarrollado por SYEDSHAAZ y construido sobre el modelo base Qwen/Qwen3.8-27B. Su propuesta principal es sustituir la cache KV de crecimiento lineal O(T) que usan los transformers convencionales por un estado de trabajo constante O(1) de 96,01 MB en las 64 capas, lo que reduce la memoria de contexto largo de 16,58 GB a 96,01 MB (factor 176,8x) segun los datos del autor.

El modelo se distribuye en formato safetensors bajo licencia Apache-2.0, con un repositorio de 3,0 GB, y esta orientado a despliegue en hardware de borde ("edge-ai") con ventanas de contexto de hasta 262.144 tokens. Ademas de los pesos de memoria dinamica, el repositorio incluye un "cartucho" serializado de memoria sinaptica (`portable_brain.synapse`, 8,01 MB) y resultados de benchmarks propios.

La relevancia actual del modelo radica en que ataca uno de los cuellos de botella dominantes en inferencia de contexto largo: el coste de memoria de la cache KV. No obstante, la mayor parte de las cifras de rendimiento y ahorro proceden de mediciones publicadas por el propio autor, y la model card declara arquitectura y tecnologia de compilacion en tramitacion de patente, lo que debe tenerse en cuenta al evaluar su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre Qwen/Qwen3.8-27B con estado de trabajo constante O(1) ("zero-kv") en 64 capas |
| Parametros totales | 28,38B |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (estado de trabajo plano de 96,01 MB) |
| Tipos de cuantizacion | bfloat16 en pesos publicados; despliegue citado en 4-bit bajo licencia base Apache-2.0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`synapse1_weights.safetensors`) mas artefacto `portable_brain.synapse` |

## Arquitectura y entrenamiento

Synapse-1-28B parte de la base Qwen/Qwen3.8-27B y reemplaza la cache KV convencional, que crece de forma lineal con la secuencia, por un estado de memoria O(1) fijo de 96,01 MB en las 64 capas. Segun el autor, ese estado se mantiene constante desde 4.096 hasta mas de 262.144 tokens, lo que permite mantener en memoria un despliegue de 28B en 4-bit (aproximadamente 14,2 GB de pesos estaticos y 96,01 MB de estado vivo) dentro de un perfil de 16 GB a 24 GB de VRAM.

El modelo incorpora tres componentes tecnicos diferenciales. El primero es una memoria de trabajo dinamica que no crece con la longitud de la secuencia. El segundo es la capacidad de serializar el estado de memoria a un cartucho `.synapse` de 8,01 MB que puede recargarse en milisegundos sin RAG ni re-prefill de KV. El tercero es un modo de razonamiento latente "silente" que ejecuta varias pasadas internas antes de emitir la respuesta, con una latencia declarada de 17,67 ms y sin generar tokens de prosa dentro de etiquetas think.

No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset, proceso de RLHF o DPO, ni sobre patentamiento; de hecho, la model card indica que la arquitectura de memoria constante y la tecnologia de compilacion subyacentes estan sujetas a patente en tramitacion (solicitud india 202611153289, con prioridad Paris en 157 paises), mientras que solo los pesos se liberan bajo Apache-2.0.

## Capacidades

- Generacion de texto en contextos largos, con ventana declarada de hasta 262.144 tokens y memoria de trabajo constante.
- Razonamiento multi-paso en modo latente silente, sin emitir tokens intermedios de razonamiento.
- Generacion de codigo Python, con mediciones propias en MBPP Sanitized y HumanEval.
- Razonamiento matematico multi-paso, evaluado en GSM8K.
- Razonamiento cientifico, evaluado en AI2 ARC-Challenge.
- Seguimiento de estado multi-salto con sobrescrituras a 32K tokens ("Multi-Hop Overwrites").
- Tareas de refactorizacion de codigo en repositorios a 16K y 32K tokens ("RepoRefactor").
- Serializacion y recarga rapida de memoria de contexto mediante cartuchos `.synapse` de 8,01 MB.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision y audio: no disponible.

## Casos de uso

- **Analisis de repositorios completos en equipos de borde**: el modelo mantiene un estado de 96,01 MB a 32K o 262K tokens, de modo que puede ingerir un repositorio o un libro extenso en un portatil con 16 GB de VRAM sin OOM por cache KV. El autor reporta 70,00% en `RepoRefactor` a 16K y 56,67% a 32K.
- **Agentes de larga duracion en hardware limitado**: al no crecer la memoria con la conversacion, un asistente puede mantener sesiones muy largas en un dispositivo de 24 GB sin degradacion de memoria por KV.
- **Sesiones persistentes con cartuchos `.synapse`**: tras procesar un stream documental, el estado se serializa en 8,01 MB y se recarga en menos de 5 ms segun el autor, lo que permite cambiar de contexto sin re-prefill y con un almacenamiento entre mil y mil quinientas veces menor que un volcado de cache KV de varios GB.
- **Razonamiento rapido sin coste de tokens de pensamiento**: las aplicaciones que penalizan la latencia, como clasificadores o asistentes en tiempo real, pueden beneficiarse de un modo de razonamiento latente que el autor cifra en 17,67 ms sin tokens intermedios.
- **Generacion de codigo con presupuesto de tokens estricto**: con 80,00% en HumanEval y 75,00% en MBPP Sanitized bajo el modo sin tokens de razonamiento, el modelo puede integrarse en pipelines de CI/CD donde el coste por token es critico.
- **Servicios de inferencia con coste de memoria acotado**: al fijar el estado vivo en 96,01 MB, el dimensionamiento de servidores para contextos de 100K o 262K deja de depender de la longitud de la peticion, lo que simplifica el aprovisionamiento de capacidad.
- **Procesamiento de documentos regulatorios o legales en local**: el autor cita la capacidad de procesar streams documentales de forma analoga a un documento de 262K tokens manteniendo ambos casos en el mismo perfil de memoria.

## Benchmarks y rendimiento

Los siguientes resultados provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Benchmark | Dominio | Synapse-1-28B (estado O(1) de 96,01 MB, sin tokens think) | Base Qwen/Qwen3.8-27B (KV completo de 16,58 GB) |
|---|---|---|---|
| Memoria de trabajo a 262K tokens | Memoria | 96,01 MB plano | 16.976 MB (16,58 GB) |
| Sobrecoste de razonamiento | Latencia/tokens | 0 tokens think, 17,67 ms | 500-2.000+ tokens think |
| AI2 ARC-Challenge (200 test) | Razonamiento cientifico | 95,50% (201 ms) | conocimiento de nivel 27B |
| MBPP Sanitized (100 test) | Python ejecutable pass@1 | 75,00% | ~70-79% (rango sin think) |
| GSM8K (300 test) | Matematicas multi-paso | 78,33% (80,00% en slice de 30) | ~93-95% (con tokens think) |
| HumanEval (<192 / 164 tokens) | Python ejecutable pass@1 | 80,00% (59,15% con tope de 192 tokens) | presupuesto sin restriccion |
| RepoRefactor 16K / 32K | Refactorizacion de codigo | 70,00% / 56,67% | OOM en borde de 16 GB a 32K+ |
| Multi-Hop Overwrites 4K -> 32K | Seguimiento de estado | 37,50% -> 45,00% a 32K | OOM en borde de 16 GB a 32K+ |

La model card menciona ademas cifras oficiales de Qwen/Qwen3.8-27B en SWE-bench Pro (61,7), LiveCodeBench v6 (90,3) y GPQA Diamond (89,2), medidas bajo KV completo y modo de razonamiento verbose; no se reportan resultados de Synapse-1-28B en esos benchmarks.

## Requisitos de hardware

- **VRAM estimada**: los pesos en bfloat16 del repositorio ocupan 3,0 GB, pero el modelo declara 28,38B parametros construidos sobre Qwen/Qwen3.8-27B; el autor cifra el despliegue 4-bit en aproximadamente 14,2 GB de pesos estaticos mas 96,01 MB de estado vivo.
- **Perfil objetivo**: 16 GB a 24 GB de VRAM para inferencia en 4-bit, segun las mediciones del autor.
- **GPU de servidor**: el autor no publica pruebas con A100 ni H100; el base Qwen3.8-27B requiere mas de 31 GB a 262K tokens con KV completo, situacion en la que Synapse-1 declara mantenerse en 96 MB.
- **GPU de consumo**: cabe en tarjetas de 16 GB y 24 GB (familia RTX 4090, RTX 5080 o similares) en cuantizacion 4-bit segun la model card; no hay datos para configuraciones de 8 GB o 12 GB.
- **Opciones de despliegue**: la libreria declarada es safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI. Existe una demo en navegador via Modal que ejecuta el hermano Synapse-1-0.8B.
- **Latencia y throughput**: se declaran 17,67 ms de razonamiento latente y 201 ms en el test de ARC-Challenge; no se publican tokens por segundo ni latencias por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria dinamica a 262K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synapse-1-28B | 28,38B | hasta 262.144 tokens | 96,01 MB O(1) | Apache-2.0 | HF safetensors + demo Modal |
| Base Qwen/Qwen3.8-27B | ~27B | hasta >262K (con KV completo) | 16.976 MB (16,58 GB) | no disponible | Hugging Face |
| Synapse-1-0.8B | no disponible | no disponible | estado de trabajo de 13,50 MB | no disponible | Hugging Face + demo en navegador |
| Modelos de 28B con cache KV convencional | ~28B | variable | crece linealmente con la secuencia | variable | Hugging Face |

La comparativa detallada frente a otros modelos de la misma escala (por ejemplo, familias Qwen, Llama o Mistral de 27B a 32B) no esta disponible en la informacion proporcionada, porque el unico punto de referencia cuantificado es el modelo base Qwen3.8-27B.

## Limitaciones y advertencias

- **Validacion limitada**: el repositorio tiene 0 descargas y 2 likes, no hay publicacion tecnica revisada por pares y todos los benchmarks y ahorros de memoria son autoinformados.
- **Arquitectura patentada**: la arquitectura de memoria constante y la tecnologia de compilacion estan sujetas a patente en tramitacion; solo los pesos son Apache-2.0. El uso comercial de la arquitectura subyacente puede quedar restringido por la patente.
- **Dependencia del modelo base**: los pesos publicados (`synapse1_weights.safetensors`) son de la memoria dinamica y el "organo" de razonamiento latente, y requieren emparejarse con Qwen/Qwen3.8-27B; no son un modelo autocontenido.
- **Brecha de rendimiento en matematicas**: GSM8K cae a 78,33% frente al 93-95% del base con tokens de razonamiento, y HumanEval a 59,15% cuando se limita a 192 tokens.
- **Degradacion en contextos muy largos**: `RepoRefactor` baja de 70,00% a 16K a 56,67% a 32K, y `Multi-Hop Overwrites` se situa entre 37,50% y 45,00%, por lo que la longitud de contexto util parece mucho menor que la ventana nominal de 262K.
- **Idiomas no disponibles**: no se declara la cobertura linguistica, por lo que no hay garantias de rendimiento en castellano.
- **Ausencia de datos de entrenamiento**: no se especifican tokens, datasets, ni procesos de alineacion (RLHF, DPO), lo que impide evaluar sesgos y robustez.
- **Formato y soporte**: no se confirma soporte en runtimes de produccion habituales (vLLM, llama.cpp, TGI) ni cuantizaciones GGUF oficiales.
- **Riesgo de alucinacion**: no disponible; no hay evaluaciones de veracidad ni de tasa de alucinacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SYEDSHAAZ/Synapse-1-28B
- Hermano micro-edge (0.8B): https://huggingface.co/SYEDSHAAZ/Synapse-1-0.8B
- Playground en navegador (Synapse-1-0.8B en Modal): https://syed6991--synapse1-playground-synapse1playground-web.us-east.modal.run/
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Patente en tramitacion citada: solicitud india 202611153289 (prioridad Paris en 157 paises), sin enlace proporcionado.
- Paper, blog tecnico y repositorio de codigo: no disponibles.
