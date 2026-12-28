# ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525

## Resumen

Aetherweave V1.1-Experimental-525 es un ajuste fino mediante LoRA sobre el modelo Qwen3.5 de 9.000 millones de parámetros, publicado por el usuario ziig en Hugging Face el 24 de diciembre de 2026. El objetivo declarado es la generación de texto orientada a rol (roleplay), la interacción con personajes y la escritura creativa, con una ventana de contexto de trabajo de 32K tokens durante el entrenamiento.

El modelo parte de DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, un ajuste previo sin censura de Qwen3.5-9B, y se distribuye principalmente en formato GGUF con un amplio abanico de cuantizaciones (desde Q2_K hasta F32). El autor lo presenta como experimental y lo publica de forma anticipada como una de las 525 iteraciones de su proyecto Aetherweave V1.1.

Su relevancia radica en que permite ejecutar un modelo de 9B especializado en narrativa y personajes en hardware de consumo, con cuantizaciones que van desde ~10,3 GB (Q8_0) hasta ~7,9 GB (Q6_K) de VRAM, y con soporte previsto en llama.cpp, Ollama, LM Studio y vLLM. La licencia Apache 2.0 facilita su reutilización comercial, aunque el autor advierte de que el contenido generado no ha sido filtrado ni verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer de tipo decoder-only; detalles internos no disponibles) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (contexto principal de entrenamiento); contexto nativo máximo no disponible |
| Tipos de cuantizacion | GGUF: Q2_K (variantes xs/s/m/l/xl), Q3_K, Q4_K (s/m/l), Q5_K (s/m/l), Q6_K (s/m), Q8_0, F16, BF16, F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); safetensors disponible en ziig/aetherweave-v1.1-experimental-safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen3.5-9B, concretamente sobre el checkpoint DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP. La model card no detalla la arquitectura interna más allá de identificarla como Qwen3.5 (transformer decoder-only), ni especifica el número de capas, cabezas de atención, dimensiones ocultas ni si emplea atención lineal o decodificación especulativa. Tampoco se documenta el dataset de entrenamiento, que figura como no publicado.

El entrenamiento se realizó mediante LoRA con Unsloth y PyTorch en precisión FP16, durante aproximadamente 25 horas en un portátil con GTX 1050 Mobile (3 GB de VRAM) más unas 2,5 horas adicionales en Google Colab con una T4 (15 GB). El autor indica que el contexto principal durante el entrenamiento fue de 32K tokens y que el checkpoint publicado corresponde a la iteración 525. No se menciona el uso de RLHF, DPO ni técnicas similares. La cuantización GGUF emplea un esquema de "more-bits layers" en el que determinadas capas de atención y de la FFN reciben cuantizaciones superiores para preservar calidad.

## Capacidades

- Generación de texto conversacional y narrativo, orientada a personajes y roleplay multi-turno.
- Escritura creativa: relatos, diálogos, construcción de escenas y continuidad de personajes.
- Soporte de plantillas conversacionales tipo ChatML; el autor recomienda plantillas basadas en persona o personaje.
- Mejora potencial de coherencia mediante chain-of-thought/razonamiento durante el rol, según indica la model card.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Vision, audio y tool calling / function calling: no documentados ni mencionados en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.

## Casos de uso

- Simulación de personajes para juegos de texto y chatbots narrativos: el modelo está específicamente afinado para mantener personas consistentes a lo largo de conversaciones, con 32K tokens de contexto que permiten conservar el historial de sesión y la ficha del personaje.
- Escritura creativa asistida: generación de capítulos, diálogos y continuidad narrativa, aprovechando el entrenamiento en creative writing y la ventana de 32K para mantener el hilo de una novela.
- Prototipado rápido de novelas visuales o RPG de texto independientes: el formato GGUF permite distribuir el modelo con el juego y ejecutarlo localmente en GPU de consumo.
- Investigación sobre alineamiento y contenido sin censura: el checkpoint base está marcado como "Uncensored", lo que lo hace útil para estudiar comportamiento en dominios creativos sin filtros, siempre con las salvaguardas legales oportunas.
- Evaluación de cuantizaciones para despliegue en hardware limitado: la tabla de cuantizaciones del repositorio permite estudiar trade-offs de calidad frente a VRAM en un modelo de 9B.
- Generación de contenido educativo y de juegos de mesa con contexto largo: narrativa ramificada y mantenimiento de estado de la partida en conversaciones extensas.
- Integración en pipelines de generación narrativa por lotes con vLLM: el soporte de la arquitectura Qwen3.5 en vLLM permite servir el modelo con throughput agregado para aplicaciones multi-usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según la model card: F16 ~19,4 GB; Q8_0 ~10,3 GB; Q6_K ~7,9 GB; Q4_K_M y Q3_K_M no se cuantifican en la ficha, pero se recomiendan como equilibrio entre calidad y VRAM.
- GPU recomendadas: el modelo cabe en GPU de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) para cuantizaciones Q4_K_M a Q6_K; Q8_0 y F16 requieren 12-24 GB (RTX 4090, A10, L4) o GPUs de datacenter (A100, H100) para servicio concurrente.
- Cabe en consumer GPU: sí, con cuantizaciones Q3_K a Q6_K en GPUs de 6-12 GB; el autor entrenó en una GTX 1050 Mobile de 3 GB, aunque solo para LoRA, no para inferencia del modelo completo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM y otros motores que soporten la arquitectura Qwen3.5.
- Latencia y throughput: no disponibles.
- Ajustes de muestreo recomendados en la model card: temperatura 1,08; Top P 1; Min P 0,05; repetition penalty desactivado; DRY con multiplicador 0,7, base 1,75, allowed length 2, penalty range 1024 y sequence breakers `\n`, `:`, `"`, `*`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aetherweave V1.1-Experimental-525 | 9B | 32K (entrenamiento) | Roleplay / escritura creativa | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-9B (base) | 9B | no disponible | Uso general | no disponible | Hugging Face |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | 9B | no disponible | Roleplay sin censura | no disponible | Hugging Face |
| Modelos similares de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la model card cita como vía de comparación únicamente el modelo base y el checkpoint del que deriva; no aporta datos de rendimiento comparativo frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y advierte de que no ha verificado la calidad de las cuantizaciones más allá de Q3_K_L, Q4_K_M y Q5_K_M.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni límites de alucinación; en tareas factuales no debe asumirse precisión.
- Contenido sin censura: el checkpoint base está marcado como "Uncensored", por lo que puede generar material sensible, ofensivo o incorrecto; el usuario es responsable de su uso conforme a la legislación aplicable.
- Mezcla de punto de vista en cuantizaciones bajas: la model card señala que las cuantizaciones agresivas pueden mezclar primera y tercera persona en la misma frase.
- Idiomas: no se documentan los idiomas soportados; no se recomienda asumir buen rendimiento en castellano sin evaluarlo.
- Contexto: 32K tokens documentados en entrenamiento; no se garantiza rendimiento fiable por encima de ese límite.
- Tool calling y agentes: no documentados; no asumir disponibilidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el checkpoint intermedio deberían verificarse por si tienen condiciones adicionales (la model card no las detalla).
- Dataset de entrenamiento no publicado: imposible auditar la composición de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1.1-Experimental-525
- Safetensors del modelo: https://huggingface.co/ziig/aetherweave-v1.1-experimental-safetensors
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
