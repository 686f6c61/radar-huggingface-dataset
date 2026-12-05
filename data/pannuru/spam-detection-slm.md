# Pannuru/Spam-Detection-SLM

## Resumen

Spam-Detection-SLM es un clasificador binario de texto desarrollado por el usuario Pannuru bajo licencia MIT. Pese a la etiqueta "SLM" (Small Language Model) del nombre, no es un modelo generativo de lenguaje, sino un transformer clasificador entrenado desde cero para distinguir entre mensajes spam y ham (legítimos). Su salida es una de dos clases: 0 = Ham, 1 = Spam.

El modelo emplea una arquitectura transformer propia inspirada en Qwen, con dimensiones muy reducidas: 19.711.490 parámetros totales, embedding de 128 dimensiones, 4 cabezas de atención, 2 grupos KV y solo 2 capas transformer con feed-forward de 256 dimensiones. El vocabulario es de 151.669 tokens, heredado del tokenizador de Qwen. El repositorio ocupa 0,3 GB e incluye los pesos en formato PyTorch (`.pth`), configuración, tokenizador y fichero de requisitos.

Es relevante como ejemplo de clasificador ligero y especializado para filtrado de spam en pipelines de mensajería, con un coste computacional mínimo. Sin embargo, conviene subrayar que no soporta conversión directa a GGUF ni ejecución estándar en Ollama, y que el autor usa Qwen2.5 0.5B como asistente explicativo separado, no como parte del clasificador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer propio inspirado en Qwen (clasificador, no generativo) |
| Parámetros totales | 19.711.490 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en `.pth`; no se documenta cuantización) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El modelo es un transformer clasificador con vocabulario de 151.669 tokens, dimensión de embedding de 128, 4 cabezas de atención, 2 grupos KV y 2 capas transformer con feed-forward de 256 dimensiones. La salida es una capa de clasificación de 2 clases (Ham/Spam). La arquitectura se describe como "inspirada en Qwen", lo que explica el uso de un tokenizador con vocabulario amplio pese al tamaño reducido del modelo.

El entrenamiento se realizó sobre un dataset propio de 28.544 registros (13.998 ham y 14.546 spam), con columnas `text` y `label`, publicado por el mismo autor en Hugging Face. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo técnicas de alineación como RLHF o DPO (no aplicables a un clasificador). No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación binaria de texto en dos clases: Ham (0) y Spam (1).
- Detección de mensajes spam en inglés (idioma no confirmado explícitamente; el dataset no documenta composición lingüística).
- Integración en pipelines de PyTorch para inferencia de clasificación.
- Uso conjunto con un asistente generativo externo (Qwen2.5 0.5B vía Ollama) para generar explicaciones de la predicción.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta generación de texto, código, matemáticas, visión ni audio.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Filtrado de spam en pasarelas de mensajería SMS: el clasificador recibe el texto del mensaje y devuelve la etiqueta Ham/Spam con un coste de inferencia mínimo gracias a sus ~19,7 M de parámetros, adecuado para volúmenes altos en tiempo real.
- Moderación de comentarios en foros y redes sociales: se puede desplegar como servicio de clasificación detrás de un endpoint HTTP para etiquetar automáticamente contenido sospechoso antes de la revisión humana.
- Pre-filtrado en bandejas de correo electrónico: como primera capa de un sistema antispam más amplio, descartando mensajes claramente spam antes de pasar a modelos más costosos.
- Enriquecimiento de datasets de entrenamiento: uso del clasificador para etiquetar grandes corpus no etiquetados y generar datos adicionales para entrenar modelos mayores.
- Detección de spam en formularios de contacto y soporte: clasificación automática de mensajes entrantes para priorizar tickets legítimos y aislar intentos de phishing o publicidad.
- Demo educativa de clasificación con transformers: por su tamaño reducido y licencia MIT, sirve como ejemplo didáctico de arquitectura transformer clasificadora y de integración con un asistente generativo para explicaciones.
- Sistema híbrido de explicabilidad: combinar la predicción del clasificador con Qwen2.5 0.5B para generar una justificación en lenguaje natural de por qué un mensaje se ha marcado como spam.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (19,7 M de parámetros ≈ 79 MB de pesos); en la práctica, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona también en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en dispositivos de baja potencia.
- Opciones de despliegue: PyTorch nativo (carga de `spam_slm_model.pth` con la arquitectura custom); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La conversión a GGUF no está soportada actualmente según el autor.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spam-Detection-SLM (Pannuru) | 19,7 M | no disponible | Clasificación binaria spam/ham | MIT | Hugging Face |
| Qwen2.5 0.5B | 0,5 B | 32.768 tokens (típico) | Generación de texto | Apache 2.0 | Hugging Face, Ollama |
| DistilBERT base | 66 M | 512 tokens | Clasificación de texto (fine-tuning) | Apache 2.0 | Hugging Face |
| BERT tiny | 4,4 M | 512 tokens | Clasificación de texto (fine-tuning) | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5 0.5B es solo referencial: ese modelo es generativo y el autor lo usa como asistente explicativo, no como clasificador. Frente a DistilBERT o BERT tiny, el modelo de Pannuru es más pequeño que DistilBERT pero mayor que BERT tiny, y está entrenado específicamente para spam/ham, aunque sin benchmarks publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generar texto, responder preguntas ni mantener conversaciones.
- No soporta conversión directa a GGUF ni ejecución estándar en Ollama; requiere implementación de inferencia dedicada para la arquitectura custom.
- No se documentan los idiomas soportados; el dataset no especifica composición lingüística, por lo que el rendimiento fuera del dominio de entrenamiento es incierto.
- No hay benchmarks publicados: no es posible evaluar su precisión, recall ni F1 frente a alternativas.
- Riesgo de sesgo y sobreajuste al dataset de 28.544 registros, con posible degradación ante spam de dominios distintos (phishing, spam multilingüe, mensajes adversariales).
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 likes y 186 descargas, lo que sugiere poca validación comunitaria.
- El campo "GitHub" de la model card está sin rellenar, lo que limita la reproducibilidad del entrenamiento.
- La fecha de creación del repositorio (2026) y la ausencia de documentación adicional aconsejan tratar el modelo con cautela en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Pannuru/Spam-Detection-SLM
- Dataset: https://huggingface.co/datasets/Pannuru/Spam-Detection-Dataset
- Repositorio GitHub: no disponible (el autor indica "Add your GitHub repository URL here")
- Paper: no disponible
- Demo: no disponible
