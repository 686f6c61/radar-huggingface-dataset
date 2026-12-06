# vantbhp/VME-1.0

## Resumen

VME-1.0 (Vietnamese Multimodal Education 1.0) es un ajuste fino del modelo base `google/gemma-4-12B` desarrollado por Van Le (`vantbhp`, investigador independiente) y orientado a educación K-12 en vietnamita. La innovación principal no está en el dataset sino en la arquitectura: el autor reconvierte el transformer plano de Gemma-4-12B en un transformer con bucle (looped transformer) con estructura 12-24-12, donde el bloque central de 24 capas puede ejecutarse una o dos veces según una compuerta de profundidad adaptativa. El resultado es un modelo multimodal (hereda la codificación sin encoder de Gemma-4) con 12 000 millones de parámetros efectivos que reutiliza cómputo en lugar de añadir pesos.

El modelo se distribuye en cuatro variantes de empaquetado: BF16 completa (22,31 GB), NF4 de 4 bits (7,19 GB), una mezcla QAT de 16 GB (10,19 GB) y una variante con caché KV TurboQuant de 3 bits. El autor reporta experimentos en una RTX PRO 6000 Blackwell de 96 GB y afirma que la variante NF4 cabe en GPUs de consumo como la RTX 3060 de 12 GB o la RTX 4060 de 8 GB. La licencia es la Gemma Terms of Use para los pesos derivados, con los arneses de entrenamiento y cuantización bajo Apache-2.0.

Es relevante ahora porque combina tres tendencias activas: transformers con bucle para ganar profundidad efectiva sin multiplicar parámetros, cuantización consciente de topología para desplegar modelos de 12B en GPUs de consumo, y compresión de caché KV (TurboQuant) para contextos largos. No obstante, el modelo tiene cero descargas y cero likes en Hugging Face en el momento de redactar esta ficha, y todos los resultados provienen del propio autor sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con bucle (12-24-12): preludio de 12 capas, núcleo recurrente de 24 capas (1 o 2 pasadas) y coda de 12 capas; puerta residual con inicialización a cero |
| Parametros totales | 12 000 millones (heredados de Gemma-4-12B; el bucle no añade parámetros) |
| Parametros activos | No aplica (no es MoE; el cómputo efectivo varía con la profundidad adaptativa) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16, NF4 de 4 bits, mezcla QAT de 16 GB (núcleo y cola en 8 bits, pasada 1 en 4 bits), caché KV TurboQuant de 3 bits |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | Gemma Terms of Use para los pesos; Apache-2.0 para código, arneses y datasets |
| Formato de pesos | safetensors (repo de 42,6 GB con cuatro subdirectorios de variantes) |

## Arquitectura y entrenamiento

La arquitectura parte de `google/gemma-4-12B` en su variante estrictamente Base (el autor insiste en que nunca usó la versión `-it`). Sobre esa base se define una estructura en tres tramos: un preludio de 12 capas, un núcleo recurrente de 24 capas que puede ejecutarse una o dos veces, y una coda de 12 capas. La conexión entre pasadas usa una puerta residual con inicialización a cero, de modo que en el paso 0 la salida es matemáticamente idéntica a la del modelo base (el autor reporta `abs_loss_diff = 0.0` y `max_logit_abs_diff = 0.0`). Para evitar el colapso por repetición en generación autorregresiva, el núcleo mantiene cachés KV separadas para la pasada 1 y la pasada 2 (`_vme_pass1_core_cache`). Una compuerta de profundidad adaptativa en la etapa 4 decide qué consultas pasan a la segunda pasada: según el autor, el 27,5 % de las consultas, con un umbral de 0,002045 y una retención del 100 % en la pasada 2.

El entrenamiento se organiza en cuatro etapas: SFT, DPO (que el autor llama Core-RPO), RFT con GRPO (Core-GRPO) y una etapa final con la compuerta de profundidad calibrada. Los datasets citados son `vantbhp/VME-1.0-STEM-Socratic-VN`, `vantbhp/vn-sovereignty-eval`, `ura-hcmut/Vietnamese-MATH`, `hllj/vi_gsm8k` y `vilm/OpenOrca-Viet`. No se especifica el número de tokens de entrenamiento ni la composición exacta del corpus. La innovación técnica destacable es la caché KV TurboQuant, que combina rotación de Hadamard aleatorizada, cuantización Gaussiana Lloyd-Max y un sketch de signo QJL de 1 bit; el autor mide una compresión de 5,175× (de 164,39 MB a 31,76 MB) sobre las 48 capas más la caché aislada de la pasada 1 del núcleo.

## Capacidades

