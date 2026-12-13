# Thox-ai/ThoxMicro-1bit-9M

## Resumen

ThoxMicro-1bit-9M es un modelo de lenguaje de 8,9 millones de parámetros desarrollado por Thox-ai, entrenado desde cero con una arquitectura de decodificador ternario BitNet b1.58. Se trata de un modelo de investigación orientado a la generación de historias cortas, entrenado sobre el corpus TinyStories, y pensado para ejecutarse en dispositivos de borde (edge) con recursos muy limitados, incluidos los dispositivos propios de la plataforma THOX (ThoxAir, ThoxMini, ThoxClip, ThoxKey).

El modelo emplea un esquema de cuantización consciente del entrenamiento (QAT) en el que el 76,4 % de los pesos se restringen al conjunto ternario {-1, 0, +1}, siguiendo el planteamiento de BitNet b1.58. Con 8 capas y un tamaño oculto de 256, el modelo se distribuye en formato GGUF en dos variantes: Q8_0 (10 MB) y TQ2_0 (6 MB). Está publicado bajo licencia Apache-2.0 y solo declara soporte para inglés.

Su relevancia actual es acotada y de carácter experimental: no es un asistente conversacional ni un modelo de razonamiento, sino una pieza base para modelos de rol de dispositivo de la familia THOX. Sirve como referencia para quienes investigan arquitecturas ternarias de muy bajo coste computacional y despliegue local-first en hardware embebido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BitNet b1.58, decodificador ternario (8 capas, tamaño oculto 256) |
| Parámetros totales | 8.917.248 (aproximadamente 9M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en ThoxAir; 32.768 tokens en ThoxMini, ThoxClip y ThoxKey |
| Tipos de cuantización | Q8_0 (10 MB) y TQ2_0 (6 MB); 76,4 % de pesos en {-1, 0, +1} por QAT ternario |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0 y TQ2_0), más Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo es un decodificador tipo transformer con 8 capas y dimensión oculta de 256, entrenado desde cero con cuantización consciente del entrenamiento ternaria según el esquema BitNet b1.58. En este esquema, la mayoría de los pesos se cuantizan a valores ternarios {-1, 0, +1} durante el entrenamiento, lo que reduce drásticamente el coste de almacenamiento y las operaciones de multiplicación, sustituyéndolas por sumas y desplazamientos. El autor indica que el 76,4 % de los pesos quedan en ese conjunto ternario.

El corpus de entrenamiento es TinyStories, un dataset sintético de historias cortas en inglés diseñado para modelos de muy pequeño tamaño. No se especifica en la información disponible el número exacto de tokens, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El modelo se distribuye en GGUF para llama.cpp y Ollama; los ficheros ternarios TQ2_0 requieren una compilación reciente de llama.cpp, mientras que Ollama y LM Studio solo cargan la variante Q8_0.

## Capacidades

- Generación de texto en inglés orientada a completar y continuar historias cortas de estilo TinyStories.
- No soporta tool calling ni function calling: la model card indica explícitamente "tool calls not supported".
- No dispone de modo de razonamiento ni de etiquetas think.
- No soporta visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No está diseñado como asistente conversacional ni para razonamiento de varios pasos.
- Sirve como modelo base para los modelos de rol de dispositivo de la familia THOX de 9M.

## Casos de uso

- Investigación en arquitecturas ternarias: permite estudiar el comportamiento de un decodificador BitNet b1.58 de 9M parámetros entrenado desde cero, con pesos mayoritariamente en {-1, 0, +1}, en un entorno reproducible y de tamaño mínimo.
- Despliegue en hardware embebido: cabe en dispositivos con 4 GB de RAM (ThoxAir) con un pico medido de 172 MB en contexto de 8.192 tokens, lo que lo hace apto para placas tipo Allwinner A733.
- Generación de historias cortas en inglés para demos de borde: con contexto de 32.768 tokens en ThoxMini, ThoxClip y ThoxKey y un pico de 455 MB, puede producir continuaciones de texto narrativo en dispositivos locales.
- Pruebas de pipelines llama.cpp/Ollama: sirve como modelo de humo para validar la carga de GGUF ternarios (TQ2_0) y cuantizados (Q8_0) en compilaciones recientes de llama.cpp.
- Base para modelos de rol de dispositivo: el autor lo describe como base de los modelos de rol de 9M de la familia THOX, útil para quien quiera derivar variantes especializadas.
- Evaluación comparativa de eficiencia: con 6 MB en TQ2_0 y 10 MB en Q8_0, es un punto de referencia para medir el coste mínimo de un LM funcional en inferencia local.

