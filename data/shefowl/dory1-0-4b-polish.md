# shefowl/Dory1.0-4B-Polish

## Resumen

Dory1.0-4B-Polish es un ajuste fino del modelo NVIDIA Nemotron-Labs Dory1.0-4B-BF16, desarrollado por el usuario independiente shefowl. El modelo base es un transformer con arquitectura de bloques recurrentes ("looped"), entrenado originalmente en inglés y código, que entiende el polaco pero lo escribe con numerosos errores gramaticales. Esta adaptación tiene como objetivo convertir ese modelo en un generador de texto competente en polaco mediante preentrenamiento continuado y ajuste supervisado.

El proceso combina 30 millones de tokens de preentrenamiento continuado en polaco (85% FineWeb-2 Polish, 15% FineWeb-Edu English), un ajuste supervisado sobre datos sintéticos evaluados por un juez y una ronda adicional de SFT sobre las propias respuestas del modelo corregidas por Mistral Large. El resultado reduce los errores de lenguaje de 3,77 a 1,64 por cada 100 palabras en la evaluación de escritura del autor.

Se trata de un artefacto de investigación no oficial, no afiliado a NVIDIA, con licencia OpenMDW-1.1 y soporte para polaco e inglés. Su relevancia radica en demostrar que un modelo de 4B parámetros con arquitectura recurrente puede adaptarse a un idioma no cubierto en su entrenamiento original mediante un presupuesto de cómputo relativamente modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bloques recurrentes (looped); arquitectura nativa `dory` en transformers |
| Parámetros totales | 3.975.229.440 (aproximadamente 4B) |
| Parámetros activos | No aplica (no es MoE); 1,47B de 4B en bloques de entrada y salida, bloque recurrente compartido congelado durante CPT |
| Longitud de contexto | No disponible (el entrenamiento usó secuencias de 2048 tokens) |
| Tipos de cuantización | GGUF Q8_0 a Q4_K_M (con matriz de importancia para polaco); BF16 en safetensors |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `dory` del checkpoint base de NVIDIA: un transformer con bloques recurrentes que se ejecutan en bucle (2 loops en entrenamiento y evaluación). Durante el preentrenamiento continuado se congeló el bloque recurrente compartido y se entrenaron únicamente los bloques de entrada y salida (1,47B de los 4B parámetros totales), con optimizador cosine, LR 2e-5, 65.000 tokens por paso, secuencias de 2048 tokens y renormalización de pesos tras cada paso (esquema nGPT).

El pipeline de datos consta de tres fases: (1) CPT con 30M tokens de FineWeb-2 Polish (85%) y FineWeb-Edu English (15%), seguido de SFT sobre el dataset `polish-sft-synthetic`; (2) una ronda de SFT sobre 3.000 respuestas propias corregidas con ediciones mínimas por Mistral Large, más 1.500 filas de replay, con LR 5e-6 durante 1 época. El SFT usó 2 épocas con LR 1e-5 y thinking desactivado. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en polaco e inglés.
- Escritura cotidiana: mensajes, correos, notas y textos breves en polaco.
- Razonamiento básico y respuesta a instrucciones (heredado del modelo base).
- Generación de código (capacidad del modelo base, no reforzada en esta adaptación).
- Soporte de plantilla de chat con control de thinking (`enable_thinking=False`).
- Comprensión lectora en polaco (con degradación respecto al base: Belebele pl 41,1 → 38,0).
- No se documenta soporte de tool calling, function calling ni capacidades multimodales.

## Casos de uso

- Generación de correspondencia cotidiana en polaco: el modelo puede redactar mensajes breves a vecinos, correos informales o notas, como demuestra el ejemplo de la model card, con una tasa de error gramatical de aproximadamente 1,64 por cada 100 palabras.
- Redacción de textos cortos en polaco para prototipos: adecuado para generar borradores que un humano revise después, dado que la fluidez evaluada es de 3,70 sobre 5.
- Investigación sobre adaptación lingüística: sirve como caso de estudio reproducible de CPT + SFT + autocorrección sobre un modelo de 4B con arquitectura recurrente.
- Evaluación comparativa de modelos pequeños en polaco: el autor publica el dataset `polish-writing-eval` con 454 prompts, útil para medir otros modelos en la misma tarea.
- Despliegue local con llama.cpp: los GGUF Q4_K_M permiten ejecución en hardware de consumo, útil para demos offline en polaco.
- Filtrado o reescritura de textos en polaco en pipelines de datos: con supervisión humana por la tasa de alucinación y errores restantes.

