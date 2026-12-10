# tarat122/inkling-selfspec-kv-bridge

## Resumen

inkling-selfspec-kv-bridge es un módulo de 6,3 millones de parámetros desarrollado por el usuario tarat122 (Tarun Tomar) que actúa como puente de caché KV para el modelo Inkling-2-Mini de Thinking Machines. No es un modelo de lenguaje autónomo, sino un componente auxiliar que predice las claves y valores de las pasadas 2 y 3 de las capas con bucle (looped layers) del modelo base a partir de las claves y valores de la pasada 1, permitiendo acelerar la decodificación especulativa sin modificar los pesos originales del modelo.

El modelo base Inkling-2-Mini ejecuta sus capas 6 a 17 tres veces por token, de modo que un token completo cuesta 48 slots de capa. El puente permite que los tokens verificados de forma diferida ejecuten solo 24 slots (capas 0-5, capas 6-17 una vez y capas 18-23), reduciendo a la mitad el tiempo de pared en el decodificador skip-verify. Según la model card, con el puente v2 el decodificador responde correctamente 46 de 50 ítems, igual que el Inkling-2-Mini estándar de 3 bucles, pero con una ratio de tiempo de pared de 0,501 (aproximadamente 2,0 veces más rápido).

El proyecto se enmarca en la White Circle Halo Competition y forma parte del espacio inkling-selfspec. La relevancia actual reside en que demuestra una técnica de destilación de caché KV aplicada a transformers con bucles, un área poco explorada frente a la decodificación especulativa convencional, y lo hace con un coste de entrenamiento muy bajo (menos de 7 dólares en una H200 de Modal).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Puente de caché KV (mapas lineales de rango 64) sobre transformer con bucles (looped transformer) |
| Parámetros totales | 6.291.456 (48 tensores fp32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las filas de entrenamiento son de hasta 1.024 tokens) |
| Tipos de cuantización | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (kv_bridge.safetensors) |

## Arquitectura y entrenamiento

El puente opera sobre las capas con bucle 6 a 17 del modelo base. Para cada capa `l` en 6..17 y cada pasada posterior `p` en {2, 3}, toma la clave y el valor de la pasada 1 almacenados en caché (claves tras el recorte L2 de Mini y valores tras su normalización RMS) y aplica un mapa de cuello de botella: una proyección descendente de 2.048 a 64 dimensiones y una ascendente de 64 a 2.048, con la ascendente inicializada a cero. La salida se suma a la clave y el valor de la pasada 1: `K_p, V_p = K1 + dK, V1 + dV`. Hay 24 mapas en total (12 capas × 2 pasadas). El modelo base no usa rotary embedding, por lo que la caché no requiere corrección posicional. Un puente a cero reproduce bit a bit las claves y valores de la pasada 1.

El entrenamiento usó el `KVBridgeDistillationTrainer` de Halo con el tronco del modelo congelado. El profesor es el forward estándar de 3 bucles en modo eval sin gradiente; el estudiante es el mismo forward con una fracción aleatoria de posiciones de cada fila (nunca la posición 0) cuyas claves y valores de pasadas 2 y 3 se sustituyen por la salida del puente. La pérdida combina la KL forward (profesor ‖ estudiante) sobre los logits del siguiente token más 0,1 veces el MSE normalizado de la salida del puente frente a las claves y valores reales del profesor. Los datos son 1.173 filas de entrenamiento y 64 de validación, cada una una respuesta estándar de Mini de 3 bucles de hasta 1.024 tokens. La v1 partió del puente a cero con tasa 1e-3 y fracción sustituida de 0,5; la v2 partió del paso 200 de v1 con tasa 5e-4 y fracción 0,75. Ambas corrieron 200 pasos en una H200 de Modal (3.137 s y 2.477 s respectivamente).

## Capacidades

- Predicción de claves y valores de las pasadas 2 y 3 de las capas con bucle 6-17 del modelo Inkling-2-Mini a partir de la pasada 1.
- Aceleración de decodificación especulativa: permite que tokens verificados de forma diferida se procesen con 24 slots de capa en lugar de 48.
- Compatibilidad con el decodificador skip-verify `skippld_bridge:1.96:look2x15`, que emite borradores de 1 bucle confiados (umbral de margen 1,96) y añade copias por búsqueda en el prompt.
- No modifica los pesos del modelo base: el Inkling-2-Mini original permanece intacto.
- Funciona por token, de forma análoga al mensaje entre bucles del propio Mini.
- No es un modelo generativo autónomo: no produce texto, código ni razonamiento por sí mismo.

## Casos de uso

