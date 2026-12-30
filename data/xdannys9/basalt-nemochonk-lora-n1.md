# xdannys9/basalt-nemochonk-lora-n1

## Resumen

`xdannys9/basalt-nemochonk-lora-n1` es un adaptador LoRA independiente en BF16 de 4,02 MiB, publicado por el usuario xdannys9, que se monta sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Su objetivo es mejorar el razonamiento algorítmico y la generación de código del modelo base, reduciendo de forma drástica los tokens de pensamiento empleados, sin degradar las tareas rutinarias ni el uso nativo de herramientas. Está diseñado específicamente para el runtime Basalt `#4231`, con soporte de caché KV FP8 de 1M tokens y decodificación especulativa MTP congelada (`--spec 4`) sobre una única RTX 5090.

El adaptador se entrenó con rollouts on-policy verificados del propio modelo base, sin trazas de modelos externos más débiles, usando una pérdida de KL forward segmentada de 2026 y un anclaje de similitud coseno sobre los estados ocultos MTP posteriores a la normalización de salida. La model card reporta mejoras notables en tareas algorítmicas difíciles y de concurrencia (SSI), pasando de un 28,6 % a un 78,6 % de aciertos, con una reducción del 90 % en tokens de pensamiento en los casos difíciles. Es relevante ahora porque demuestra que un adaptador de apenas 4 MiB puede corregir patrones de truncamiento y de espirales de repetición en modelos de razonamiento grandes sin sacrificar la fidelidad del modelo base.

La información disponible procede casi exclusivamente de la model card del autor; no hay descargas ni likes registrados, y el repositorio se creó el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA / rsLoRA heterogéneo (PEFT) sobre transformer MoE `NemoChonk-Nano-95B-A7B-Preview` |
| Parametros totales | 2.070.528 parámetros del adaptador (80 tensores BF16); el modelo base tiene 95B totales |
| Parametros activos | A7B en el modelo base (7B activos); no aplica al adaptador |
| Longitud de contexto | No disponible en el adaptador; el runtime Basalt declara caché KV FP8 de 1M tokens para el modelo base |
| Tipos de cuantizacion | BF16 en los pesos del adaptador; cuantizaciones del modelo base no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), BF16; 2,0 GB de tamaño de repo |

## Arquitectura y entrenamiento

El adaptador aplica rsLoRA sobre 40 proyecciones tardías: capas `NeMo` 34..43 y capas `Basalt` 29..39, lo que suma 80 tensores BF16 con 2.070.528 parámetros y 4.141.056 bytes en bruto. La configuración es heterogénea: 35 de los 40 sitios usan rango `r=8` y se ejecutan en kernels CUDA fusionados de un solo lanzamiento, mientras que los 5 sitios `routed_expert_up_proj` (LatUp) de la capa MoE emplean `r=16`. El coste de banco en Basalt C++ (`read_peft.cpp`) es de 4.215.296 bytes (4,02 MiB), con `place_count=40`, `max_rank=16` y `total_factors=80`.

El entrenamiento se realizó íntegramente con rollouts on-policy del propio `NemoChonk-Nano-95B`, verificados contra un conjunto de test oculto y generados mediante autoelicitación con forzado de presupuesto en fronteras de frase escalonadas. Se cubrieron 22 familias de primera parte bajo licencia Apache-2.0: algoritmia, concurrencia y serializabilidad (SSI), código rutinario y batching nativo de herramientas en paralelo. La función de pérdida combina una KL forward segmentada con pesos 0,01 / 0,06 / 0,02 y un anclaje coseno de 0,06 sobre los estados ocultos MTP posteriores a la normalización de salida. No se utilizaron trazas de modelos débiles externos.

## Capacidades

- Generación de código en rutinas de programación general, con tasa de acierto del 100 % en el conjunto de evaluación rutinario (12/12).
- Razonamiento algorítmico y de concurrencia, incluyendo mediadas deslizantes, conectividad dinámica, linealizabilidad de colas y detección de pivotes peligrosos en SSI.
- Batching nativo de herramientas en paralelo, con tasa de acierto del 100 % en el conjunto de evaluación.
- Modo de pensamiento reducido y controlado: elimina por completo los truncamientos de etiquetas think sin cerrar (de 3 a 0) y reduce los tokens de pensamiento un 70 % en tareas rutinarias y un 90,2 % en tareas difíciles.
- Compatibilidad con decodificación especulativa MTP `--spec 4` del runtime Basalt, con similitud coseno post-normalización de 0,9785.
- Despliegue independiente como adaptador único; se recomienda no montarlo junto a `rdsm` o `nemochonk-concise` en el mismo banco para evitar degradación de rango.
- No se documentan capacidades multimodales, de audio ni multilingües específicas del adaptador.

## Casos de uso

- Resolución de problemas algorítmicos en entornos de evaluación: el adaptador eleva la tasa de acierto en tareas difíciles de algoritmia y SSI del 28,6 % al 78,6 %, lo que lo hace adecuado para pipelines de generación de soluciones verificadas automáticamente.
- Asistentes de programación con presupuesto de tokens ajustado: al reducir un 52,3 % los tokens de salida medios y un 90,2 % los tokens de pensamiento en casos difíciles, permite servir más peticiones por GPU y reducir costes de inferencia.
- Automatización de agentes con llamadas a herramientas en paralelo: mantiene el 100 % de acierto en batching nativo de herramientas, por lo que es apto para flujos multi-paso que invocan varias APIs simultáneamente.
- Despliegue en hardware de consumo: al ocupar solo 4,02 MiB el adaptador, puede montarse sobre el modelo base cuantizado en una única RTX 5090 con el runtime Basalt, sin necesidad de GPUs de centro de datos.
- Generación de código en producción con decodificación especulativa: la similitud coseno de 0,9785 con los estados MTP permite usar `--spec 4` sin pérdida apreciable de calidad (acuerdo top-1 del 99,88 %), acelerando la inferencia.
- Control de divagación en razonamiento largo: la eliminación de truncamientos de etiquetas think sin cerrar y de espirales de repetición lo hace útil en sistemas donde los bucles de pensamiento infinitos rompen el servicio.
- Evaluación comparativa de adaptadores LoRA: con digests SHA-256 verificables y métricas detalladas por prompt, sirve como caso de referencia para reproducir experimentos de ajuste fino con rsLoRA sobre modelos MoE.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 64 filas de validación congeladas y 12 canarios de ejecución no forzados (límite de 1.536 tokens, decodificación greedy, `reasoning_effort=low`):

