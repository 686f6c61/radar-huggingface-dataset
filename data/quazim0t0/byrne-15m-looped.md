# Quazim0t0/Byrne-15M-Looped

## Resumen

Byrne-15M-Looped es un modelo de lenguaje de escala muy reducida (15,2M de parámetros activos, 18,9M totales) desarrollado por el usuario Quazim0t0. Se trata de una prueba de concepto y un banco de pruebas de humo (*smoke test*) para el modelo mayor Byrne-100M-Ultra-MC, no de un producto final ni de una versión escalada de forma equivalente. Su propósito declarado es validar que la pila de entrenamiento SpikeWhale v2 con apilamiento de bucles (*looping*) sigue entrenando correctamente antes de invertir el presupuesto de cómputo del modelo de 114M.

La arquitectura es un decoder transformer con bucles: 10 capas repetidas 3 veces, lo que da una profundidad efectiva de 30. Incorpora mezcla de expertos (MoE) con 4 expertos enrutados más 1 compartido y top-2, atención multi-query con *multi-head latent attention* (MLA), embeddings atados y un tokenizador byte-level Length-MAX con vocabulario de 16.512 entradas. El contexto es de 1.024 tokens en todos los checkpoints.

Es relevante ahora por dos motivos: primero, porque publica un A/B emparejado en parámetros entre la variante con bucles y la variante sin bucles, con resultados concretos sobre pérdida de validación y repetición en muestreo; segundo, porque documenta de forma transparente el proceso de entrenamiento (preentrenamiento en UltraX, SFT en UltraChat y DPO) y sus métricas completas sin recortar el número de ejemplos evaluados. No obstante, conviene subrayar que sus capacidades de conocimiento y código son débiles por diseño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder transformer con bucles (SpikeWhale v2), MoE, MQA con MLA |
| Parámetros totales | 18,9M |
| Parámetros activos | 15,2M |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación) y checkpoints PyTorch `.pt` |

Detalles adicionales de arquitectura: tamaño oculto 384, 10 capas con `loop_count=3` (profundidad efectiva 30), 8 cabezas de atención con 1 KV (MQA) y MLA, dimensión de cabeza 64 (RoPE 32 + NoPE 32), FFN MoE con 4 expertos enrutados más 1 compartido, top-2, anchura 160, embeddings atados y vocabulario de 16.512 tokens mediante tokenizador byte-level Length-MAX.

## Arquitectura y entrenamiento

El modelo es un decoder transformer con apilamiento de bucles: las mismas 10 capas se ejecutan tres veces, compartiendo pesos entre pasadas salvo por 1.152 parámetros adicionales de embeddings por pasada respecto al baseline sin bucles. La atención combina MQA (una única cabeza KV para ocho cabezas de consulta) con MLA, y usa RoPE en la mitad de las dimensiones de cabeza y NoPE en la otra mitad. La FFN es MoE con enrutamiento top-2 sobre 4 expertos más uno compartido. Además incorpora fractal RoPE (γ=1), Elo, Engram con tabla de 1.024, refinamiento HRM ×3 con supervisión profunda, cabeza de abstención, XSA e hiperconexiones. No incluye Memory Cache, rama que se reserva para Ultra-MC.

El entrenamiento se hizo desde cero en UltraX con 246M tokens en el punto de comparación A/B (paso 40k) y 419M tokens en el paso 68,25k. Después se aplicó SFT sobre UltraChat con 82M tokens empaquetados (10k pasos × batch 8 × 1.024) y finalmente DPO. El A/B emparejado en parámetros en el paso 40k muestra pérdida de validación de 4,195 para la variante con bucles frente a 4,231 para la variante sin bucles, y repetición en muestreo de 0,011 frente a 0,049; el colapso de repetición de `% % %` (0,92) que apareció en el baseline sin bucles no se manifestó en la variante con bucles, a costa de triplicar el cómputo por token.

## Capacidades

- Generación de texto y continuación de texto en inglés con fluidez limitada.
- Razonamiento básico y respuesta a preguntas de opción múltiple, con rendimiento mayoritariamente cercano al azar.
- Aritmética elemental evaluada con ArithMark-3.0 (0,345 de precisión en el modelo base).
- Conocimiento lingüístico superficial, medido con BLiMP (0,734 de precisión).
- Modo conversacional mediante SFT y DPO con formato ChatML.
- Cabeza de abstención para expresar incertidumbre.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades de visión ni de audio.
- Multilingüismo limitado al inglés.

## Casos de uso

- Validación de pipelines de entrenamiento: el modelo sirve para comprobar que una pila de preentrenamiento, SFT y DPO completa todas las etapas sin divergencias antes de escalar a un modelo mayor, tal como lo usó el propio autor con Byrne-100M-Ultra-MC.
- Investigación sobre apilamiento de bucles: permite reproducir el A/B entre `loop_count=1` y `loop_count=3` con el checkpoint `base_40k.pt` y comparar pérdida de validación y tasas de repetición en muestreo con un coste de cómputo mínimo.
- Pruebas de integración de harnesses de evaluación: al incluir resultados completos y sin recortar en múltiples benchmarks (ARC, HellaSwag, PIQA, BoolQ, Winogrande, OpenBookQA, BLiMP, ArithMark), es útil para verificar que un arnés de evaluación reproduce cifras conocidas.
- Experimentos de tokenización: el tokenizador byte-level Length-MAX con vocabulario de 16.512 permite estudiar el efecto de este esquema de tokenización en un modelo pequeño con contexto de 1.024 tokens.
- Docencia y divulgación: un modelo de 18,9M parámetros totales que cabe en cualquier GPU de consumo y que se ejecuta con scripts de generación simples resulta adecuado para explicar conceptos de MoE, MLA y bucles de capas en un entorno controlado.
- Pruebas de decodificación y verificación de caché: los scripts `generate.py` y `verify.py` permiten validar que la decodificación con caché codiciosa coincide con el recálculo completo, útil como test de regresión en implementaciones de inferencia propias.

