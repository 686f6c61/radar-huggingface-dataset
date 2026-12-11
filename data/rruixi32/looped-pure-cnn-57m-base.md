# rruixi32/Looped-Pure-CNN-57M-Base

## Resumen

Looped-Pure-CNN-57M-Base es un modelo de lenguaje de tipo base (sin ajuste conversacional) desarrollado por el usuario rruixi32, que implementa una arquitectura 100 % de convolución causal pura, sin mecanismo de atención ni caché KV. Con 57,34 millones de parámetros, emplea una topología de profundidad recurrente en tres tramos (Prelude, Core con pesos compartidos y Coda) que reutiliza un bloque convolucional seis veces con dilataciones crecientes (1, 2, 4, 8, 16 y 32), lo que permite alcanzar una profundidad efectiva de 22 capas con solo un conjunto reducido de pesos.

El modelo se entrenó desde cero en una única GPU de consumo (RTX 5070 Ti de 16 GB en BF16) sobre 644 millones de tokens únicos en chino, con una mezcla equilibrada de conocimiento, narrativa, diálogo y código. Su contexto nativo es de 1.024 tokens y su vocabulario de 16.384 entradas con weight tying. Está publicado bajo licencia MIT y soporta chino e inglés.

Su relevancia radica en demostrar que una arquitectura sin atención puede igualar o superar a modelos transformer de mayor tamaño en tareas de modelado de lenguaje en chino, con una huella de memoria muy reducida (0,123 GB en inferencia) y una velocidad de 108,8 tokens por segundo. Es un punto de partida pensado para ajuste fino posterior (SFT, DPO, GRPO) y para investigación en arquitecturas alternativas a la atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN causal pura con profundidad recurrente (Prelude 2 capas → Core 6 bloques con pesos compartidos × K → Coda 2 capas); Pre-Norm con RMSNorm, LayerScale, FFN SwiGLU, convolución causal multi-escala (k=7 dilatada en paralelo con rama densa k=3, d=1), reinyección de entrada 1/(k+1) por vuelta y FiLM con inicialización a cero |
| Parametros totales | 57.336.704 (57,34 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens nativos; campo receptivo de 1.165 con K=3 |
| Tipos de cuantizacion | No disponible (solo se documenta BF16 en la model card) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, checkpoint con `state_dict` y configuración embebida); tokenizador en JSON (`tokenizer_750m_16k.json`) |

## Arquitectura y entrenamiento

La arquitectura abandona por completo la atención: cada bloque del Core es una convolución causal con dos ramas paralelas (una dilatada con kernel 7 y otra densa con kernel 3 y dilatación 1), combinadas mediante compuertas multi-escala, seguidas de un FFN SwiGLU. El bloque Core se comparte en pesos y se aplica K veces con dilataciones 1, 2, 4, 8, 16 y 32, de modo que la profundidad efectiva crece sin aumentar el número de parámetros. Cada vuelta reinyecta la entrada escalada por 1/(k+1) y aplica una modulación FiLM inicializada a cero, lo que estabiliza el entrenamiento recurrente. La configuración recomendada en inferencia es K=3, que da 22 capas efectivas y un campo receptivo de 1.165 tokens, suficiente para cubrir el contexto de 1.024.

El preentrenamiento usó 644 millones de tokens únicos procedentes de un corpus chino deduplicado y equilibrado en cuatro bloques: 33,9 % conocimiento divulgativo, 35,7 % narrativa y novela web, 22,0 % diálogo y preguntas-respuestas, y 8,5 % código y matemáticas. Se realizaron 10.000 pasos, aproximadamente 1,02 épocas, sin señales de sobreajuste. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación; se trata de un checkpoint puramente base.

## Capacidades

- Generación de texto en chino: continuación de prosa, relatos y novela web con coherencia local gracias al campo receptivo convolucional.
- Respuesta a preguntas y continuación de diálogo en formato pregunta-respuesta, sin modo conversacional ajustado.
- Finalización de código Python sencillo, limitada a fragmentos cortos.
- Modelado de lenguaje y puntuación de secuencias (útil para calcular BPC o perplejidad).
- Capacidad multilingüe limitada: entrenado principalmente en chino, con soporte declarado de inglés pero sin evaluación publicada en ese idioma.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento explícito, visión ni audio.
- Inferencia sin caché KV: el coste por token es constante respecto a la longitud previa dentro del contexto, lo que simplifica el despliegue en streaming.

## Casos de uso

