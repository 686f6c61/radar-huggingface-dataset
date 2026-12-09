# vital-ar/adversarial-physics-verifier-e4-curated-lora

## Resumen

El modelo `vital-ar/adversarial-physics-verifier-e4-curated-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `CohereLabs/tiny-aya-global` (3,35B parámetros en FP16). Lo desarrolla el usuario `vital-ar` en el marco del proyecto Adversarial Physics Solver–Verifier, concretamente en su Track 1 ("Data-Scarce University Physics"). Su función es actuar como verificador/evaluador de soluciones de problemas de física universitaria: recibe un par `[problema, solución propuesta]` y emite una directiva física concisa y autocontenida, seguida de una etiqueta de decisión `[[APPROVE]]` o `[[CHALLENGE]]`.

El adaptador está pensado para integrarse en un bucle de revisión de dos LoRA sobre un mismo backbone: un Solver (E4a) propone la solución y este Verifier (E4b) la inspecciona, forzando hasta tres iteraciones de corrección cuando detecta errores físicos, algebraicos o de unidades. La directiva que emite el modelo evita deliberadamente referencias a pasos o líneas y no filtra la respuesta final, de modo que el Solver debe razonar de nuevo en lugar de copiar la solución.

El modelo es relevante en el contexto de la investigación sobre verificación automática de razonamiento científico en entornos con pocos datos: el conjunto de entrenamiento tiene 1511 ejemplos curados con separación semántica estricta (< 0,80 de similitud coseno MiniLM) respecto a los splits de evaluación limpios. La licencia es CC BY-NC 4.0, por lo que su uso comercial está restringido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `CohereLabs/tiny-aya-global`) con adaptador LoRA (PEFT) |
| Parámetros totales | 3,35B en el modelo base; el adaptador LoRA es de rango 16 y alfa 32 (número exacto de parámetros del adaptador no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo contiene pesos safetensors del adaptador; el modelo base admite las cuantizaciones habituales de su ecosistema) |
| Idiomas soportados | Inglés (`en`) según la model card; el modelo base tiny-aya es multilingüe, pero el adaptador está entrenado para física en inglés |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `CohereLabs/tiny-aya-global`, un transformer decoder-only de 3,35B parámetros. El entrenamiento se realizó con `AlignTune` (versión `aligntune==0.1.32`) mediante SFT con LoRA de rango 16 y alfa 32, tasa de aprendizaje 0,00015, entre 5 y 10 épocas según la estrategia de versión, 425 pasos, pérdida final de entrenamiento 0,6626, checkpoint seleccionado `final`, `completion_only_loss=true` y semilla 42. La model card menciona además las herramientas `curatorkit` y `auditkit` en el pipeline de datos.

El conjunto de entrenamiento (`vital-ar/physics-verifier-e4-curated`) contiene 1511 ejemplos con una separación semántica estricta (< 0,80 de similitud coseno MiniLM) frente a los splits limpios de evaluación. El balance de clases es muy asimétrico: 180 ejemplos `[[APPROVE]]` (11,9%) y 1331 `[[CHALLENGE]]`, de los cuales 681 son errores sintéticos generados con `aya-expanse-8b` bajo una taxonomía de cinco tipos y 650 son fallos reales recolectados de `tiny-aya-global`. La distribución por dominios es: mecánica 782, electromagnetismo 324, física moderna 153, relatividad 100, óptica 78 y termodinámica 74. El filtrado y la generación de datos usaron exclusivamente `aya-expanse-8b`, mientras que el entrenamiento y la recolección de fallos usaron exclusivamente `tiny-aya-global`.

## Capacidades

- Verificación de derivaciones físicas: inspecciona pares `[problema, solución propuesta]` y detecta errores físicos, algebraicos o de unidades.
- Emisión de directivas autocontenidas: genera una regla o restricción física/matemática concisa, sin referencias a pasos o líneas y sin filtrar la respuesta final.
- Clasificación binaria de decisión mediante las etiquetas `[[APPROVE]]` y `[[CHALLENGE]]`.
- Soporte de bucle iterativo de corrección: la etiqueta `[[CHALLENGE]]` fuerza al Solver a corregir hasta en tres iteraciones.
- Cobertura de seis dominios de física universitaria: mecánica, electromagnetismo, física moderna, relatividad, óptica y termodinámica.
- Generación de texto conversacional (`text-generation`, `conversational` según los tags).
- No se documentan capacidades de tool calling, function calling, agentes generales, visión ni audio.

## Casos de uso

- Tutoría automática de física universitaria: el Verifier revisa la resolución del estudiante y devuelve una directiva física concreta (por ejemplo, la conservación de energía aplicable) sin revelar la respuesta, lo que permite al estudiante corregir por sí mismo.
- Bucle Solver–Verifier en investigación: integrado con el Solver E4a en un mismo backbone con dos LoRA, permite generar soluciones y refinarlas automáticamente hasta tres iteraciones, útil para estudiar la calidad del razonamiento científico en modelos pequeños.
- Generación de datos de entrenamiento para verificación: los pares `[[CHALLENGE]]` con directivas asociadas pueden reutilizarse como datos supervisados para entrenar otros verificadores o para aumentar un dataset de física.
- Control de calidad en pipelines de resolución automática de problemas: actuar como filtro entre la salida de un solver y la entrega final, marcando como `[[CHALLENGE]]` cualquier solución con error de unidades o álgebra.
- Evaluación de modelos de razonamiento científico: usar el Verifier como juez automático sobre las salidas de otros modelos en problemas de física, aprovechando su entrenamiento específico en detección de errores.
- Investigación sobre verificación con datos escasos: el adaptador sirve como referencia reproducible (semilla 42, hiperparámetros documentados) para experimentos de verificación adversarial en dominios con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la versión v1 no fue evaluada por separado en los splits limpios (cosine < 0,80), al haber sido superada por las versiones v2 y v3.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 3,35B parámetros; en FP16 requiere aproximadamente 6,7 GB solo para pesos, más memoria para el contexto y el adaptador. En cuantización de 8 bits rondaría 3,5 GB y en 4 bits unos 2 GB (estimaciones a partir del tamaño, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para inferencia en FP16 con lotes grandes; RTX 4090, RTX 3090 o A10G para FP16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 y superiores); en cuantización de 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` + `peft` (formato de uso documentado en la model card), y previsiblemente vLLM, TGI o llama.cpp con el adaptador fusionado o cargado por separado, aunque el autor solo documenta el flujo con `transformers` y `peft`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vital-ar/adversarial-physics-verifier-e4-curated-lora` | 3,35B (base) + LoRA r=16 | No disponible | Verificador de física universitaria | CC BY-NC 4.0 | Hugging Face (39 descargas) |
| `CohereLabs/tiny-aya-global` (base) | 3,35B | No disponible | Generación de texto multilingüe | No disponible en la información proporcionada | Hugging Face |
| `CohereForAI/aya-expanse-8b` | 8B | No disponible | Generación de texto multilingüe | No disponible en la información proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial sin autorización expresa del autor.
- Entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Fuerte desbalance de clases en el entrenamiento (11,9% `[[APPROVE]]` frente a 88,1% `[[CHALLENGE]]`), lo que puede sesgar al modelo hacia la etiqueta `[[CHALLENGE]]` y producir falsos positivos en soluciones correctas.
- Riesgo de alucinación en la directiva física generada: el modelo puede enunciar reglas incorrectas aunque la etiqueta de decisión sea correcta.
- Cobertura limitada a seis dominios de física universitaria; fuera de ellos el comportamiento no está caracterizado.
- El adaptador depende del prompt exacto documentado (formato de AlignTune); variaciones en el formato pueden degradar el rendimiento.
- No evaluado en los splits limpios en la versión v1; las versiones v2 y v3 no están disponibles en este repositorio.
- El modelo base es pequeño (3,35B), por lo que su capacidad de razonamiento físico complejo es limitada en comparación con modelos de mayor tamaño.
- No se documentan sesgos específicos más allá del desbalance de clases mencionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-verifier-e4-curated-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-verifier-e4-curated
- Dataset PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Colección de modelos: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Colección de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Modelo usado para generación de datos: https://huggingface.co/CohereForAI/aya-expanse-8b
