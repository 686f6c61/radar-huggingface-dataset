# nikhilbhima/Shield-9B-LoRA

## Resumen

Shield-9B-LoRA es un adaptador LoRA (PEFT) publicado por el usuario nikhilbhima que se aplica sobre el modelo base Qwen/Qwen3.5-9B para construir Shield 9B, un modelo especializado en detectar ataques de envenenamiento de direcciones (address poisoning) en pagos pendientes de USDT o USDC sobre Ethereum y explicar la respuesta en una sola frase. No es un modelo independiente: requiere fusionar el adaptador con el modelo base para obtener los pesos completos.

El adaptador ocupa unos 233 MB y el repositorio 0,3 GB, con rango 32 y alpha 64, entrenado durante 2 épocas sobre 68.274 tarjetas de ejemplo (learning rate 1e-4, batch 8, hasta 4.096 tokens por tarjeta) en una GPU en la nube. Su relevancia radica en que aborda un vector de fraude concreto y creciente en el ecosistema DeFi, ofreciendo una verificación previa a la firma de transacciones con una salida binaria y una justificación breve, lo que facilita su integración en flujos de billetera o pasarelas de pago.

La licencia es Apache 2.0 y el modelo está orientado exclusivamente al inglés. El repositorio incluye la plantilla de chat con el system prompt de una línea usado en entrenamiento y mantiene el modo de razonamiento desactivado, tal como se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer híbrido Qwen3.5-9B: 24 capas con linear attention y 8 capas con full attention |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-9B tiene 9B (según nomenclatura) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento usó hasta 4.096 tokens por tarjeta |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (bf16/fp); existe una build GGUF y una build 4-bit MLX publicadas por el autor en repos separados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); builds adicionales en GGUF y MLX 4-bit en repos del autor |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer híbrido que combina 24 capas de linear attention con 8 capas de full attention. El LoRA tiene rango 32, alpha 64 y sin dropout, y se aplica a 128 módulos del modelo de lenguaje: las tres proyecciones MLP en las 32 capas y las proyecciones q, k, v y o en las 8 capas de full attention. Las capas de linear attention (24) no se adaptan, lo que concentra la capacidad aprendida en las proyecciones MLP y en la atención completa.

El entrenamiento consistió en 2 épocas sobre 68.274 tarjetas (cards) con learning rate 1e-4, batch 8 y hasta 4.096 tokens por tarjeta, realizado en una GPU en la nube. No se documenta en la información disponible el uso de RLHF, DPO ni detalles sobre la composición exacta del dataset más allá del número de tarjetas. El adaptador pesa aproximadamente 233 MB.

## Capacidades

