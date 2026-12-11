# suryatmodulus/Quark-150M-VL-Raw

## Resumen

Quark-150M-VL-Raw es un checkpoint experimental de visión-lenguaje (VLM) de aproximadamente 261 millones de parámetros, publicado por el usuario suryatmodulus y construido sobre el modelo de lenguaje empero-ai/Quark-150M-1M-RL. La propuesta técnica consiste en injertar una torre visual SigLIP2-Base-384 de Google (Apache 2.0) sobre el backbone lingüístico mediante un proyector MLP con pixel-shuffle espacial 2×2, sin modificar la arquitectura del LLM ni emplear M-RoPE. Es, por tanto, una verificación empírica de que el backbone híbrido de contexto largo de Quark acepta torres visuales ajenas.

El modelo corresponde a la etapa 2 de la familia Quark-150M-VL, centrada en SFT multimodal de una sola imagen. Según la model card, obtiene resultados notables en tareas sintéticas de OCR (100 %), relaciones espaciales (100 %) y conteo (100 %), y resultados modestos pero medibles en benchmarks reales retenidos: 47,5 % en VQAv2, 25 % en TextVQA, 10 % en DocVQA y 10 % en ChartQA. El contexto declarado es de 1.048.576 tokens, heredado del backbone lingüístico.

