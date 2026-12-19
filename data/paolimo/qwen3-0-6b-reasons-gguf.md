# paolimo/Qwen3-0.6B-reasons-GGUF

## Resumen

Qwen3-0.6B-reasons-GGUF es un repositorio de dos ajustes finos (fine-tunes) del modelo base Qwen/Qwen3-0.6B, publicados por el usuario paolimo en Hugging Face. El modelo está pensado como componente de clasificación de texto para un videojuego educativo llamado *Undergrowth*, desarrollado en el marco de un curso de E-Health de la Politecnico di Milano. Su función no es generar texto libre, sino asignar una única etiqueta cerrada a una frase escrita por el jugador, restringiendo la salida mediante una gramática GBNF y el prompt del juego.

El repositorio incluye dos variantes cuantizadas a Q4_K_M en formato GGUF: la versión actual (`advice-reasons`), que clasifica el motivo por el que un jugador recomienda un remedio a un paciente, y una versión anterior (`reasons`), que clasifica el motivo por el que se elige una seta. Ambos modelos se entrenaron con datos sintéticos generados por un modelo abierto de mayor tamaño en inglés e italiano, y se ajustaron completamente durante 2 épocas sobre una GPU T4.

La relevancia de este modelo es acotada pero clara: demuestra un patrón de uso de LLM pequeños (0.6B parámetros) como clasificadores deterministas con salida restringida por gramática, lo que permite desplegarlos en entornos con recursos muy limitados y con comportamiento predecible, algo útil en juegos educativos, sistemas de etiquetado y pipelines de clasificación cerrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B, no se detalla en la model card) |
| Parametros totales | 0.6B (según el nombre del modelo base; alcance sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en), italiano (it) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py` de llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer de 0.6B parámetros. La model card no describe innovaciones arquitectónicas propias: se trata de un ajuste fino completo (fully fine-tuned) durante 2 épocas, con batch size 16 y learning rate 2e-5, realizado sobre una GPU NVIDIA T4. Posteriormente, los pesos se convirtieron a GGUF con `convert_hf_to_gguf.py` de llama.cpp y se cuantizaron a Q4_K_M.

Los datos de entrenamiento son sintéticos, generados por un modelo abierto de mayor tamaño, en inglés e italiano. La variante `advice-reasons` usó 4.757 razones de jugador para 10 etiquetas (`onlyrepeated`, `nobodytested`, `nothingcompared`, `everyonesays`, `sourceknown`, `testedonothers`, `comparedfairly`, `testedonalike`, `failuresonly`, `unclear`). La variante `reasons` usó 2.818 razones para 6 etiquetas (`soilread`, `scrollread`, `rootchecked`, `itwasbig`, `iwastold`, `unclear`). No se menciona RLHF, DPO ni técnicas de alineación adicionales. La innovación técnica destacable es el uso de una gramática GBNF que restringe la decodificación a las etiquetas permitidas, garantizando salidas válidas.

## Capacidades

- Clasificación de texto en etiqueta única (single-label) sobre un conjunto cerrado de categorías.
- Salida restringida mediante gramática GBNF, lo que evita generación de texto libre y reduce el riesgo de respuestas fuera de formato.
- Comprensión de frases en inglés e italiano.
- Modo conversacional declarado en los tags del repositorio, aunque la función descrita es de clasificación.
- Capacidad de abstención implícita mediante la etiqueta `unclear` cuando la frase es vaga o fuera de tema (según la evaluación de la variante `advice-reasons`).
- No se declaran capacidades de razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Clasificación de motivos en juegos educativos: el modelo asigna una etiqueta cerrada a la razón escrita por el jugador, integrándose en el bucle de diálogo del juego con la gramática GBNF para garantizar salidas válidas.
- Evaluación formativa en cursos de salud: permite categorizar las justificaciones de los estudiantes sobre por qué recomiendan o descartan un remedio, con etiquetas como `nobodytested` o `comparedfairly`.
- Etiquetado de razones en encuestas abiertas: útil para procesar respuestas cortas en inglés o italiano y mapearlas a un conjunto fijo de categorías predefinidas.
- Componente de moderación o enrutado en aplicaciones con recursos limitados: al ser un modelo de 0.6B en Q4_K_M, puede ejecutarse en CPU o GPU de gama baja para clasificar entradas antes de pasarlas a un modelo mayor.
- Clasificación de justificaciones en dominios cerrados: cualquier tarea donde las categorías estén predefinidas y se requiera una salida determinista y verificable.
- Prototipado rápido de clasificadores con datos sintéticos: el patrón de generar datos con un modelo mayor y ajustar un modelo pequeño es reutilizable para nuevas taxonomías.
- Despliegue local en entornos sin conexión: el formato GGUF y el tamaño reducido permiten ejecución con llama.cpp en equipos personales.

## Benchmarks y rendimiento

La model card reporta métricas de evaluación propias, no benchmarks estándar:

| Variante | Conjunto de evaluación | Resultado |
|---|---|---|
| `advice-reasons` | Conjunto de control de 100 casos | 99% |
| `advice-reasons` | Tres conjuntos de 60 casos de frases no vistas | 93.3%, 93.3% y 98.3% |
| `reasons` | Conjunto de gating de 65 casos | 98.5% |
| `reasons` | Conjunto held-out de 50 casos | 100% |
| `reasons` (base Qwen3-0.6B sin ajustar) | Conjunto de gating de 65 casos | 61.5% |
| `reasons` (base Qwen3-0.6B sin ajustar) | Conjunto held-out de 50 casos | 56% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0.8 GB en total, por lo que cada archivo GGUF Q4_K_M de un modelo de 0.6B debería situarse en torno a unos cientos de MB; no se proporciona una cifra exacta en la model card.
- GPU recomendadas: el ajuste fino se realizó en una NVIDIA T4, lo que indica que el entrenamiento cabe en GPUs de gama media con 16 GB. Para inferencia, cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, así como en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y otros runners compatibles con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-reasons-GGUF | 0.6B | No disponible | 93.3-100% en conjuntos propios cerrados | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-0.6B (base) | 0.6B | No disponible | 56-61.5% en los mismos conjuntos de la variante `reasons` | Apache-2.0 | Hugging Face |
| Qwen3-1.7B | 1.7B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Llama 3.2 1B | 1B | No disponible | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face |

La comparativa se limita al modelo base y a alternativas de tamaño similar; no hay datos de benchmarks cruzados en la información disponible.

## Limitaciones y advertencias

- El modelo es un componente de juego: no juzga afirmaciones de salud ni ofrece consejo médico, según advierte explícitamente la model card.
- Debilidad conocida: las formas indirectas de expresar que solo se contaron los fallos (`failuresonly`) se clasifican peor.
- Riesgo de alucinación reducido por la gramática GBNF, pero la etiqueta asignada puede ser incorrecta en frases ambiguas o fuera de dominio.
- El modelo está ajustado para dos taxonomías concretas y no generaliza a otras tareas de clasificación sin reentrenamiento.
- Idiomas limitados a inglés e italiano; no se declara soporte para castellano.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B impone sus propios términos que conviene revisar.
- Los datos de entrenamiento son sintéticos, generados por otro modelo, lo que puede introducir sesgos del generador.
- El alcance de parámetros está sin verificar y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se proporcionan datos de contexto máximo, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paolimo/Qwen3-0.6B-reasons-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
