# Tugrases/trenet-plus-v4-medium

## Resumen

trenet+-v4-medium es un modelo de lenguaje conversacional en turco de 70 millones de parámetros, desarrollado por Tugrases y entrenado desde cero. Se trata de una variante ampliada del trenet+-v4-mini (46M), aproximadamente una vez y media más grande, entrenada en un entorno doméstico con una única GPU. Su propósito es la investigación experimental sobre modelos pequeños de idioma turco, no la producción.

El modelo emplea una arquitectura decoder-only Transformer propia denominada `trenet4`, con 17 capas, dimensión 576 y FFN con activación ReLU². Usa un tokenizador BPE byte-level turco de 8.192 tokens y soporta una ventana de contexto de 2.048 tokens. El entrenamiento combina aproximadamente 7.000 millones de tokens de preentrenamiento con ajuste fino multiturno de conversación y habilidades.

Su relevancia radica en ser un ejemplo reproducible de modelo conversacional en turco de tamaño reducido, entrenado íntegramente en hardware de consumo, con benchmarks abiertos publicados y una licencia MIT permisiva. El propio autor lo califica explícitamente como un experimento de investigación cuyos resultados no deben tomarse como fiables para usos serios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`trenet4`): 17 capas, dimension 576, FFN con ReLU² |
| Parametros totales | 70.004.752 (~70M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor indica que funciona en CPU y en GPU de consumo) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only propia llamada `trenet4`, con 17 capas, dimensión de modelo de 576 y una capa feed-forward con activación ReLU². El tokenizador es un BPE byte-level específico para turco con un vocabulario de 8.192 tokens, lo que reduce el tamaño del embedding y el coste computacional para un modelo de este tamaño.

El entrenamiento se realizó desde cero (no es un fine-tune de un modelo base ajeno) con aproximadamente 7.000 millones de tokens de preentrenamiento, seguido de ajuste fino para conversación multiturno y habilidades específicas (memoria conversacional, aritmética básica, recomendaciones). No se han publicado detalles sobre la composición del dataset ni sobre el uso de RLHF o DPO. Existe un modelo base asociado, `trenet+-v4-medium-base`, del que deriva esta versión ajustada.

## Capacidades

- Generación de texto en turco para conversación corta y de carácter cotidiano.
- Empatía básica en respuestas conversacionales breves.
- Memoria conversacional de corto alcance dentro de la ventana de contexto (recordar nombres, ciudades o preferencias mencionadas en turnos previos).
- Aritmética elemental de cuatro operaciones y cálculo de días de la semana.
- Recomendaciones simples (sueño, mascotas, géneros cinematográficos).
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de chatbots conversacionales en turco: el modelo puede gestionar intercambios cortos de uno a pocos turnos con memoria básica dentro de su ventana de 2.048 tokens, útil para validar interfaces de chat antes de escalar a modelos mayores.
- Investigación sobre modelos pequeños de idioma: sirve como referencia reproducible para estudiar el efecto del tamaño (46M frente a 70M) en tareas conversacionales y de comprensión en turco.
- Experimentos de ajuste fino en hardware de consumo: con 70M de parámetros y pesos safetensors de ~0,3 GB, es viable reentrenar o hacer fine-tuning en una sola GPU doméstica, por ejemplo una RTX 4090.
- Evaluación de benchmarks turcos: el modelo publica resultados en XCOPA-TR, HellaSwag-TR, WinoGrande-TR, ARC, PIQA, Belebele-TR y TurkishMMLU, lo que permite usarlo como línea base en comparativas académicas de modelos pequeños en turco.
- Pruebas de despliegue en CPU: el autor indica que funciona sin GPU, por lo que puede integrarse en entornos de bajo recursos para validar pipelines de inferencia (tokenización, generación, gestión de historial) antes de migrar a modelos mayores.
- Demostraciones educativas: por su tamaño reducido y licencia MIT, es adecuado para enseñar conceptos de tokenización BPE, arquitectura Transformer y ajuste fino conversacional en un contexto controlado.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Test | v4-mini (46M) | v4-medium (70M) |
|---|---:|---:|
| Test de conversación de un turno (/190) | 114 | 121 |
| Test de conversación multiturno (/44) | 25 | 29 |
| Test mixto de 1.098 preguntas | 48,0 % | 54,6 % |
| Seguimiento de instrucciones (IFEval-TR, estricto) | 22,6 % | 21,1 % |
| GSM8K-TR (200 preguntas) | 3,0 % | 3,0 % |