- Aceleración de inferencia de Inkling-2-Mini en producción: integrado en el decodificador skip-verify, reduce el tiempo de pared a la mitad (ratio 0,501) manteniendo la precisión de 46/50 ítems, lo que abarata el coste por token servido.
- Servicio de razonamiento interactivo de baja latencia: al recortar los slots de capa por token verificado, mejora el tiempo hasta el primer token útil en aplicaciones de chat o agentes que requieren respuestas rápidas.
- Investigación en decodificación especulativa sobre transformers con bucles: sirve como referencia reproducible para estudiar la destilación de caché KV entre pasadas de un mismo modelo.
- Prototipado de técnicas de compresión de caché: el diseño de cuello de botella de rango 64 (2.048 → 64 → 2.048) es un patrón reutilizable para otras arquitecturas con reutilización de estados.
- Evaluación comparativa de decodificadores: permite medir el compromiso entre velocidad y calidad (KL de validación de 0,0888 en v2) frente al modelo estándar en conjuntos como cal-A y fresh.
- Reproducción de bajo coste: el registro de entrenamiento completo (recipe.yaml, curve.json, trainer_state.json, cost.json) permite replicar el experimento por unos 4-6 dólares en una GPU H200 en la nube.
- Docencia y divulgación: ejemplo didáctico de destilación con profesor congelado y pérdida KL combinada con MSE para audiencias de investigación.

## Benchmarks y rendimiento

Los resultados se midieron con decodificación greedy en esfuerzo alto, con el modelo repartido en dos RTX A6000. Cada conjunto de evaluación tiene 25 ítems.

| Métrica | Valor |
|---|---|
| Ítems correctos con puente v2 (skip-verify) | 46 de 50 |
| Ítems correctos con Inkling-2-Mini estándar de 3 bucles | 46 de 50 |
| Ratio de tiempo de pared (v2 frente a estándar) | 0,501 (aproximadamente 2,0× más rápido) |
| KL en validación, v1 (pasos 50 → 200) | 0,0757 → 0,0668 |
| KL en validación, v2 (pasos 0 → 200) | 0,0970 → 0,0888 |
| KL de entrenamiento en el primer paso de v1 (puente a cero) | 0,329 |

Conjuntos de evaluación: cal-A (25 ítems de calibración excluidos del entrenamiento), fresh (aritmética con plantillas, 25 ítems) y fresh2 (25 ítems adicionales con otra semilla).

## Requisitos de hardware

- El puente en sí ocupa unos 0,1 GB (48 tensores fp32, 6,3 M de parámetros), por lo que cabe holgadamente en cualquier GPU.
- Requiere el modelo base Inkling-2-Mini completo para funcionar; el puente no es autónomo.
- La evaluación se realizó repartiendo el modelo en dos RTX A6000 (48 GB cada una).
- El entrenamiento se ejecutó en una sola H200 de Modal (3.137 s para v1, 2.477 s para v2).
- Despliegue: el código de referencia está en el fork TarunTomar122/halo (rama inkling-selfspec) y en scripts/benchmarks/inkling2_skippld_bridge.py; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card solo reporta el ratio de tiempo de pared de 0,501; no se publican valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-selfspec-kv-bridge (este) | 6,3 M | no disponible | Puente KV para Inkling-2-Mini | Apache 2.0 | Hugging Face, 0 descargas |
| Inkling-2-Mini (base) | no disponible | no disponible | Modelo de lenguaje con bucles | no disponible | thinkingmachines/Inkling-2-Mini |
| Decodificadores especulativos convencionales (p. ej. EAGLE, Medusa) | variable | variable | Predicción de tokens borrador | variable | múltiples |
| Puentes KV genéricos | no disponible | no disponible | Compresión/reutilización de caché | variable | no disponible |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde consultas por sí mismo; solo predice claves y valores para el modelo base.
- Solo es válido para Inkling-2-Mini y sus capas con bucle 6-17; no es transferible a otras arquitecturas sin reentrenamiento.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.
- Los conjuntos de evaluación son pequeños (25 ítems cada uno), por lo que las cifras de precisión tienen alta varianza.
- El entrenamiento usó solo 1.173 filas de hasta 1.024 tokens; el comportamiento con contextos más largos no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia no especificada en la información disponible.
- El puente v2 parte de v1 (paso 200) y usa una fracción de sustitución de 0,75; los resultados dependen del decodificador skip-verify con umbral de margen 1,96 y no se han probado otras configuraciones.
- Riesgo de degradación en dominios alejados de los datos de entrenamiento (aritmética con plantillas y trazas del proyecto), no evaluado.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/tarat122/inkling-selfspec-kv-bridge
- Dataset de entrenamiento: https://huggingface.co/datasets/tarat122/inkling-selfspec-kv-bridge-data
- Trazas p1: https://huggingface.co/datasets/tarat122/inkling-selfspec-p1-traces
- Espacio del proyecto: https://huggingface.co/spaces/tarat122/inkling-selfspec
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Halo: https://github.com/whitecircle/halo
- Fork de Halo (rama inkling-selfspec): https://github.com/TarunTomar122/halo/tree/inkling-selfspec
