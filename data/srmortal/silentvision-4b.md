# srmortal/SilentVision-4B

## Resumen

SilentVision-4B es un modelo de lenguaje conversacional bilingüe (inglés-árabe) desarrollado por el autor independiente Youssef Mohamed Aly (usuario srmortal en Hugging Face). A pesar del sufijo "4B" en su identificador, el modelo real es extremadamente compacto: 52.078.080 parámetros totales (aproximadamente 52M), derivado de Qwen2.5-0.5B mediante un proceso de "slicing" que reduce la profundidad a 8 capas, la dimensión oculta a 512 y el vocabulario de 151.000 a 8.192 tokens bilingües. El objetivo declarado es funcionar en dispositivos de borde extremos, concretamente en una Raspberry Pi Zero 2 W con 512 MiB de RAM física y CPU ARM Cortex-A53 a 1,0 GHz.

La propuesta técnica va más allá de un simple modelo reducido: combina una base de 52M parámetros con un conjunto de adaptadores LoRA de rango 16 especializados por dominio (matemáticas, física, historia), un motor simbólico AST determinista para expresiones aritméticas y una capa de recuperación de conocimiento sobre SQLite en disco, todo ello para sortear la "barrera de capacidad" de los dispositivos con memoria muy limitada.

El modelo es relevante en el contexto de la IA de borde porque demuestra que es posible ejecutar inferencia conversacional a más de 14 tokens por segundo en hardware de 512 MiB de RAM con cero paginación a swap, algo que alternativas como MobileLLM-143M no consiguen según las mediciones del propio autor. La licencia Apache 2.0 y la disponibilidad en formatos ONNX, safetensors y GGUF facilitan su integración en pipelines embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 8 capas, 512 dimensiones ocultas, 8 cabezas de atención, 2 cabezas KV |
| Parametros totales | 52.078.080 (aproximadamente 52M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (configuración de inferencia recomendada en llama.cpp; ventana de entrenamiento multi-turno limitada a 384 tokens) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, FP16 (GGUF); safetensors en FP32/FP16; ONNX |
| Idiomas soportados | Inglés (en) y árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only derivado de Qwen2.5-0.5B, recortado a 8 capas con dimensión oculta de 512, 8 cabezas de atención y 2 cabezas KV (GQA). El vocabulario se comprime de 151.000 a 8.192 tokens bilingües, lo que exige un mapeo explícito de IDs mediante `vocab_mapping.json` para usar el modelo con el tokenizador original. Sobre esta base se aplican tres adaptadores LoRA de rango 16 especializados por dominio (matemáticas, física e historia), que se cargan bajo demanda. Además, el sistema incorpora dos componentes no neuronales: un motor simbólico AST determinista que resuelve expresiones aritméticas con latencia inferior a 0,7 ms y precisión exacta del 100%, y una capa de recuperación de conocimiento sobre SQLite en disco que permite recuperar hechos sobre entidades, monedas y geografía sin consumir RAM.

El alineamiento se realizó mediante un currículo de cinco fases: (1) correferencia multi-turno con enmascaramiento de pérdida en turnos de usuario y seguimiento de entidades acotado a 384 tokens; (2) seguridad epistémica y rechazo honesto ante consultas fuera de dominio o privadas; (3) agencia de clarificación ante instrucciones ambiguas; (4) seguimiento estricto de restricciones negativas y estructurales; y (5) estabilidad de marco en code-switching árabe-inglés. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y árabe, con seguimiento de entidades entre turnos.
- Razonamiento matemático y algebraico mediante el adaptador `silentvision_math` combinado con el motor simbólico AST para aritmética exacta.
- Conocimiento especializado en física y mecánica a través del adaptador `silentvision_physics`.
- Conocimiento histórico bilingüe mediante el adaptador `silentvision_history`.
- Recuperación factual de entidades, monedas y geografía desde una base SQLite en disco, sin consumo de RAM.
- Code-switching estable entre árabe e inglés sin colapso de idioma.
- Rechazo honesto ante consultas fuera de dominio o que solicitan información privada.
- Solicitud proactiva de aclaración ante instrucciones ambiguas.
- Seguimiento estricto de restricciones negativas y estructurales en las respuestas.
- No dispone de soporte declarado de tool calling genérico, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional en Raspberry Pi Zero 2 W: el modelo cabe en 94,7 MB de RAM activa con cuantización Q4_K_M y genera a 14,28 tokens/s, lo que permite desplegar un chatbot local en hardware de 512 MiB sin swap.
- Tutor de matemáticas en dispositivos embebidos: la combinación del adaptador `silentvision_math` con el motor AST resuelve ecuaciones lineales como `4x - 8 = 16` con precisión exacta y latencia inferior a 0,7 ms en la parte simbólica.
- Asistente educativo bilingüe árabe-inglés: el modelo mantiene conversaciones multi-turno con code-switching estable, adecuado para entornos de aprendizaje donde el usuario alterna ambos idiomas.
- Consulta de datos factuales sin conexión: la capa SQLite en disco permite responder preguntas sobre monedas, geografía y entidades en dispositivos sin acceso a red y con RAM muy limitada.
- Kiosco o terminal de información en campo: al consumir menos de 100 MB de RAM en Q4_K_M, deja más de 250 MB libres para el sistema operativo y otras aplicaciones en una Pi Zero 2 W.
- Prototipado de agentes conversacionales con restricciones: las fases de alineamiento de clarificación y seguimiento de restricciones negativas lo hacen adecuado para flujos donde el modelo debe pedir aclaraciones en lugar de inventar respuestas.
- Filtro de seguridad epistémica en pipelines de borde: su capacidad de rechazo honesto ante consultas fuera de dominio permite usarlo como primera capa de triaje en sistemas embebidos.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del propio autor en una Raspberry Pi Zero 2 W física con Debian 12 de 64 bits y 415 MiB de RAM utilizable.

| Modelo / cuantización | Parámetros | Tamaño GGUF | RAM activa | RAM libre | Velocidad | Paginación |
|---|---|---|---|---|---|---|
| SilentVision-52M Q4_K_M | 52,6M | 32,8 MB | 94,7 MB | 252,9 MB | 14,28 t/s | 0 páginas/s |
| SilentVision-52M Q8_0 | 52,6M | 63,0 MB | 128,2 MB | 219,4 MB | 10,15 t/s | 0 páginas/s |
| SilentVision-52M FP16 | 52,6M | 116,1 MB | 198,4 MB | 149,2 MB | 6,42 t/s | Mínima (<2 MB) |
| MobileLLM-143M (referencia) | 143,0M | ~85 MB | ~230 MB | <80 MB | 7,20 t/s | Severa |

| Dominio | Configuración | Precisión | Tasa de aprobación estricta | Latencia |
|---|---|---|---|---|
| Conversacional general | Base v1.0 | 95,9% | 92,3% | ~14,28 t/s |
| Matemáticas y álgebra | Base + LoRA math | 95,0% | 95,0% | ~13,80 t/s |
| Física y mecánica | Base + LoRA physics | 89,6% | 89,6% | ~13,85 t/s |
| Historia bilingüe | Base + LoRA history | 86,2% | 86,2% | ~13,90 t/s |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible. Las cifras anteriores corresponden a suites internas estratificadas de 500 elementos del propio autor.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 94,7 MB activos en Q4_K_M, 128,2 MB en Q8_0 y 198,4 MB en FP16.
- GPU recomendadas: no requiere GPU; está diseñado para CPU ARM Cortex-A53. Puede ejecutarse en cualquier CPU x86 o ARM moderna.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, aunque su diseño objetivo es CPU. También cabe holgadamente en Raspberry Pi Zero 2 W (512 MiB) y en placas similares.
- Opciones de despliegue: llama.cpp (`llama-cli`), Transformers con PyTorch, ONNX Runtime, y cualquier runtime compatible con GGUF (Ollama, llama-cpp-python).
- Latencia y throughput medidos: 14,28 t/s en Q4_K_M, 10,15 t/s en Q8_0 y 6,42 t/s en FP16 sobre Raspberry Pi Zero 2 W; el motor AST resuelve aritmética en menos de 0,7 ms.
- Configuración recomendada en llama.cpp: `-t 4 -c 512 -n 128` para equilibrar contexto y memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| SilentVision-52M | ~52M | 512 tokens | en, ar | Apache 2.0 | Borde extremo (512 MiB), bilingüe, LoRA por dominio |
| MobileLLM-143M | 143M | no disponible | en | no disponible | Borde, monolingüe |
| Qwen2.5-0.5B | 494M | 32.768 tokens | multilingüe | Apache 2.0 | Propósito general, mayor contexto |
| SmolLM-135M | 135M | 2.048 tokens | en | Apache 2.0 | Borde, monolingüe |

SilentVision-52M sacrifica tamaño y contexto frente a Qwen2.5-0.5B para ganar viabilidad en dispositivos de 512 MiB, y supera a MobileLLM-143M en velocidad (14,28 frente a 7,20 t/s) y huella de memoria (94,7 frente a ~230 MB) según las mediciones del autor. La comparación con SmolLM-135M no está respaldada por benchmarks en la información disponible.

## Limitaciones y advertencias

- El identificador "4B" del repositorio no corresponde al tamaño real del modelo (52M); puede inducir a error en la selección.
- Contexto muy limitado: 512 tokens en inferencia y 384 tokens en el entrenamiento multi-turno, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta inglés y árabe; no hay capacidades multilingües más allá de esos dos idiomas.
- El vocabulario está recortado a 8.192 tokens y requiere remapeo explícito de IDs con `vocab_mapping.json`; un uso incorrecto produce salidas incoherentes.
- Las cifras de benchmarks son internas del autor (suites de 500 elementos) y no están validadas de forma independiente ni en benchmarks estándar como MMLU o GSM8K.
- Riesgo de alucinación en conocimiento factual fuera del alcance de la capa SQLite y de los adaptadores LoRA; el modelo está alineado para rechazar consultas fuera de dominio, pero no se han publicado tasas de error en producción.
- No dispone de tool calling genérico, function calling, visión, audio ni modo de razonamiento extendido.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican garantías ni limitaciones adicionales por parte del autor.
- El rendimiento medido corresponde a una Raspberry Pi Zero 2 W concreta; en otros hardware o configuraciones los valores pueden variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/srmortal/SilentVision-4B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs o demos adicionales en la información disponible.
