# zjwan461/bonsai2.5-27b-ninfer

## Resumen

Ternary Bonsai 2.5 27B (artefacto NInfer) es una conversión del modelo base Ternary-Bonsai-2.5-27B de prism-ml a un contenedor propietario de inferencia (`ninfer`) para el motor `ninfer-windows` de zjwan461. El modelo original es un transformer de 27B parámetros cuantizado en ternario (2 bits por peso), con atención híbrida, torre de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa. El artefacto empaqueta en un único fichero de 6,48 GB decimales el backbone de texto, la torre de visión, la cabeza de draft MTP y una cabeza de propuesta indexada.

La relevancia de este artefacto radica en que reduce un modelo de 27B a ~5,5 GiB de pesos en dispositivo, lo que permite desplegarlo en GPUs con VRAM limitada (se ha medido en un slice MIG de H20 con 78 SMs) manteniendo un throughput de 156 tok/s en decode greedy. La rotación Hadamard por bloques de Prism se pliega en los pesos durante la conversión, de modo que el motor actual la carga sin necesidad de configuración adicional.

La ficha describe tanto las características heredadas del modelo base (arquitectura, capacidades, contexto) como las particularidades del contenedor NInfer (formato de fichero, opciones de decodificación especulativa, requisitos de ejecución). Los datos disponibles son escasos en cuanto a benchmarks y dataset de entrenamiento del modelo base, por lo que se indica explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention), torre de visión y cabeza MTP |
| Parametros totales | 27B (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor de `--max-context` usado en los ejemplos de ejecución) |
| Tipos de cuantizacion | Ternaria (2-bit) para el backbone; BF16 para la torre de visión (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (1.061 objetos, 6,48 GB decimales); el modelo base se distribuye en GGUF |
| Libreria | ninfer |
| Tamano del repo | 58,3 GB |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27B parámetros con atención híbrida y cuantización ternaria (2 bits por peso). El artefacto NInfer incluye además una torre de visión (procedente de un mmproj en BF16, no del Q8_0) y una cabeza MTP (bloque 64) que habilita decodificación especulativa. La rotación Hadamard por bloques de Prism se aplica durante la conversión y queda plegada en los pesos, eliminando el miembro de configuración `prism_hadamard` que usaban versiones anteriores del motor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo base se distribuye como GGUF con cuantización ternaria PTQ (post-training quantization) según el nombre del fichero fuente (`Ternary-Bonsai-2.5-27B-PTQ1_0-mtp.gguf`), lo que sugiere que la cuantización ternaria se aplicó tras el entrenamiento en precisión completa.

La decodificación especulativa se soporta exclusivamente con `--spec mtp` y `--draft-tokens 2`, con una tasa de aceptación medida del 87,0 % en un slice MIG de Hopper compartido. El texto generado es byte-idéntico con y sin especulación. El parámetro `--reasoning-effort` admite `xhigh` (valor por defecto del modelo) o `medium`; `low` no está soportado.

## Capacidades

- Generación de texto en modo texto puro o multimodal (con `--vision`).
- Razonamiento con niveles de esfuerzo configurables (`xhigh` por defecto, `medium`; `low` no soportado).
- Procesamiento de visión: la torre de visión se carga desde el mmproj BF16 e integra imagen y texto en el mismo contenedor.
- Decodificación especulativa mediante cabeza MTP con `--draft-tokens 2` y `--lm-head-draft`.
- Cabeza de propuesta indexada incluida en el artefacto.
- Contexto de hasta 32.768 tokens en los ejemplos de ejecución.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento con `--reasoning-effort` sugiere capacidad de cadena de pensamiento.

## Casos de uso

- Inferencia multimodal en GPUs con VRAM limitada: el artefacto ocupa 6,48 GB en disco y ~5,52 GiB en dispositivo, lo que permite ejecutar un modelo de 27B con visión en GPUs de gama media o en slices MIG de datacenter (medido en H20 MIG con 78 SMs a 156 tok/s). Adecuado cuando el presupuesto de memoria es la restricción principal.
- Generación de texto de alta velocidad en producción: con decodificación especulativa MTP (`--spec mtp --draft-tokens 2`) se alcanzan 161,5-166,4 tok/s con 87 % de aceptación, manteniendo salida byte-idéntica. Útil en servicios de chat o completado donde la latencia de decode es crítica.
- Procesamiento de documentos con imágenes: la torre de visión integrada permite pasar mensajes multimodales (`--vision --messages messages.json`) para tareas de extracción de información, resumen de capturas o análisis de diagramas sin un pipeline separado de OCR.
- Razonamiento con esfuerzo configurable: el parámetro `--reasoning-effort` permite elegir entre `xhigh` (máxima calidad de razonamiento, por defecto) y `medium` (menor coste computacional) según el caso, lo que facilita ajustar el trade-off calidad/latencia en producción.
- Despliegue en Windows: el artefacto está pensado para el motor `ninfer-windows`, por lo que encaja en entornos de desarrollo o estaciones de trabajo Windows con GPU consumer o profesional, sin depender de stacks Linux.
- Evaluación de modelos ternarios: el contenedor expone el formato de cada tensor en `bonsai25-VL-MTP-v2.ninfer.conversion.json`, lo que facilita auditar la cuantización ternaria y comparar el comportamiento frente al GGUF original.
- Prototipado de decodificación especulativa: la inclusión de la cabeza MTP y la cabeza de propuesta indexada permite experimentar con draft tokens y medir tasas de aceptación en distintos prompts sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento medidos son de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decode greedy | 156 tok/s | H20 MIG slice (78 SMs), 24 tokens nuevos |
| Tiempo de carga del motor | 17,4 s | H20 MIG slice, 5,52 GiB de pesos en dispositivo |
| Decode con especulación MTP | 161,5-166,4 tok/s | Hopper MIG compartido, `--spec mtp --draft-tokens 2`, 87,0 % de aceptación |
| Decode sin especulación (artefactos pre-v2) | 143,8-144,2 tok/s | Hopper MIG compartido |

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,52 GiB de pesos en dispositivo según la medición del autor (el fichero en disco ocupa 6,48 GB decimales). La VRAM total necesaria será mayor al añadir KV cache; con `--kv-capacity auto` el motor gestiona la asignación.
- GPU recomendadas: H20 (medido en slice MIG con 78 SMs) y Hopper en general. No se especifican otras GPU en la información disponible.
- GPU consumer: no hay datos explícitos, pero 5,52 GiB de pesos permiten en principio ejecutar en GPUs consumer con 8 GB o más de VRAM; no confirmado por el autor.
- Opciones de despliegue: motor `ninfer` (binario `./build/apps/ninfer`, repositorio `ninfer-windows`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 156 tok/s en decode greedy en H20 MIG; 161,5-166,4 tok/s con especulación MTP; carga del motor en 17,4 s.
- Contexto máximo en ejecución: 32.768 tokens según los ejemplos (`--max-context 32768`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparativa de rendimiento con alternativas. A continuación se comparan características estructurales con modelos de tamaño similar y cuantización agresiva, indicando "no disponible" donde falte información.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (NInfer) | 27B | 32.768 | Ternaria 2-bit + visión BF16 | Apache 2.0 | `.ninfer` (base en GGUF) |
| Ternary Bonsai 2.5 27B (GGUF base) | 27B | no disponible | Ternaria 2-bit | Apache 2.0 | GGUF |
| Alternativas de 27B en 2-bit | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables concretos con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El artefacto `.ninfer` es específico del motor `ninfer` (repositorio `ninfer-windows`); no es portable a vLLM, llama.cpp u otros runtimes sin reconversión.
- La rotación Hadamard de Prism está plegada en los pesos: builds anteriores del motor que esperaban `prism_hadamard` en la configuración ya no ejecutan este artefacto.
- La decodificación especulativa solo admite `--spec mtp`; otras estrategias de especulación no están soportadas.
- El nivel de esfuerzo `low` no está soportado por el modelo; solo `xhigh` y `medium`.
- La cuantización ternaria (2-bit) implica una pérdida de precisión frente al modelo en BF16/FP16; no se han publicado evaluaciones de calidad (benchmarks) que cuantifiquen esa pérdida.
- No hay información sobre sesgos conocidos, riesgo de alucinación ni comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el artefacto deben verificarse individualmente por si el autor del modelo base añade restricciones adicionales.
- El tamaño del repo (58,3 GB) es muy superior al del fichero de inferencia (6,48 GB), probablemente por incluir los GGUFs fuente y artefactos intermedios; conviene revisar qué se descarga realmente.
- No se dispone de datos de entrenamiento ni de evaluación de seguridad, por lo que en producción se recomienda validación propia antes de exponer el modelo a usuarios finales.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/zjwan461/bonsai2.5-27b-ninfer
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio del motor: https://github.com/zjwan461/ninfer-windows
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
