# OrkhonAI/Orkhon-Bilge-9B-base-GGUF

## Resumen

Orkhon-Bilge-9B-base-GGUF es la conversión a formato GGUF de los pesos del modelo base Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación en informática de Turquía). El modelo cuenta con aproximadamente 9.031 millones de parámetros y está orientado a la generación de texto en turco e inglés, con especial énfasis en el idioma turco. Esta versión GGUF la publica OrkhonAI para su uso con llama.cpp y runtimes compatibles.

Se trata de un modelo base, no ajustado para seguir instrucciones ni para conversación: su función es la compleción de texto plano. La model card advierte explícitamente de que puede repetirse y de que no es adecuado para responder preguntas. Para uso conversacional, el autor remite a su variante Tigin-9B-Instruct-GGUF.

La relevancia técnica de esta publicación radica en que el modelo emplea un pre-tokenizador propio (`bilge`), cuyo soporte se integró en llama.cpp mediante el commit `5303dd9c7bf2ce61248dff810d091d7b5a5b9f89`. Hasta que los runtimes incorporen ese soporte, herramientas como LM Studio fallan al cargar los ficheros con el error `unknown pre-tokenizer type: 'bilge'`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun pesos de 9B) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (ficheros publicados); MLX 4-bit en repo separado |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other", ver LICENSE) |
| Formato de pesos | GGUF (llama.cpp); MLX 4-bit en repo aparte |
| Modelo base | BILGEM-AI/Bilge-9B-base (revision 80a1afcddd45b33cebad7924d3233316d33dde88) |
| Tamano del repo | 15.1 GB |
| Pre-tokenizador | `bilge` (requiere soporte en el runtime) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de su condición de modelo base de 9B parámetros. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Los pesos originales son de TÜBİTAK BİLGEM y OrkhonAI se limita a convertirlos sin modificar a GGUF, preservando el formato de compleción de texto plano del modelo original.

La innovación técnica destacable de esta publicación no está en el modelo en sí, sino en el soporte del tokenizador `bilge` dentro de llama.cpp. El autor documenta que el tokenizador sin modificar coincide con Hugging Face en los 20.580 IDs de token de su conjunto de 247 textos de prueba, para cada uno de los cuatro ficheros GGUF públicos. Forzar el tokenizador por defecto de builds antiguos incrementó un 7,75% el recuento de tokens en la muestra turca y alteró la continuación greedy, lo que subraya la importancia de usar una build con soporte nativo.

## Capacidades

- Generación de texto plano (compleción), no conversación ni instrucciones.
- Continuación de secuencias en turco e inglés.
- Manejo del tokenizador específico `bilge`, con coincidencia exacta de IDs frente a Hugging Face.
- No soporta tool calling ni function calling de forma nativa (es un modelo base).
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües limitadas a turco e inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Compleción de texto en turco: el modelo continúa secuencias de texto plano, como demuestra el ejemplo de la model card completando los días de la semana ("Pazartesi, salı, çarşamba," → "perşembe, cuma, cumartesi ve pazar"). Adecuado para tareas de autocompletado donde no se requiere instrucción.
- Generación de borradores y texto libre en turco: útil para producir texto continuo a partir de un prefijo, por ejemplo en herramientas de escritura asistida que no dependan de formato conversacional.
- Evaluación comparativa de tokenizadores: sirve como banco de pruebas para verificar la fidelidad del pre-tokenizador `bilge` frente a la implementación de Hugging Face en pipelines de validación.
- Investigación sobre modelos base turcos: apropiado para estudiar el comportamiento de un modelo base de 9B en tareas de compleción en turco dentro de entornos de investigación.
- Punto de partida para fine-tuning: al ser un modelo base, puede servir como base para ajustes posteriores orientados a tareas específicas, siempre que se respete la licencia.
- Despliegue local con llama.cpp: gracias a las cuantizaciones Q4_K_M y Q8_0, puede ejecutarse en estaciones de trabajo y GPUs de consumo para pruebas de inferencia de compleción.

## Benchmarks y rendimiento

La model card incluye una reproducción de benchmarks del modelo base en BF16 (media no ponderada del 60,25% frente al 59,29% de la card original), así como un control con Qwen3-8B-Base bajo el mismo arnés.

| Dataset | Reproduccion Bilge-9B | Card original | Control Qwen3-8B (mismo arnes) | Control Qwen (card BILGEM) |
|---|---|---|---|---|
| ARC-Challenge-TR | 829/1.172 (70,73%) | 54,35% | 938/1.172 (80,03%) | 52,90% |
| GSM8K-TR | 707/1.319 (53,60%) | 51,48% | 1.005/1.319 (76,19%) | 66,34% |
| HellaSwag-TR | 780/1.554 (50,19%) | 58,40% | 964/1.554 (62,03%) | 50,51% |
| PIQA-TR | 1.222/1.838 (66,49%) | 72,91% | 1.327/1.838 (72,20%) | 64,04% |
| Media macro | no disponible | no disponible | 72,61% | 58,45% |