| Metrica | NemoChonk-Nano-95B base | W2-E R4 (scale=1.00) | Delta |
|---|---:|---:|---:|
| Tasa de acierto global en código | 61,5 % (16/26) | 88,5 % (23/26) | +26,9 pp |
| Algoritmia difícil y SSI | 4/14 (28,6 %) | 11/14 (78,6 %) | 2,75x |
| Código rutinario | 12/12 (100 %) | 12/12 (100 %) | 0 regresiones |
| Batching nativo de herramientas | 100 % | 100 % | 0 regresiones |
| Truncamientos de etiquetas think sin cerrar | 3 | 0 | -100 % |
| Espirales de repetición | 0 | 0 | 0 |
| Mediana de tokens de pensamiento (rutina) | 123 | 37 | -70,0 % |
| Mediana de tokens de pensamiento (difícil) | 1.535 | 151 | -90,2 % |
| Tokens de salida medios (12 prompts) | 524,1 (6.289 en total) | 250,0 (3.000 en total) | -52,3 % |
| Similitud coseno MTP post-normalización | 1,0000 | 0,9785 | Apto para `--spec 4` |
| Acuerdo top-1 de respuesta | 100,0 % | 99,88 % | Prácticamente sin pérdida |

Con `scale=0.85` el adaptador resuelve además `dynamic_connectivity` (3/3 en 255 tokens de pensamiento y 973 de generación), con coseno post-normalización de 0,9839 y un 27,4 % menos de tokens medios (10/14 en difíciles). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 4,02 MiB en BF16 (4.215.296 bytes en el banco de Basalt), por lo que los requisitos reales vienen del modelo base `NemoChonk-Nano-95B-A7B-Preview`.
- Escenario soportado oficialmente: una única RTX 5090 con el runtime Basalt `#4231`, caché KV FP8 de 1M tokens y `--spec 4` de decodificación especulativa MTP congelada.
- VRAM estimada para el modelo base: no disponible (95B totales y 7B activos; requiere cuantización o reparto de pesos para caber en GPU de consumo).
- GPU recomendadas: no disponibles específicamente para el adaptador; la model card solo documenta la RTX 5090.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el formato es PEFT safetensors y el runtime de referencia es Basalt C++.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B base | 95B totales / 7B activos | 1M FP8 KV en Basalt | 61,5 % global en código; 28,6 % en difícil/SSI | no disponible | Base sobre el que se monta el adaptador |
| basalt-nemochonk-lora-n1 (este) | 2,07M en adaptador; 95B/7B en base | Heredado del base | 88,5 % global; 78,6 % en difícil/SSI | Apache-2.0 | Hugging Face, 0 descargas |
| `rdsm` y `nemochonk-concise` | adaptadores sobre el mismo base | Heredado del base | No disponible | No disponible | Mencionados en la model card como adaptadores previos |

No hay datos suficientes para comparar con otros adaptadores LoRA o modelos de razonamiento de la misma categoría.

## Limitaciones y advertencias

- No hay idiomas declarados ni evaluación multilingüe; el adaptador se entrenó sobre familias de tareas verificadas en inglés y código, por lo que el comportamiento en castellano no está documentado.
- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinación: no evaluado de forma independiente; la evaluación del autor se centra en código, algoritmia y herramientas, no en respuestas factuales.
- El adaptador debe montarse de forma independiente; co-montarlo con `rdsm` o `nemochonk-concise` en el mismo banco provoca degradación de rango en Basalt.
- El rendimiento reportado se ha medido con límite de 1.536 tokens y `reasoning_effort=low`; con presupuestos mayores o en tareas fuera de las 22 familias de entrenamiento la mejora no está garantizada.
- El ajuste `scale=0.85` mejora una tarea adicional pero reduce ligeramente el score de coseno MTP; debe probarse como alias separado del mismo directorio.
- Los números de `Overall Code Pass Rate` (88,5 %) y similar se refieren a un conjunto pequeño (26 filas), por lo que la varianza es alta.
- Licencia Apache-2.0 en el adaptador; los términos del modelo base `NemoChonk-Nano-95B-A7B-Preview` no están documentados en la información disponible.
- Repositorio sin descargas ni interacciones registradas; no hay validación comunitaria del resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xdannys9/basalt-nemochonk-lora-n1
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Commit fuente de verificación: `xdannys9/basalt-nemochonk-lora-n1@325963d82d68b81704a652835bcdab1e5a2e8b01`
- SHA-256 de `adapter_config.json`: `93d39e18066941f773219639e9bdde0d31524ab3d08ba2ba3fe0f3d01d299f72`
- SHA-256 de `adapter_model.safetensors`: `c4fcd3c6481ae8114b0eac9b0baf83004f4ec32e3d6b9977f9c5c704650023fa`
