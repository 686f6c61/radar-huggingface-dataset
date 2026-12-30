# Thox-ai/ThoxQwen3-0.6B

## Resumen

ThoxQwen3-0.6B es un ajuste fino (fine-tune) del modelo Qwen3-0.6B de Qwen, desarrollado por Thox-ai y publicado en Hugging Face. El modelo está pensado como asistente en dispositivos locales (on-device) para la línea de productos THOX (ThoxAir, ThoxMini, ThoxClip y ThoxKey), con especial énfasis en conversación y uso de herramientas (tool calling) sobre hardware modesto.

Se trata de un fine-tune con LoRA de rango 32 sobre un corpus propio de 205 ejemplos de chat y tool-use (Thox-ai/thox-factory-sft-v5), posteriormente fusionado en los pesos base. El modelo base, Qwen3-0.6B, cuenta con unos 596 millones de parámetros y es de tipo transformer con aproximadamente 32.000 tokens de contexto; la variante Q4_K_M ocupa 397 MB y está disponible en formato GGUF para llama.cpp y Ollama.

Su relevancia actual radica en ser un modelo pequeño (clase 0.6B) que puede ejecutarse en placas embebidas como Allwinner A733 con 4-12 GB de RAM, lo que permite despliegues local-first sin dependencia de la nube. Es importante señalar que el propio autor documenta que el fine-tune rinde por debajo del modelo base en tareas de razonamiento general (GSM8K, MATH, ARC-Challenge) y que está diseñado para ejecutarse con un prompt de sistema específico de THOX ("grounding prompt") y con el modo de razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B; fine-tune LoRA rank 32 fusionado) |
| Parametros totales | 596.049.920 (aproximadamente 596 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (configurado en dispositivos ThoxMini, ThoxClip y ThoxKey); 8.192 tokens en ThoxAir |
| Tipos de cuantizacion | GGUF Q4_K_M (397 MB); pesos safetensors en precisión completa (1,19 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer pequeño de la familia Qwen3. Sobre esa base, Thox-ai aplicó un ajuste fino con LoRA de rango 32 entrenado con un corpus propio de 205 ejemplos de conversación y uso de herramientas (dataset Thox-ai/thox-factory-sft-v5), que después se fusionó en los pesos. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de esos 205 ejemplos.

No se documentan técnicas de RLHF o DPO. El modelo conserva las capacidades del base en cuanto a formato de chat y etiquetas think de Qwen3, aunque el autor recomienda servirlo con el modo de pensamiento desactivado y con un prompt de sistema de "grounding" específico de THOX. Una de las características destacadas del fine-tune es que las respuestas son mucho más cortas que las del modelo base (mediana de 86 tokens frente a 612 en GSM8K), lo que reduce la latencia en dispositivos con recursos limitados a costa de precisión en razonamiento.

## Capacidades

- Generación de texto en inglés con respuestas conversacionales breves.
- Soporte de tool calling / function calling, con una tasa de invocación nativa del 95,9 % en el conjunto de evaluación de THOX (146 prompts reservados), aunque la coincidencia exacta de argumentos es del 32,2 %.
- Capacidad de abstenerse de llamar a una herramienta cuando ninguna aplica: 91,0 % de acierto en 100 preguntas sin herramienta adecuada.
- Razonamiento y matemáticas básicas, aunque con rendimiento inferior al modelo base (GSM8K 34 %, MATH niveles 1-4: 44 %).
- Diseñado para ejecución local en dispositivos embebidos (edge) mediante Ollama y llama.cpp.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni agentes multi-paso complejos.

## Casos de uso

- Asistente de dispositivo embebido: el modelo está pensado para ejecutarse en placas Allwinner A733 con 4-12 GB de RAM usando cuantización Q4_K_M (397 MB). Se emplearía como asistente conversacional local con contexto de hasta 32.768 tokens en dispositivos con 12 GB y 8.192 tokens en dispositivos con 4 GB.
- Automatización de llamadas a funciones en local: con un 95,9 % de invocación nativa en prompts de function calling, puede integrarse en flujos donde el dispositivo deba decidir si llamar a una API local (por ejemplo, control de domótica o consulta de sensores) y abstenerse cuando ninguna herramienta aplique (91 % en el conjunto de evaluación).
- Chat de soporte en kiosco o terminal sin conexión: al ejecutarse con Ollama y caber en 397 MB, permite desplegar un asistente de preguntas frecuentes en hardware de bajo coste sin depender de la nube.
- Prototipado rápido en portátil: la cuantización Q4_K_M y la compatibilidad con Ollama permiten probar el modelo en un Apple M4 Pro u ordenador de sobremesa sin GPU dedicada, con consumo de memoria medido de 1,5 a 4,2 GB según contexto.
- Integración en pipelines de CI/CD para pruebas de tool calling: el formato GGUF y la compatibilidad con text-generation-inference/endpoints permiten automatizar evaluaciones de invocación de funciones en entornos de integración continua.
- Base para ajustes adicionales locales: al ser un modelo Apache 2.0 con pesos safetensors de 1,19 GB y arquitectura de 0,6B, sirve como punto de partida para fine-tunes propios en dominios concretos con recursos modestos.

## Benchmarks y rendimiento

Los resultados provienen de la evaluación estándar de THOX (150 ítems por conjunto, Ollama 0.40.26, modo de pensamiento activado, prompt de sistema genérico, ejecutado el 29 de diciembre de 2026 en un Apple M4 Pro). Según el autor, estos datos miden capacidad general porque no se usó el prompt de grounding ni el modo de pensamiento desactivado propios del uso previsto.

| Test | Base (Qwen/Qwen3-0.6B) | ThoxQwen3-0.6B |
|---|---|---|
| GSM8K accuracy | 77,3 % | 34,0 % |
| MATH L1-4 accuracy | 66,7 % | 44,0 % |
| ARC-Challenge accuracy | 64,0 % | 45,3 % |
| Tool calls: native call made | 95,9 % | 95,9 % |
| Tool calls: exact match | 34,9 % | 32,2 % |
| No call when no tool fits | 100,0 % | 91,0 % |
| GSM8K median reply tokens | 612 | 86 |
| MATH median reply tokens | 1.526 | 141 |
| ARC median reply tokens | 488 | 14 |

El "THOX facts gate" (GATE49) obtuvo 22 de 49 en un conjunto de desarrollo medido anteriormente. El autor indica que con 150 ítems el margen es de ±4 puntos y con 50 ítems de ±7 puntos.

## Requisitos de hardware

- VRAM/RAM en cuantización Q4_K_M: entre 1.509 MB (contexto de 8.192 tokens en ThoxAir, 4 GB de RAM) y 4.198 MB (contexto de 32.768 tokens en ThoxMini/ThoxClip, 12 GB de RAM y ThoxKey con 8 GB asumidos).
- Pesos en precisión completa (safetensors): 1,19 GB de archivo, por lo que la inferencia en FP/BF16 requiere del orden de 1,2-2 GB de memoria más los estados de atención.
- Dispositivos probados por el autor: Allwinner A733 (con y sin XIAO ESP32-S3 Sense) y host PC con Ollama. No se documentan GPU recomendadas (A100, H100, RTX 4090, etc.).
- Caben en GPU de consumo muy modestas y en CPU; no hay datos de latencia o throughput publicados en la información disponible.
- Opciones de despliegue documentadas: Ollama (`ollama run Thox-ai/thoxqwen3-0.6b`), llama.cpp (formato GGUF), transformers y text-generation-inference.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThoxQwen3-0.6B | 596 M | Hasta 32.768 (según dispositivo) | Apache 2.0 | Hugging Face, Ollama |
| Qwen/Qwen3-0.6B (base) | 596 M | Aproximadamente 32.768 (según familia Qwen3, no detallado en la información) | Apache 2.0 | Hugging Face, Ollama |
| Otros modelos comparables de 0.6B (p. ej. alternativas de 0.5-1B) | No disponible en la información | No disponible | No disponible | No disponible |

En la información proporcionada solo se dispone de datos comparativos directos frente a Qwen3-0.6B. En ese contraste, ThoxQwen3-0.6B iguala la tasa de invocación nativa de herramientas (95,9 %), reduce drásticamente la longitud de las respuestas (por ejemplo, 86 frente a 612 tokens medianos en GSM8K) y empeora en razonamiento (GSM8K 34,0 % frente a 77,3 %). Para el resto de modelos comparables de la misma categoría no hay datos disponibles.

## Limitaciones y advertencias

- El autor documenta explícitamente que el modelo rinde por debajo de su base en GSM8K, MATH, ARC-Challenge y coincidencia exacta en tool calls; no es aconsejable para matemáticas o razonamiento general.
- Debe servirse con el prompt de sistema de grounding de THOX y con el modo de pensamiento desactivado; un despliegue sin ese contrato se considera fuera de especificación según la model card.
- El modelo está entrenado únicamente en inglés; no hay soporte documentado de castellano.
- El corpus de fine-tune es muy pequeño (205 ejemplos), lo que aumenta el riesgo de sobreajuste al formato y de alucinación fuera del dominio THOX.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción fuera del escenario previsto.
- Existe un límite de contexto práctico según dispositivo: 8.192 tokens en ThoxAir y 32.768 en el resto, lo que limita conversaciones largas en el dispositivo más pequeño.
- Los resultados se obtuvieron con un prompt de sistema genérico, no con la configuración recomendada, por lo que no representan el rendimiento acumulado en su caso de uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Ejecución con Ollama: `ollama run Thox-ai/thoxqwen3-0.6b`
- Repositorio y página del autor en Hugging Face: https://huggingface.co/Thox-ai