## Benchmarks y rendimiento

Resultados publicados por el autor, con el conjunto completo de ejemplos (sin límite de 200).

| Métrica | Base | DPO seg1 | Azar |
|---|---|---|---|
| WikiText-2 byte_ppl ↓ | 2,943 | 3,014 | — |
| BLiMP acc ↑ | 0,734 | 0,711 | 0,50 |
| ARC-Easy acc | 0,335 | 0,325 | 0,25 |
| ARC-Easy acc_norm | 0,328 | 0,326 | 0,25 |
| ARC-Challenge acc | 0,182 | 0,179 | 0,25 |
| ARC-Challenge acc_norm | 0,224 | 0,232 | 0,25 |
| HellaSwag acc | 0,267 | 0,269 | 0,25 |
| HellaSwag acc_norm | 0,272 | 0,271 | 0,25 |
| Winogrande acc | 0,509 | 0,512 | 0,50 |
| PIQA acc | 0,533 | 0,554 | 0,50 |
| PIQA acc_norm | 0,521 | 0,539 | 0,50 |
| OpenBookQA acc | 0,126 | 0,138 | 0,25 |
| OpenBookQA acc_norm | 0,248 | 0,262 | 0,25 |
| BoolQ acc | 0,378 | 0,397 | 0,50 |
| ArithMark-3.0 acc | 0,345 | 0,322 | 0,25 |
| ArithMark-3.0 acc_norm | 0,347 | 0,327 | 0,25 |

Tamaños de muestra: ARC-Easy 2.376, ARC-Challenge 1.172, HellaSwag 10.042, Winogrande 1.267, PIQA 1.838, OpenBookQA 500, BoolQ 3.270, ArithMark 1.000, BLiMP 1.800.

El checkpoint de 68k evaluado con límite de 200 arroja: WikiText-2 byte_ppl 2,937, BLiMP 0,728, ARC-Easy 0,360, HellaSwag acc_norm 0,330, PIQA 0,515, BoolQ 0,365 y ArithMark-3.0 acc_norm 0,335. Esta tabla no sustituye a la completa.

Comparación de bucles frente a no bucles en el paso 40k (246M tokens, emparejado en parámetros): pérdida de validación 4,195 con bucles frente a 4,231 sin bucles; repetición en muestreo 0,011 frente a 0,049.

No se han publicado resultados en MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para los 18,9M parámetros totales; el repositorio ocupa 0,8 GB, mayoritariamente por los checkpoints y la exportación en safetensors.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Funciona en GTX 1650, RTX 3050, RTX 4090 o superiores sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo, incluida una iGPU con memoria compartida suficiente.
- Opciones de despliegue: el repositorio proporciona scripts propios en PyTorch (`generate.py`, `verify.py`, `safetensors/load.py`) con un cargador común para todos los checkpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. El contexto máximo de 1.024 tokens y el triple paso por las capas limitan la longitud de las secuencias generadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Byrne-15M-Looped | 15,2M activos / 18,9M totales | 1.024 | Apache 2.0 | MoE con bucles, MLA, inglés, orientado a pruebas |
| Byrne-100M-Ultra-MC | aproximadamente 114M (presupuesto declarado) | no disponible | no disponible | Modelo mayor del mismo autor; incluye Memory Cache |
| Modelos de menos de 50M tipo GPT-2 small (117M) | 117M | 1.024 | MIT | Referencia habitual de escala pequeña; comparación de rendimiento no disponible en la información |

No se dispone de comparaciones directas de rendimiento con alternativas en la información proporcionada. El propio autor indica que Byrne-15M-Looped no es un escalado equivalente de Ultra-MC, por lo que la comparación con modelos de la misma familia debe tomarse con cautela.

## Limitaciones y advertencias

- Conocimiento del mundo muy limitado: la mayoría de las métricas de opción múltiple están en el entorno del azar (ARC-Challenge 0,182, OpenBookQA 0,126, BoolQ 0,378).
- Código y matemáticas débiles; el autor lo declara explícitamente. ArithMark-3.0 se sitúa en 0,345.
- Alto riesgo de alucinación: con 246M-419M tokens de preentrenamiento y 15,2M parámetros activos, la cobertura factual es mínima.
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no hay soporte multilingüe declarado.
- El SFT y el DPO son una sonda, no un producto conversacional; el DPO reduce la perplejidad de 2,943 a 3,014 y empeora varias métricas de lenguaje.
- El DPO mejora ligeramente PIQA y BoolQ a costa de perplejidad y de ARC-Easy y ArithMark.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo no es adecuado para producción por su calidad.
- El repositorio no incluye pesos cuantizados ni integración con runtimes de inferencia estándar, lo que limita su despliegue fuera de los scripts propios.
- No se han publicado evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Quazim0t0/Byrne-15M-Looped
- Modelo mayor de referencia: https://huggingface.co/Quazim0t0/Byrne-100M-Ultra-MC
- Paper del tokenizador Length-MAX (Dong & Su): https://arxiv.org/abs/2511.20849
- Resultados de benchmarks del modelo base: benchmarks/Byrne-15M-Looped.json (en el repositorio)
- Resultados del checkpoint DPO: benchmarks/Byrne-15M-DPOseg1.json (en el repositorio)
- Resultados del checkpoint de 68k con límite 200: benchmarks/Byrne-15M-Looped-base68k-cap200.json (en el repositorio)
- Documentación interna del repositorio: BENCHMARKS.md, FINDINGS.md, DECODING-DEFAULTS.md, PROVENANCE.md