## Benchmarks y rendimiento

Resultados de la evaluación estándar THOX publicada por el autor (una ejecución el 2026-12-03, modelo Ollama, 150 ítems por conjunto, ollama 0.40.17, sin modo de razonamiento, semilla por ítem):

| Test | Base | ThoxMicro-1bit-9M |
|---|---|---|
| GSM8K accuracy | no medido | 0,0 % |
| MATH L1–4 accuracy | no medido | 0,0 % |
| ARC-Challenge accuracy | no medido | 0,0 % |
| GSM8K mediana de tokens de respuesta | no medido | 57 |
| MATH mediana de tokens de respuesta | no medido | 46 |
| ARC mediana de tokens de respuesta | no medido | 32 |

El autor advierte que no existe columna base porque es un modelo original THOX sin modelo base con el que comparar, y que los conjuntos pequeños (±4 puntos a 150 ítems, ±7 a 50) se midieron en un solo PC, por lo que cifras cercanas deben tratarse como empates. El modelo no declara la capacidad de tool calling, por lo que no se probó.

## Requisitos de hardware

- VRAM/RAM estimada: pico medido de 172 MB en ThoxAir (contexto 8.192) y 455 MB en ThoxMini, ThoxClip y ThoxKey (contexto 32.768), con la variante Q8_0.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y SoC embebidos (Allwinner A733, XIAO ESP32-S3 Sense, RV1103), no para GPU de datacenter.
- Cabe en cualquier GPU de consumo e incluso en placas de 4 GB de RAM; el fichero Q8_0 ocupa 10 MB y el TQ2_0 6 MB.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxmicro-1bit-9m:q8_0`), llama.cpp (`llama-cli` con el GGUF TQ2_0 o Q8_0) y LM Studio (solo Q8_0). Los ficheros ternarios TQ2_0 requieren una compilación reciente de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMicro-1bit-9M | 8,9M | 8.192–32.768 | BitNet b1.58 ternario, TinyStories | Apache-2.0 | GGUF en Hugging Face y Ollama |
| ThoxMicro-1bit-16M | no disponible en esta ficha | no disponible | BitNet b1.58 ternario, hermano mayor según el autor | Apache-2.0 (según el autor) | Hugging Face |
| Otros modelos TinyStories de tamaño similar | no disponible | no disponible | Transformers pequeños entrenados en TinyStories | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo califica explícitamente como "RESEARCH MODEL" y no como asistente.
- Rendimiento nulo en razonamiento: 0,0 % en GSM8K, MATH L1–4 y ARC-Challenge en la evaluación publicada.
- Sin soporte de tool calling ni de function calling.
- Solo inglés; no hay capacidades multilingües declaradas.
- Entrenado únicamente en TinyStories, un corpus sintético de historias cortas, por lo que su dominio es muy estrecho y no debe esperarse generalización fuera de él.
- Riesgo alto de alucinación y de respuestas incoherentes fuera del dominio narrativo.
- Algunas afirmaciones de la sección "About this model" provienen de una model card anterior y, según el propio autor, no se volvieron a medir para esta página.
- Las cifras de benchmarks proceden de una sola ejecución con conjuntos pequeños (±4 puntos a 150 ítems), por lo que su fiabilidad estadística es limitada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no es adecuado para producción como asistente general.
- Los ficheros ternarios TQ2_0 no cargan en Ollama ni en LM Studio; requieren llama.cpp reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M
- Fichero Q8_0: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M/resolve/main/thoxmicro-1bit-9m.Q8_0.gguf
- Fichero TQ2_0: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M/resolve/main/thoxmicro-1bit-9m.TQ2_0.gguf
- Imagen de badges: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M/resolve/main/assets/thoxmicro-1bit-9m-badges.png
- Diagrama de stack: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M/resolve/main/assets/thoxmicro-1bit-9m-stack.png
- Diagrama de dispositivos: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M/resolve/main/assets/devices.png
- Gráfica de precisión: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M/resolve/main/assets/thoxmicro-1bit-9m-accuracy.png
- Gráfica de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M/resolve/main/assets/thoxmicro-1bit-9m-tokens.png
