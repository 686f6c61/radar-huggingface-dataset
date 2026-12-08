# p-hoep/jevma-4-E2B-it-L25-v2-8bit

## Resumen

jevma-4-E2B-it-L25-v2-8bit es una compilacion cuantizada a 8 bits (INT8) del modelo Jevma-4-E2B-it-L25-v2, desarrollado por el usuario p-hoep. Se trata de un modelo derivado de la familia Gemma 4 (arquitectura gemma4_text) con 25 capas, disenado especificamente como un "System 1 decision model": recibe un contexto y una lista de opciones posibles y devuelve una decision con una puntuacion de confianza calibrada, en lugar de generar texto libre. El modelo base consta de 3.304.504.601 parametros totales y esta afinado sobre el corpus de destilacion SargeDev/jev-distill-corpus-v3.

La innovacion principal reside en su cabeza de decision `EquivariantOptionHead` en float32, seis tokens latentes de pausa, temperatura aprendida por prompt y truncado central de contextos a partir de 2048 tokens. Esto lo orienta a tareas de clasificacion y eleccion entre alternativas con calibracion de probabilidades (ECE y Brier score reportados), no a generacion de lenguaje general. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse con PyTorch y bitsandbytes sobre GPU.

Esta version INT8 ocupa 5,06 GB en disco y esta optimizada para CUDA, con latencias de decodificacion en el entorno de 75-103 ms en una RTX 5090. Frente a la version de precision completa (17,1 ms p50), la cuantizacion a 8 bits penaliza la latencia pero reduce el peso en disco de 6,28 GB a 5,06 GB, manteniendo una precision identica en el split easy (100%) y ligeramente inferior en original (83,33% frente a 84,72%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (gemma4_text) con cabeza de decision EquivariantOptionHead en float32 |
| Parametros totales | 3.304.504.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048+ tokens, con truncado central de contextos largos |
| Tipos de cuantizacion | 8-bit (INT8) via bitsandbytes; la familia incluye tambien 4-bit, MLX 4/6/8-bit y ONNX Q4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura gemma4_text con 25 capas y una cabeza de decision especifica, `EquivariantOptionHead`, mantenida en float32 para preservar la calibracion. Incorpora seis tokens latentes de pausa que actuan como estado interno de computacion antes de emitir la decision, y una temperatura aprendida por prompt que ajusta la distribucion de probabilidad sobre las opciones. El truncado central de contextos permite manejar entradas de 2048 tokens o mas sin perder informacion relevante de los extremos.

El entrenamiento parte del modelo base p-hoep/jevma-4-E2B-it-L25-v2, afinado sobre el corpus SargeDev/jev-distill-corpus-v3 en un esquema de destilacion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles. La innovacion destacable es el enfoque "System 1": decision en un solo paso con calibracion explicita (ECE y Brier score) y soporte de un numero ilimitado de opciones de eleccion.

## Capacidades

- Decision entre alternativas: dado un contexto y una lista de opciones, devuelve la opcion elegida con puntuacion de confianza calibrada.
- Salida con esquema estricto: validacion de esquema del 100% en las 231 tareas publicas de JevBench.
- Calibracion de probabilidades: reporta ECE y Brier score, adecuada para umbrales de decision automatizados.
- Soporte de contextos largos mediante truncado central (2048+ tokens).
- Numero ilimitado de opciones de eleccion por prompt.
- Temperatura aprendida por prompt para ajuste fino de la confianza.
- Idioma: unicamente ingles.
- No orientado a generacion de texto libre, razonamiento multi-paso, codigo ni vision.

## Casos de uso

- Enrutamiento de incidencias en operaciones: dado un contexto de alerta (por ejemplo, CPU al 100% en una replica) y una lista de acciones posibles, el modelo elige la accion recomendada con confianza calibrada, como muestra el ejemplo de la model card.
- Triaje automatizado en atencion al cliente: clasificar una consulta entrante en una de N categorias de cola o departamento, usando la puntuacion de confianza para derivar casos ambiguos a revision humana.
- Seleccion de respuesta en pipelines de agentes: actuar como "System 1" que elige entre varias acciones candidatas propuestas por un planificador, reduciendo la latencia de decision frente a un LLM generativo.
- Moderacion y clasificacion de contenido: elegir entre etiquetas de politica predefinidas con umbral de confianza calibrado (ECE bajo en el split easy).
- Decisiones de negocio acotadas: seleccionar entre alternativas de pricing, priorizacion de tickets o asignacion de recursos a partir de un contexto textual.
- Sistemas de recomendacion con opciones cerradas: elegir el siguiente mejor item o accion de un conjunto candidato con probabilidad asociada.
- Control de calidad en produccion: validar decisiones con esquema estricto y latencia de decenas de milisegundos en GPU, apto para servicios sincronos.

## Benchmarks y rendimiento

Resultados oficiales de JevBench (231 tareas publicas) en RTX 5090 con el endpoint `/v1/systemone`:

| Split | Precision | ECE (menor mejor) | Brier (menor mejor) | Parafraseo | Latencia p50 | Latencia p95 |
|---|---|---|---|---|---|---|
| easy (48) | 100,00% | 0,0201 | 0,0077 | no disponible | 75,0 ms | 76,0 ms |
| original (72) | 83,33% | 0,0517 | 0,2382 | 83,3% | 74,9 ms | 76,0 ms |
| hard (111) | 45,05% | 0,1839 | 0,7218 | no disponible | 79,3 ms | 102,9 ms |

Comparativa dentro de la familia L25-v2:

| Variante | Hardware | Disco (GB) | easy Acc | original Acc | hard Acc | original p50/p95 |
|---|---|---|---|---|---|---|
| v2 (completo) | RTX 5090 | 6,28 | 100,00% | 84,72% | 45,95% | 17,1 / 17,5 ms |
| MLX-4bit | Apple Silicon | 1,78 | 100,00% | 80,56% | 46,85% | 395,2 / 4035,6 ms |
| ONNX-Q4 | RTX 5090 (ORT CPU) | 2,02 | 100,00% | 81,94% | 47,75% | 353,8 / 444,1 ms |
| MLX-6bit | Apple Silicon | 2,55 | 100,00% | 86,11% | 43,24% | 380,4 / 4000,6 ms |
| MLX-8bit | Apple Silicon | 3,32 | 100,00% | 83,33% | 44,14% | 340,4 / 2866,1 ms |
| 8bit (esta) | RTX 5090 | 5,06 | 100,00% | 83,33% | 45,05% | 74,9 / 76,0 ms |
| 4bit | RTX 5090 | 4,51 | 100,00% | 75,00% | 40,54% | 27,8 / 28,4 ms |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para los pesos en INT8 mas overhead de activaciones y la cabeza en float32.
- GPU recomendada: RTX 5090 (hardware de referencia con latencias reportadas); cualquier GPU CUDA con al menos 6-8 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070).
- Despliegue: PyTorch con bitsandbytes; el autor ofrece el paquete `jevmma` (nota: la model card muestra `from jevmma import Jevmma`) y un endpoint `/v1/systemone`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia: p50 de 74,9 ms y p95 de 76,0 ms en el split original sobre RTX 5090. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-8bit | 3,30 B | 2048+ | Decision System 1 calibrada | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2 (completo) | 3,30 B | 2048+ | Decision System 1 calibrada | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2-MLX-8bit | 3,30 B | 2048+ | Decision System 1, Apple Silicon | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2-ONNX-Q4 | 3,30 B | 2048+ | Decision System 1, ONNX CPU | Apache 2.0 | Hugging Face |

