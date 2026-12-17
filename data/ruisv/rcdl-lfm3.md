# ruisv/rcdl-lfm3

## Resumen

`ruisv/rcdl-lfm3` es una conversión cuantizada de los modelos LiquidAI LFM3-1.7B (lenguaje) y LFM3-VL-2B (visión-lenguaje) para ejecutarse en la NPU del SoC Rockchip RK3588 / RK3588S. La publica el autor `ruisv` dentro del ecosistema RCDL, una librería C++17 / Python que accede directamente al driver del kernel rknpu sin depender de librknnrt, rkllm ni rknn-toolkit2. El objetivo es desplegar un LLM con soporte de chat, razonamiento y tool calling, además de lectura de imágenes en la variante VL, sobre placas de bajo consumo.

La relevancia actual radica en que permite ejecutar un modelo de 1.7B parámetros en hardware de borde con NPU a 1 GHz a velocidades de 13-15 tokens/s, con una degradación de perplejidad de solo −0.02% frente al modelo original en float32 y una tasa de acuerdo de siguiente token del 97.8%. El repositorio ocupa 3.9 GB y se distribuye en dos directorios autocontenidos: `lfm3-1.7b-w8/` (1.75 GB) y `lfm3-vl-2b-w8/` (2.15 GB).

Es importante señalar que la conversión es obra de RCDL y no una publicación oficial de Liquid AI, y que la licencia no es Apache-2.0 sino la LFM Open License v1.0, con restricciones comerciales por volumen de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con convoluciones con compuerta, atención de ventana deslizante y 6 capas de atención global (24 capas en el LM); codificador de visión en 9 piezas |
| Parametros totales | 1.7B (LFM3-1.7B) / 2B (LFM3-VL-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo se evalúa con ventanas de 512 tokens y se miden velocidades hasta 8192 tokens de contexto) |
| Tipos de cuantizacion | int8 en capas lineales (escala por canal de salida tras rotaciones de Hadamard, activaciones cuantizadas por token); float32 en convoluciones, atención y normas; float16 en el codificador de visión |
| Idiomas soportados | en, zh |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, `license: other`) |
| Formato de pesos | `weights.safetensors` (layout del motor RCDL), `vision_576_p0.rnpu`…`vision_576_p8.rnpu` y `vision_576.npz` para la visión, `model.json`, `tokenizer.json`, `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B tiene 24 capas que combinan convoluciones con compuerta de corto alcance, atención de ventana deslizante y seis capas de atención global. En esta conversión, las capas lineales se ejecutan en la NPU en int8, con pesos cuantizados por canal de salida tras aplicar rotaciones de Hadamard y activaciones cuantizadas por token en tiempo de ejecución; las convoluciones, la atención y las normas permanecen en CPU en float32. La variante LFM3-VL-2B añade un codificador de visión que corre en la NPU en float16, dividido en nueve piezas con convoluciones 3×3 en CPU entre ellas, de modo que se preserva la relación de aspecto de las imágenes y se admiten hasta 576 parches de 16×16 píxeles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card se centra en la conversión y no en el entrenamiento original. La conversión se realizó con los comandos `python -m rcdl.llm.convert ... --precision w8` y `python -m rcdl.llm.vision` (export-lfm3, compile, attach) a partir de las revisiones `f382538c` de LiquidAI/LFM3-1.7B y `2c4698d3` de LiquidAI/LFM3-VL-2B.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento en modo "think" (etiquetas think) según la model card.
- Soporte de tool calling / function calling: en la evaluación con 20 prompts, los 20 se parsean y llaman a lo mismo que el modelo en float32.
- Capacidad de visión en la variante LFM3-VL-2B: lectura de imágenes con preservación de relación de aspecto, hasta 576 parches de 16×16 píxeles.
- Multilingüe limitado a inglés y chino.
- Streaming de respuestas (`stream_chat`).
- Ejecución en NPU de Rockchip RK3588 / RK3588S con el stack RCDL (no requiere transformers ni compilación en el dispositivo).

## Casos de uso

- Asistente conversacional en placa de borde: el modelo mantiene conversaciones multi-turno con streaming y un consumo de memoria de unos 3.5 GB, adecuado para dispositivos embebidos sin GPU dedicada.
- Automatización con tool calling en dispositivos industriales: el modelo puede invocar funciones locales (sensores, actuadores, APIs internas) con una tasa de acierto de parseo del 100% en los 20 prompts evaluados.
- Descripción y análisis de imágenes en cámaras conectadas: la variante VL codifica una imagen de 147.456 píxeles en 0.38 s y responde a "Describe this image." desde 1.4 s, útil para inspección visual en el borde.
- Chatbot multilingüe inglés-chino para atención al cliente en mercados asiáticos: el modelo cubre ambos idiomas de forma nativa y mantiene contexto de hasta 8192 tokens con una velocidad de 13.8 tokens/s.
- Razonamiento asistido en modo think para tareas de clasificación o resolución de problemas en entornos sin conectividad, donde no es viable llamar a un modelo en la nube.
- Prototipado de agentes de múltiples pasos en robótica o domótica: el modelo puede encadenar llamadas a herramientas y mantener estado conversacional en placas RK3588 con NPU a 1 GHz.
- Evaluación comparativa de cuantización en hardware de borde: el repositorio sirve como referencia reproducible para medir perplejidad y velocidad frente a llama.cpp con GGUF Q8_0 en la misma placa.

## Benchmarks y rendimiento

| Metrica | RCDL (NPU) | llama.cpp Q8_0 GGUF (4 núcleos grandes) |
|---|---|---|
| Generación a 64 tokens de contexto | 15.3 tokens/s (13.2 con governors por defecto) | 13.2 tokens/s |
| Generación a 2048 tokens de contexto | 15.0 tokens/s | 11.3 tokens/s |
| Generación a 8192 tokens de contexto | 13.8 tokens/s | 6.5 tokens/s |
| Prompt de 512 tokens | 187 tokens/s | 85 tokens/s |
| Tiempo hasta primer token con imagen | no disponible (respuesta desde 1.4 s) | 3.9–4.3 s |
| Generación sostenida 10 minutos | 13.1 tokens/s, 69 °C | 12.8 → 9.5 tokens/s, 90 °C |
| Perplejidad WikiText-2 vs float32 | −0.02% (13.850 vs 13.853), acuerdo 97.8% | no disponible |
| MMLU (500 preguntas, 0-shot) | 52.2% (float32: 52.6%) | no disponible |
| C-Eval (500 preguntas, 0-shot) | 43.6% (float32: 44.6%) | no disponible |
| Tool calls (20 prompts) | 20/20 parsean y llaman igual que float32 | no disponible |
| Codificación de imagen 147.456 px | 0.38 s | no disponible |
| Similitud coseno del codificador de visión vs float32 | 0.9996–0.9998 (5 fotos, 4 formas) | no disponible |

Mediciones realizadas en RK3588S con kernel BSP 6.1.118, driver NPU 0.9.8, NPU a 1 GHz, memoria a máxima frecuencia y governor de CPU en `performance` salvo indicación. Una placa RK3588 (kernel 6.1.141) ofrece los mismos tokens y perplejidad bit a bit. La perplejidad se calcula sobre 32 ventanas de 512 tokens frente a Hugging Face transformers en float32 con los mismos token ids.

## Requisitos de hardware

- Placa Rockchip RK3588 o RK3588S con driver NPU del kernel BSP (RKNPU 0.9.x).
- Usuario perteneciente a los grupos `video` y `render`.
- Aproximadamente 3.5 GB de memoria libre.
- RCDL 0.10.0 o superior (instalación vía conda desde `https://mirrors.ruis.ai/conda`).
- No cabe en GPU de consumo convencional: el formato de pesos es específico para la NPU Rockchip y no es compatible con CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Opciones de despliegue: únicamente el stack RCDL (librería C++17 / Python que accede al driver rknpu directamente).
- Throughput estimado: 15.3 / 15.0 / 13.8 tokens/s según contexto de 64 / 2048 / 8192 tokens; 187 tokens/s en prompt de 512 tokens; 0.38 s para codificar una imagen de 147.456 píxeles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RK3588S | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rcdl-lfm3 (este) | 1.7B / 2B VL | no disponible (medido hasta 8192) | 15.3 tokens/s a 64 ctx, 13.8 a 8192 | LFM Open License v1.0 | Hugging Face, stack RCDL |
| LiquidAI/LFM3-1.7B (float32, transformers) | 1.7B | no disponible | referencia de calidad (MMLU 52.6%, C-Eval 44.6%) | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B Q8_0 GGUF en llama.cpp | 1.7B | no disponible | 13.2 tokens/s a 64 ctx, 6.5 a 8192 | LFM Open License v1.0 | GGUF en llama.cpp |
| LiquidAI/LFM3-VL-2B (float32, transformers) | 2B | no disponible | referencia de calidad de visión | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la LFM Open License v1.0 permite uso comercial solo a entidades con ingresos anuales inferiores a 10 millones de dólares (contando entidades controladas o que comparten control); por encima se requiere licencia de Liquid AI. Las organizaciones sin ánimo de lucro pueden usarla para investigación y fines no comerciales.
- Esta conversión es de RCDL y no ha sido revisada ni publicada por Liquid AI.
- Solo soporta inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- La longitud máxima de contexto no está documentada explícitamente en la model card; las mediciones llegan hasta 8192 tokens.
- Riesgo de alucinación inherente a un modelo de 1.7B parámetros: MMLU de 52.2% y C-Eval de 43.6% indican un rendimiento moderado en conocimiento factual.
- Dependencia estricta de hardware Rockchip RK3588 / RK3588S y de una versión concreta del driver NPU (RKNPU 0.9.x); no es portable a otras plataformas sin reconversión.
- La cuantización int8 con rotaciones de Hadamard introduce una degradación mínima (−0.02% en perplejidad, 97.8% de acuerdo de siguiente token), pero no es idéntica al modelo en float32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El codificador de visión requiere dividir el procesamiento en nueve piezas con convoluciones 3×3 en CPU, lo que añade latencia y complejidad de integración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruisv/rcdl-lfm3
- Licencia LFM Open License v1.0 (copia en el repo): https://huggingface.co/ruisv/rcdl-lfm3/blob/main/lfm3-1.7b-w8/LICENSE
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base LFM3-VL-2B: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Guía de modelos de lenguaje en RCDL: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md#liquidais-lfm3-models-and-d1
- Liquid AI (licenciante original): https://www.liquid.ai/
