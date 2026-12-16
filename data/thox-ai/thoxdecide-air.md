# Thox-ai/ThoxDecide-Air

## Resumen

ThoxDecide-Air (publicado también como ThoxDecide-0.6B) es un modelo de decisión de la familia ThoxMind desarrollado por THOX.ai. Se trata de un ajuste fino (SFT) sobre Qwen/Qwen3-0.6B orientado a puntuar opciones tipadas mediante probabilidades por opción, sin generar tokens de texto libre. Su propósito es actuar como un "sistema uno" de enrutamiento y decisión en dispositivos de borde (edge), reduciendo drásticamente la longitud de las respuestas frente al modelo base.

El modelo se distribuye en formato GGUF para llama.cpp y Ollama, con variantes Q8_0 (639 MB), Q4_K_M (397 MB) y BF16 (1,20 GB), además de adaptadores safetensors. Su relevancia actual radica en su enfoque de bajo consumo de memoria (1.723 MB de pico en ThoxAir con contexto de 8.192 tokens) y en la sustitución de generación autoregresiva larga por una decisión compacta, lo que reduce la latencia en tareas de clasificación, enrutamiento de herramientas y selección de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino de Qwen/Qwen3-0.6B) |
| Parametros totales | 0,6 B (modelo base Qwen3-0.6B; el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en ThoxAir; 32.768 tokens en ThoxMini, ThoxClip y ThoxKey |
| Tipos de cuantizacion | Q8_0, Q4_K_M, BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

ThoxDecide-Air parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6 B de parámetros, y se ajusta mediante SFT sobre el dataset Thox-ai/thoxmind-decision-sft. El objetivo del ajuste es transformar el modelo base en un decisor que puntúa opciones tipadas con probabilidades por opción, evitando la generación de texto libre. Esto se refleja en la mediana de tokens de respuesta: 40 tokens en GSM8K frente a 703 del base, 81 en MATH frente a 1.528, y 18 en ARC frente a 482.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que las evaluaciones se realizaron con "thinking on" (etiquetas think) y un system prompt plano, lo que indica que el modelo conserva la plantilla de razonamiento del base Qwen3, aunque no se detalla cómo se integró en el entrenamiento.

## Capacidades

- Decisión y puntuación de opciones tipadas con probabilidades por opción, sin generación de texto libre.
- Enrutamiento y selección de herramientas (tool routing): 65,8 % de llamadas nativas y 34,2 % de coincidencia exacta en 146 prompts de function calling retenidos.
- Detección de "sin herramienta aplicable": 100 % de acierto en 100 preguntas donde ninguna herramienta ofrecida encaja.
- Razonamiento matemático y de sentido común reducido pero funcional: GSM8K 30,7 %, MATH L1–4 36,0 %, ARC-Challenge 54,0 %.
- Respuestas muy compactas (mediana de 18–81 tokens según tarea), adecuadas para entornos de baja latencia.
- Soporte de modo "thinking" (etiquetas think) heredado del modelo base.
- Capacidad multilingüe limitada al inglés.
- Ejecución en dispositivos de borde mediante Ollama y llama.cpp.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo puede decidir qué función invocar y con qué argumentos en pipelines de agentes, gracias a su 65,8 % de llamadas nativas y su 100 % de precisión al rechazar herramientas no aplicables.
- Clasificación de intenciones en asistentes conversacionales: al puntuar opciones tipadas con probabilidades, permite seleccionar la intención del usuario sin generar texto, reduciendo la latencia en dispositivos de borde.
- Control de dispositivos IoT en hardware THOX: en ThoxAir (Allwinner A733, 4 GB) con contexto de 8.192 tokens y 1.723 MB de pico, puede ejecutarse localmente para decidir acciones sobre sensores y actuadores.
- Filtrado y moderación de decisiones binarias o multiclase: su capacidad de devolver probabilidades por opción lo hace adecuado para clasificar contenido o decidir si una consulta requiere escalado a un modelo mayor.
- Selector de modelo en cascadas de inferencia: puede actuar como "sistema uno" que decide si una consulta se resuelve localmente o se deriva a un LLM de mayor tamaño, minimizando el coste computacional.
- Evaluación rápida de opciones en sistemas de recomendación: al no generar texto, permite puntuar candidatos (productos, rutas, respuestas) con probabilidades calibradas en entornos con restricciones de memoria.
- Automatización de formularios y diálogos estructurados: útil para elegir entre campos o valores predefinidos en flujos de atención al cliente con contexto de hasta 32.768 tokens en ThoxMini o ThoxClip.

## Benchmarks y rendimiento

Evaluación estándar THOX realizada el 2026-12-03 con 150 ítems por conjunto, Ollama 0.40.17, thinking activado y semilla por ítem. Los intervalos de confianza son de ±4 puntos a 150 ítems y ±7 a 50 ítems.

| Test | Base (Qwen/Qwen3-0.6B) | ThoxDecide-0.6B |
|---|---|---|
| GSM8K accuracy | 73,3 % | 30,7 % |
| MATH L1–4 accuracy | 66,7 % | 36,0 % |
| ARC-Challenge accuracy | 64,0 % | 54,0 % |
| Tool calls: native call made | 95,2 % | 65,8 % |
| Tool calls: exact match | 34,2 % | 34,2 % |
| No call when no tool fits | 100,0 % | 100,0 % |
| GSM8K median reply tokens | 703 | 40 |
| MATH median reply tokens | 1.528 | 81 |
| ARC median reply tokens | 482 | 18 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M 397 MB, Q8_0 639 MB, BF16 1,20 GB. En ThoxAir (4 GB) con Q8_0 y contexto de 8.192 tokens, el pico medido es de 1.723 MB; en ThoxMini y ThoxClip (12 GB) con contexto de 32.768 tokens, el pico es de 4.604 MB.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo está orientado a SoC de borde como Allwinner A733 y a PC host (ThoxKey, 8 GB asumidos).
- Cabe en GPU de consumo: sí, en cualquier GPU con más de 1,5 GB de VRAM libre en Q8_0 o BF16; en Q4_K_M basta con menos de 500 MB.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxdecide-0.6b`), llama.cpp (archivos GGUF), safetensors con adaptadores para integración en frameworks estándar.
- Latencia y throughput estimados: no disponibles. La reducción de tokens de respuesta (de 703 a 40 en GSM8K) sugiere menor tiempo de generación, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH L1–4 | ARC-C | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ThoxDecide-0.6B | 0,6 B | 8.192–32.768 | 30,7 % | 36,0 % | 54,0 % | Apache 2.0 | GGUF, safetensors, Ollama |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible | 73,3 % | 66,7 % | 64,0 % | Apache 2.0 | safetensors, GGUF |
| Qwen3-0.6B-Base-Q8_0 (comparador) | 0,6 B | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |
| Qwen3-0.6B-Base-Q4_K_M (comparador) | 0,6 B | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |

La comparativa se limita al modelo base y sus cuantizaciones, ya que la model card no incluye otros modelos de decisión o enrutamiento como alternativas.

## Limitaciones y advertencias

- Pérdida significativa de precisión en razonamiento frente al base: GSM8K cae de 73,3 % a 30,7 % y MATH de 66,7 % a 36,0 %; no debe usarse para tareas matemáticas complejas.
- La coincidencia exacta en llamadas a herramientas se mantiene en 34,2 %, igual que el base, por lo que la precisión de argumentos en function calling es limitada.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El modelo está diseñado para decisión y enrutamiento, no para generación de texto libre de calidad.
- Los benchmarks provienen de una única ejecución con 150 ítems por conjunto; diferencias inferiores a ±4 puntos deben considerarse empates.
- El tamaño del repo (13,6 GB) incluye múltiples artefactos (adaptadores, cuantizaciones, comparadores) y no refleja el tamaño de un único checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni sesgos conocidos.
- Riesgo de alucinación en las probabilidades por opción no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-Air
- Modelo relacionado (ThoxDecide-0.6B): https://huggingface.co/Thox-ai/ThoxDecide-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thoxmind-decision-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