No se dispone de comparacion con modelos de clasificacion o decision de otros autores en la informacion proporcionada; los unicos comparables documentados son las variantes de la propia familia Jevma.

## Limitaciones y advertencias

- Modelo especializado en decision entre opciones cerradas; no es un modelo generativo de proposito general.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Precision limitada en tareas dificiles: 45,05% en el split hard de JevBench.
- La calibracion se degrada en tareas dificiles (ECE 0,1839 y Brier 0,7218), lo que exige umbrales conservadores en produccion.
- La cuantizacion a 8 bits reduce la precision en el split original (83,33% frente a 84,72% del modelo completo) y multiplica por cuatro la latencia p50 (74,9 ms frente a 17,1 ms).
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de una cabeza de decision, el riesgo se manifiesta como eleccion erronea con confianza alta.
- El paquete de inferencia `jevmma` y el endpoint `/v1/systemone` son especificos del autor; no hay integracion documentada con ecosistemas estandar.
- Uso comercial permitido por Apache 2.0, pero se recomienda verificar la procedencia del corpus de destilacion SargeDev/jev-distill-corpus-v3.
- Modelo con solo 42 descargas y sin likes en el momento de la consulta; ecosistema y validacion externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-8bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante MLX 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-8bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4
- Variante 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-4bit
- Repositorio de codigo, notebooks y exportadores: https://github.com/P-Hoep/Jevma-2b
- JevBench: https://huggingface.co/fstandhartinger/jevbench
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
