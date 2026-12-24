# prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2

## Resumen

Qwen4-35B-A3B-NVFP4-DFlash2 es una cabeza de borrador (draft head) para decodificación especulativa, entrenada por los mineros de Prexon y publicada por `prexon-ai`. No es un modelo independiente: funciona únicamente junto al modelo objetivo RadixArk/Qwen4-35B-A3B-NVFP4 dentro de SGLang, acelerando su generación mediante el algoritmo DFLASH.

El proyecto nace de la subred 137 de Bittensor, donde distintos mineros compiten por entrenar la mejor cabeza de borrador sobre un benchmark propio de 2.000 prompts extraídos de conversaciones reales, documentos, código, matemáticas y tareas de agente. Cada ganador se publica y se convierte en la referencia a batir, de modo que las sucesivas versiones mejoran de forma acumulativa: la versión v9 (la publicada) alcanza una longitud de aceptación media de 3,666 frente a 3,193 de la cabeza base pública de RadixArk, lo que supone una ganancia media por prompt del 15,9 %.

Su relevancia actual es práctica: independientemente de la calidad del modelo objetivo, una cabeza de borrador bien entrenada reduce el coste por token generado en despliegues de alto rendimiento, y aquí está disponible con licencia Apache 2.0, en safetensors y con un repositorio de apenas 7,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de borrador (draft head) DFlash2 para decodificación especulativa sobre un transformer MoE (modelo objetivo Qwen4-35B-A3B) |
| Parametros totales | No disponible (el autor advierte de que el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No disponible (el modelo objetivo se denomina 35B-A3B, pero el dato no está confirmado en la información disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue fija `--context-length 8192` y `--chunked-prefill-size 8192` |
| Tipos de cuantizacion | NVFP4 en el modelo objetivo (según su denominación y el `base_model`); la cabeza se sirve con KV cache en `bf16` según la configuración de ejemplo |
| Idiomas soportados | No disponibles oficialmente; el benchmark incluye prompts en varios idiomas (entre ellos, no ingleses vía FineWeb-2) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `sglang`; tamaño del repo: 7,1 GB) |

## Arquitectura y entrenamiento

Se trata de una cabeza de borrador para decodificación especulativa DFLASH integrada en SGLang, pensada para verificar bloques de tokens propuestos frente al modelo objetivo (indicadores `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8` y `--speculative-use-block-verification` en la configuración recomendada). No se dispone de información pública sobre el número de capas, dimensión oculta ni presupuesto de entrenamiento de la cabeza.

El entrenamiento es competitivo y descentralizado: los mineros de Prexon entrenan nuevas cabezas y cada candidata se evalúa frente a la vigente sobre los mismos 2.000 prompts, extraídos en cada sesión de forma fresca de conversaciones reales, instrucciones, documentos, código, matemáticas y tareas de agente. Para ganar debe superar al campeón en más de un 1 % con un 95 % de confianza y no ser más de un 2 % más lenta en ningún tipo de prompt. Las tres últimas ganadoras comparten recompensas. Las versiones v0 (cabeza pública de RadixArk) hasta v9 están disponibles como etiquetas del repositorio.

## Capacidades

- Generación de texto acelerada: actúa como borrador en decodificación especulativa para el modelo objetivo Qwen4-35B-A3B-NVFP4, multiplicando los tokens aceptados por paso del modelo objetivo.
- Modo de razonamiento: la configuración de ejemplo activa `--reasoning-parser qwen4`; el benchmark propio mezcla razonamiento desactivado, alto y xhigh.
- Soporte de tool calling: se configura con `--tool-call-parser qwen4`; el conjunto de evaluación incluye conversaciones con llamadas a herramientas (ToolMind).
- Tareas de agente y razonamiento multi-paso: entrenada y evaluada también sobre sesiones de agente de terminal (AgentTrove), donde la ganancia observada es la más alta (+51,1 %).
- Código: los prompts de código fuente (The Stack) muestran una ganancia del +13,0 %.
- Matemáticas: evaluación sobre FineMath (+10,2 %) y WebInstructSub (+7,1 %).
- Multilingüe: los prompts de FineWeb-2 (no ingleses) muestran una ganancia del +16,8 %.
- No es un modelo autónomo: no genera texto válido sin el modelo objetivo con el que debe emparejarse.

## Casos de uso

- Servicio de chat de alto rendimiento: desplegar el par Qwen4-35B-A3B-NVFP4 más esta cabeza en SGLang con 24 solicitudes concurrentes permite servir conversaciones reales con una longitud de aceptación de 3,227 en WildChat-4,8M, un 14,7 % más que la cabeza base.
- Agentes de terminal y automatización de shell: en sesiones de agente (AgentTrove) la longitud de aceptación sube de 3,622 a 5,467, un 51,1 % de mejora, por lo que es el escenario donde el ahorro de cómputo es mayor.
- Asistentes con tool calling: con prompts de conversación con herramientas (ToolMind) se pasa de 3,230 a 5,909, un +85,8 %, reduciendo la latencia percibida en llamadas encadenadas a funciones.
- Procesamiento de documentos y preguntas sobre páginas web: en prompts de FineWeb y FineWeb-2 se obtienen ganancias del 14,4 % y del 16,8 % respectivamente, útil en pipelines de RAG o resumen de documentos.
- Asistencia a la programación: los prompts sobre código fuente en The Stack pasan de 3,456 a 3,913 (+13,0 %), adecuado para autocompletado y revisión en entornos de desarrollo.
- Tutoría y resolución de problemas matemáticos: WebInstructSub y FineMath rinden 4,192 y 4,103 de longitud de aceptación, lo que reduce el coste en consultas largas de matemáticas.
- Investigación en decodificación especulativa: el repositorio y el benchmark competitivo son un banco de pruebas reproducible (2.000 prompts, configuración de GPU documentada) para estudiar cabezas de borrador en modelos MoE cuantizados a NVFP4.

## Benchmarks y rendimiento

Resultados de la longitud de aceptación (tokens generados por paso del modelo objetivo; mayor es más rápido) sobre el benchmark propio de Prexon, con decodificación voraz, 1.024 tokens de salida por prompt y 24 solicitudes concurrentes. v0 es la cabeza pública de RadixArk; v9 es la versión publicada en este repositorio.

| Dataset | Tipo de prompt | Prompts | v0 | v9 | Ganancia media por prompt |
|---|---|---:|---:|---:|---:|
| WildChat-4.8M | Conversaciones reales de chatbot | 540 | 2,820 | 3,227 | +14,7 % |
| Arena human preference | Conversaciones reales de chatbot | 60 | 2,761 | 3,011 | +9,3 % |
| FineWeb | Peticiones sobre páginas web | 160 | 3,277 | 3,744 | +14,4 % |
| FineWeb-2 | Peticiones sobre páginas web, no en inglés | 100 | 2,858 | 3,332 | +16,8 % |
| The Stack | Peticiones sobre código fuente | 160 | 3,456 | 3,913 | +13,0 % |
| FineMath | Peticiones sobre páginas de matemáticas | 80 | 3,701 | 4,103 | +10,2 % |
| WebInstructSub | Preguntas de matemáticas | 200 | 3,909 | 4,192 | +7,1 % |
| Infinity-Instruct 7M | Instrucciones | 300 | 3,416 | 3,731 | +10,0 % |
| Infinity-Instruct Gen | Instrucciones | 100 | 2,718 | 2,915 | +8,8 % |
| Orca AgentInstruct | Instrucciones | 100 | 3,431 | 3,740 | +10,3 % |
| AgentTrove | Sesiones de agente de terminal | 160 | 3,622 | 5,467 | +51,1 % |
| ToolMind | Conversaciones con llamadas a herramientas | 40 | 3,230 | 5,909 | +85,8 % |
| **Total** | | **2.000** | **3,193** | **3,666** | **+15,9 %** |

Evolución de las versiones ganadoras:

| Version | Fecha | Minero | Longitud de aceptación | Ganancia media sobre v0 |
|---|---|---|---:|---:|
| v0 | – | Cabeza pública de RadixArk | 3,193 | línea base |
| v7 | 2026-12-18 | UID 59 | 3,553 | +12,4 % |
| v8 | 2026-12-19 | UID 102 | 3,609 | +14,3 % |
| v9 | 2026-12-20 | UID 106 | 3,666 | +15,9 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible; la evaluación publicada mide exclusivamente la longitud de aceptación en decodificación especulativa.

## Requisitos de hardware

- VRAM: no disponible para la cabeza por separado. El autor indica expresamente que no debe inferirse el tamaño de pesos ni la VRAM a partir del recuento de parámetros. El repositorio ocupa 7,1 GB en safetensors.
- Configuración probada: una GPU RTX PRO 6000 Blackwell con la imagen `lmsysorg/sglang:v1.0.1`, junto al modelo objetivo en NVFP4, `--dtype bfloat16`, `--kv-cache-dtype bf16` y `--mem-fraction-static 0.85`.
- GPU recomendadas: la documentación solo cita la RTX PRO 6000 Blackwell como entorno validado; no hay datos sobre A100, H100 ni otras tarjetas.
- GPU de consumo: el modelo objetivo es un MoE de 35B cuantizado a NVFP4, por lo que cabe con holgura en GPU de 48 GB o más, pero no hay confirmación en la información disponible de que quepa en tarjetas de consumo de 24 GB junto con la cabeza y la caché KV.
- Opciones de despliegue: únicamente SGLang con el algoritmo DFLASH y verificación por bloques; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de tokens por segundo; la única métrica es la longitud de aceptación (3,666 de media y hasta 5,909 en ToolMind). El benchmark se ejecutó con 24 solicitudes concurrentes a la vez y 1.024 tokens de salida por prompt.

## Comparativa con modelos similares

| Modelo | Tipo | Longitud de aceptación | Licencia | Disponibilidad |
|---|---|---|---|---|
| prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2 (v9) | Cabeza de borrador DFlash2 para Qwen4-35B-A3B-NVFP4 | 3,666 (benchmark de Prexon) | apache-2.0 | Hugging Face, etiquetas v1–v6 y ganadoras v7–v9 |
| RadixArk/Qwen4-35B-A3B-Dflash2 (v0) | Cabeza de borrador pública de referencia | 3,193 en el mismo benchmark | No disponible en la información proporcionada | Hugging Face |
| prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2 (v7 y v8) | Versiones anteriores del mismo campeonato | 3,553 y 3,609 | apache-2.0 | Etiquetas del repositorio |

No hay comparación disponible frente a otras familias de cabezas de borrador (por ejemplo, borradores estándar de decodificación especulativa) ni frente a modelos de la misma categoría entrenados por terceros.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona emparejado con RadixArk/Qwen4-35B-A3B-NVFP4; sin el modelo objetivo no produce generaciones.
- Evaluación propia: las cifras de mejora proceden del benchmark de Prexon, no de las pruebas estándar de RadixArk. Los propios autores advierten de que los mineros entrenan sobre los mismos datasets públicos, por lo que cabe esperar ganancias menores en prompts distintos, como tests estándar de matemáticas y código, donde v0 ya es fuerte.
- La evaluación publicada mide longitud de aceptación, no calidad de las respuestas: no hay datos de MMLU, HumanEval ni GSM8K que respalden el rendimiento del modelo objetivo.
- Distribución del benchmark sesgada hacia conversación: el 30 % de los prompts son charla, frente al 76 % de matemáticas de la evaluación de RadixArk, de modo que las mejoras por tarea no son directamente comparables entre ambos informes.
- Restricción de entorno: la configuración de ejemplo está probada solo con SGLang v1.0.1 y una RTX PRO 6000 Blackwell; el comportamiento en otros backends o versiones no está documentado.
- Límites de contexto: la información disponible no especifica la longitud de contexto de la cabeza ni del modelo objetivo; el ejemplo fija 8.192 tokens, lo que puede resultar insuficiente para documentos muy largos.
- Idioma: no se publica la lista oficial de idiomas soportados; las ganancias en el subconjunto no inglés (FineWeb-2) sugieren generalización multilingüe, pero sin garantías.
- Estabilidad y madurez: el repositorio tiene 146 descargas y 1 like, y fue creado el 2026-12-20; las cabezas se reemplazan cada sesión, por lo que conviene fijar la versión (etiqueta) en producción en lugar de usar `main`.
- Sesgos y alucinaciones: no se dispone de análisis de sesgos ni de tasas de alucinación; la cabeza solo propone tokens que el modelo objetivo verifica, pero no corrige sesgos del modelo base.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para dimensionar hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2
- Modelo objetivo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Cabeza pública v0: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- SGLang: https://github.com/sgl-project/sglang
- Prexon (web): https://prexonai.com
- Panel de la competición: https://dashboard.prexonai.com
- Subred en GitHub: https://github.com/prexon-ai/prexon-subnet
- Datasets del benchmark: WildChat-4.8M (https://huggingface.co/datasets/allenai/WildChat-4.8M), Arena human preference (https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k), FineWeb (https://huggingface.co/datasets/HuggingFaceFW/fineweb), FineWeb-2 (https://huggingface.co/datasets/HuggingFaceFW/fineweb-2), The Stack (https://huggingface.co/datasets/bigcode/the-stack-dedup), FineMath (https://huggingface.co/datasets/HuggingFaceTB/finemath), WebInstructSub (https://huggingface.co/datasets/TIGER-Lab/WebInstructSub), Infinity-Instruct (https://huggingface.co/datasets/BAAI/Infinity-Instruct), Orca AgentInstruct (https://huggingface.co/datasets/mlabonne/orca-agentinstruct-1M-v1-cleaned), AgentTrove (https://huggingface.co/datasets/open-thoughts/AgentTrove), ToolMind (https://huggingface.co/datasets/Nanbeige/ToolMind)
