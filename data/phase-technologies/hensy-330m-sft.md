# Phase-Technologies/hensy-330m-sft

## Resumen

Hensy-330M-SFT es un modelo de lenguaje causal denso de 328,5 millones de parámetros desarrollado por Phase-Technologies (Soham Pal), entrenado desde cero sobre 5.000 millones de tokens y posteriormente ajustado mediante Supervised Fine-Tuning (SFT) sobre 20 millones de tokens de diálogo conversacional multiturno. Se trata del checkpoint alineado para instrucciones de la familia Hensy, inicializado a partir de Phase-Technologies/hensy-330m-pretrain.

El modelo emplea una arquitectura transformer densa con 24 capas Pre-LayerNorm, dimensión oculta de 768, 12 cabezas de atención con RoPE y SDPA, vocabulario de 206.464 tokens (tokenizador CRAYON Turbo) y weight tying entre embedding y cabeza de salida. El entrenamiento se realizó en BF16 nativo sobre un clúster de 4× NVIDIA H100 80GB SXM5 con NVLink, alcanzando más de 565.000 tokens por segundo y una pérdida que descendió de 12,4 a 4,3.

Su relevancia radica en ser un modelo fundacional entrenado íntegramente desde cero por un desarrollador independiente con presupuesto personal, publicado bajo licencia Apache 2.0. Está orientado a generación de texto conversacional en inglés y su tamaño reducido lo hace viable para inferencia en GPU de consumo e incluso CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (24 capas Pre-LayerNorm, 768 hidden, 12 cabezas, RoPE, SDPA, weight tying) |
| Parametros totales | 328,5 M (328.500.000 aprox.) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en BF16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 nativo) |

## Arquitectura y entrenamiento

Hensy-330M-SFT es un transformer causal puramente denso con 24 capas Pre-LayerNorm, dimensión oculta de 768 y 12 cabezas de atención. Utiliza RoPE (Rotary Positional Embeddings) y atención escalada de producto punto (SDPA), además de weight tying entre la matriz de embedding y la cabeza de lenguaje, lo que reduce el recuento de parámetros. El vocabulario es de 206.464 tokens mediante el tokenizador CRAYON Turbo (wrapper ForgeTokenizer). El modelo se distribuye en BF16 nativo con Safetensors.

El preentrenamiento se realizó desde cero sobre 5.000 millones de tokens en un clúster de 4× NVIDIA H100 80GB SXM5 con NVLink, a más de 565.000 tokens por segundo, con una pérdida que descendió de 12,4 a 4,3. Posteriormente se aplicó SFT sobre 20 millones de tokens de diálogo conversacional multiturno con enmascaramiento de pérdida por token del asistente (per-token assistant loss masking). El autor menciona que el SFT consolidó la capacidad de turn-taking sin necesidad de técnicas de alineación más pesadas; no se documenta RLHF ni DPO. No se especifica la composición del dataset de preentrenamiento ni del de SFT.

## Capacidades

- Generación de texto conversacional en inglés con formato de plantilla de chat basado en etiquetas USR y ASST.
- Diálogo multiturno con capacidad de turn-taking consolidada mediante SFT.
- Razonamiento básico y respuesta a preguntas generales (a escala de 330M de parámetros).
- Generación de código y matemáticas: no documentado explícitamente; capacidad limitada esperable por tamaño.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Asistentes conversacionales ligeros en inglés: el modelo puede gestionar diálogos multiturno con la plantilla USR/ASST, adecuado para chatbots de soporte básico donde el coste de inferencia es crítico y la latencia importa más que la profundidad de razonamiento.
- Prototipado rápido en Google Colab o CPU: al caber en una GPU T4 gratuita o incluso en CPU (según el código de la model card), sirve para validar pipelines de generación antes de escalar a modelos mayores.
- Educación y experimentación: útil como modelo de referencia para estudiar el efecto del SFT sobre un preentrenamiento desde cero, dado que el autor publica tanto el checkpoint base como el ajustado.
- Generación de texto de bajo coste en producción: con 328,5M de parámetros y licencia Apache 2.0, puede desplegarse en entornos con recursos limitados para tareas de completado, resumen corto o reescritura de texto en inglés.
- Fine-tuning específico de dominio: su tamaño reducido permite reajustarlo sobre datasets propios en una sola GPU de consumo para tareas verticales (clasificación conversacional, respuestas FAQ).
- Investigación en alineación: el contraste entre el checkpoint pretrain y el SFT permite analizar cómo el ajuste supervisado modifica el comportamiento conversacional en modelos pequeños.
- Componente en pipelines de agentes: como generador de borradores o clasificador de intenciones en inglés dentro de un sistema mayor, delegando el razonamiento complejo a modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,66 GB para los pesos (328,5M × 2 bytes), más overhead de activaciones y caché KV; cabe holgadamente en cualquier GPU moderna.
- VRAM estimada en FP32: aproximadamente 1,3 GB para los pesos.
- GPU recomendadas: cualquier GPU con soporte BF16 (A100, H100, RTX 4090, RTX 3090, L4, T4). El autor indica que funciona en T4 gratuita de Colab.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU según el código de ejemplo de la model card.
- Opciones de despliegue: el modelo requiere código propio (config.py, model.py y tokenizer CRAYON) descargado del repositorio; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput estimados: no disponibles; el autor reporta 565.000 tokens/s durante el entrenamiento en 4× H100, no en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Hensy-330M-SFT | 328,5 M | no disponible | Apache 2.0 | en | Hugging Face, requiere código propio |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 tokens | Apache 2.0 | multilingue | Hugging Face, amplio ecosistema |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens | Apache 2.0 | en (principalmente) | Hugging Face, soporte en transformers/llama.cpp |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | en | Hugging Face, amplio ecosistema |

Datos de benchmarks comparativos: no disponibles para Hensy-330M-SFT. Los modelos alternativos cuentan con evaluaciones públicas, pero no se dispone de cifras de Hensy para comparar directamente.

## Limitaciones y advertencias

- Modelo de 328,5M de parámetros: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparación con modelos de varios miles de millones de parámetros.
- Entrenado solo en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo elevado de alucinación, especialmente en preguntas factuales, por el tamaño reducido y los 5.000 millones de tokens de preentrenamiento.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificarla empíricamente.
- No se documentan sesgos específicos, pero un modelo entrenado desde cero sin auditoría puede reproducir sesgos presentes en sus datos.
- Requiere código personalizado (config.py, model.py, tokenizer CRAYON) para cargarse; no es compatible directamente con transformers, vLLM o llama.cpp, lo que complica el despliegue en producción.
- No se documenta soporte de tool calling, agentes ni cuantización; cualquier uso en esos escenarios requiere validación propia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El checkpoint base (hensy-330m-pretrain) y el SFT comparten arquitectura; verificar la versión correcta antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phase-Technologies/hensy-330m-sft
- Modelo base (pretrain): https://huggingface.co/Phase-Technologies/hensy-330m-pretrain
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Google Colab: https://colab.research.google.com/
- RunPod (infraestructura de entrenamiento): https://runpod.io
- Paper, blog o repositorio adicional: no disponible