- Generación de texto y razonamiento en vietnamita e inglés, con foco declarado en educación K-12.
- Capacidades multimodales heredadas de Gemma-4 (el autor describe el modelo base como "encoder-free multimodal"); no se detalla qué modalidades concretas conserva tras el ajuste.
- Razonamiento matemático y resolución de problemas STEM, con datasets específicos de matemáticas vietnamitas y GSM8K traducido.
- Modo de profundidad adaptativa: las consultas que superan el umbral se procesan con dos pasadas del núcleo, lo que en la práctica equivale a un modo de razonamiento extendido interno.
- Estilo socrático en las respuestas educativas, según el dataset `VME-1.0-STEM-Socratic-VN`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la profundidad adaptativa es un mecanismo interno, no un framework de agentes.
- Capacidades multilingües limitadas a vietnamita e inglés; el autor reporta cero fugas de caracteres CJK en las evaluaciones.

## Casos de uso

- Tutoría de matemáticas y STEM en vietnamita: el modelo se entrenó con `ura-hcmut/Vietnamese-MATH` y `hllj/vi_gsm8k`, y el estilo socrático del dataset SFT lo hace adecuado para guiar al alumno paso a paso en lugar de dar la respuesta directa.
- Preparación de exámenes de secundaria en Vietnam: el ajuste sobre el currículo GDPT-2018 (etiqueta `gdpt-2018`) permite generar ejercicios y explicaciones alineados con el programa oficial.
- Despliegue en aulas con hardware modesto: la variante NF4 de 7,15 GB de VRAM cabe en una RTX 3060 de 12 GB o una RTX 4060 de 8 GB, lo que permite montar un asistente educativo local sin depender de la nube.
- Servicio de inferencia con contexto largo: la caché KV TurboQuant de 3 bits reduce la memoria de caché 5,175×, útil para conversaciones multi-turno o documentos largos en servidores con VRAM limitada.
- Investigación sobre transformers con bucle: el código de `modeling_gemma4_loop.py` y la puerta residual con inicialización a cero sirven como referencia reproducible para experimentar con profundidad recurrente sobre modelos abiertos.
- Evaluación de soberanía lingüística: el dataset `vn-sovereignty-eval` y la métrica de fugas CJK permiten medir si un modelo mantiene el vietnamita sin contaminación de otros idiomas asiáticos en producción.
- Generación de material didáctico bilingüe vi/en: el soporte de ambos idiomas permite producir glosarios y explicaciones paralelas para estudiantes que aprenden inglés técnico.

## Benchmarks y rendimiento

Resultados reportados por el autor en una NVIDIA RTX PRO 6000 Blackwell de 96 GB. No hay validación independiente.

| Etapa / checkpoint | alpha | tridm/VMLU (P1 / P2) | anvo25/vmmu (P1 / P2) | STEM held-out (P1) | vn-sovereignty-eval | Fugas CJK |
|---|---|---|---|---|---|---|
| Stage 0: gemma-4-12B | 0,0000 | 62,5 % / 62,5 % | 21,0 % / 21,0 % | — | 60,0 % | 0 |
| Stage 1: VME-1.0-SFT | 0,0223 | 64,5 % / 65,0 % | 34,0 % / 35,0 % | 6,7 % | 70,0 % | 0 |
| Stage 2: VME-1.0-DPO | 0,0223 | 64,0 % / 63,0 % | 30,0 % / 33,0 % | 20,0 % | 90,0 % | 0 |
| Stage 3: VME-1.0-RFT | 0,0981 | 64,5 % / 64,0 % | 32,0 % / 30,0 % | 53,3 % | 100,0 % | 0 |
| Stage 4: VME-1.0-Final | 0,0450 | 64,5 % / 64,5 % | 32,0 % / 28,0 % | 20,0 % (384 tok) | 100,0 % | 0 |

Ablación de cuantización y TurboQuant:

| Variante | VRAM | Disco | VMLU (P1 / P2) | VMMU (P1 / P2) | vn-sovereignty-eval | Caché KV |
|---|---|---|---|---|---|---|
| BF16 | 22,28 GB | 22,31 GB | 64,5 % / 64,5 % | 32,0 % / 28,0 % | 100,0 % | 164,39 MB |
| Mixed-16GB-PTQ | 10,11 GB | — | 64,0 % / 64,5 % | 30,0 % / 30,0 % | — | BF16 |
| Mixed-16GB-QAT | 10,23 GB | 10,19 GB | 63,5 % / 62,5 % | 27,0 % / 29,0 % | 90,0 % | BF16 |
| Mixed-16GB-QAT + TurboQuant-3bit | 10,23 GB | — | 63,5 % / 62,5 % | 27,0 % / 29,0 % | — | 31,76 MB (5,175×) |
| All-4bit-NF4 | 7,15 GB | 7,19 GB | 61,0 % / 60,5 % | 27,0 % / 31,0 % | 70,0 % | BF16 |

