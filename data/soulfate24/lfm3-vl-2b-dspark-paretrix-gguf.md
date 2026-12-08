# Soulfate24/LFM3-VL-2B-DSpark-Paretrix-GGUF

## Resumen

LFM3-VL-2B-DSpark-Paretrix-GGUF es una cuantización GGUF del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario Soulfate24 bajo el paraguas de su suite experimental Paretrix. El modelo base, desarrollado por Liquid AI, es un transformer híbrido orientado a dispositivos edge con capacidades de visión y lenguaje (pipeline image-text-to-text). Esta versión no es un modelo nuevo, sino un paquete de cuantizaciones de precisión mixta planificadas empíricamente, acompañadas de un módulo de decodificación especulativa (DSpark draft) que acelera la inferencia en llama.cpp.

La relevancia de esta ficha radica en su enfoque de cuantización: en lugar de aplicar una familia de bitwidth uniforme a toda la red, Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantización contra los logits en BF16 y resuelve un problema de mochila (knapsack) para asignar el presupuesto de bits donde mayor retorno ofrece. El resultado son múltiples "peldaños" (rungs) con nombres como Quality-36pc, Nano-27pc o Femto-21pc, cada uno con métricas de perplejidad, divergencia KL y RMS de probabilidad documentadas.

El modelo base cuenta con 1.728.801.600 parámetros reales (según safetensors), una ventana de contexto que la model card asocia a un draft de 32.768 tokens y soporte para 16 idiomas. El repositorio ocupa 19,6 GB e incluye tanto los pesos cuantizados como el draft DSpark. La licencia es LFM1.0 (lfm1.0), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (liquid, LFM3) con capacidades de visión; etiqueta custom_code |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el draft Lite DSpark entrenado sobre 32K tokens; el contexto nativo del modelo base no se detalla en la información disponible) |
| Tipos de cuantizacion | GGUF con cuantización híbrida de precisión mixta: Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc; además de un draft DSpark en Paretrix-Balanced |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B es un transformer híbrido de la familia LFM3 de Liquid AI, diseñado para ejecución en dispositivos edge y con soporte multimodal (image-text-to-text). La información disponible no detalla la composición exacta de capas híbridas ni el número de tokens de entrenamiento del modelo base original. El modelo tiene 1.728.801.600 parámetros reales, lo que lo sitúa en la categoría de 2B.

La innovación principal de esta publicación es el proceso de cuantización Paretrix: se toman cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), se mueve cada clase de tensor individualmente a cada tipo de cuantización y se mide contra los logits en BF16; después, un knapsack exacto planifica cada peldaño a partir de esas celdas y un duelo en el régimen de veredicto (contexto 4096×8) decide si el plan reemplaza al campeón. Adicionalmente, se incluye un draft Lite DSpark entrenado mediante el script 16_dspark-generator.py de la suite Paretrix, partiendo del draft Lite de LFM3-1.7B, sobre las propias respuestas del modelo a prompts de texto, con una lectura sobre los 32.768 tokens que más escribe (d2t). Este draft actúa como modelo especulativo para decodificación especulativa en llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno, con etiqueta conversational en el modelo.
- Comprensión de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas visuales junto a texto.
- Soporte de razonamiento y respuesta a prompts de texto, base sobre la que se entrenó el draft DSpark.
- Capacidades multilingües en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Decodificación especulativa mediante el draft DSpark Lite, que acelera la generación en llama.cpp (hasta ×2,12 según la model card).
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con llama.cpp.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o audio.

## Casos de uso

- Asistencia conversacional en edge: el modelo de 1,7B parámetros puede desplegarse en dispositivos con recursos limitados para mantener diálogos multi-turno, gracias a su tamaño reducido y a las cuantizaciones de 738 MiB (Femto-21pc) hasta 1.761 MiB (Q8_0).
- Descripción y análisis de imágenes en local: al ser image-text-to-text, puede procesar capturas, documentos escaneados o fotos y generar descripciones o respuestas, sin depender de la nube.
- Atención al cliente multilingüe: con soporte para 16 idiomas, puede gestionar consultas en español, inglés, árabe o chino en un mismo despliegue, usando la cuantización Quality-36pc (1.210 MiB) como equilibrio entre calidad y tamaño.
- Prototipado rápido en llama.cpp: la inclusión de múltiples peldaños permite al desarrollador elegir el compromiso entre perplejidad y memoria; por ejemplo, Nano-27pc (927 MiB) para pruebas en CPU o GPU de gama baja.
- Aceleración de inferencia en producción: el draft DSpark Lite, con 142 MiB de módulo, permite decodificación especulativa con `--spec-type draft-dspark --spec-draft-n-max 5`, alcanzando 222,3 t/s (KV q8_0) o 229,3 t/s (KV q5_1) frente al objetivo Quality-36pc en una RTX 4060 de 8 GB.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar las métricas publicadas (PPL, KLD, RMS Δp, top-p) para estudiar el impacto de la cuantización de precisión mixta en modelos multimodales pequeños.
- Despliegue en entornos con restricciones de memoria: la cuantización Femto-21pc (738 MiB) permite ejecutar el modelo en GPUs integradas o sistemas embebidos con poca VRAM.