## Benchmarks y rendimiento

Evaluación `polish-writing-eval`: 454 prompts de escritura cotidiana, decodificación greedy, 2 loops, juez Mistral Large (diciembre de 2026). Menos errores es mejor; intervalo bootstrap del 95% sobre los prompts.

| Modelo | Errores de lenguaje / 100 palabras | Fluidez (1–5) | Tarea (1–5) | Loops |
|---|---:|---:|---:|---:|
| Aion-1.0-Instruct-2.3B-Polish | 1,19 (1,05–1,33) | 3,65 | 3,24 | 29% |
| Ministral 3B | 1,26 (1,16–1,37) | 3,85 | 4,03 | 5% |
| **Dory1.0-4B-Polish** | **1,64** (1,46–1,82) | 3,70 | 3,72 | 18% |
| Dory1.0-4B original | 3,77 (3,54–3,99) | 2,16 | 2,67 | 19% |

FLORES-200 devtest (nats por pasaje relativos al inglés): original 1,97 → este modelo 1,60.

Progresión del recipe (errores / 100 palabras): original 3,77 → CPT + SFT 2,11 → SFT sobre respuestas autocorregidas 1,64.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo para pesos (3,97B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en GGUF Q8_0: aproximadamente 4,2 GB; en Q4_K_M: aproximadamente 2,5 GB.
- GPU recomendadas: A100 o H100 para BF16 con throughput alto; RTX 4090 (24 GB) para BF16 con margen amplio; RTX 3090/4080 (16–24 GB) para BF16 o Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantizaciones Q4_K_M o Q8_0.
- Opciones de despliegue: transformers 5.25 o superior (arquitectura `dory` nativa, `use_kernels=False`), llama.cpp mediante el fork indicado en la model card del base para los GGUF. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Errores / 100 palabras (polaco) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Dory1.0-4B-Polish | 3,97B | no disponible | 1,64 | OpenMDW-1.1 | Hugging Face |
| Aion-1.0-Instruct-2.3B-Polish | 2,3B | no disponible | 1,19 | no disponible | Hugging Face |
| Ministral 3B | 3B | no disponible | 1,26 | no disponible | Hugging Face |
| Dory1.0-4B original | 3,97B | no disponible | 3,77 | OpenMDW-1.1 | Hugging Face |

## Limitaciones y advertencias

- Sigue cometiendo errores gramaticales: aproximadamente uno cada 60 palabras, más que la adaptación Aion del mismo autor, que tuvo seis veces más preentrenamiento en polaco.
- La comprensión lectora en polaco empeora respecto al base: Belebele pl 41,1 → 38,0 (el inglés mejora de 56,6 a 58,3). El CPT aporta escritura fluida, no comprensión.
- El checo y otros idiomas no objetivo se degradan: FLORES Czech 615 → 665 nats por pasaje.
- Bucles en aproximadamente una de cada seis respuestas con decodificación greedy; se recomienda limitar `max_new_tokens`.
- Los hechos son débiles, como en el modelo base a este tamaño; riesgo de alucinación relevante.
- Sin ajuste de seguridad adicional más allá del del modelo base; es un artefacto de investigación, no un producto.
- La fusión lineal con el modelo base (0,5 o 0,75) no ayuda: recupera algo de checo a costa de más errores, menor fluidez y más bucles.
- La penalización por repetición (1,05 / 1,1) reduce los bucles del 17% al 9% / 3% pero eleva los errores de 2,11 a 2,55 / 2,93 (medido antes de la autocorrección).
- Requiere transformers 5.25 o superior; los GGUF necesitan un fork específico de llama.cpp.
- Licencia OpenMDW-1.1: revisar sus términos antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/Dory1.0-4B-Polish
- GGUF: https://huggingface.co/shefowl/Dory1.0-4B-Polish-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Dataset de evaluación: https://huggingface.co/datasets/shefowl/polish-writing-eval
- Dataset SFT sintético: https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Adaptación Aion-1.0-Instruct-2.3B-Polish: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
