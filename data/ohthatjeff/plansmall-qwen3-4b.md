# ohthatjeff/plansmall-qwen3-4b

## Resumen

PlanSmall es un modelo de 4B parámetros derivado de Qwen/Qwen3-4B-Instruct-2507, ajustado por ohthatjeff (equipo liderado por Kushaan Naskar) para planificación de tareas robóticas de sobremesa. Dada una descripción textual de una escena y una instrucción en lenguaje natural, el modelo genera un plan JSON con primitivas de robot (`move_to`, `open`, `close`, `grasp`, `place`, `push`) que un simulador simbólico puede verificar.

El modelo se entrenó en dos fases: un SFT con LoRA (r=64) sobre 5.000 escenas con planes óptimos generados por un planificador A*, seguido de 26 rondas de GRPO offline con Halo, con recompensa basada en éxito del simulador, acciones extra, acciones ilegales y parseabilidad. Es relevante porque demuestra que un modelo de 4B puede superar ampliamente a su base en una tarea estructurada de planificación (0,876 frente a 0,241 de éxito en test) mediante RL con verificación simbólica.

El checkpoint es un merge completo en bf16, no un adaptador, y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4B (según el modelo base Qwen3-4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint mergeado en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y conserva su arquitectura transformer. El entrenamiento consta de dos etapas. La primera es un SFT con LoRA de rango 64 sobre 5.000 escenas (2.000 fáciles, 3.000 medias) con planes óptimos del planificador A* del simulador; 1.684 de esas escenas incluían instrucciones parafraseadas por llama-3.3-70b-instruct, retenidas solo cuando qwen-2.5-72b-instruct recuperaba el mismo objetivo. Se añadieron 500 filas de instrucciones generales de allenai/tulu-3-sft-personas-instruction-following, con 2 épocas y semilla 0. Una ablación sin las filas parafraseadas obtuvo un éxito SFT similar (0,568 frente a 0,546, una ejecución cada una).

La segunda etapa es GRPO offline iterado con Halo: en cada ronda se muestrean 8 planes para cada una de 256 escenas nuevas, se puntúan con el simulador y se entrena un LoRA nuevo con KL respecto a la política de esa ronda, que luego se mergea. Se realizaron 26 rondas sobre un currículo fácil, medio y difícil, con las últimas 12 centradas en escenas difíciles. La recompensa combina éxito, penalización por acciones extra (-0,15, elevada a -0,3 en las últimas 4 rondas), acciones ilegales (-0,5), planes no parseables (-1,0) y la puntuación de política de White Circle (-0,25 × (1 - score)).

## Capacidades

- Generación de planes robóticos en JSON con seis primitivas: `move_to`, `open`, `close`, `grasp`, `place`, `push`.
- Planificación multi-paso verificable por un simulador simbólico.
- Interpretación de instrucciones en lenguaje natural sobre escenas de sobremesa descritas en texto.
- Generación de texto general (capacidad heredada del modelo base, con cambios medidos en MMLU, GSM8K e IFEval).
- No dispone de tool calling, visión, audio ni modo de razonamiento explícito documentados.
- Capacidades multilingües no documentadas.

## Casos de uso

- Planificación de tareas en simulación robótica: el modelo recibe `Scene.to_prompt()` y devuelve un plan JSON que el simulador `tabletop_sim` valida antes de ejecutarlo; encaja porque el entrenamiento con GRPO optimizó directamente la legalidad y el éxito frente a ese verificador.
- Generación de datos de entrenamiento para robótica: al muestrear varios planes por escena y filtrar los legales, se obtienen trayectorias etiquetadas para entrenar políticas o modelos posteriores.
- Evaluación de planificadores simbólicos: sirve como baseline neuronal frente al planificador A* en escenas procedurales, con métricas de éxito, tasa de ilegales y acciones por plan.
- Investigación en RL con verificación simbólica: el pipeline SFT + GRPO offline con recompensa programática es reproducible con los scripts y configs publicados, útil para estudiar cómo escala el RL en modelos pequeños.
- Selección de planes por muestreo: muestrear 3 planes y ejecutar el primero legal eleva el éxito en test de 0,877 a 0,900 y en heldout de 0,634 a 0,696, lo que permite integrarlo en un bucle de control con verificación previa.
- Asistente de instrucciones de manipulación en entornos domésticos simulados: traduce órdenes como abrir un cajón y colocar un cubo dentro en secuencias de primitivas ejecutables por un robot de sobremesa.

## Benchmarks y rendimiento

Conjunto de test fijo: 2.000 escenas generadas proceduralmente (500 fáciles, 500 medias, 500 difíciles, 500 heldout), 3 semillas de muestreo, temperatura 0,7, top_p 0,95. Heldout usa pares color-tipo de objeto y plantillas de instrucción nunca vistas en entrenamiento.

| Modelo | Éxito | Difícil | Heldout | Tasa de ilegales | Acciones / óptimo | Tokens por plan | Tasa de parseo |
|---|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 0,241 | 0,006 | 0,008 | 0,650 | 2,006 | 135,9 | 0,991 |
| SFT only | 0,546 | 0,341 | 0,161 | 0,398 | 1,047 | 76,6 | 0,998 |
| PlanSmall (este modelo) | 0,876 | 0,882 | 0,639 | 0,084 | 1,097 | 87,5 | 1,000 |

En 2.000 escenas nuevas (semillas desde 2.000.000): base 0,233, SFT 0,546, PlanSmall 0,885 de éxito (heldout 0,693). En capacidades generales: IFEval prompt-level strict accuracy baja de 0,828 (base) a 0,745 (PlanSmall); MMLU sube de 0,619 a 0,692 y GSM8K strict de 0,729 a 0,866.

## Requisitos de hardware

- VRAM estimada: el checkpoint se publica en bf16; para un modelo de 4B, la inferencia en bf16 requiere aproximadamente 8-9 GB de VRAM (pesos más overhead de contexto), aunque el dato exacto no está documentado en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 12-16 GB para bf16 (RTX 4090, A100, H100); cuantizaciones GGUF no están publicadas por el autor, aunque podrían generarse con llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más en bf16 (por ejemplo RTX 4080/4090); en tarjetas de 8-12 GB requeriría cuantización, no disponible oficialmente.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags; no se documentan recetas para vLLM, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlanSmall (este modelo) | 4B | no disponible | 0,876 | Apache 2.0 | Hugging Face, safetensors bf16 |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 0,241 | Apache 2.0 | Hugging Face |
| SFT only (ablación del autor) | 4B | no disponible | 0,546 | Apache 2.0 | no publicado como checkpoint independiente |

No se dispone de datos de otros planificadores robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre el dominio simbólico de `tabletop_sim`: 4 regiones, cubos, cilindros, cuencos y cajones, y seis primitivas. No se ha probado en robots reales ni en otros dominios de planificación.
- Los planes son aproximadamente un 10% más largos que el óptimo en escenas resueltas; el modelo usa a menudo `grasp` y `place` donde bastaría un `push`.
- El éxito en heldout es 0,639. Los análisis de sondas indican que las plantillas de instrucción no vistas cuestan unos 0,14 de éxito (una plantilla sola cae a 0,41), los pares color-tipo no vistos unos 0,02 y las escenas de 11-12 objetos frente a 8-10 unos 0,14 (acciones ilegales, sobre todo agarrar un objeto que tiene otro encima).
- El seguimiento de instrucciones generales empeora respecto al base: IFEval prompt-level strict accuracy baja de 0,828 a 0,745.
- Riesgo de alucinación en planes: la tasa de parseo es 1,000, pero la tasa de acciones ilegales es 0,084, por lo que conviene verificar cada plan contra la escena antes de ejecutarlo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 impone sus propios términos que deben revisarse.
- El tamaño del repositorio (24,1 GB) es mayor de lo esperable para un 4B en bf16, lo que sugiere ficheros adicionales; conviene comprobar el contenido antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ohthatjeff/plansmall-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/ohthatjeff/plansmall-data
- Demo y writeup: https://huggingface.co/spaces/ohthatjeff/plansmall
- Código, receta y evaluación: https://github.com/Kushaan-N/halo/tree/work/plansmall
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