## Requisitos de hardware

- VRAM para BF16: 22,28 GB en inferencia; requiere GPU profesional o de gama alta (A100 40 GB, H100, RTX PRO 6000, RTX 4090 24 GB justo al límite).
- VRAM para mezcla QAT de 16 GB: 10,23 GB; encaja en RTX 4080, RTX 4070 Ti Super, RTX 3080 Ti y similares.
- VRAM para NF4 de 4 bits: 7,15 GB (pico de 7,21 GB); cabe en RTX 3060 12 GB y RTX 4060 8 GB según el autor.
- Caché KV: 164,39 MB en BF16, reducible a 31,76 MB con TurboQuant de 3 bits.
- Opciones de despliegue: el repo incluye `modeling_gemma4_loop.py` y `turboquant_kv_cache.py`, lo que sugiere carga con `transformers` y pesos safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La segunda pasada del núcleo duplica el cómputo en el 27,5 % de las consultas, según la compuerta adaptativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VME-1.0 | 12B (12-24-12 con bucle) | no disponible | Educación K-12 en vietnamita, multimodal | Gemma Terms of Use | Hugging Face, repo de 42,6 GB |
| google/gemma-4-12B | 12B | no disponible | Modelo base multimodal generalista | Gemma Terms of Use | Hugging Face (oficial) |
| Qwen2.5-14B | 14B | 32 768 tokens (versión estándar) | LLM generalista multilingüe | Apache-2.0 (mayoría de variantes) | Hugging Face, amplio ecosistema |
| Llama 3.1 8B | 8B | 128 000 tokens | LLM generalista multilingüe | Llama 3.1 Community License | Hugging Face, amplio ecosistema |

La comparación con Qwen2.5-14B y Llama 3.1 8B es orientativa: no hay benchmarks comunes publicados para VME-1.0 frente a esos modelos, y el soporte de vietnamita de VME-1.0 está específicamente ajustado mientras que los generalistas lo cubren de forma parcial. La ventaja diferencial de VME-1.0 es la combinación de bucle con cuantización para 16 GB y caché KV comprimida; su desventaja es la ausencia de validación externa y de ecosistema de despliegue.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor; no hay evaluación independiente ni reproducción por terceros.
- El modelo tiene cero descargas y cero likes en Hugging Face, lo que indica que no ha sido probado por la comunidad.
- El rendimiento en STEM held-out es inestable entre etapas: 53,3 % en Stage 3 frente a 20,0 % en Stage 4, lo que sugiere que la calibración final de la compuerta de profundidad degradó esa métrica.
- El contexto máximo no está documentado; no se puede asumir la ventana de Gemma-4 sin verificación.
- Idiomas limitados a vietnamita e inglés; el uso en castellano no está soportado ni evaluado.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribución que deben revisarse antes de producción.
- La segunda pasada del núcleo duplica el cómputo en una fracción de consultas, lo que introduce latencia variable difícil de presupuestar.
- El autor describe el modelo base como "encoder-free multimodal", pero no detalla qué capacidades de visión sobreviven al ajuste ni cómo se activan.
- La cuantización NF4 reduce la métrica de soberanía lingüística del 100 % al 70 %, un descenso de 30 puntos que puede afectar a la calidad del vietnamita en producción.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue escalable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vantbhp/VME-1.0
- Repositorio de código: https://github.com/vantbhp/VME-1.0
- DOI en Zenodo: https://doi.org/10.5281/zenodo.24903721
- Colección en Hugging Face: https://huggingface.co/collections/vantbhp/vme-10-6b15b750bc9b1f1290e1ac14
- Portal de investigación: https://vantbhp.github.io
- ORCID del autor: https://orcid.org/0009-0005-3514-106X
- Términos de la licencia Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Dataset STEM socrático: https://huggingface.co/datasets/vantbhp/VME-1.0-STEM-Socratic-VN
- Dataset de soberanía lingüística: https://huggingface.co/datasets/vantbhp/vn-sovereignty-eval
- Dataset de matemáticas vietnamitas: https://huggingface.co/datasets/ura-hcmut/Vietnamese-MATH
- Dataset GSM8K vietnamita: https://huggingface.co/datasets/hllj/vi_gsm8k
- Dataset OpenOrca-Viet: https://huggingface.co/datasets/vilm/OpenOrca-Viet