## Benchmarks y rendimiento

La model card proporciona métricas de cuantización (perplejidad, ΔPPL, KLD, RMS Δp, top-p) para cada peldaño, medidas contra los logits en BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Modelo (peldaño) | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 72,5538 | −0,2753 | 0,0023 | 1,01% | 97,6% |
| Fidelity-48pc | 1586 | 72,3604 | −0,4688 | 0,0037 | 1,24% | 96,8% |
| Precision-42pc | 1397 | 72,7719 | −0,0572 | 0,0067 | 1,70% | 95,6% |
| Q6_K-imx (stock) | 1362 | 71,6176 | −1,2116 | 0,0105 | 2,06% | 94,9% |
| Quality-36pc | 1210 | 72,6525 | −0,1766 | 0,0174 | 2,70% | 93,2% |
| Q5_K_M-imx (stock) | 1200 | 74,2463 | +1,4172 | 0,0292 | 3,58% | 91,7% |
| Compact-33pc | 1116 | 70,1715 | −2,6577 | 0,0304 | 3,67% | 91,4% |
| Mini-30pc | 1021 | 71,9673 | −0,8619 | 0,0559 | 4,86% | 88,4% |
| IQ4_XS-imx (stock) | 957 | 81,4097 | +8,5806 | 0,1524 | 7,95% | 82,0% |
| Nano-27pc | 927 | 68,1664 | −4,6627 | 0,0879 | 6,24% | 85,4% |
| Pico-24pc | 832 | 69,7715 | −3,0576 | 0,1687 | 8,71% | 80,3% |
| IQ3_M-imx (stock) | 829 | 77,6518 | +4,8226 | 0,2685 | 10,71% | 75,6% |
| Femto-21pc | 738 | 68,7865 | −4,0426 | 0,2755 | 10,74% | 74,3% |

Rendimiento del draft DSpark Lite (medido contra Quality-36pc, draft KV q8_0, build 13024, prefijo de 16.000 tokens con `-c 16384`, plantilla de chat en cada prueba, `--spec-draft-n-max 5`, RTX 4060 8 GB):

| Objetivo | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-VL-2B Quality-36pc | draft-lite32K | 142 MiB | 222,3 t/s · ×1,95 | 229,3 t/s · ×2,12 |

## Requisitos de hardware

- VRAM estimada: entre 738 MiB (Femto-21pc) y 1.761 MiB (Q8_0) para los pesos del modelo, más el draft DSpark de 142 MiB si se usa decodificación especulativa.
- GPU recomendadas: RTX 4060 8 GB (configuración usada en las mediciones de la model card), A100, H100 para despliegues de mayor concurrencia; también cabe en GPUs de gama media y baja.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones más pequeñas, y en GPUs integradas para Femto-21pc (738 MiB).
- Opciones de despliegue: llama.cpp (build 13024 o superior, con soporte para `--spec-type draft-dspark`), llama-server; también es compatible con transformers para el modelo base.
- Latencia y throughput: 222,3 t/s con KV q8_0 y 229,3 t/s con KV q5_1 en una RTX 4060 8 GB, medidos contra Quality-36pc con el draft Lite DSpark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-DSpark-Paretrix-GGUF | 1,73B | 32K (draft) | lfm1.0 | GGUF en HF | Cuantización híbrida con draft especulativo |
| LiquidAI/LFM3-VL-2B (base) | 1,73B | no disponible | lfm1.0 | HF (safetensors) | Modelo original sin cuantizar |
| LFM3-1.7B (familia LFM3) | 1,7B | no disponible | lfm1.0 | HF | Origen del draft Lite usado como punto de partida |
| Otros GGUF de la familia LFM3 | no disponible | no disponible | lfm1.0 | HF | No se dispone de datos de cuantizaciones comparables en la información proporcionada |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes (p. ej., Qwen2-VL-2B, SmolVLM) en términos de benchmarks estándar.

## Limitaciones y advertencias

- La licencia LFM1.0 (license: other) puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Las métricas de perplejidad y KLD se midieron en un régimen de veredicto concreto (contexto 4096×8) y pueden no extrapolarse a otros contextos o dominios.
- El modelo base es de 1,7B parámetros: su capacidad de razonamiento complejo y conocimiento factual es limitada en comparación con modelos de mayor tamaño, con mayor riesgo de alucinación.
- El draft DSpark se entrenó sobre respuestas del propio modelo a prompts de texto; su rendimiento en tareas multimodales o de visión no está documentado.
- No se documentan sesgos específicos del modelo base en la información disponible.
- La cuantización Femto-21pc presenta una KLD de 0,2755 y un RMS Δp de 10,74%, lo que indica una degradación notable respecto a BF16; no es recomendable para tareas sensibles a la fidelidad.
- El repositorio ocupa 19,6 GB, lo que requiere espacio en disco considerable para alojar todos los peldaños.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Soulfate24/LFM3-VL-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Script del generador DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (referencia a 16_dspark-generator.py)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp #31372 (soporte DSpark): https://github.com/ggml-org/llama.cpp/pull/31372