Además, se documenta una comparación de tokenizadores forzados sobre los 1.172 ítems de ARC-Challenge-TR con Q4_K_M:

| Pre-tokenizador GGUF | Correctas | Nuevas correctas | Nuevas incorrectas |
|---|---|---|---|
| bilge | 842/1.172 (71,84%) | 0 | 0 |
| default | 852/1.172 (72,70%) | 33 | 23 |
| qwen2 | 834/1.172 (71,16%) | 7 | 15 |

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 15,1 GB; Q4_K_M y Q8_0 son los ficheros publicados (Q8_0 requiere más memoria que Q4_K_M). El build MLX 4-bit reporta 5,1 GB de pesos y 5,1 GB de pico de memoria.
- GPU recomendadas: RTX 4070 Ti de 12 GB (probada con CUDA en Ubuntu), Apple Silicon (Mac Studio M2 Ultra de 128 GB y MacBook Pro M5 Pro de 48 GB).
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 12 GB o superiores; el build MLX 4-bit cabe en configuraciones con ~6 GB de memoria.
- Opciones de despliegue: llama.cpp (build con soporte del commit `5303dd9c7bf2ce61248dff810d091d7b5a5b9f89` o posterior), imagen Docker `ghcr.io/ggml-org/llama.cpp:light-b13209`, mlx-lm 0.32.2 para el build MLX. LM Studio falla con `unknown pre-tokenizer type: 'bilge'` en las versiones probadas.
- Rendimiento Q4_K_M (llama-bench `-p 512 -n 128 -r 5 -ngl 99 -fa 1`):

| Dispositivo | Tokens/s de prompt | Tokens/s generados |
|---|---:|---:|
| Mac Studio M2 Ultra, 128 GB | 850,5 | 76,8 |
| MacBook Pro M5 Pro, 48 GB | 1.047,5 | 49,7 |
| NVIDIA RTX 4070 Ti, 12 GB (Ubuntu, CUDA) | 6.013,9 | 84,0 |

- El build MLX 4-bit en Mac Studio genera aproximadamente 95-99 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media macro, mismo arnes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orkhon-Bilge-9B-base-GGUF | 9,03B | no disponible | 60,25% (media de 4 sets) | bilge-community-1.0 | GGUF y MLX |
| Qwen3-8B-Base (control) | 8B | no disponible | 72,61% | no disponible | no disponible |
| Tigin-9B-Instruct-GGUF (OrkhonAI) | 9B | no disponible | no disponible | no disponible | GGUF, mismo tokenizador |

El control con Qwen3-8B-Base bajo el mismo arnés supera a Bilge-9B en las cuatro tareas evaluadas, con una media macro de 72,61% frente a la reproducción de Bilge. La variante Tigin-9B-Instruct es la opción conversacional del mismo autor y requiere el mismo tokenizador `bilge`.

## Limitaciones y advertencias

- Es un modelo base: puede repetirse e inventar hechos; la model card lo declara no apto para responder preguntas.
- No está ajustado para seguir instrucciones ni para conversación; para chat debe usarse Tigin-9B-Instruct.
- Requiere un runtime con soporte del pre-tokenizador `bilge`; LM Studio (llmster 0.1.5+1, motor 2.86.1) falla al cargar Q4_K_M. Cambiar la etiqueta del tokenizador altera los IDs de token y el comportamiento.
- Riesgo de alucinación inherente a un modelo base sin alineación.
- Idiomas limitados a turco e inglés; no se documenta cobertura adicional.
- La licencia bilge-community-1.0 es de tipo "other"; deben revisarse las condiciones en el fichero LICENSE antes de cualquier uso comercial.
- La configuración de evaluación original está incompletamente especificada, lo que dificulta reproducir exactamente las cifras de la card de BİLGEM.
- La longitud de contexto no se documenta en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Revision de los pesos fuente: https://huggingface.co/BILGEM-AI/Bilge-9B-base/tree/80a1afcddd45b33cebad7924d3233316d33dde88
- Variante instruct: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-GGUF
- Build MLX 4-bit: https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-MLX-4bit
- Licencia Bilge: https://bilge.gov.tr/license
- Commit de llama.cpp con soporte del tokenizador: https://github.com/ggml-org/llama.cpp/commit/5303dd9c7bf2ce61248dff810d091d7b5a5b9f89
- Pull request fusionado: https://github.com/ggml-org/llama.cpp/pull/34408
- Propuesta original: https://github.com/ggml-org/llama.cpp/pull/34397
- Documentacion Docker de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/b13209/docs/docker.md
- Documentacion de runtimes de LM Studio: https://lmstudio.ai/docs/cli/runtime/runtime
