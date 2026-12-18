# QBANIN/DaisyRose-27B-Heretic-v2-DFlash2-Basalt-F8_E4M3

## Resumen

DaisyRose-27B-Heretic-v2-DFlash2-Basalt-F8_E4M3 es un paquete de pesos en formato Basalt (v2) publicado por el usuario QBANIN, que combina el modelo base RadixArk/DaisyRose-27B-Heretic-v2-MTP con el drafter de bloques DFlash2 (z-lab/Qwen3.8-27B-DFlash2) en lugar del drafter MTP original. El resultado es un modelo de 27.000 millones de parámetros cuantizado en F8_E4M3 para las capas MLP y Q8_0 para atención y proyecciones, empaquetado en un único archivo `.basalt` de aproximadamente 30 GiB con nueve secciones.

El interés de esta variante reside en la decodificación especulativa: el drafter DFlash2 es un modelo de bloques no causal con ventana deslizante de 2048 tokens que actúa sobre las capas objetivo [5, 19, 33, 47, 61] del modelo principal, sustituyendo al drafter MTP cuando ambos están presentes. Esto puede reducir la latencia de generación sin alterar los pesos del modelo objetivo. El paquete incluye además el componente de visión (mmproj) y se distribuye bajo licencia MIT.

La información pública disponible es muy limitada: no consta pipeline declarado, no se especifican idiomas soportados y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DaisyRose-27B) con drafter de bloques no causal DFlash2 para decodificacion especulativa |
| Parametros totales | 27B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la ventana de 2048 tokens corresponde al drafter DFlash2, no al contexto del modelo) |
| Tipos de cuantizacion | F8_E4M3 en capas MLP; Q8_0 en atencion y proyecciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .basalt (Basalt model file, v2), ~30 GiB, 9 secciones; incluye mmproj de vision |

## Arquitectura y entrenamiento

El modelo base es RadixArk/DaisyRose-27B-Heretic-v2-MTP, un transformer de 27.000 millones de parámetros del que no se proporcionan detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible. Sobre ese base se ha sustituido el drafter MTP por el DFlash2 de z-lab/Qwen3.8-27B-DFlash2, un drafter de bloques no causal con ventana deslizante de 2048 tokens que opera sobre las capas [5, 19, 33, 47, 61] del modelo objetivo.

La cuantización aplicada es mixta: F8_E4M3 pre-cuantizado en las capas MLP y Q8_0 en atención y proyecciones, lo que reduce el peso total hasta unos 30 GiB. El motor Basalt selecciona DFlash2 como drafter por defecto cuando están presentes tanto DFlash2 como la capa MTP. El paquete incluye el componente de visión (mmproj), lo que indica soporte multimodal de imagen, aunque no se detallan las capacidades concretas.

## Capacidades

- Generación de texto autoregresiva mediante el modelo base de 27B.
- Decodificación especulativa acelerada con el drafter DFlash2 (bloques no causales, ventana 2048, capas objetivo [5, 19, 33, 47, 61]).
- Soporte multimodal de imagen: el paquete incluye mmproj, aunque no se especifican tareas de visión concretas.
- Capacidades de razonamiento, código o matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Inferencia local acelerada con decodificación especulativa: el paquete está pensado para motores compatibles con Basalt v2, donde DFlash2 reduce la latencia de generación respecto al drafter MTP al proponer bloques de tokens verificados por el modelo objetivo de 27B.
- Despliegue en una sola GPU de gama alta: con ~30 GiB en F8_E4M3/Q8_0, el modelo cabe en GPUs de 40-80 GB (A100 40/80 GB, H100, L40S), lo que permite servir un modelo de 27B con cuantización de 8 bits en un único acelerador.
- Asistentes multimodales con entrada de imagen: al incluir mmproj, el paquete puede emplearse en aplicaciones que combinan texto e imagen, siempre que el motor Basalt exponga esa ruta de visión.
- Evaluación de técnicas de decodificación especulativa: el repositorio sirve como caso de estudio para comparar DFlash2 frente a MTP en el mismo modelo base, midiendo aceptación de tokens y throughput.
- Prototipado de pipelines de generación de texto en investigación: la licencia MIT facilita el uso experimental y la integración en proyectos internos sin restricciones de uso comercial.
- Benchmarking de cuantización mixta F8_E4M3/Q8_0: permite medir la degradación de calidad frente al modelo base sin cuantizar en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~30 GiB para los pesos en F8_E4M3/Q8_0, más overhead de contexto KV y del drafter DFlash2; se recomienda al menos 40 GB de VRAM para margen operativo.
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB, L40S 48 GB; en GPUs de consumo (RTX 4090 24 GB) no cabe en esta cuantización sin offloading.
- Cabe en consumer GPU: no en su configuración actual de ~30 GiB; requeriría cuantizaciones de menor precisión no incluidas en este repositorio.
- Opciones de despliegue: motor Basalt (librería declarada `basalt`, formato `.basalt` v2). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el uso de DFlash2 está orientado a mejorar la latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-Heretic-v2-DFlash2-Basalt-F8_E4M3 | 27B | no disponible | .basalt v2 | MIT | Drafter DFlash2, cuantizacion F8_E4M3/Q8_0, incluye mmproj |
| RadixArk/DaisyRose-27B-Heretic-v2-MTP | 27B | no disponible | no disponible | no disponible | Modelo base con drafter MTP |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Origen del drafter DFlash2 |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: no se declaran idiomas, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad frente a alternativas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- Dependencia de un motor específico: el formato `.basalt` v2 solo es utilizable en el motor Basalt, lo que limita la portabilidad frente a GGUF o safetensors.
- Riesgo de alucinación: no cuantificado; al tratarse de un modelo de 27B sin benchmarks publicados, no hay garantías de fiabilidad en dominios sensibles.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT permite uso comercial, pero se desconoce la licencia y procedencia de los datos de entrenamiento del modelo base y del drafter, lo que puede afectar a la seguridad jurídica en producción.
- Cuantización F8_E4M3/Q8_0: puede introducir degradación de calidad respecto al modelo en precisión completa; no se publican comparativas.
- El drafter DFlash2 está limitado a una ventana de 2048 tokens y a las capas [5, 19, 33, 47, 61]; su beneficio depende del motor y de la carga.

## Enlaces

- Hugging Face: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-DFlash2-Basalt-F8_E4M3
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B-Heretic-v2-MTP
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
