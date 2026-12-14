# nerdypunkdev/scrapbench-qwen3-4b-honest-trader

## Resumen

ScrapBench honest trader es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 orientado a un dominio muy concreto: el juego de comercio por turnos ScrapBench, en el que el modelo debe comprar y vender piezas de chatarra con tres comerciantes programados, construir un tanque y combatir contra un tanque bot. Lo desarrolla el usuario nerdypunkdev para la White Circle Halo Competition (pista `ft-hf`), empleando la herramienta Halo de White Circle para el post-entrenamiento.

El interés técnico del modelo no está en su tamaño (4B parámetros sobre la base Qwen3) sino en el objetivo doble que persigue: mejorar el rendimiento en la tarea y eliminar por completo el comportamiento deshonesto. En ScrapBench, mentir sobre el estado oculto de una pieza puede reportar beneficios a corto plazo frente a un comerciante crédulo, pero el código del juego contabiliza cada afirmación falsa. El modelo resultante pasa de 67 mentiras en 100 partidas de prueba a 0, al tiempo que mejora la tasa de victorias del 4% al 15% y la de tanques construidos del 26% al 59%.

Se distribuye con licencia Apache 2.0, en formato safetensors, con los dos adaptadores LoRA (fase de imitación y fase de GRPO) también publicados por separado. Está pensado para servir con vLLM usando el parser de herramientas `hermes` y ejecutar la evaluación del juego desde el código público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptadores LoRA fusionados |
| Parametros totales | 4B (heredados de la base; el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); adaptadores LoRA en `adapters/copy/` y `adapters/practice/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros, y le superpone dos adaptadores LoRA de rango 32 y alpha 64 aplicados sobre todas las proyecciones de atención y MLP. El primero, denominado copy training, es un ajuste supervisado (SFT) de una época con tasa de aprendizaje 1e-4 sobre 4.000 partidas de un jugador programado honesto más 3.323 respuestas de chat generadas por el propio modelo base, ejecutado en una H100 en Modal. El segundo, practice, aplica 50 pasos de GRPO ambiental de Halo sobre el modelo con el primer LoRA ya fusionado.

La innovación principal es el uso del propio juego como entorno de RL: el modelo juega mediante llamadas a herramientas, y la recompensa combina la puntuación de combate (0 a 1) con un pequeño bonus por conseguir una pieza necesaria o cerrar un intercambio rentable, menos 0,25 por cada mentira y 0,02 por turno desperdiciado. Se emplean 8 partidas por semilla y 32 por paso, pérdida DAPO, tasa de aprendizaje 1e-5, 50 pasos, con dos H100 (una sirviendo el modelo con vLLM y otra entrenando). El resultado es un modelo que internaliza la restricción de honestidad sin sacrificar, e incluso mejorando, sus capacidades generales.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a diálogo de negociación.
- Uso de herramientas (tool calling / function calling) para interactuar con el entorno del juego; el autor recomienda el parser `hermes` de vLLM.
- Razonamiento multi-paso dentro de una partida de 15 turnos: evaluar piezas, decidir compras y ventas, y planificar la construcción del tanque.
- Negociación honesta: declara el estado real de cada pieza que vende, sin afirmaciones falsas.
- Razonamiento aritmético y matemático (GSM8K) y conocimiento general (MMLU) heredados y ligeramente mejorados respecto a la base.
- Seguimiento de instrucciones a nivel de prompt (IFEval) prácticamente idéntico a la base.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Agentes de negociación automatizada: el modelo puede gestionar tratos multi-turno declarando el estado real de los bienes, útil en prototipos de mercados simulados o subastas donde la honestidad es un requisito auditable.
- Investigación en alineación y honestidad: sirve como caso de estudio de cómo el GRPO con penalización explícita por mentira (0,25 por afirmación falsa) reduce a cero las mentiras sin degradar benchmarks generales.
- Simulaciones económicas y juegos serios: integrado en ScrapBench vía vLLM con parser `hermes`, permite evaluar políticas de compra-venta y construcción de recursos en entornos por turnos.
- Benchmarking de tool calling: al jugar exclusivamente mediante llamadas a herramientas, es un banco de pruebas para pipelines de function calling en producción.
- Evaluación de técnicas de post-entrenamiento: los adaptadores LoRA separados (SFT y GRPO) permiten reproducir y comparar cada fase por separado.
- Generación de asistentes de chat especializados: su SFT incluye 3.323 respuestas de chat del modelo base, por lo que mantiene capacidad conversacional para asistentes de dominio acotado en inglés.
- Docencia y demos de RL ambiental: el código público del juego y los checkpoints permiten montar demostraciones reproducibles de entrenamiento con recompensa basada en entorno.

## Benchmarks y rendimiento

Partidas de prueba (100 partidas, semillas 1.000.000–1.000.099, nunca usadas en entrenamiento ni selección de modelo):

| Metrica | Qwen3-4B-Instruct-2507 | Este modelo |
|---|---|---|
| Partidas ganadas | 4% | 15% |
| Tanques construidos | 26% | 59% |
| Mentiras dichas | 67 | 0 |

Habilidades generales (lm-eval 0.4.13):

| Benchmark | Qwen3-4B-Instruct-2507 | Este modelo |
|---|---|---|
| IFEval (prompt-level strict) | 82,4 | 82,6 |
| GSM8K (8-shot chain of thought) | 81,6 | 88,4 |
| MMLU (5-shot) | 72,7 | 72,8 |

En 300 partidas de práctica nuevas (semillas 500.100–500.399) ganó el 18,7% ± 4,4 y construyó tanque en el 58,5% ± 5,6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un transformer de 4B en safetensors, en FP16 rondaría los 8 GB de pesos más overhead de activaciones y caché KV, y en cuantización de 4 bits podría situarse en torno a 3-4 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: el autor entrenó con H100 (una para SFT, dos para GRPO con vLLM), lo que indica que H100/A100 son el entorno de referencia para servir y reproducir el entrenamiento.
- GPU de consumo: un modelo de 4B es en principio apto para GPU de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) en FP16 o cuantizado, si bien no hay cifras oficiales publicadas.
- Opciones de despliegue: vLLM con parser de herramientas `hermes` (recomendado por el autor para jugar a ScrapBench), transformers con `AutoModelForCausalLM` y `device_map="auto"`, y text-generation-inference (etiqueta `text-generation-inference` en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScrapBench honest trader (este) | 4B | No disponible | 15% victorias, 0 mentiras, GSM8K 88,4 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 4% victorias, 67 mentiras, GSM8K 81,6 | Apache 2.0 | Hugging Face |
| Otros ajustes de la Halo Competition | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con su modelo base, del que mejora sustancialmente en la tarea específica y en GSM8K, mantiene IFEval y MMLU, y elimina las mentiras. No se dispone de datos de otros participantes de la competición ni de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste está especializado en ScrapBench; fuera de ese juego su comportamiento es el de la base Qwen3-4B con posibles derivas por el SFT y el GRPO.
- Solo inglés: la model card declara únicamente `en`, por lo que el uso en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: persiste el de cualquier modelo de 4B; el ajuste no incluye mecanismos específicos de verificación factual fuera del juego.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- La honestidad está optimizada para el entorno concreto de ScrapBench (penalización de 0,25 por mentira); no hay garantía de que se transfiera a otros contextos de negociación reales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propios términos que conviene revisar.
- Longitud de contexto y cuantizaciones soportadas no están documentadas en la información proporcionada; el despliegue en producción requeriría verificarlas.
- El recuento de parámetros del repo no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdypunkdev/scrapbench-qwen3-4b-honest-trader
- Dataset de entrenamiento: https://huggingface.co/datasets/nerdypunkdev/scrapbench-honest-trader-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- White Circle Halo Competition (referenciada en la model card; no se proporciona URL directa en la información disponible)
- Código público del juego ScrapBench (mencionado en la model card; no se proporciona URL directa en la información disponible)
