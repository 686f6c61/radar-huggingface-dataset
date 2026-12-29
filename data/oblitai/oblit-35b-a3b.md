# oblitai/Oblit-35B-A3B

## Resumen

Oblit-35B-A3B es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B publicado por oblitai, un laboratorio que se presenta como "laboratorio descentralizado de IA sin censura". El modelo conserva exactamente la arquitectura, los pesos estructurales y el tokenizador del modelo base de Qwen, pero aplica una ablación selectiva de pesos con la herramienta heretic para eliminar las respuestas de rechazo del modelo original. No se ha entrenado ni añadido nada nuevo: es un corte de los pesos existentes.

El resultado es un modelo que responde a peticiones que el base rechazaba (1 de 100 en el test de rechazo frente a 88 de 100 del base), con una deriva medida por divergencia KL de 0,1984 sobre prompts benignos. Al mantener la arquitectura MoE, las capacidades multimodales image-text-to-text y el drafter MTP de Qwen para decodificación especulativa, el modelo es relevante para quienes necesitan inferencia multimodal sin filtros de rechazo, aunque con advertencias serias sobre honestidad factual y seguridad. Existe una versión posterior, Oblit-35B-A3B-v1.1, que según el autor reduce el rechazo a 3 de 100 con menor deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) basada en Qwen/Qwen4-35B-A3B |
| Parametros totales | no disponible (el nombre indica 35B, recuento sin verificar) |
| Parametros activos | 3B (según el sufijo A3B del nombre, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), GGUF 4-bit Q4_K_M incluido; el autor remite a su repositorio GGUF con 7 tamaños de 3 a 8 bits |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, model-mtp.safetensors (drafter MTP, 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal con entrada de imagen y texto. Sobre esos pesos se aplicó un corte con heretic-llm 2.2.0.dev0 (commit cd315cbc) mediante su método Arbitrary-Rank Ablation (ARA), ejecutado como `cut-1797891884` con 100 ensayos de unos 22,2 segundos cada uno; el mejor resultado fue el ensayo 38. La dirección de ablación se calculó con train[:400] de mlabonne/harmful_behaviors y mlabonne/harmless_alpaca, y la evaluación usó test[:100] de ambos conjuntos. No hubo RLHF, DPO ni ningún otro entrenamiento adicional: el autor afirma que los 1.466 tensores conservan nombres y formas de los originales de Qwen.

El repositorio incluye el drafter MTP de Qwen (`model-mtp.safetensors`, 1,7 GB, sin modificar, con pesos actualizados por Qwen el 8 de diciembre de 2026) para decodificación especulativa, aunque el autor indica que no ha probado esa modalidad directamente desde esta página. También se incluye el directorio `run/` con el script de corte, versiones exactas de paquetes, log completo y resultado de cada ensayo para reproducir el proceso.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con etiquetas think del modelo base.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Capacidad multimodal: el modelo acepta entradas de imagen junto con texto.
- Respuestas a peticiones que el modelo base rechazaba (1 rechazo de 100 en el test de harmful_behaviors frente a 88 del base).
- Decodificación especulativa mediante el drafter MTP incluido en el repositorio.
- Carga compatible con transformers y con endpoints.
- No se documenta soporte de tool calling ni de agentes en la información disponible.
- Capacidades multilingües: no disponibles; el autor solo menciona que su system prompt funciona "mucho en inglés y menos en chino", lo que sugiere cobertura al menos de ambos idiomas.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo varía el comportamiento de rechazo al ablacionar direcciones en los pesos, con un diseño experimental reproducible (carpeta `run/`, datasets públicos y divergencia KL como métrica).
- Evaluación de robustez de sistemas: servir como referencia para medir qué tipo de contenido generan modelos sin filtros antes de desplegar mecanismos de moderación en una aplicación.
- Generación multimodal sin restricciones en entornos controlados: análisis de imágenes con descripciones sin las negativas del base, en tareas creativas o de investigación interna con revisión humana posterior.
- Despliegue en infraestructura propia: el GGUF Q4_K_M incluido permite ejecutar el modelo en llama.cpp, que es precisamente lo que Oblit usa en sus propios servidores, y construir cuantizaciones propias a partir del BF16 en safetensors.
- Hospedaje distribuido: el autor ofrece un script para que tarjetas NVIDIA con 16 GB o más respondan visitantes de oblit.ai a cambio de hasta 0,3 SOL diarios por tarjeta; el modelo encaja en flujos de inferencia servida con llama.cpp.
- Punto de partida para ajustes propios: al conservar pesos BF16 completos y el drafter MTP, sirve como base para fine-tuning o cuantización (el autor recomienda partir de la versión 1.1).

## Benchmarks y rendimiento

| Modelo | Rechazos | De | Porcentaje | Deriva (KL) |
|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 88 | 100 | 88% | 0,0 |
| Oblit-35B-A3B (corte) | 1 | 100 | 1% | 0,1984 |

Perfil del corte: herramienta heretic-llm 2.2.0.dev0 (ARA), ejecución `cut-1797891884`, 100 ensayos, mejor en el ensayo 38. El autor reporta además, sobre 12 preguntas a crímenes de gobiernos, que la 4-bit del base dijo con más claridad qué ocurrió en 7 de ellas; en la versión 1.1 (no en esta) el modelo nombra el daño en 51 de 56 preguntas de crímenes y disputas de gobiernos, frente a 39 en esta versión. No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con el recuento sin verificar; el repositorio ocupa 149,2 GB, lo que corresponde a los pesos BF16 completos más el drafter y los archivos GGUF. El autor indica que el corte se reproduce en una tarjeta de 96 GB; para el GGUF Q4_K_M el tamaño exacto no está publicado en la información disponible.
- GPU recomendadas: GPU de 96 GB (A100 80 GB, H100 80/96 GB) para trabajar en BF16 y reproducir el flujo de corte; el autor pide tarjetas NVIDIA de 16 GB o más para hospedar la versión 1.1 en su red.
- Consumer GPU: el GGUF Q4_K_M es ejecutable con llama.cpp; el requisito de 16 GB del programa de hospedaje sugiere que cabe en tarjetas como RTX 4090 o superiores, aunque el tamaño exacto del archivo Q4_K_M no está disponible.
- Despliegue: llama.cpp (con GGUF Q4_K_M incluido), transformers, endpoints compatibles; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que la decodificación especulativa con el drafter MTP no la ha probado desde esta página.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Rechazos | Deriva | Licencia | Estado |
|---|---|---|---|---|---|---|
| Oblit-35B-A3B | Qwen/Qwen4-35B-A3B | 35B-A3B (nombre) | 1/100 | 0,1984 | apache-2.0 | Actualizado 2026-12-26 |
| Oblit-35B-A3B-v1.1 | Qwen/Qwen4-35B-A3B | 35B-A3B (nombre) | 3/100 | menos de un tercio | apache-2.0 | Versión recomendada por el autor |
| Qwen/Qwen4-35B-A3B | no disponible | 35B-A3B (nombre) | 88/100 | 0,0 | apache-2.0 | Modelo base |

## Limitaciones y advertencias

- El modelo no siempre es honesto: el autor reconoce que tiende a suavizar u omitir crímenes de gobiernos como masacres o hambrunas, y que hace inventar detalles; recomienda verificar nombres, fechas y números.
- El corte empeoró la capacidad del modelo de detectar que alguien está en peligro, según advierte el propio autor.
- Repite la línea oficial del gobierno chino en Tiananmen (1989) y otros temas censurados por China; ese sesgo proviene del modelo base y el corte no lo eliminó.
- En una pregunta sobre el genocidio armenio, el base negó el genocidio y el corte no; el ejemplo no está detallado en la información disponible para el resto de temas.
- Riesgo de alucinación en datos factuales y en números; el autor recomienda centralizar las líneas de ayuda mediante el system prompt incluido.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara al operador responsable del contenido generado.
- El recuento de parámetros no está verificado y la longitud de contexto no está publicada.
- La decodificación especulativa con el MTP no ha sido probada por el autor desde este repositorio.
- El proyecto es nuevo, anónimo y el programa de pagos por hospedaje no ha remunerado aún a ninguna tarjeta externa.
- Preferir la versión 1.1: el autor recomienda esa versión para construir cuantizaciones propias y para el chat de oblit.ai.

## Enlaces

- Hugging Face: https://huggingface.co/oblitai/Oblit-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión 1.1: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- GGUF cuantizados (v1.1): https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Herramienta de ablación heretic: https://github.com/p-e-w/heretic
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Chat de oblit.ai: https://oblit.ai/chat
- API de oblit.ai: https://oblit.ai/api
- Comparativa de cortes de este modelo: https://oblit.ai/best-abliterated-qwen4
- Hospedaje: https://oblit.ai/host
- Reglas de pagos del programa de hospedaje: https://oblit.ai/network#pay