Se trata de un artefacto de investigación, no de un modelo listo para producción: el autor lo describe explícitamente como experimental, sin evaluación de seguridad, y pensado como paso previo al entrenamiento de un ViT propio. Su interés radica en la demostración arquitectónica y en su huella reducida (0,5 GB de repositorio), que permite experimentar con multimodalidad y contexto largo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (LLM Quark con atención local SWA + atención global GQA) + torre visual SigLIP2 ViT + proyector MLP con PixelShuffle 2×2 |
| Parametros totales | 261.384.320 (165,3M LLM + 93,2M ViT + 2,95M proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El backbone lingüístico es Quark-150M-1M-RL, un transformer de 16 capas que combina 12 capas con atención local de ventana deslizante de 256 tokens más convolución de kernel 4, y 4 capas con atención global GQA. Incorpora extensión de contexto mediante YaRN hasta 1M de tokens. Sobre él se acopla la torre SigLIP2-Base-384, que procesa imágenes de 384×384 con patch_size de 16. El proyector aplica un pixel-shuffle espacial 2×2 que reduce la secuencia visual a 144 tokens por imagen, seguido de RMSNorm(3072) → Linear → GELU → Linear.

La integración no requiere cambios en la arquitectura del LLM ni emplea M-RoPE: los tokens visuales se insertan mediante tokens especiales reservados dentro del vocabulario existente (vocab_size=32896): `[IMAGE]` (32772), `[/IMAGE]` (32773) y `<|image_pad|>` (32774). El entrenamiento corresponde a una etapa 2 de SFT multimodal de imagen única; la model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta etapa. El autor sitúa el modelo como verificación previa al entrenamiento de un ViT propio.

## Capacidades

- Generación de texto e image-text-to-text conversacional (pipeline declarado: image-text-to-text).
- Descripción de imágenes y respuesta a preguntas visuales (VQA).
- OCR sintético de alta fiabilidad (100 % en cadenas de 4-6 caracteres) y OCR real limitado (25 % en TextVQA, 10 % en DocVQA).
- Razonamiento espacial básico y conteo de objetos (100 % en pruebas sintéticas de 1-5 objetos).
- Comprensión de gráficos y documentos de forma incipiente (10 % en ChartQA, 10 % en DocVQA).
- Extracción de características (feature-extraction) gracias a la torre SigLIP2.
- Capacidad de contexto largo heredada del backbone (hasta 1M de tokens), aunque esta variante está entrenada para imagen única.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Investigación en acoplamiento de torres visuales: sirve como referencia reproducible para validar que un LLM con contexto largo acepta un ViT externo sin cambios arquitectónicos, útil en laboratorios que exploran VLMs de bajo coste.
- Prototipado de asistentes de imagen en entornos con GPU modesta: con 261M de parámetros y pesos en bfloat16 (unos 0,5 GB), permite iterar rápidamente en una sola GPU consumer para tareas de captioning y VQA simple.
- Clasificación y descripción de imágenes sintéticas: sus resultados del 100 % en color, forma, conteo y relaciones espaciales lo hacen adecuado para pipelines de datos generados (por ejemplo, verificación de datasets sintéticos).
- Extracción de texto en imágenes controladas: útil para OCR de cadenas cortas en capturas limpias o formularios sencillos, donde el modelo alcanza el 100 % en pruebas sintéticas.
- Base para fine-tuning multimodal: al ser Apache 2.0 y de tamaño reducido, puede servir como punto de partida para SFT específico de dominio (documentos, tickets, etiquetas) sin grandes requisitos de cómputo.
- Educación y demostraciones: su huella mínima y su API de transformers con `trust_remote_code` facilitan tutoriales y talleres sobre arquitecturas VLM y proyectores visuales.
- Evaluación comparativa de proyectores: permite estudiar el efecto del pixel-shuffle 2×2 y del número de tokens visuales (144 por imagen) frente a alternativas de mayor resolución.

## Benchmarks y rendimiento

Datos publicados en la model card (conjuntos retenidos de 40 ejemplos y pruebas sintéticas de 25):

| Benchmark | Ablación 224px (49 tok/img) | Quark-150M-VL-Raw | Quark-150M-VL-Base (etapa 3) |
|---|---|---|---|
| Sintético: color + forma (25) | 100,0 % | 100,0 % | 100,0 % |
| Sintético: conteo 1-5 (25) | 92,0 % | 100,0 % | 100,0 % |
| Sintético: relaciones espaciales (25) | 80,0 % | 100,0 % | 100,0 % |
| Sintético: OCR 4-6 caracteres (25) | 0,0 % | 100,0 % | 92,0 % |
| VQAv2 retenido (40) | 22,5 % | 47,5 % | 50,0 % |
| TextVQA retenido (40) | 7,5 % | 25,0 % | 12,5 % |
| ChartQA retenido (40) | 7,5 % | 10,0 % | 25,0 % |
| DocVQA retenido (40) | 0,0 % | 10,0 % | 0,0 % |
| Sanidad solo texto | Intacta | Intacta | Intacta |

No se han publicado resultados de benchmarks estándar completos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 261M de parámetros ocupan aproximadamente 0,5 GB de pesos; con activaciones y buffers de imagen, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; también funciona en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM; también es viable en CPU para pruebas puntuales.
- Opciones de despliegue: transformers con `trust_remote_code=True` (método documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la presencia de código personalizado complica su uso en servidores de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quark-150M-VL-Raw | 261,4M | 1.048.576 | VLM imagen única, investigación | Apache 2.0 | Hugging Face |
| Quark-150M-VL-Base | no disponible | 1.048.576 | VLM multi-imagen y contexto largo | Apache 2.0 | Hugging Face |
| Quark-150M-OCR-SFT | no disponible | 1.048.576 | OCR AnyRes 5 tiles | Apache 2.0 | Hugging Face |
| Quark-150M-OCR-RL | no disponible | 1.048.576 | OCR con RL | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con VLMs de otros autores en la información proporcionada. Dentro de la propia familia Quark, VL-Base supera a este modelo en VQAv2 (50 % frente a 47,5 %) y ChartQA (25 % frente a 10 %), mientras que VL-Raw es superior en TextVQA (25 % frente a 12,5 %) y OCR sintético (100 % frente a 92 %).

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara explícitamente que no ha sido evaluado para seguridad ni para uso en producción.
- Riesgo elevado de alucinación en preguntas visuales reales: los resultados en DocVQA (10 %) y ChartQA (10 %) indican fiabilidad muy baja fuera de dominios sintéticos.
- Solo inglés: el modelo declara únicamente el idioma `en`, sin capacidades multilingües documentadas.
- Contexto largo no verificado en esta variante: aunque el backbone soporta 1M de tokens, esta etapa está entrenada para imagen única; el manejo multi-imagen se reserva a VL-Base.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de desplegarlo.
- Sin cuantizaciones publicadas: no hay pesos GGUF, AWQ ni GPTQ, lo que limita el despliegue en herramientas de inferencia estándar.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación de sesgos y seguridad desaconseja su uso directo en aplicaciones con usuarios finales.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryatmodulus/Quark-150M-VL-Raw
- Modelo base lingüístico: https://huggingface.co/empero-ai/Quark-150M-1M-RL
- Torre visual: https://huggingface.co/google/siglip2-base-patch16-384
- Variante etapa 3 (multi-imagen): https://huggingface.co/empero-ai/Quark-150M-VL-Base
- Variante OCR SFT: https://huggingface.co/empero-ai/Quark-150M-OCR-SFT
- Variante OCR RL: https://huggingface.co/empero-ai/Quark-150M-OCR-RL