- Clasificación de pagos pendientes de USDT o USDC en Ethereum para detectar address poisoning.
- Explicación de la decisión en una sola frase, con salida pensada para ser legible por el usuario final.
- Generación de texto conversacional (pipeline text-generation) con plantilla de chat específica que incluye un system prompt de una línea.
- Modo de razonamiento desactivado por defecto, tal como se entrenó (etiquetas think ausentes en la salida esperada).
- Procesamiento de tarjetas (cards) estructuradas como mensaje de usuario con hasta 4.096 tokens.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Verificación previa a la firma en billeteras cripto: antes de que el usuario firme una transferencia de USDT o USDC, la billetera envía una tarjeta con los datos del pago y el modelo devuelve si hay indicios de address poisoning junto con una frase explicativa, reduciendo el riesgo de enviar fondos a una dirección señuelo.
- Pasarelas de pago y exchanges: integración en el flujo de retirada para marcar automáticamente direcciones sospechosas antes de ejecutar la transacción, aprovechando la salida binaria y la justificación breve para mostrar advertencias al operador.
- Sistemas de alerta antifraude: uso del modelo como clasificador en un pipeline que revisa lotes de pagos pendientes y escala solo los casos marcados como sospechosos a revisión humana.
- Herramientas de desarrollador para Ethereum: el script `scripts/check_payment.py --card-only` del repositorio principal construye tarjetas a partir de pagos reales, lo que permite al modelo integrarse en utilidades CLI de auditoría de transacciones.
- Educación y concienciación de usuarios: la explicación en una frase hace que el modelo sea adecuado para mostrar mensajes comprensibles en interfaces de billetera sobre por qué una dirección concreta resulta sospechosa.
- Evaluación comparativa de modelos de seguridad on-chain: el repositorio principal incluye exámenes y las respuestas de cada modelo, lo que permite usar Shield 9B como referencia en pruebas de detección de address poisoning frente a otros modelos.
- Despliegue local en Mac Apple Silicon: gracias a la build 4-bit MLX y al script `merge_adapter.py` (que fusiona el adaptador sin PyTorch en equipos con 24 GB o más), el modelo puede ejecutarse en local para prototipado o uso personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio principal menciona exámenes (exams) y las respuestas de cada modelo, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 9B, la inferencia en bf16 requiere aproximadamente 18-20 GB de VRAM (estimación habitual para un modelo de 9B en bf16), y en 4-bit alrededor de 5-7 GB.
- GPU recomendadas: no se especifican en la información; por tamaño del modelo base, cabría esperar GPUs con 24 GB o más (RTX 4090, A10, L4) para bf16, y GPUs consumer de 8-12 GB para cuantización 4-bit.
- Cabe en consumer GPU: sí, en configuraciones cuantizadas (4-bit) según la build MLX mencionada; en bf16 requiere GPUs de gama alta o profesionales.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` + `merge_and_unload`), llama.cpp, Ollama y LM Studio mediante la build GGUF, y mlx-lm en Apple Silicon mediante `merge_adapter.py` y `mlx_lm.convert -q`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de despliegue: el autor recomienda decodificación greedy y usar la plantilla de chat del repositorio, que fija el system prompt de una línea y mantiene el razonamiento desactivado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables especializados en detección de address poisoning en la información proporcionada. Como referencia estructural, el modelo base Qwen3.5-9B es el punto de comparación natural:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shield-9B-LoRA (sobre Qwen3.5-9B) | Adaptador LoRA sobre 9B | No disponible (entrenado hasta 4.096 tokens) | Detección de address poisoning en USDT/USDC | Apache 2.0 | Hugging Face (adaptador, GGUF, MLX) |
| Qwen3.5-9B (base) | 9B | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| Otros modelos antifraude on-chain | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: debe fusionarse con Qwen3.5-9B para funcionar; usarlo sin el modelo base no produce resultados válidos.
- El modelo está entrenado y evaluado únicamente en inglés; no se documenta soporte para otros idiomas.
- La especialización es muy estrecha: solo cubre pagos de USDT y USDC en Ethereum, y no se documenta su comportamiento en otras cadenas, tokens o tipos de transacción.
- Riesgo de alucinación: como todo modelo generativo, puede producir explicaciones plausibles pero incorrectas; la salida debe tratarse como señal de alerta y no como verificación definitiva.
- El modo de razonamiento está desactivado por diseño; forzar el modo thinking puede degradar la calidad respecto al entrenamiento.
- La decodificación recomendada es greedy; el uso de muestreo no está validado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B también es Apache 2.0 según la model card, por lo que las obligaciones de atribución se heredan.
- El número de descargas (47) y likes (0) indica un modelo muy reciente y poco validado por la comunidad; no hay benchmarks públicos que respalden su eficacia.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ataques adversariales sobre el propio clasificador.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/nikhilbhima/Shield-9B-LoRA
- Modelo completo Shield 9B (repositorio principal, con scripts, ejemplos, exámenes y build para Mac): https://huggingface.co/nikhilbhima/Shield-9B
- Build GGUF (LM Studio, Ollama, llama.cpp): https://huggingface.co/nikhilbhima/Shield-9B-GGUF
- Tarjetas de ejemplo: https://huggingface.co/nikhilbhima/Shield-9B/tree/main/examples
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
