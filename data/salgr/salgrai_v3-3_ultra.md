# salgr/SalgrAI_v3.3_Ultra

## Resumen

SalgrAI v3.3 Ultra (snapshot `1208`) es un modelo de lenguaje de tipo decoder-only derivado de Qwen2.5-Coder-1.5B-Instruct mediante poda y destilación, desarrollado por el autor independiente "salgr". Con 964.310.528 parámetros reales (por debajo del 1B), se presenta como la evolución de SalgrAI v3.1 Ultra sobre la misma arquitectura Qwen2 comprimida, manteniendo 28 capas, anchura MLP de 5.376, GQA con 12 cabezas de atención y 2 KV heads, y un contexto de 32.768 tokens. Su vocabulario podado es de 75.776 tokens.

El modelo está orientado a generación de texto conversacional y código, con el ruso como idioma principal y el inglés para programación y chat. Su rasgo diferencial es una persona informal rusa ("tú", sin registro corporativo), endurecimiento anti-bucle y una velocidad de respuesta directa sin modo "thinking" (sin sobrecarga de etiquetas think). Se distribuye en BF16 safetensors y en GGUF (F16, Q8_0, Q4_K_M), con este último ocupando solo 579 MB.

Es relevante para quienes necesitan un modelo ultraligero desplegable en CPU o GPU de gama baja, con licencia Apache-2.0 y un perfil de rendimiento medido en su propio benchmark SBKCB. No obstante, su ecosistema de evaluación es propietario del autor y su adopción en la comunidad es prácticamente nula (0 descargas, 0 likes en el momento de la ficha).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 decoder-only podado (transformer denso, GQA) |
| Parámetros totales | 964.310.528 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | BF16, F16 (GGUF), Q8_0 (GGUF), Q4_K_M (GGUF) |
| Idiomas soportados | Ruso (principal), inglés (código y chat) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (F16, Q8_0, Q4_K_M) |

Detalles adicionales de arquitectura: 28 capas, hidden size 1.536, 12 cabezas de atención con 2 KV heads (GQA), FFN de 5.376, embeddings atados (tied embeddings), vocab_size 75.776. Plantilla de chat ChatML (`chat_template.jinja`). Parámetros de muestreo recomendados: temperature 0.35, top_k 30, top_p 0.85, repetition_penalty 1.06.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen2 podado y destilado a partir de Qwen2.5-Coder-1.5B-Instruct, pasando por una cadena intermedia (SalgrAI v3 Ultra Full de 1,54B y SalgrAI v3.1 Ultra). La poda reduce el backbone hasta los 964M de parámetros mediante reducción de la anchura MLP a 5.376 y del vocabulario a 75.776 tokens, conservando 28 capas y el esquema de atención GQA con 2 KV heads. Los embeddings están atados para ahorrar parámetros.

La model card menciona destilación y DPO como parte del proceso de ajuste, además de un endurecimiento específico anti-bucle para idiomas no vistos, dibujo ASCII y listas. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni los detalles del pipeline de RLHF/DPO. El modelo opera en modo directo sin razonamiento explícito (sin etiquetas think), lo que reduce latencia a costa de capacidad de razonamiento multi-paso.

## Capacidades

- Generación de texto conversacional en ruso informal, con persona definida (trato de "tú", tono cercano, sin registro corporativo).
- Generación y depuración de código, con énfasis en Python y trazas de ejecución (code_exec, code_trace).
- Instrucciones y seguimiento de formato (IFEval en ruso), con gestión de memoria y límites de contexto en diálogo.
- Matemáticas y lógica básica, con menor rendimiento en aritmética de varios dígitos sin herramientas externas.
- Conocimiento enciclopédico limitado y razonamiento STEM básico.
- Generación de mini-aplicaciones funcionales verificadas (Snake en Python tkinter, Snake en HTML5 Canvas, calculadoras en Python y HTML5).
- Manejo de incertidumbre honesta ante premisas absurdas o posteriores al corte de conocimiento.
- Soporte de tool calling / function calling: no disponible (no documentado en la información).
- Soporte de agentes y multi-step reasoning: no disponible (modo no-thinking).
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: limitadas a ruso e inglés.

## Casos de uso

- Asistente conversacional en ruso para atención al cliente informal: el modelo mantiene conversaciones multi-turno con un tono cercano y coherente gracias a su persona entrenada y a la ventana de 32.768 tokens, adecuado para soporte de bajo coste en CPU.
- Generación de código en producción ligera: puede integrarse en pipelines de CI/CD para autocompletar fragmentos, generar tests o depurar trazas de ejecución en Python, con un rendimiento medido de 40/70 en coding en el benchmark del autor.
- Despliegue en dispositivos de borde o entornos sin GPU: la variante Q4_K_M de 579 MB permite ejecutar el modelo en CPU con llama.cpp u Ollama, ideal para prototipos, demos y aplicaciones offline.
- Generación de mini-aplicaciones y utilidades web: el modelo produce código HTML5/Canvas y Python tkinter funcional, útil para herramientas internas de generación de prototipos rápidos.
- Educación y tutoría básica en ruso: puede explicar conceptos de programación y resolver ejercicios sencillos, con la advertencia de que su conocimiento enciclopédico y matemático es limitado.
- Chatbot de bajo consumo para integración en aplicaciones móviles o embebidas: el tamaño reducido y la latencia directa (sin modo thinking) lo hacen apto para respuestas rápidas en entornos con recursos restringidos.
- Filtrado y clasificación de texto en ruso/inglés: puede usarse para tareas de formato y seguimiento de instrucciones (IFEval en ruso, 13/20) en pipelines de preprocesamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en su benchmark propietario SBKCB (no verificado de forma independiente):

