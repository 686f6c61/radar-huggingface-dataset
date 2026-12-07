# Shokou1/Qwen4-35B-A3B-Looped-2x-Q3

## Resumen

Looped Qwen4-35B-A3B · 2x-q3 es una distribución GGUF experimental del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario independiente Shokou1. No se trata de un modelo entrenado desde cero, sino de un parche de runtime para llama.cpp que hace ejecutar dos veces el bloque de capas intermedias 20–23 (indexadas desde cero) sobre los pesos congelados del modelo base, manteniendo cachés de atención y estados recurrentes separados por cada pasada. El objetivo es explorar si el "looping" de capas en inferencia mejora la eficiencia de tokens sin reentrenar.

El paquete incluye los pesos de texto cuantizados en UD-Q3_K_XL (procedentes del GGUF de Unsloth), el parche de runtime, scripts de arranque y trazas de test. La arquitectura subyacente es un transformer híbrido con mezcla de expertos (MoE), atención QSA y capas Gated DeltaNet, con capacidades de entrada imagen-texto heredadas del modelo base. El repositorio ocupa 30,9 GB y declara 56.376.690.560 parámetros totales en safetensors, aunque la variante cuantizada Q3 reduce sustancialmente el peso en disco.

La relevancia es de investigación: el autor documenta una mejora del 3,7% en tokens generados en un caso de reparación de código (variante 3x-q4), pero no aporta evaluaciones pareadas de capacidad que demuestren mejora de calidad. Es un artefacto para quienes experimentan con arquitecturas "looped" en local, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención QSA y capas Gated DeltaNet; runtime con bucle 2x sobre capas 20–23 |
| Parametros totales | 56.376.690.560 (dato safetensors del modelo base) |
| Parametros activos | No disponible (etiquetado A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | No disponible (los tests usan 1.024 y 2.048 tokens) |
| Tipos de cuantizacion | UD-Q3_K_XL (Q3); variantes del proyecto en Q4 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con bloque MTP auxiliar omitido en carga |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina atención QSA (con caché de clave/valor e indexador) y capas Gated DeltaNet con estado recurrente y convolucional. El parche "looped" no modifica pesos: ejecuta el bloque de cuatro capas 20–23 dos veces en el grafo, de modo que el total de pasos de capa pasa de 40 a 44, mientras se mantienen los 40 conjuntos de parámetros originales. Cada pasada adicional dispone de su propia caché QSA (KV + indexador) y su propio estado GDN, lo que incrementa el uso de memoria de estado en aproximadamente 2,5 MiB de QSA y 6,3 MiB de GDN por pasada adicional según las trazas del autor.

El entrenamiento corresponde íntegramente al modelo base Qwen4-35B-A3B; este repositorio no aporta datos de entrenamiento, RLHF ni DPO propios. La experimentación se realizó con pesos congelados, inferencia solo de texto y decodificación especulativa MTP desactivada. El autor menciona un estudio de entrenamiento previo sobre un modelo de 4B ("Sparse-Loop Hybrid") como origen del enfoque, pero no se detallan tokens, composición del dataset ni metodología de alineación en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think), aunque el autor indica que la variante Q3 no ha sido evaluada en modo pensamiento con pruebas pareadas.
- Entrada de imágenes y texto (image-text-to-text) mediante el proyector visual oficial de Qwen4, descargable por separado.
- Reparación de código y tareas de programación (validado en un caso MSW con 6/6 tests superados en la variante 3x-q4).
- Reutilización de caché de prompt y reinicio en frío, verificado en las pruebas de humo.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir vía API.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información proporcionada.

## Casos de uso

