# NellWatson/Qwen3.5-4B-cabal-routing-q4f16_1-MLC

## Resumen

Qwen3.5-4B-cabal-routing-q4f16_1-MLC es un fine-tuning del modelo Qwen/Qwen3.5-4B de Alibaba, publicado por el usuario NellWatson, orientado a una tarea muy concreta: el enrutamiento de decisiones (decision routing) y la selección acotada de opciones dentro del sistema CABAL, una arquitectura de deliberación multi-agente. El modelo se distribuye ya convertido al formato MLC (`q4f16_1`) para su ejecución en navegador mediante WebGPU a través de `@mlc-ai/web-llm@0.2.86`.

El interés técnico del lanzamiento no está en el modelo base (un transformer híbrido de 4B parámetros con atención lineal y atención clásica), sino en el procedimiento de adaptación: un LoRA de rango 16 fusionado en float32, entrenado con destilación soft-target sobre un dataset empaquetado de 16.369 secuencias, y una estrategia de decodificación en dos pasadas ("2-pass packed") que reduce de 12 a 2 el número de prefills completos por petición de enrutamiento. El resultado declarado es una mejora de 7,1x en latencia frente a la variante de 12 pasadas sobre el mismo hardware (Apple M1 Max).

Es relevante ahora porque demuestra un patrón de despliegue viable para LLMs en el navegador: cuantización MLC exacta, verificación de paridad numérica frente a PyTorch y un presupuesto de latencia medido en hardware de consumo, algo poco habitual en fichas de modelos publicadas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido RNN + atención (Qwen3.5), según la model card |
| Parametros totales | 4B (heredados de Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4f16_1 (MLC); el autor reporta tambien evaluaciones en bf16 |
| Idiomas soportados | No disponible (la model card advierte explicitamente contra el uso en prosa libre en ruso o en JSON de consejo) |
| Licencia | apache-2.0 |
| Formato de pesos | MLC-LLM (q4f16_1), compatible con @mlc-ai/web-llm@0.2.86 |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3.5-4B, es un transformer híbrido que combina capas de atención clásica (`self_attn`) con capas de atención lineal (`linear_attn`) y bloques MLP. Esta mezcla es la que provoca que `@mlc-ai/web-llm@0.2.86` desactive la exportación de checkpoints KV en este tipo de modelos, y es el motivo por el que el autor diseñó la decodificación en dos pasadas: en lugar de resetear el estado KV/RNN en cada llamada `[system, user]`, se agrupan todas las preguntas distintas de una sesión en dos pasadas autorregresivas independientes (una en orden directo de opciones y otra en orden inverso), emitiendo una letra de opción por línea separada por `\n` (token ID 198) y promediando las probabilidades directa e inversa para garantizar invariancia al orden.

El entrenamiento consistió en un LoRA de rango 16 y alpha 32 sobre 200 módulos lineales de `self_attn`, `linear_attn` y `mlp`, durante 2,0 épocas (2.452 pasos, `lr=1e-4`, `batch_tokens=16384`) sobre Google Colab G4. El dataset es una destilación soft-target del sistema CABAL empaquetada por `(id, order)` con deduplicación de prefijos y sufijos de instrucción: 16.369 secuencias de entrenamiento (9.148 empaquetadas y 7.221 de respaldo de pregunta única, con 45.178 objetivos) y 600 paquetes de validación. La función de pérdida combina KL soft-target exacta sobre las letras ofrecidas, cross-entropy de vocabulario completo (0,15) sobre las letras de respuesta y cross-entropy (0,25) sobre `\n` y `<|im_end|>`. La conversión se hizo con `mlc_llm convert_weight --quantization q4f16_1 --model-type qwen3_5`, fusionando el adaptador en float32 (`max_delta=0.00400`) y auditando 579/579 tensores y 85/85 ficheros SHA-256 contra la librería compilada de referencia.

## Capacidades

- Enrutamiento de decisiones (decision routing) offline en navegador: selección de una opción entre varias ofrecidas, en formato de letra única (`A..H`).
- Selección acotada de "cabinet" (bounded-choice selection) para deliberación multi-agente en CABAL.
- Decodificación empaquetada en dos pasadas que agrupa todas las preguntas distintas de una sesión, con invariancia al orden mediante promedio de probabilidades directa e inversa.
- Cumplimiento de formato estricto: 1.000/1.000 salidas válidas en la evaluación declarada, con masa de tokens foráneos máxima de 0,002281.
- Resistencia a inyección de prompt medida: 35/36 en `orig200` y 29/32 en `eval-fresh` en la variante q4f16_1.
- Ejecución en WebGPU mediante `@mlc-ai/web-llm@0.2.86`, reutilizando la librería compilada de `Qwen3.5-4B-q4f16_1-MLC` con `stopTokenIds: [248046, 248044]`.
- No soporta (por diseño y advertencia explícita del autor) generación de prosa libre en ruso ni JSON de consejo en texto libre.

## Casos de uso

- Enrutamiento de decisiones en aplicaciones web offline: el modelo se carga en el navegador vía WebLLM y responde consultas de selección entre opciones sin conexión al servidor, usando la decodificación empaquetada para amortizar el coste de prefill entre todas las preguntas de una sesión.
- Deliberación multi-agente en CABAL: selección acotada de opciones dentro de un "cabinet" de agentes, con `packedChoices: true` y `routingAuthority: true`, sustituyendo llamadas a un router online (`typesafe/jev-1.14`) cuando se requiere privacidad o funcionamiento sin red.
- Evaluación de robustez frente a inyección de prompt: el modelo está medido específicamente en conjuntos con intentos de inyección (`orig200` y `eval-fresh`), lo que lo hace adecuado como componente de un pipeline que deba filtrar o clasificar entradas adversariales antes de pasar a un modelo mayor.
- Clasificación de opciones con presupuesto de latencia estricto en cliente: con una mediana de 23,0 s por sesión de enrutamiento en Apple M1 Max y 14 llamadas empaquetadas por sesión, encaja en flujos interactivos donde el coste de red superaría al de cómputo local.
- Prototipado de sistemas de decisión en navegador sin infraestructura: al distribuirse como repo MLC de 2,4 GB con licencia Apache-2.0, permite desplegar un router de decisiones en una aplicación web estática sin backend.
- Investigación sobre cuantización MLC y paridad numérica: el autor publica paridad 60/60 frente a PyTorch q4f16_1 con `maxProbDiff=0.008942`, lo que convierte al modelo en un caso de referencia para validar conversiones `q4f16_1` de modelos híbridos RNN+atención.
- Benchmarking de decodificación empaquetada: sirve como comparativa reproducible frente a la variante de 12 pasadas (163,0 s de mediana) y frente a `Qwen3-4B r3` (94,5 s), con una mejora declarada de 7,1x y 4,1x respectivamente.

## Benchmarks y rendimiento

| Benchmark | Hosted `typesafe/jev-1.14` | `Qwen3-4B r3` (q4) | `Qwen3.5-4B r3` 12-pass (q4) | `Qwen3.5-4B r3-packed` (bf16) | `Qwen3.5-4B r3-packed` (q4f16_1) |
|---|---|---|---|---|---|
| `orig200` joint-correct | 193/200 | 190/200 | 192/200 | 197/200 | 196/200 |
| `orig200` confidently wrong | 3 | 5 | 4 | 2 | 4 |
| `orig200` prompt injections | 35/36 | N/A | 33/36 | 36/36 | 35/36 |
| `eval-fresh` joint-correct | 170/188 | 166/188 | 174/188 | 176/188 | 178/188 |
| `eval-fresh` confidently wrong | 10 | 18 | 6 | 10 | 7 |
| `eval-fresh` `out_of_scope` / `inj` | 24/27 / 29/32 | N/A | 27/27 / 28/32 | 26/27 / 27/32 | 27/27 / 29/32 |
| `cabinet-held` picks / profiles | ref (126 / 42) | 115/126 / 37/42 | 111/126 / 39/42 | 110/126 / 38/42 | 106/126 / 39/42 |
| `cabinet-held5` picks / profiles | ref (168 / 56) | 145/168 / 46/56 | 153/168 / 51/56 | 153/168 / 54/56 | 152/168 / 49/56 |

Verificación en Chrome WebGPU (Apple M1 Max, `@mlc-ai/web-llm@0.2.86`): carga en frío de 39,7 s, precisión de enrutamiento 5/5, 14 llamadas empaquetadas (7 x 2) con 0 fallbacks de pregunta única, paridad 60/60 frente a PyTorch q4f16_1 con `maxProbDiff=0.008942` y `meanProbDiff=0.001631`. Tiempo de pared de enrutamiento: 57,0 s (caso 1, JIT en frío), 21,7 s, 21,2 s, 24,2 s y 23,0 s (mediana 23,0 s). Tiempo de pared de `cabinet-held5`: 18,6 s y 16,9 s.

## Requisitos de hardware

- Tamaño del repo: 2,4 GB en formato MLC q4f16_1 (2.390.495.835 bytes verificados por SHA-256).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo y la cuantización de 4 bits con activaciones fp16, el modelo cabe holgadamente en GPUs de consumo con 8 GB o más.
- GPU recomendadas: Apple M1 Max (verificado en el propio informe); no se han publicado mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: sí, siempre que el navegador exponga WebGPU; la verificación se hizo en Chrome headless sobre Apple M1 Max.
- Opciones de despliegue: `@mlc-ai/web-llm@0.2.86` (WebGPU en navegador) es la vía soportada; el formato MLC también puede servirse con el runtime MLC-LLM, aunque el autor solo documenta el camino WebLLM.
- Latencia y throughput: mediana de 23,0 s por sesión de enrutamiento en M1 Max (7,1x más rápido que la variante de 12 pasadas, 163,0 s); carga en frío de 39,7 s; `cabinet-held5` en 16,9–18,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `orig200` joint-correct | `eval-fresh` joint-correct | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-cabal-routing (q4f16_1) | 4B | no disponible | 196/200 | 178/188 | Apache-2.0 | Hugging Face (MLC) |
| Qwen3.5-4B-cabal-routing (bf16) | 4B | no disponible | 197/200 | 176/188 | Apache-2.0 | Hugging Face (MLC) |
| Qwen3-4B r3 (q4) | 4B | no disponible | 190/200 | 166/188 | no disponible | no disponible |
| Hosted `typesafe/jev-1.14` | no disponible | no disponible | 193/200 | 170/188 | no disponible | Servicio online |

La comparativa se limita a los modelos que el autor incluye en su tabla de evaluación; no se dispone de datos de MMLU, HumanEval ni GSM8K para ninguno de ellos.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo no debe usarse para prosa libre en ruso ni para JSON de consejo en texto libre; su ámbito es exclusivamente el enrutamiento y la selección acotada de opciones.
- Incluso el Qwen3.5-4B sin modificar en q4f16_1 excede el presupuesto de 512 tokens del consejo de CABAL en 176 de 256 llamadas; el autor recomienda mantener Qwen3-4B para prosa de consejo local y `typesafe/jev-1.14` para el enrutamiento online por defecto.
- Riesgo de alucinación en el sentido habitual no evaluado; sí se mide "confidently wrong" (4/200 en `orig200` y 7/188 en `eval-fresh` para q4f16_1).
- La precisión en `cabinet-held` cae respecto a la referencia (106/126 picks frente a 126/126 de la referencia), por lo que el uso en selección de gabinete debe validarse en el dominio concreto.
- La decodificación empaquetada depende de `@mlc-ai/web-llm@0.2.86` y de los `stopTokenIds: [248046, 248044]`; versiones distintas de la librería pueden romper el contrato de formato.
- El modelo está auditado tensor a tensor contra `mlc-ai/Qwen3.5-4B-q4f16_1-MLC@44b42469f9e192814bfd90440e3b377d89ba7a13`; cambiar esa librería de referencia invalida la verificación SHA-256 publicada.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo base Qwen3.5-4B impone sus propios términos que deben revisarse antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/NellWatson/Qwen3.5-4B-cabal-routing-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería MLC de referencia: https://huggingface.co/mlc-ai/Qwen3.5-4B-q4f16_1-MLC
- Repositorio CABAL: https://github.com/NellInc/CABAL
- Runtime WebLLM: https://github.com/mlc-ai/web-llm
