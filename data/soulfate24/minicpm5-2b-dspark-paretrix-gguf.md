# Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF

## Resumen

MiniCPM5-2B-DSpark-Paretrix-GGUF es una familia de cuantizaciones GGUF del modelo MiniCPM5-2B de OpenBMB, generada por Soulfate24 mediante su suite Paretrix. El modelo base es un transformer de 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) orientado a generación de texto, contexto largo, tool calling y despliegue en dispositivos edge. La variante DSpark añade un módulo de decodificación especulativa (draft model) que permite acelerar la inferencia en llama.cpp.

La relevancia de esta publicación no reside en un modelo nuevo, sino en la metodología de cuantización: en lugar de aplicar un único bitwidth uniforme a toda la red, Paretrix mide la sensibilidad de cada clase de tensores frente a los logits en BF16 y planifica cada nivel de compresión mediante un problema de mochila exacto. El resultado son cuantizaciones híbridas que, según la model card, dominan estrictamente a las cuantizaciones estándar de llama.cpp en la mayoría de los niveles de tamaño.

El repositorio ocupa 44,3 GB e incluye múltiples variantes (desde Q8_0 hasta Femto-21pc), lo que permite elegir un compromiso entre fidelidad y tamaño según el hardware disponible. La licencia Apache 2.0 y el soporte de llama.cpp lo hacen apto para producción y despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5, compatible con llama.cpp) |
| Parámetros totales | 2.516.756.480 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (etiquetado como long-context) |
| Tipos de cuantización | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo también etiquetado con transformers) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer de aproximadamente 2,5 mil millones de parámetros. Los tags y datasets asociados (Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609, UltraData-RL-2609) indican un pipeline de entrenamiento que combina preentrenamiento con datos web filtrados, datos matemáticos y de código, seguido de fases de SFT y RL orientadas a agentes y tool calling. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

La innovación principal de esta publicación es la cuantización Paretrix. El proceso parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensores individualmente a cada tipo de cuantización y mide la desviación frente a los logits en BF16. Con esas mediciones, un problema de mochila exacto planifica cada nivel de compresión, y un duelo en el régimen de veredicto (contexto 4096×8) decide si el plan sustituye al campeón anterior. Además, la variante DSpark incorpora un módulo de decodificación especulativa que actúa como draft model para acelerar la generación en llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Soporte de contexto largo (etiquetado como long-context; longitud exacta no disponible).
- Tool calling y function calling, según los tags y los datasets de SFT/RL orientados a agentes.
- Razonamiento multi-paso y flujos de agente, respaldado por los datasets UltraData-SFT-Agent y UltraData-RL.
- Capacidades matemáticas y de código, derivadas de los datasets UltraData-Math y UltraData-Code.
- Decodificación especulativa mediante el módulo DSpark (draft model), que acelera la inferencia en llama.cpp.
- Despliegue on-device y edge, con múltiples niveles de cuantización para adaptarse a distintos presupuestos de memoria.

## Casos de uso

- Asistente conversacional en dispositivo: con cuantizaciones de 1,2-1,5 GB (Pico-24pc, Nano-27pc, Mini-30pc), el modelo puede ejecutarse en portátiles y mini-PC sin GPU dedicada, gestionando conversaciones multi-turno en inglés o chino.
- Agente con tool calling en producción: los datasets de SFT-Agent y RL sugieren un ajuste específico para invocar funciones; puede integrarse en pipelines que requieran llamadas a APIs externas con pasos intermedios de razonamiento.
- Generación de código asistida en IDE: la variante Quality-36pc (1,7 GB) ofrece un equilibrio razonable entre fidelidad (ΔPPL +0,09) y tamaño para autocompletado y explicación de código en local.
- Procesamiento de documentos largos: el etiquetado long-context permite resumir o extraer información de documentos extensos, aunque la longitud exacta de contexto no está confirmada en la información disponible.
- Despliegue en edge con llama.cpp: la variante Compact-33pc (1,6 GB) iguala aproximadamente a Q5_K_M-imx estándar (1,7 GB) con menor tamaño, adecuada para entornos con memoria limitada.
- Servicio de inferencia de bajo coste: la variante Fidelity-48pc (2,3 GB) mantiene una fidelidad cercana a Q8_0 (ΔPPL +0,02 frente a +0,01) con un 10 % menos de tamaño, útil en servidores con múltiples instancias.
- Aceleración mediante decodificación especulativa: el módulo DSpark actúa como draft model en llama.cpp, reduciendo la latencia en tareas de generación larga cuando se dispone de la GPU adecuada.