- Generación de narrativa y novela web en chino: el modelo se entrenó con un 35,7 % de este tipo de contenido, por lo que puede continuar relatos con estilo consistente y ritmo adecuado, aprovechando su campo receptivo de 1.165 tokens para mantener coherencia en pasajes de hasta 1.024 tokens.
- Punto de partida para ajuste fino supervisado: al ser un base de 57 M, cabe en una sola GPU de consumo y permite experimentar con SFT, DPO o GRPO, incluida la variante de ajuste solo de la Coda (`--coda-only`) que congela el Core recurrente.
- Investigación en arquitecturas sin atención: sirve como referencia reproducible para estudiar profundidad recurrente, compartición de pesos y convoluciones causales multi-escala frente a transformers de tamaño comparable.
- Prototipado de asistentes de preguntas y respuestas de dominio acotado: tras un ajuste fino con datos específicos, puede desplegarse en entornos con recursos muy limitados (0,123 GB de VRAM en BF16) para responder consultas frecuentes.
- Generación de texto en dispositivos de borde: su reducida huella de memoria y la ausencia de caché KV facilitan la ejecución en GPUs integradas o incluso CPU, con velocidad aceptable para aplicaciones interactivas de baja concurrencia.
- Completado de código educativo: puede autocompletar fragmentos de Python simples en entornos de aprendizaje o como asistente local de bajo coste, siempre con revisión humana.
- Evaluación comparativa de eficiencia: útil como baseline ligero para medir BPC, latencia y consumo de memoria frente a modelos transformer pequeños en tareas de modelado de lenguaje en chino.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos en RTX 5070 Ti con BF16 y K=3, comparados con MiniMind2 104M:

| Evaluacion | Looped-Pure-CNN-57M-Base | MiniMind2 104M |
|---|---:|---:|
| BPC en 80 relatos cortos chinos no vistos (menor es mejor) | 5,166 | 5,264 |
| Preguntas de sentido común cotidiano en chino, 20 ítems (acierto) | 90 % (18/20) | 70 % (14/20) |
| ARC-Easy completo, 2.376 ítems (acierto) | 28,70 % | 26,47 % |
| CMMLU completo, 11.582 ítems (acierto) | 25,20 % | 25,11 % |
| Velocidad de inferencia (B=1, sin caché) | 108,8 tok/s | 77,4 tok/s |
| Memoria pico en inferencia | 0,123 GB | 0,209 GB |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,123 GB en BF16 con K=3 y lote 1, según medición del autor; el checkpoint en disco ocupa aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor lo entrenó y evaluó en una RTX 5070 Ti de 16 GB. Funciona igualmente en RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU para inferencia interactiva de baja concurrencia.
- Opciones de despliegue: el autor proporciona un script propio (`generate.py`) y el módulo `model.py` con PyTorch y la librería `tokenizers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura no es transformer estándar.
- Latencia y throughput: 108,8 tokens por segundo con lote 1 en RTX 5070 Ti, sin caché KV; al no requerir caché, el coste por token no crece con la longitud del contexto previo dentro de los 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Arquitectura | Rendimiento destacado |
|---|---:|---:|---|---|---|
| Looped-Pure-CNN-57M-Base | 57,34 M | 1.024 | MIT | CNN causal recurrente | BPC 5,166; CMMLU 25,20 %; 108,8 tok/s |
| MiniMind2 104M | 104 M | No disponible | No disponible | Transformer | BPC 5,264; CMMLU 25,11 %; 77,4 tok/s |
| Alternativas transformer de menos de 100 M | No disponible | No disponible | No disponible | Transformer | No disponible |

La comparación directa disponible se limita a MiniMind2 104M, que casi duplica los parámetros y obtiene resultados ligeramente inferiores en las métricas publicadas, con mayor consumo de memoria y menor velocidad. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste conversacional: no sigue instrucciones de forma fiable ni mantiene diálogos multi-turno estructurados.
- Capacidad física limitada por sus 57 M de parámetros: falla en aritmética exacta con varios dígitos y en extracción precisa de entidades en textos largos, como reconoce el propio autor.
- Contexto nativo de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado principalmente en chino; el soporte de inglés está declarado pero no se han publicado evaluaciones que lo respalden.
- Riesgo de alucinación inherente a un modelo de lenguaje de este tamaño, agravado por el escaso volumen de entrenamiento (644 M de tokens, 1,02 épocas).
- No se documentan sesgos específicos ni evaluaciones de seguridad; el corpus incluye novela web y diálogo sin filtrar, lo que puede introducir sesgos de dominio.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrece garantía ni soporte.
- El despliegue requiere código propio: no hay integración con runtimes estándar de inferencia, lo que añade trabajo de ingeniería en producción.
- El checkpoint se distribuye como `best.pt` de PyTorch, no como safetensors, lo que exige cargar con `weights_only=True` y confiar en el origen del archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rruixi32/Looped-Pure-CNN-57M-Base
- Repositorio GitHub con código, experimentos de ablación e informe técnico: https://github.com/rruixi/CNN-LLM
- Paper: no disponible
- Blog o demo: no disponible