- Investigación sobre arquitecturas looped: permite reproducir el experimento de repetir capas intermedias en un MoE grande sin reentrenar, comparando tokens generados y calidad frente al modelo base.
- Evaluación de eficiencia de tokens en reparación de código: el autor documenta un caso concreto donde el bucle 3x reduce un 3,7% los tokens de salida manteniendo 6/6 tests; útil para estudiar trade-offs coste/calidad.
- Inferencia local en GPU de consumo: con cuantización Q3 y unos 24 GB de VRAM (probado en RTX 5090 Laptop), permite ejecutar un MoE de ~56B parámetros totales en hardware de gama alta doméstica.
- Pruebas de pipeline multimodal: integrable con el proyector visual de Qwen4 para tareas de descripción de imágenes y lectura de texto renderizado, útil en prototipos de OCR ligero.
- Servicio de chat bilingüe en/zh en entornos controlados: adecuado para demos internas que requieran conversación multi-turno con caché de prompt reutilizable.
- Benchmarking de runtimes llama.cpp: sirve como banco de pruebas para medir sobrecoste de memoria y latencia al añadir pasadas de capa y cachés separadas.
- Docencia y divulgación: ejemplo práctico de cómo un parche de runtime altera el grafo de ejecución sin tocar pesos, útil para explicar MoE e inferencia cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo aporta métricas de ejecución y un caso cualitativo:

| Metrica | 1x | 2x | 3x |
|---|---:|---:|---:|
| Pasos de capa | 40 | 44 | 48 |
| Caché QSA KV + indexer (MiB) | 25,00 | 27,50 | 30,00 |
| Estado GDN (MiB) | 63,09 | 69,38 | 75,66 |
| Tokens de prompt cacheados | 43 / 47 | 43 / 47 | 43 / 47 |

Caso de reparación de código (variante 3x-q4): 6/6 tests superados en ambos casos; 8.557 tokens generados con bucle frente a 8.888 sin bucle (−3,7%). No hay datos de throughput ni latencia publicados.

## Requisitos de hardware

- VRAM estimada: el autor probó la variante Q3 en una RTX 5090 Laptop con 24 GB, con contexto de 1.024 tokens y lote 1; el tag del repo apunta a "24gb-vram".
- GPU recomendadas: RTX 5090 (24 GB) validada; previsiblemente RTX 4090 (24 GB), A100 y H100 por capacidad, aunque no hay pruebas documentadas en estas.
- Cabe en GPU de consumo de 24 GB con cuantización Q3; para contexto mayor o el proyector visual conviene vigilar el uso de memoria (el flag `--mmproj-cpu` mantiene el proyector en CPU).
- Despliegue: llama.cpp con el parche incluido y el script `serve.py`; también compatible con endpoints. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; solo se reporta ejecución correcta con lote 1 y contexto 1.024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q3 | ~56,4B totales (MoE) | No disponible | Q3_K_XL | Apache 2.0 | Runtime con bucle 2x, experimental |
| Qwen4-35B-A3B (base) | ~56,4B totales (MoE) | No disponible | BF16 / GGUF | Apache 2.0 | Modelo original sin bucle |
| Looped Qwen4-35B-A3B 3x-q4 | ~56,4B totales (MoE) | No disponible | Q4 | Apache 2.0 | Variante 3 pasadas, mayor precisión |
| Looped Qwen4-35B-A3B 2x-q4 | ~56,4B totales (MoE) | No disponible | Q4 | Apache 2.0 | Variante 2 pasadas en Q4 |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluaciones pareadas de capacidad que demuestren que el bucle mejora la calidad; el autor lo indica explícitamente.
- La variante Q3 no ha sido evaluada en modo pensamiento con pruebas pareadas.
- El bucle añade sobrecoste de memoria de estado (≈2,5 MiB QSA y ≈6,3 MiB GDN por pasada) y de cómputo (44 pasos frente a 40).
- Solo se validaron pruebas de humo con contexto corto (1.024–2.048 tokens); el comportamiento en contexto largo no está evaluado.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- La lectura de dígitos de siete segmentos en baja resolución falla en algunos casos (un test devolvió `31` en todas las variantes), por lo que no es fiable como OCR.
- El proyector visual no está incluido en el repo y debe descargarse aparte.
- El bloque MTP auxiliar se omite en carga y la decodificación especulativa está desactivada en los experimentos.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un artefacto de investigación, no se recomienda su uso en producción sin validación propia.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de benchmarks desaconsejan su despliegue en entornos críticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/Qwen4-35B-A3B-Looped-2x-Q3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Proyector visual Qwen4: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección del proyecto: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
