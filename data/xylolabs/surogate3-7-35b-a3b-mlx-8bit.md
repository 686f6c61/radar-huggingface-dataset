# Xylolabs/Surogate3.7-35B-A3B-MLX-8bit

## Resumen

Surogate3.7-35B-A3B-MLX-8bit es una cuantización de 8 bits para Apple Silicon (framework MLX) del modelo multimodal surogate/Surogate3.7-35B-A3B, publicada por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) identificado con la arquitectura `qwen3_5_moe`, con pipeline `image-text-to-text`, lo que indica capacidad de entrada conjunta de imagen y texto y salida textual. El nombre indica 35B de parámetros totales y aproximadamente 3B activos por token, aunque el recuento oficial de parámetros no está verificado.

La relevancia de esta ficha radica en que permite ejecutar en local un modelo multimodal MoE de gran tamaño en Macs con memoria unificada de 64 GB o superior, con una ventana de contexto indicada de 32K tokens según el autor. La cuantización 8-bit con cuantización afín de grupo 64 y normas/escalas/sesgos en BF16 degrada poco respecto al modelo original: la divergencia KL media en WikiText-2 es de 0,012688 con un 95,15 % de acuerdo top-1 frente al BF16 de referencia.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, y el modelo está empaquetado en safetensors con la librería MLX. Se publica junto a una variante de 4 bits (OBS) de 21,39 GB para equipos con menos memoria, y el repositorio pesa 36,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts, etiqueta `qwen3_5_moe` |
| Parámetros totales | ~35B según la nomenclatura del modelo (no verificado) |
| Parámetros activos | ~3B según la nomenclatura del modelo (no verificado) |
| Longitud de contexto | 32.768 tokens según la guía de hardware del autor |
| Tipos de cuantización | 8 bits (cuantización afín, grupo 64, normas/escalas/sesgos en BF16); variante 4 bits OBS disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo subyacente es un Mixture-of-Experts con arquitectura etiquetada como `qwen3_5_moe`, es decir, un transformer con capas MoE de mezcla fina. El identificador 35B-A3B indica 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia a un tercio del de un modelo denso de papámetros equivalentes. El pipeline `image-text-to-text` confirma que el modelo acepta imágenes y texto como entrada y genera texto, lo que implica un codificador visual y una proyección hacia el espacio de tokens del LLM.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO, y cualquier innovación de atención) no hay información en la documentación proporcionada. La cuantización de Xylolabs aplica cuantización afín de 8 bits con grupos de tamaño 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precisión de las capas sensibles. Según los datos del autor, la fidelidad respecto al BF16 es alta: KL media de 0,0127 en WikiText-2 y 0,0146 en prosa retenida, con acuerdos top-1 del 95,15 % y 95,72 %, respectivamente.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Comprensión de imágenes combinada con texto (pipeline `image-text-to-text`).
- Razonamiento y respuesta a instrucciones de contexto largo hasta 32K tokens.
- Capacidades multilingües no documentadas en la información disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento explícito u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente multimodal local en macOS: el modelo puede procesar capturas de pantalla, tickets o diagramas junto a preguntas en lenguaje natural en un MacBook Pro con 64 GB de memoria unificada, sin enviar datos a la nube, gracias a su formato MLX nativo y su cuantización de 8 bits.
- Análisis documental con contexto largo: con 32K tokens de ventana, es adecuado para resumir contratos, actas o informes extensos junto a imágenes escaneadas, manteniendo la conversación en un solo contexto.
- Atención al cliente automatizada en entornos de escritorio: el formato conversacional y la ventana de 32K permiten gestionar hilos multi-turno con historial extenso, desplegado localmente con `mlx_lm` en estaciones Mac.
- Prototipado de aplicaciones de visión por computador asistida por lenguaje: el pipeline image-text-to-text permite describir, etiquetar o responder preguntas sobre imágenes dentro de herramientas de escritorio desarrolladas en Swift o Python con MLX.
- Evaluación académica de cuantización: el modelo sirve como referencia práctica para medir el impacto de la cuantización 8-bit frente a 4-bit en una arquitectura MoE multimodal, comparando divergencia KL y acuerdo top-1 publicados.
- Generación de código asistida con contexto visual: para desarrolladores que necesitan explicar una captura de error, un diagrama de arquitectura o un fragmento de interfaz y obtener código o explicaciones técnicas en un entorno local con Mac Studio de 128 GB o más.
- Inferencia de bajo consumo en servidores de escritorio Mac: el autor indica que cabe en Mac Studio Ultra de 256 GB con contexto de 32K, útil como servicio local para equipos pequeños con políticas estrictas de privacidad.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente al modelo BF16 de referencia, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.):

| Métrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamaño | 36,83 GB | 21,39 GB |
| WikiText-2 KL | 0,012688 | 0,026673 |
| WikiText-2 top-1 | 95,15 % | 93,07 % |
| Held-out KL | 0,014562 | 0,041799 |
| Held-out top-1 | 95,72 % | 92,94 % |

No se han publicado resultados de benchmarks de capacidades (conocimiento, razonamiento, código) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el autor indica que la versión 8-bit cabe en MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, en todos los casos con contexto de 32K.
- El repositorio ocupa 36,8 GB en disco; la inferencia requiere al menos esa cantidad más el espacio de caché KV para 32K tokens.
- GPU recomendadas: no aplica a GPUs NVIDIA/AMD, ya que el formato MLX está diseñado para Apple Silicon (M1/M2/M3/M4). El autor no lista GPUs concretas.
- Cabe en equipos de consumo Apple con 64 GB de memoria unificada o superior; no cabe en Macs de 16, 32 o 48 GB para cargar los pesos completos en 8-bit, aunque la variante de 4 bits (21,39 GB) podría ajustarse en configuraciones más compactas.
- Opciones de despliegue: `mlx_lm.generate` según el autor, con `ml-explore/mlx-lm` como librería de referencia. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato safetensors MLX es específico de Apple.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---:|---:|---|---|
| Xylolabs/Surogate3.7-35B-A3B-MLX-8bit | MLX safetensors | 8 bits afín g=64 | 36,83 GB | 32K | Apache 2.0 | Este modelo; KL 0,0127 en WikiText-2 |
| Xylolabs/Surogate3.7-35B-A3B-MLX-4bit | MLX safetensors | 4 bits OBS | 21,39 GB | 32K | Apache 2.0 | Misma familia; KL 0,0267 en WikiText-2 |
| surogate/Surogate3.7-35B-A3B (BF16) | safetensors | BF16 | no disponible | no disponible | no disponible | Referencia de fidelidad |
| Otros modelos MoE de 35B de la familia Qwen 3.5 | safetensors | varias | no disponible | no disponible | no disponible | No disponible en la información proporcionada |

No hay comparativas de rendimiento frente a modelos de la misma categoría en los datos disponibles. Los modelos MoE densos con etiqueta `qwen3_5_moe` podrían servir como referencia estructural, pero no se dispone de datos verificados para comparar.

## Limitaciones y advertencias

- Sesgos: no disponibles; el modelo base no documenta análisis de sesgos en la información proporcionada.
- Riesgo de alucinación: inherente a los LLM; no se ha evaluado específicamente en este modelo.
- Limitación de idiomas: los idiomas soportados no están documentados; la model card no incluye información de cobertura multilingüe.
- Restricción de hardware: el formato MLX solo se ejecuta en Apple Silicon; no es portable a GPUs NVIDIA/AMD ni a servidores x86 convencionales sin conversión previa.
- Contexto máximo anunciado de 32K en la guía de hardware; no se confirma si el modelo base soporta ventanas mayores.
- La cuantización de 8 bits introduce una divergencia KL media de 0,0127 frente al BF16; puede degradar tareas sensibles a precisión numérica, como razonamiento matemático complejo o código con dependencias exactas.
- Recuento de parámetros no verificado: el identificador "35B-A3B" no está respaldado por el recuento oficial de Hugging Face, que marca los parámetros como no verificados.
- Licencia Apache 2.0: permite uso comercial, redistribución y modificación sin obligación de compartir mejores prácticas; se recomienda revisar las condiciones del modelo base (surogate/Surogate3.7-35B-A3B) por si añade cláusulas adicionales.
- El repositorio pesa 36,8 GB pero el autor lista 36,83 GB para el archivo de cuantización, sin desglose del tamaño de la caché KV para 32K tokens; conviene prever un margen de memoria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-mlx-8bit/
- Librería ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Variante 4 bits: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Fichero BENCHMARKS.md referenciado en la model card: no disponible (no se ha facilitado la URL completa)
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