| Benchmark | SalgrAI v3.3 Ultra | Referencia comparada |
|---|---|---|
| SBKCB V2.0 (300 tareas) | 132/300 (44,0%) | v3.1 Ultra: 99/300 (33,0%) |
| SBKCB V2.0 Coding | 40/70 (57,1%) | Qwen2.5-Coder-1.5B-Instruct: 40/70; Qwen2.5-Coder-1.5B: 10/25 en trace |
| SBKCB V2.0 Instrucciones/Memoria/Límites | 34/50 (68,0%) | Gemma 3 1B IT: 34/50 |
| SBKCB V2.0 Matemáticas y lógica | 29/80 (36,2%) | v3.1 Ultra: 15/80 |
| SBKCB V2.0 Conocimiento | 29/100 (29,0%) | v3.1 Ultra: 29/100 |
| SBKCB V1.0 (150 tareas, F16) | 115/150 (76,7%) | Coding 18/20 (90%) |
| SBKCB V1.0 (150 tareas, Q4_K_M) | 115/150 (76,7%) | Coding 18/20 (90%) |
| SBKCB V1.0 (150 tareas, Q8_0) | 114/150 (76,0%) | — |
| SBKCB V1.0 (150 tareas, BF16) | 113/150 (75,3%) | Coding 17/20 (85%) |
| Perplejidad prosa rusa (held-out) | 8,64 | v3.1 Ultra: 9,95; v3 Ultra Full 1,54B: 11,94 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en BF16/F16, unos 1 GB en Q8_0 y unos 0,6 GB en Q4_K_M (más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); en A100/H100 el modelo queda sobredimensionado y el cuello de botella será el ancho de banda.
- Cabe en GPU de consumo: sí, en todas las GPU modernas de consumo, e incluso en iGPU y CPU.
- Opciones de despliegue: `transformers` (BF16), `llama.cpp` / `llama-server` (GGUF), Ollama (importando el GGUF), y text-generation-inference (etiqueta `text-generation-inference` presente, aunque no se detalla configuración).
- Latencia y throughput estimados: no disponibles de forma numérica; el autor destaca "velocidad directa no-thinking" y el uso en CPU con Q4_K_M de 579 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (SBKCB V2.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SalgrAI v3.3 Ultra | 964M | 32.768 | 132/300 (44,0%) | Apache-2.0 | HF (0 descargas) |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 | Coding 40/70 (según autor) | Apache-2.0 | HF, ampliamente adoptado |
| Gemma 3 1B IT | ~1B | no disponible | Instrucciones/Safety 34/50 (según autor) | Gemma license | HF, ampliamente adoptado |
| SalgrAI v3.1 Ultra | ~964M | 32.768 | 99/300 (33,0%) | Apache-2.0 | HF (modelo predecesor) |

La comparación se basa exclusivamente en el benchmark propietario del autor; no hay datos independientes que permitan contrastar con MMLU, HumanEval o GSM8K. En tamaño y contexto es comparable a Qwen2.5-Coder-1.5B-Instruct, del que deriva, pero con menos parámetros y un vocabulario podado.

## Limitaciones y advertencias

- Modelo de capacidad pequeña (964M): conocimiento enciclopédico limitado (29/100 en conocimiento del SBKCB V2.0), biografías oscuras y aritmética compleja de varios dígitos sin herramientas externas.
- Prosa creativa abierta y razonamiento profundo por debajo de modelos mayores; el autor recomienda su variante de 3,85B para razonamiento pesado o visión.
- Idioma: solo ruso e inglés; el rendimiento en otros idiomas no está documentado y el autor menciona endurecimiento anti-bucle para idiomas no vistos.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en trivia y datos posteriores al corte de entrenamiento (backbone de 2024).
- Benchmarks propietarios (SBKCB) no verificados de forma independiente; los resultados deben tomarse con cautela.
- Adopción comunitaria nula en el momento de la ficha (0 descargas, 0 likes), lo que implica ausencia de validación externa y soporte limitado.
- Licencia Apache-2.0 permite uso comercial, pero se debe revisar `NOTICE` por posibles atribuciones heredadas del modelo base Qwen.
- Modo no-thinking: no dispone de razonamiento explícito multi-paso, lo que limita tareas de agentes complejos.
- No se documentan capacidades de tool calling ni function calling, lo que restringe su uso en pipelines de agentes con herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salgr/SalgrAI_v3.3_Ultra
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- README en ruso: README_RU.md (referenciado en la model card, dentro del repositorio)
- Informes de benchmark: carpeta `eval/` del repositorio (`sbkcb_v2_bf16.json`, `sbkcb_v1_bf16.json`, `sbkcb_v1_*_gguf.json`)
- Script de chat de ejemplo: `chat_example.py` en el repositorio
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
