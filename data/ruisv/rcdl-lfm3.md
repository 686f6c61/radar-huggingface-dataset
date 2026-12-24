# ruisv/rcdl-lfm3

## Resumen

`ruisv/rcdl-lfm3` es una conversión de dos modelos de Liquid AI, LFM3-1.7B y LFM3-VL-2B, empaquetados para ejecutarse en la NPU de los SoC Rockchip RK3588 y RK3588S (y RK3576 con RCDL 0.12.0 o superior). La conversión la realiza el autor del repositorio (ruisv) y no es una publicación oficial de Liquid AI, que no ha revisado el resultado. El objetivo es eliminar el trabajo de conversión y compilación en el lado del usuario: los pesos se cargan directamente con la librería C++17/Python RCDL, que habla con el driver `rknpu` del kernel y no necesita `librknnrt`, `rkllm` ni `rknn-toolkit2`.

El paquete incluye dos directorios independientes: `lfm3-1.7b-w8/` (1,75 GB), un modelo de lenguaje con modo de razonamiento y tool calling, y `lfm3-vl-2b-w8/` (2,15 GB), que añade un codificador visual de float16 dividido en nueve piezas para procesar imágenes conservando su relación de aspecto. El modelo de lenguaje tiene 24 capas con convoluciones con compuerta, atención de ventana deslizante y seis capas de atención global. La relevancia es doble: demuestra que un modelo de 1,7 B con capacidades de agente y visión puede ejecutarse íntegramente en la NPU de una placa SBC de bajo coste con pérdida de perplejidad de apenas −0,02 % frente a float32, y lo hace con una licencia (LFM Open License v1.0) que no es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas con convoluciones cortas con compuerta, atención de ventana deslizante y 6 capas de atención global; codificador visual aparte en LFM3-VL-2B |
| Parametros totales | 1,7 B (LFM3-1.7B y el LM de LFM3-VL-2B); el codificador visual de la variante VL no se detalla (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; se han medido 8192 tokens de contexto en las pruebas de velocidad |
| Tipos de cuantizacion | Int8 por canal de salida para capas lineales tras rotaciones de Hadamard, activaciones int8 por token; normas y convoluciones en float32; codificador visual en float16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | LFM Open License v1.0 (`other`); uso comercial solo para entidades con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | `weights.safetensors` (int8 + escalas, float32 para normas y convoluciones); `vision_576_p0.rnpu` a `vision_576_p8.rnpu` (float16); `vision_576.npz`; `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`; `model.json` con SHA-256 de cada archivo |

## Arquitectura y entrenamiento

El modelo de lenguaje de LFM3 tiene 24 capas que combinan convoluciones cortas con compuerta (gated convolutions), atención de ventana deslizante y seis capas de atención global, un diseño híbrido de Liquid AI que alterna mecanismos locales eficientes con atención completa. En esta conversión, todas las capas lineales se ejecutan en la NPU en int8, con pesos cuantizados por canal de salida después de rotaciones de Hadamard y activaciones cuantizadas por token en tiempo de ejecución; las convoluciones, la atención y las normas permanecen en la CPU en float32. El codificador visual de LFM3-VL-2B corre en la NPU en float16 dividido en nueve piezas de hasta 576 parches de 16 × 16 píxeles, con las convoluciones 3 × 3 intermedias en la CPU, lo que permite mantener la relación de aspecto de la imagen.

No se proporcionan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible; el autor indica que la procedencia es `LiquidAI/LFM3-1.7B` (revisión `f382538c`) y `LiquidAI/LFM3-VL-2B` (revisión `2c4698d3`), y que la conversión se realizó con `python -m rcdl.llm.convert ... --precision w8` y `python -m rcdl.llm.vision`. Las innovaciones técnicas destacables de esta conversión son la cuantización int8 con rotaciones de Hadamard para preservar la precisión y el particionado del codificador visual en nueve segmentos que permite ejecutarlo en la NPU con convoluciones intermedias en CPU.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Modo de razonamiento ("thinks"): el modelo puede generar una fase de pensamiento antes de responder, según indica el autor.
- Llamada a herramientas (tool calling): las 20 pruebas de tool calls realizadas se analizaron correctamente y llamaron a las mismas herramientas que la versión float32.
- Comprensión de imágenes en LFM3-VL-2B: codifica imágenes de hasta 147.456 píxeles y responde preguntas sobre ellas ("Describe this image." respondida desde 1,4 s).
- Capacidades multilingües limitadas a inglés y chino.
- Ejecución en NPU de Rockchip RK3588/RK3588S/RK3576 mediante la librería RCDL (requiere RCDL ≥ 0.10.1; 0.10.0 presenta errores con prompts de 66, 194, 322… tokens).

## Casos de uso

- Asistente conversacional en placa embebida: el modelo carga con RCDL sin conversión previa y genera a 13,8-15,3 tokens/s según la longitud de contexto, suficiente para un asistente local en un dispositivo con 3,5 GB de memoria libre y sin conexión a la nube.
- Automatización de agentes con tool calling en el borde: las 20 pruebas de tool calls pasan, por lo que el modelo puede integrarse en flujos de automatización local que invoquen funciones del sistema o de la propia placa (sensores, APIs locales).
- Descripción de imágenes en cámaras IP o sistemas de vigilancia local: LFM3-VL-2B codifica una imagen de 147.456 píxeles en 0,38 s y responde desde 1,4 s, lo que permite generar descripciones o alertas a partir de capturas sin salir del dispositivo.
- Procesamiento de documentos con componente visual: el codificador conserva la relación de aspecto de la imagen, útil para leer capturas de pantalla, formularios o etiquetas en un dispositivo industrial.
- Inferencia continua con restricciones térmicas: en 10 minutos de generación con governors por defecto la placa se estabiliza a 69 °C y mantiene 13,1 tokens/s, frente a los 90 °C y la degradación a 9,5 tokens/s de llama.cpp con GGUF Q8_0, lo que hace viable un uso prolongado en carcasas cerradas.
- Prototipado de modelos híbridos con razonamiento en educación e investigación: el modo de pensamiento y la ventana de hasta 8192 tokens de contexto permiten experimentar con cadenas de razonamiento en un SoC asequible en lugar de una GPU dedicada.
- Sustitución de pipelines de servidor por inferencia local en aplicaciones con requisitos de privacidad: al no depender de `librknnrt`, `rkllm` ni `rknn-toolkit2`, la integración se reduce a la librería RCDL y los pesos ya convertidos.

## Benchmarks y rendimiento

| Medida | RCDL (int8 en NPU) | llama.cpp Q8_0 GGUF en los 4 núcleos grandes | Referencia float32 |
|---|---|---|---|
| Generación, 64 / 2048 / 8192 tokens de contexto | 15,3 / 15,0 / 13,8 tok/s (13,2 a 64 con governors por defecto) | 13,2 / 11,3 / 6,5 tok/s | No disponible |
| Prompt de 512 tokens | 363 tok/s | 85 tok/s | No disponible |
| Generación 10 minutos, governors por defecto | 13,1 tok/s constante; 69 °C | 12,8 → 9,5 tok/s; 90 °C | No disponible |
| Perplejidad WikiText-2 | 13,850 (−0,02 %) | No disponible | 13,853; concordancia de siguiente token del 97,8 % |
| MMLU, 500 preguntas, 0-shot | 52,4 % | No disponible | 52,6 % |
| C-Eval, 500 preguntas, 0-shot | 44,0 % | No disponible | 44,6 % |
| Tool calls, 20 prompts | 20/20 correctos | No disponible | 20/20 |
| Imagen de 147.456 píxeles | Codificada en 0,38 s; respuesta desde 1,4 s | 3,9-4,3 s hasta el primer token con imagen | No disponible |
| Filas del codificador visual vs float32 | Similitud coseno media 0,9996-0,9998 (5 fotos, 4 formas) | No disponible | Referencia |

Medido en RK3588S (kernel BSP 6.1.118, driver NPU 0.9.8, NPU a 1 GHz, memoria a máxima frecuencia, governor `performance` salvo indicación); un RK3588 (kernel 6.1.141) da los mismos tokens y perplejidad bit a bit. La perplejidad se calcula sobre 32 ventanas de 512 tokens con los mismos token ids que el modelo en float32 de Hugging Face transformers.

## Requisitos de hardware

- Placa Rockchip RK3588, RK3588S o RK3576 (con RCDL ≥ 0.12.0) y driver NPU del kernel BSP RKNPU 0.9.x.
- Unsario en los grupos `video` y `render` y aproximadamente 3,5 GB de memoria libre.
- No requiere GPU; la inferencia se reparte entre NPU (capas lineales int8, codificador visual float16) y CPU (convoluciones, atención y normas en float32).
- RCDL ≥ 0.10.1 (la versión 0.10.0 produce resultados incorrectos con prompts de 66, 194, 322… tokens).
- Despliegue mediante `rcdl.llm.load("lfm3-vl-2b-w8")` o `lfm3-1.7b-w8` tras instalar RCDL desde el canal conda `https://mirrors.ruis.ai/conda` y descargar los pesos con `hf download`.
- Latencia y throughput medidos: 15,3 / 15,0 / 13,8 tok/s según contexto, 363 tok/s en prompt de 512 tokens y 69 °C en régimen sostenido de 10 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RK3588 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruisv/rcdl-lfm3 (esta ficha) | 1,7 B (LM) + visual en VL | Hasta 8192 tokens medidos | 15,3 tok/s (64 tok); 363 tok/s en prompt; 69 °C sostenido | LFM Open License v1.0 | Hugging Face, requiere RCDL |
| LFM3-1.7B + GGUF Q8_0 con llama.cpp | 1,7 B | No disponible | 13,2 / 11,3 / 6,5 tok/s; 85 tok/s en prompt; 90 °C y degradación a 9,5 tok/s | LFM Open License v1.0 | GGUF listo para llama.cpp |
| LFM3-VL-2B original (float32 en transformers) | 2 B aprox. | No disponible | No aplica (no usa NPU); referencia de precisión | LFM Open License v1.0 | LiquidAI/LFM3-VL-2B |
| Otros modelos de 1-2 B cuantizados para RK3588 (rkllm) | No disponible | No disponible | No disponible en la información proporcionada | Variable | Requieren rkllm/rknn-toolkit2 |

## Limitaciones y advertencias

- La licencia es la LFM Open License v1.0, no Apache-2.0: el uso comercial solo se permite a entidades legales con ingresos anuales (incluidas entidades controladas, controladoras o bajo control común) inferiores a 10 millones de USD; por encima se necesita licencia de Liquid AI. Las organizaciones sin ánimo de lucro pueden usarla para investigación y trabajo no comercial.
- Esta conversión es de RCDL, no de Liquid AI, que no la ha fabricado ni revisado; los cambios respecto al original se documentan en `NOTICE.md`.
- Solo se soportan inglés y chino; no hay datos de otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks MMLU (52,4 %) y C-Eval (44,0 %) indican un rendimiento moderado en conocimiento factual de 0-shot, inferior a modelos de mayor tamaño.
- Requiere versiones concretas: RCDL ≥ 0.10.1 (0.10.0 falla con ciertos tamaños de prompt) y RKNPU 0.9.x del kernel BSP; RK3576 necesita RCDL ≥ 0.12.0.
- La memoria necesaria (3,5 GB libres) puede ser un límite en placas con poca RAM compartida con el sistema.
- Las velocidades dependen del governor y de la refrigeración: con governors por defecto bajan a 13,2 tok/s a 64 tokens de contexto.
- El paquete `lfm3-vl-2b-w8` no incluye el modelo de lenguaje por separado: cada directorio se carga de forma independiente y LFM3-VL-2B incluye el LM.
- No se proporcionan datos sobre sesgos, seguridad o filtrado de contenidos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruisv/rcdl-lfm3
- Modelo base de lenguaje: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base visión-lenguaje: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Librería RCDL: https://github.com/ruisv/rcdl
- Guía de modelos de lenguaje de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md#liquidais-lfm3-models-and-d1
- Licencia LFM Open License v1.0: https://huggingface.co/ruisv/rcdl-lfm3/blob/main/lfm3-1.7b-w8/LICENSE
- Liquid AI: https://www.liquid.ai/
