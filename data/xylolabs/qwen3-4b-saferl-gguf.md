# Xylolabs/Qwen3-4B-SafeRL-GGUF

## Resumen

Qwen3-4B-SafeRL-GGUF es una colección de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un Qwen3 de 4.022.468.096 parámetros (aproximadamente 4B), una familia de transformers densos desarrollada por Alibaba Qwen, aquí en una variante afinada con técnicas de seguridad y alineamiento (SafeRL) según indica el nombre del checkpoint base. Esta publicación no entrena un modelo nuevo, sino que distribuye el modelo base en ocho niveles de cuantización calibrados con imatrix, desde Q2_K hasta Q8_0.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 4B parámetros en hardware de consumo con pérdidas de calidad medibles y documentadas: el autor publica la divergencia KL y el acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada. Esa transparencia en la evaluación de cuantizaciones es poco habitual y facilita elegir el nivel adecuado para cada restricción de memoria.

El paquete está pensado para despliegue local con llama.cpp y es compatible con endpoints, con licencia Apache 2.0 y pesos en formato GGUF. El contexto soportado según la tabla de hardware del autor es de 32K tokens. No se proporcionan datos sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), según el modelo base; detalles no disponibles |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware del autor) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-SafeRL, un transformer denso de aproximadamente 4B parámetros de la familia Qwen3. El sufijo "SafeRL" indica que el checkpoint ha pasado por un proceso de alineamiento orientado a seguridad, presumiblemente mediante aprendizaje por refuerzo, aunque la información disponible no detalla la metodología, los datos ni las etapas de entrenamiento. No se dispone de datos sobre el número de tokens de preentrenamiento, la composición del dataset ni si hubo fases de SFT o DPO.

Esta publicación concreta no entrena pesos: aplica cuantización GGUF con calibración imatrix (matriz de importancia) sobre el checkpoint `1b95ccb8` del modelo base, generando una escalera de ocho niveles. La calibración imatrix ajusta la cuantización según la importancia de cada peso, lo que mejora la fidelidad respecto a cuantizaciones sin calibrar, especialmente en niveles bajos. El autor evalúa cada nivel calculando la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite cuantificar la degradación de forma objetiva.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento y generación de código: capacidades heredadas de la familia Qwen3; no verificadas en la información disponible para esta variante.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking (etiquetas think): no confirmado para esta variante SafeRL.
- Despliegue local con llama.cpp y compatibilidad con endpoints.

## Casos de uso

- Inferencia local en estación de trabajo: con la cuantización Q8_0 (4,28 GB) el modelo cabe holgadamente en una RTX 4090 o 3090 de 24 GB y permite 32K de contexto, adecuado para asistentes locales sin dependencia de la nube.
- Prototipado rápido de chatbots: la variante Q4_K_M (2,50 GB) mantiene un 91,75% de acuerdo top-1 en WikiText-2 y cabe en GPUs de consumo de 8 GB, lo que permite iterar sobre prompts y flujos conversacionales con coste mínimo.
- Despliegue en portátiles y equipos con poca VRAM: Q2_K (1,67 GB) o Q3_K_M (2,08 GB) permiten ejecutar el modelo en hardware modesto, aceptando la pérdida de fidelidad documentada (74,65% y 84,81% de top-1 respectivamente).
- Evaluación de cuantizaciones en pipelines de investigación: las métricas KL y top-1 publicadas permiten comparar el impacto de cada nivel y elegir el punto de equilibrio calidad/memoria para un dominio concreto.
- Servicio de generación de texto autoalojado: al ser compatible con endpoints y Apache 2.0, puede integrarse en servicios internos con llama.cpp como backend sin restricciones de licencia comercial.
- Educación y experimentación: el tamaño de 4B y la disponibilidad de ocho niveles de cuantización lo convierten en un banco de pruebas accesible para estudiar el efecto de la cuantización en la calidad del modelo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente a la referencia BF16), no benchmarks de tareas como MMLU o HumanEval.

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,435808 | 74,65% | 0,465768 | 72,79% |
| Q3_K_M | 2,08 GB | 0,149285 | 84,81% | 0,157652 | 84,25% |
| IQ4_XS | 2,27 GB | 0,058376 | 90,56% | 0,056032 | 90,75% |
| Q4_K_S | 2,38 GB | 0,052518 | 91,17% | 0,053659 | 90,61% |
| Q4_K_M | 2,50 GB | 0,046543 | 91,75% | 0,046023 | 90,77% |
| Q5_K_M | 2,89 GB | 0,015944 | 94,67% | 0,017414 | 94,78% |
| Q6_K | 3,31 GB | 0,005922 | 96,77% | 0,007880 | 96,28% |
| Q8_0 | 4,28 GB | 0,001609 | 98,18% | 0,001653 | 98,11% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,67 GB (Q2_K) y 4,28 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV para el contexto elegido.
- GPU recomendadas según el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí; Q4_K_M (2,50 GB) es viable en GPUs de 8 GB y Q8_0 (4,28 GB) en GPUs de 8-12 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf Xylolabs/Qwen3-4B-SafeRL-GGUF:Q4_K_M`), y por extensión cualquier frontend compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-GGUF | 4,02B | 32K | GGUF (8 niveles) | Apache 2.0 | Cuantizaciones con métricas KL publicadas |
| Qwen/Qwen3-4B-SafeRL | 4,02B | No disponible | Safetensors (BF16) | Apache 2.0 | Modelo base de referencia |
| Qwen3-4B (estándar) | ~4B | No disponible | Safetensors, GGUF | Apache 2.0 | Variante sin el alineamiento SafeRL |

No se dispone de datos de rendimiento comparativo en tareas entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: Q2_K pierde más del 25% de acuerdo top-1 frente a BF16 y Q3_K_M alrededor del 15%; para producción se recomienda Q5_K_M o superior.
- El modelo base tiene 4B parámetros, por lo que su capacidad de razonamiento complejo es limitada frente a modelos de mayor tamaño.
- No se documentan sesgos conocidos, pero al ser un modelo afinado con RL de seguridad, puede presentar rechazos excesivos o comportamientos conservadores ante peticiones legítimas.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación publicada específica para esta variante.
- Idiomas soportados no documentados; el rendimiento fuera del inglés y el chino podría ser inferior.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B-SafeRL.
- El repositorio tiene muy pocas descargas (28) y ningún like, lo que indica escasa validación por parte de la comunidad.
- No se han publicado benchmarks de tareas ni evaluaciones de seguridad independientes para esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
