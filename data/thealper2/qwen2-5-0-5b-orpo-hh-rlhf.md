# thealper2/qwen2.5-0.5b-orpo-hh-rlhf

## Resumen

`thealper2/qwen2.5-0.5b-orpo-hh-rlhf` es un adaptador LoRA entrenado con ORPO (Odds Ratio Preference Optimization) sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`. Lo desarrolla el usuario de Hugging Face thealper2 como artefacto de investigacion: un unico experimento con una semilla, 10 000 pares de preferencia del subconjunto `helpful-base` de `Anthropic/hh-rlhf` y una epoca de entrenamiento. El adaptador anade 8 798 208 parametros entrenables (1,75 % de los 502 830 976 del modelo completo) sobre las proyecciones de atencion y MLP con rango 16.

El resultado documentado por el autor es que el adaptador se ajusta con fuerza a la distribucion de respuestas de HH-RLHF (la perplejidad sobre respuestas elegidas en el conjunto de test baja de 28,1 a 6,4) y adopta un estilo conversacional corto, pero la senal de preferencia no mejora de forma medible: la exactitud de preferencia por token cae de 0,553 a 0,510 (p = 0,26 en McNemar exacto) y la mayor parte de la reduccion de perdida proviene del termino NLL (SFT) de ORPO. Es, por tanto, un modelo de investigacion para estudiar el comportamiento de ORPO con beta = 0,1 en modelos pequenos, no un asistente listo para produccion.

Su relevancia actual es metodologica: documenta de forma transparente un caso en el que ORPO degenera en SFT sobre las respuestas elegidas, algo util para quien disene pipelines de alineacion con TRL y PEFT en modelos de menos de 1 000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), 24 capas, hidden size 896, embeddings atados; adaptador LoRA sobre el modelo base |
| Parametros totales | 502 830 976 (base + adaptador); 8 798 208 entrenables en el adaptador (1,75 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento filtro prompts > 512 tokens y completions > 256, con total > 768) |
| Tipos de cuantizacion | no disponible; el entrenamiento y la evaluacion se hicieron en bf16 sin cuantizacion |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 (adaptador); modelo base Apache 2.0; dataset MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repositorio pesa 0,0 GB segun la metadata |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 494 M de parametros con 24 capas, hidden size 896 y embeddings atados. La configuracion LoRA es r = 16, alpha = 32, dropout = 0,05, aplicada a todas las proyecciones de atencion y MLP. El metodo es ORPO, una optimizacion de preferencias sin modelo de referencia que combina un termino NLL sobre la respuesta elegida con un termino de razon de probabilidades (odds ratio) entre elegida y rechazada; el autor indica que con beta = 0,1 el termino log-odds apenas se movio durante el entrenamiento (-0,728 en el paso 100 y -0,728 en el paso 625).

Los datos provienen de `Anthropic/hh-rlhf`, subconjunto `helpful-base`, con las particiones originales de train y test. Cada transcripcion se dividio en el prefijo comun mas largo (ultimo turno `Assistant:` compartido) para construir un prompt conversacional multi-turno y dos finales alternativos como `chosen` y `rejected`, renderizados con la plantilla de chat de Qwen2.5 y su system prompt por defecto. Se eliminaron pares malformados (303 en train, 21 en test) y pares demasiado largos (1 135 en train, 60 en test) sin truncar. Del conjunto util de 42 397 pares de train se muestreo aleatoriamente con semilla un subconjunto de 10 000, y del de 2 273 de test, 500 para evaluacion. El entrenamiento fue de una epoca en bf16.

## Capacidades

- Generacion de texto conversacional en ingles con la plantilla de chat de Qwen2.5 (EOS `<|im_end|>`, padding `<|endoftext|>`).
- Ajuste de estilo hacia respuestas cortas y conversacionales, proximas a las respuestas de referencia de HH-RLHF (longitud media en caracteres de 831 a 144 en cinco prompts muestreados).
- Capacidades heredadas del modelo base Qwen2.5-0.5B-Instruct (razonamiento basico, codigo, matematicas, tool calling y multilingue), aunque no se han evaluado en este adaptador y la model card no las documenta.
- No se documenta soporte de agentes, modo thinking, vision ni audio en este adaptador.

## Casos de uso

- Investigacion sobre alineacion con ORPO: el adaptador sirve como caso de estudio reproducible de como el termino NLL domina el entrenamiento con beta = 0,1 y una epoca sobre 10 000 pares, util para calibrar hiperparametros en modelos pequenos.
- Evaluacion de metricas de preferencia: su conjunto de test de 500 pares y las cifras publicadas (exactitud de preferencia 0,510 por token, 0,443 por suma de log-prob) permiten comparar implementaciones de ORPO en TRL con una linea base concreta.
- Analisis de estilo conversacional: para estudiar el efecto de HH-RLHF en la longitud y el tono de las respuestas, comparando el base (831 caracteres de media) con el adaptador (144).
- Prototipado de pipelines PEFT: ejemplo de carga con `AutoPeftModelForCausalLM`, fusion con `merge_and_unload()` y despliegue sin dependencia de PEFT en tiempo de inferencia.
- Experimentos de destilacion de estilo en modelos de menos de 1 000 millones de parametros, como punto de partida para entrenar adaptadores similares sobre otros subconjuntos de HH-RLHF (`helpful-online`, `harmless-base`).
- Docencia y divulgacion: ilustra de forma cuantitativa la diferencia entre reducir perplejidad sobre respuestas elegidas y mejorar la separacion entre elegidas y rechazadas.

## Benchmarks y rendimiento

| Metrica | Base (Qwen2.5-0.5B-Instruct) | ORPO fine-tuned | Cambio |
|---|---|---|---|
| Log-prob medio por token de respuestas elegidas en test | -3,336 | -1,861 | +1,475 |
| Perplejidad de respuestas elegidas en test | 28,1 | 6,4 | -77 % |
| Exactitud de preferencia, log-prob medio por token (300 pares) | 0,553 | 0,510 | -0,043 |
| Exactitud de preferencia, suma de log-prob (300 pares) | 0,437 | 0,443 | +0,007 |
| Margen medio elegida - rechazada (log-prob por token) | 0,212 | 0,066 | -0,146 |
| Longitud media de respuesta en 5 prompts muestreados (caracteres) | 831 | 144 | -83 % |

El autor senala que la caida de exactitud por token no es estadisticamente significativa (McNemar exacto sobre 300 pares emparejados, p = 0,26) y que la exactitud de recompensa del trainer se mantuvo plana en torno a 0,52. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 494 M de parametros; en bf16 ocupa aproximadamente 1 GB de pesos, mas el adaptador LoRA (unos 17 MB en bf16). Con overhead de activaciones y cache KV, cabe comodamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU. Para entrenamiento del adaptador, una GPU consumer de 8-12 GB basta dado el tamano del modelo y la longitud maxima de 768 tokens.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: Transformers con PEFT (`AutoPeftModelForCausalLM`), fusion con `merge_and_unload()` para servir el modelo standalone; al ser un Qwen2.5 estandar, es compatible con vLLM, llama.cpp, Ollama y TGI una vez fusionado y convertido a GGUF si se desea.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thealper2/qwen2.5-0.5b-orpo-hh-rlhf | 502,8 M (8,8 M entrenables) | no disponible | ORPO + LoRA sobre HH-RLHF | Apache 2.0 | Repositorio privado en Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (segun documentacion de Qwen2.5) | SFT + RLHF de Qwen | Apache 2.0 | Publico en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1 540 M | 32 768 tokens (segun documentacion de Qwen2.5) | SFT + RLHF de Qwen | Apache 2.0 | Publico en Hugging Face |

La comparativa directa con otros adaptadores ORPO de 0,5 B no esta disponible en la informacion proporcionada. Frente al base, el adaptador sacrifica detalle en las respuestas (longitud media 144 frente a 831 caracteres) y no mejora la exactitud de preferencia.

## Limitaciones y advertencias

- Artefacto de investigacion: un solo run, una semilla, una epoca y 10 000 pares; el autor lo declara explicitamente no listo para produccion y no alineado en seguridad.
- El repositorio es privado: requiere autenticacion (`hf auth login`) con una cuenta con acceso, lo que limita su reproducibilidad publica.
- La senal de preferencia no mejoro de forma medible; el comportamiento es esencialmente SFT sobre las respuestas elegidas.
- Las respuestas son mucho mas cortas y, segun el autor, a menudo menos informativas que las del modelo base.
- Solo ingles; no se ha evaluado el comportamiento multilingue del adaptador.
- Riesgo de alucinacion heredado del modelo base de 0,5 B, agravado por la reduccion de detalle en las respuestas.
- Sesgos heredados de HH-RLHF y del modelo base; no se ha realizado ninguna evaluacion de sesgo o toxicidad.
- Licencia Apache 2.0 en adaptador y base, dataset MIT: permite uso comercial, pero el estado de investigacion y la falta de evaluacion desaconsejan su uso en produccion.
- El entrenamiento filtro prompts mayores de 512 tokens y completions mayores de 256 (total 768), por lo que el comportamiento en contextos largos no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/thealper2/qwen2.5-0.5b-orpo-hh-rlhf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Paper ORPO (arxiv:2403.07691): https://arxiv.org/abs/2403.07691
- Paper HH-RLHF (arxiv:2204.05862): https://arxiv.org/abs/2204.05862
- Paper Qwen2.5 (arxiv:2412.15115): https://arxiv.org/abs/2412.15115
