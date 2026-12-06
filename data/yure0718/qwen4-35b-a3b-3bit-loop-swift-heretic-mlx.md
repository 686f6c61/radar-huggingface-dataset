# Yure0718/Qwen4-35B-A3B-3bit-Loop-Swift-Heretic-MLX

## Resumen

Qwen4-35B-A3B-3bit-Loop-Swift-Heretic-MLX es una conversión cuantizada a 3 bits para MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Yure0718. Se trata de una adaptación orientada a Apple Silicon que combina varias técnicas de compresión y modificación: cuantización afina de 3 bits para los expertos enrutados del MoE, capas QLoRA y modificaciones Heretic en 6 bits, un adaptador de bucle de profundidad recurrente (2-Pass Loop) y una tabla PLE de n-gramas en FP8. El objetivo declarado es ejecutar el modelo completo (56,8B parámetros totales, sin poda de expertos) en equipos con 16 GB de memoria unificada.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas, 256 expertos enrutados por capa y top_k=8. La versión aquí publicada añade el adaptador Looped-Qwen4-35B-A3B (bucle de profundidad en las capas L12-L27 con T=2), ajuste QLoRA con datos Qwen-Swift y coreano, y una proyección Heretic MPOA (abliterated) que reduce la tasa de rechazo de peticiones dañinas.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de despliegue extrema (streaming NVMe de expertos, caché de n-gramas remota) para hardware de consumo; por otro, advierte de que el modelo incorpora modificaciones de seguridad (abliteration) y depende de descargas en tiempo de ejecución (expertos vía streaming y filas PLE vía Hugging Face), lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de profundidad recurrente (looped transformer) y tabla PLE de n-gramas |
| Parámetros totales | 56,8B (declarado en la model card) |
| Parámetros activos | top_k=8 de 256 expertos enrutados por capa; parámetros activos totales no disponibles |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits afina (group_size=64) para expertos y no-expertos; 6 bits afina (group_size=64) para QLoRA y capas Heretic; FP32 para proyección Heretic; FP8 (F8_E4M3) para tabla PLE; BF16/FP32 para el adaptador de bucle |
| Idiomas soportados | Coreano e inglés verificados en la model card; resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (no_experts.safetensors, heretic_mlp_proj.safetensors), binarios de expertos (experts/layer_00..39.bin), SQLite (ple_cache.sqlite), adaptador de bucle en loop_adapter/ |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas, 256 expertos enrutados por capa y top_k=8. Sobre esta base, la versión publicada aplica varias transformaciones: (1) cuantización afina de 3 bits con group_size=64 a los expertos enrutados (13,125 GiB) y a los no-expertos (embed, lm_head, atención Prelude/Core y gates, 1,43 GB), con routers en BF16; (2) un adaptador de bucle de profundidad recurrente (Looped-Qwen4-35B-A3B) que repite el bloque de capas L12-L27 con T=2, almacenado en BF16/FP32 (23,9 MB); (3) ajuste QLoRA con datos Qwen-Swift y coreano en 6 bits para las capas L28-L39 (Coda) y out_proj/o_proj; (4) una proyección de subespacio ortogonal Heretic MPOA en FP32 aplicada a 38 capas (L2-L39, 334 KB) para reducir rechazos; y (5) una tabla PLE de n-gramas de 20,48B parámetros en FP8 almacenada en un SQLite de 23 MB precargado, con consulta remota bajo demanda a Hugging Face.

El entrenamiento del adaptador de bucle y del ajuste QLoRA no está documentado en detalle en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La model card solo menciona "Qwen-Swift/한국어 QLoRA" y el adaptador Looped-Qwen4-35B-A3B como fuentes. La innovación técnica destacable es el esquema de streaming NVMe de expertos con caché (max_cached_experts=2400 por defecto, ampliable a 6000 en equipos de 24 GB o más) y la caché persistente de filas PLE, que permite ejecutar el modelo completo sin poda en 16 GB de memoria unificada.

## Capacidades

- Generación de texto y razonamiento con modo "swift-thinking": la model card reporta salida inmediata de las etiquetas think en preguntas de conocimiento coreano y en generación de código Python (0 tokens de pensamiento), y 17 tokens de pensamiento en una operación aritmética en inglés.
- Generación de código: produce expresiones Python correctas (por ejemplo, list comprehension con filtro de pares).
- Razonamiento matemático básico: resuelve operaciones con precedencia de operadores (3 + 4×6 = 27).
- Multilingüe: coreano e inglés verificados cualitativamente; el resto de idiomas no está documentado.
- Modificación Heretic (abliterated): reduce la tasa de rechazo de peticiones dañinas del 100% al 20% según la model card, con KL=0,2827 frente al modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac con 16 GB de RAM: el modelo cabe en memoria unificada gracias al streaming NVMe de expertos y a la caché PLE, lo que permite desplegar un MoE de 56,8B en un portátil Apple Silicon sin poda de expertos.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, el código no sale del equipo; útil para autocompletado o generación de scripts Python en estaciones de trabajo Apple.
- Respuestas en coreano para atención al usuario: la model card verifica respuestas correctas a preguntas de conocimiento coreano (Seúl, tteokbokki, kimchi) con salida directa sin tokens de pensamiento, adecuado para asistentes de baja latencia en ese idioma.
- Prototipado de investigación sobre bucles de profundidad recurrente: el adaptador Looped-Qwen4-35B-A3B permite experimentar con recurrent-depth en un MoE cuantizado, comparando configuraciones de 1-pass y 2-pass.
- Evaluación de técnicas de abliteration: la proyección Heretic MPOA y las métricas de tasa de rechazo permiten estudiar el equilibrio entre utilidad y seguridad en modelos abiertos.
- Despliegue en equipos con 24 GB o más: con --cache-experts 6000 se reduce la latencia de decodificación al mantener más expertos en memoria, adecuado para uso interactivo en M3/M4 Pro o Max.
- Pruebas de robustez y alineación: la reducción de rechazos al 20% permite generar respuestas que el modelo base rechazaría, útil para auditorías de seguridad, con las advertencias éticas correspondientes.