## Benchmarks y rendimiento

Los datos disponibles son métricas de cuantización (perplejidad, divergencia KL, RMS Δp y top-p) medidas frente al modelo en BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación tal como figuran en la model card:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 2556 | 11,9747 | +0,0145 | 0,0015 | 1,02 % | 97,8 % |
| Fidelity-48pc | 2309 | 11,9815 | +0,0213 | 0,0025 | 1,29 % | 97,3 % |
| Precision-42pc | 2032 | 11,9826 | +0,0224 | 0,0043 | 1,70 % | 96,5 % |
| Q6_K-imx (stock) | 1974 | 12,0129 | +0,0526 | 0,0059 | 1,92 % | 95,8 % |
| Quality-36pc | 1758 | 12,0520 | +0,0918 | 0,0106 | 2,61 % | 94,5 % |
| Q5_K_M-imx (stock) | 1724 | 12,1174 | +0,1571 | 0,0171 | 3,41 % | 93,3 % |
| Compact-33pc | 1621 | 12,1503 | +0,1901 | 0,0169 | 3,38 % | 93,2 % |
| Mini-30pc | 1484 | 12,3077 | +0,3474 | 0,0342 | 4,77 % | 90,9 % |
| IQ4_XS-imx (stock) | 1358 | 12,4567 | +0,4965 | 0,0712 | 6,72 % | 87,0 % |
| Nano-27pc | 1348 | 12,4412 | +0,4810 | 0,0521 | 5,88 % | 88,9 % |
| Pico-24pc | 1210 | 12,7422 | +0,7820 | 0,0957 | 7,82 % | 84,7 % |
| IQ3_M-imx (stock) | 1169 | 13,9382 | +1,9779 | 0,2027 | 11,87 % | 78,5 % |
| Femto-21pc | 1071 | 14,1412 | +2,1810 | 0,2043 | 11,80 % | 77,0 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 1,1 GB (Femto-21pc) y 2,6 GB (Q8_0), a los que hay que sumar la memoria del contexto y del módulo DSpark.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para las variantes pequeñas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles en función de la variante y del tamaño de contexto.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de consumo modernas (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) e incluso en iGPUs y CPUs con llama.cpp.
- Opciones de despliegue: llama.cpp (motor de referencia, build 12420 según la model card), Ollama y otros frontends compatibles con GGUF; el repo también está etiquetado con transformers, aunque el formato principal es GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa con DSpark está diseñada para reducir la latencia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-DSpark-Paretrix (este) | 2,52 B | No disponible (long-context) | Apache 2.0 | GGUF | Cuantizaciones híbridas Paretrix con draft DSpark |
| MiniCPM5-2B (base) | 2,52 B | No disponible | Apache 2.0 | Safetensors/GGUF | Modelo original de OpenBMB, sin cuantización Paretrix |
| MiniCPM5-2B-DSpark | 2,52 B | No disponible | Apache 2.0 | Safetensors | Variante con módulo de decodificación especulativa, sin cuantizar |
| Qwen2.5-3B | 3,09 B | 32 768 | Apache 2.0 | Safetensors/GGUF | Alternativa de tamaño similar con contexto documentado |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos web (Ultra-FineWeb) es probable que herede sesgos presentes en esos corpus.
- Riesgo de alucinación: no cuantificado; los modelos de 2,5 B tienden a alucinar más que modelos mayores, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado. La longitud exacta de contexto no está confirmada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento.
- Caveats para producción: las cuantizaciones por debajo de Quality-36pc muestran degradaciones notables de perplejidad (ΔPPL superior a +0,19 en Compact-33pc y +0,35 en Mini-30pc); para tareas sensibles a la fidelidad se recomienda Fidelity-48pc o Precision-42pc. La decodificación especulativa con DSpark requiere configuración adicional en llama.cpp y puede no estar soportada en todos los frontends.
- El repositorio es una cuantización de terceros, no una publicación oficial de OpenBMB; la reproducibilidad depende de la metodología Paretrix descrita en su model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset UltraX-Preview: https://huggingface.co/datasets/openbmb/UltraX-Preview
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Dataset UltraData-SFT-Agent-2609: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- Dataset UltraData-RL-2609: https://huggingface.co/datasets/openbmb/UltraData-RL-2609