Benchmarks abiertos en turco (0-shot / 5-shot, precisión en %, por log-probabilidad):

| Benchmark | Azar | v4-mini-base | v4-mini | v4-medium-base | v4-medium |
|---|---:|---:|---:|---:|---:|
| XCOPA-TR | 50,0 | 56,0 / 55,8 | 58,4 / 57,2 | 56,8 / 57,6 | 57,0 / 58,4 |
| HellaSwag-TR | 25,0 | 28,2 / 28,0 | 28,2 / 27,3 | 29,2 / 28,7 | 28,9 / 29,0 |
| WinoGrande-TR | 50,0 | 47,0 / 49,4 | 46,9 / 47,7 | 49,4 / 49,0 | 49,9 / 48,2 |
| ARC-Challenge-TR | 25,0 | 25,8 / 24,4 | 26,3 / 26,5 | 25,9 / 25,2 | 25,9 / 24,6 |
| ARC-Easy-TR | 25,0 | 36,6 / 39,4 | 35,8 / 36,8 | 36,7 / 39,7 | 39,0 / 39,4 |
| PIQA-TR | 50,0 | 59,4 / 58,8 | 57,3 / 58,1 | 60,1 / 60,1 | 61,7 / 60,2 |
| Belebele-TR | 25,0 | 31,0 / 31,0 | 30,2 / 30,2 | 32,3 / 32,3 | 31,2 / 31,2 |
| TurkishMMLU | 20,0 | 20,7 / 21,7 | 20,1 / 21,6 | 19,3 / 20,0 | 18,4 / 19,8 |
| Media (8) | 33,8 | 38,1 / 38,6 | 37,9 / 38,2 | 38,7 / 39,1 | 39,0 / 38,9 |

El autor señala que, en este tamaño, todos los modelos están cerca del nivel de azar en los benchmarks abiertos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 70M de parámetros en safetensors (aproximadamente 0,28 GB en fp32), la inferencia en fp16/bf16 ocupa del orden de 0,15-0,3 GB de pesos, más el coste del KV cache para 2.048 tokens. Cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor indica que también funciona en CPU.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o inferiores.
- Opciones de despliegue: el autor proporciona un script `chat.py` con `torch`, `tokenizers` y `safetensors`; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un Transformer estándar en safetensors podría convertirse a GGUF manualmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---:|---:|---|---|---|
| trenet+-v4-medium | 70M | 2.048 | MIT | Turco | Hugging Face |
| trenet+-v4-mini | 46M | No disponible | MIT | Turco | Hugging Face |
| trenet+-v4-medium-base | 70M | No disponible | MIT | Turco | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría (modelos conversacionales turcos de ~70M) en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un experimento de investigación y que no debe usarse para tareas serias.
- No es un compañero conversacional fluido: en conversaciones largas y multiturno pierde el hilo, divaga o repite contenido.
- No es una fuente de conocimiento fiable: falla con frecuencia en cultura general y genera información falsa con tono seguro.
- Tiene dificultades para decir "no lo sé" y no corrige preguntas con premisas erróneas.
- El razonamiento matemático verbal (incluidos problemas simples de cambio), la detección de patrones, el conteo de sílabas y la lectura de código son muy débiles (GSM8K-TR en el 3,0 %).
- Puede producir caracteres corruptos o palabras pegadas en algunas respuestas.
- El seguimiento de instrucciones estrictas (IFEval-TR) es bajo (21,1 %) y ligeramente inferior al de la versión mini.
- En benchmarks abiertos de turco los resultados están cerca del nivel de azar.
- La licencia MIT permite uso comercial, pero el propio autor desaconseja su uso en producción.
- Solo soporta turco; no hay capacidades multilingües documentadas.
- No se han publicado detalles sobre la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v4-medium
- Modelo base: https://huggingface.co/Tugrases/trenet-plus-v4-medium-base