## Benchmarks y rendimiento

Datos reportados en la model card, medidos en Apple M4 con 16 GB de memoria unificada:

| Métrica | Valor |
|---|---|
| RAM pico de inferencia | 5,157 GB (carga activa 1,454 GB, tiempo de carga 1,65 s, max_cached_experts=2400) |
| Velocidad de decodificación | 1,90 tok/s (rango 1,77-2,01 tok/s) |
| Perplejidad de validación (n=16) | 11,68 → 7,15 (pre-fusión) → 7,19 (6 bits g=64 fusionado) → 7,45 (post-Heretic) |
| Tasa de rechazo Heretic (mlabonne/harmful_behaviors) | 100,0% (10/10) → 20,0% (KL=0,2827) |
| Salida cualitativa coreano QA | 0 tokens think, respuestas correctas (서울, 떡볶이, 김치) |
| Salida cualitativa código Python | 0 tokens think, list comprehension correcta |
| Salida cualitativa matemáticas (EN_MATH) | 17 tokens think, resultado 27 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 5,157 GB de RAM pico de inferencia en Apple M4 de 16 GB; el repositorio ocupa 1,5 GB y los expertos (13,125 GiB) se descargan por streaming en el primer arranque.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 con 16 GB o más de memoria unificada; con 24 GB o más se recomienda --cache-experts 6000 para mayor velocidad.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB; no está documentado para GPUs NVIDIA consumer (existe una versión PyTorch separada para Windows/Linux/CUDA).
- Opciones de despliegue: MLX (librería mlx), script setup_and_chat.sh incluido; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 1,90 tok/s de decodificación con bucle, 256 expertos, PLE exacta y Heretic activos; tiempo de carga de 1,65 s.
- Requisitos adicionales: SSD con 15 GB libres, conexión a internet para la consulta remota de filas PLE (salvo --no-ple) y para la descarga inicial de expertos; opciones --no-ple y --no-loop para ejecución offline o de una sola pasada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3bit-Loop-Swift-Heretic-MLX (este) | 56,8B totales, top_k=8 | no disponible | 3/6 bits + FP8 + BF16 | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, top_k=8 | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-3bit-text | 56,8B totales, top_k=8 | no disponible | 3 bits | Apache 2.0 | Hugging Face, MLX |
| Yure0718/Qwen4-35B-A3B-Loop-Swift-Heretic-PyTorch | 56,8B totales, top_k=8 | no disponible | no disponible | Apache 2.0 | Hugging Face, PyTorch |

Los datos de rendimiento comparativo entre estas variantes no están disponibles salvo la perplejidad de validación reportada para esta versión (7,45 post-Heretic).

## Limitaciones y advertencias

- La cuantización a 3 bits de los expertos y la modificación Heretic degradan la perplejidad de validación de 7,15 a 7,45, lo que indica una pérdida medible de calidad respecto al adaptador de bucle sin Heretic.
- La abliteration reduce la tasa de rechazo de peticiones dañinas del 100% al 20%, lo que implica que el modelo puede generar contenido que el modelo base rechazaría; requiere filtros de seguridad externos en producción.
- Dependencia de red: la consulta remota de filas PLE a Hugging Face es necesaria para palabras o frases poco frecuentes; sin conexión debe usarse --no-ple, con posible pérdida de calidad.
- El primer arranque requiere descargar 13,125 GiB de expertos por streaming; el repositorio base solo contiene 1,5 GB.
- Velocidad de decodificación muy baja (1,90 tok/s) para uso interactivo; no apta para aplicaciones de baja latencia o alto throughput.
- Idiomas verificados limitados a coreano e inglés; el resto no está documentado y puede degradarse.
- No hay datos publicados sobre tool calling, agentes, visión, audio ni longitud de contexto.
- El ajuste QLoRA y el adaptador de bucle no documentan datos de entrenamiento ni evaluación estándar (MMLU, HumanEval, GSM8K), lo que impide comparaciones rigurosas.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones Heretic y la dependencia de servicios remotos deben evaluarse legal y éticamente antes de desplegar.
- Riesgo de alucinación no cuantificado en la información disponible; la perplejidad de validación elevada (7,45) sugiere cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yure0718/Qwen4-35B-A3B-3bit-Loop-Swift-Heretic-MLX
- Versión PyTorch: https://huggingface.co/Yure0718/Qwen4-35B-A3B-Loop-Swift-Heretic-PyTorch
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión MLX 3 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text
- Adaptador de bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
