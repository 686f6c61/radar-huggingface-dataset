# SigmaCreature/aeon-e13-lr2e4-wt103

## Resumen

AEON-72M (`wt103_72M_e13_lr2e4_W2048`) es un checkpoint experimental de investigación desarrollado por SigmaCreature dentro del marco DuoNeural Lab. Se trata de un modelo de lenguaje de arquitectura propia denominada AEON, con 72,18 millones de parámetros, `d_model=512`, 16 capas y 8 cabezas de atención, entrenado sobre WikiText-103 (106,1 millones de tokens de entrenamiento). Su rasgo distintivo es el uso de geometría no euclidiana (hiperbólica) en el diseño de la red, junto con un mecanismo de "ponderación" (ponder dynamics) que ajusta dinámicamente el cómputo por capa.

El modelo no es un producto de propósito general: el propio autor lo declara explícitamente como un artefacto científico experimental, liberado únicamente para reproducibilidad investigadora, interpretabilidad mecanicista y estudios de leyes de escalado. No dispone de pipeline declarado, no tiene descargas ni interacciones en Hugging Face y su model card está orientada a métricas de sonda (probe metrics) más que a casos de uso aplicados.

Su relevancia actual es, por tanto, académica: ofrece un punto de medida verificable sobre cómo una arquitectura no convencional se comporta en extrapolación de longitud de contexto (mejora del 6,03 % en perplejidad al pasar de 256 a 2048 tokens en la métrica last-64) y sobre dinámicas internas de cómputo adaptativo, datos útiles para quien investigue arquitecturas alternativas al transformer estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | AEON (transformer con geometría no euclidiana/hiperbólica, `attn_every=2`, `throat=[6, 10]`, `window_size=2048`) |
| Parámetros totales | 72.178.476 |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 2048 tokens (ventana nativa; evaluado en extrapolación hasta 2048) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `aeon_best.pt` (checkpoint PyTorch; no se declara safetensors ni GGUF) |

## Arquitectura y entrenamiento

AEON es una arquitectura propia con `d_model=512`, 16 capas, 8 cabezas de atención y `d_ff=1024`. Incorpora dos particularidades estructurales: `attn_every=2`, que intercala capas de atención cada dos bloques, y `throat=[6, 10]`, un cuello de botella en las capas 6 y 10. El checkpoint se etiqueta como "non-euclidean" e "hyperbolic", lo que indica que el espacio de representación no es euclídeo estándar. Además, la model card reporta "soliton layers" (capas con `pr_p_rel < 0.35`) en los índices 0, 1, 4 y 14, y un mecanismo de "ponder dynamics" con media de cómputo 1,8892 y desviación 0,2477, correlacionado negativamente con sorpresa (`corr = -0,2703`), entropía (`-0,0933`) y entropía cruzada (`-0,0629`).

El entrenamiento se realizó sobre WikiText-103 (106,1 M tokens de train, 248.461 de validación) con `lr=2.0e-4`, `seed=55`, reanudando desde el checkpoint `wt103_72M_e12_W2048/aeon_best.pt` y avanzando de 116,5k a 133,5k pasos (checkpoint final en el paso 130.750). No se documentan fases de RLHF, DPO ni ajuste por instrucciones; es un modelo de modelado de lenguaje puro.

## Capacidades

- Modelado de lenguaje autoregresivo sobre texto en inglés (WikiText-103), con perplejidad nativa de 26,31 a `T=2048`.
- Extrapolación de longitud de contexto: la métrica last-64 mejora de 24,94 (T=256) a 23,44 (T=2048), es decir, un 6,03 % mejor a 8× el contexto.
- Cómputo adaptativo por capa mediante ponder dynamics (media 1,8892), con correlación negativa entre cómputo y sorpresa.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponibles; no se declaran en la model card.
- No se documenta modo thinking, ni soporte de function calling, ni capacidades multimodales.

## Casos de uso

- Reproducibilidad de experimentos de escalado: sirve como punto de referencia fijo (72 M parámetros, WikiText-103, paso 130.750) para comparar variantes de arquitectura AEON bajo condiciones idénticas de datos y semilla.
- Interpretabilidad mecanicista: las "soliton layers" identificadas (0, 1, 4, 14) y las correlaciones de ponder dynamics permiten estudiar qué capas concentran cómputo adaptativo y cómo se relaciona con la sorpresa del token.
- Estudio de extrapolación de contexto: el modelo ofrece curvas medidas de perplejidad last-64 a 256, 512, 1024 y 2048 tokens, útiles para validar hipótesis sobre generalización de longitud en arquitecturas no euclídeas.
- Investigación en geometría hiperbólica: permite analizar si las representaciones internas se ajustan a las predicciones teóricas de embeddings en espacios de curvatura negativa.
- Baseline para modelos pequeños: con 72 M parámetros y licencia Apache 2.0, puede usarse como referencia de perplejidad en experimentos con corpus WikiText-103 frente a transformers estándar del mismo tamaño.
- Docencia y divulgación: su tamaño reducido (repo de 0,9 GB) y su documentación de métricas de sonda lo hacen adecuado para demostrar metodologías de evaluación no convencionales en cursos de investigación.

## Benchmarks y rendimiento

| Métrica | Configuración | Resultado |
|---|---|---|
| Perplejidad nativa (best) | T=2048, W=2048 | 26,31 |
| Perplejidad full non-overlap | T=256 | 31,48 (val_loss=3,4493) |
| Perplejidad last-64 | T=256 | 24,94 |
| Perplejidad last-64 | T=512 | 24,44 |
| Perplejidad last-64 | T=1024 | 23,79 |
| Perplejidad last-64 | T=2048 | 23,44 |
| Ponder dynamics | media / desv. | 1,8892 / 0,2477 |
| Correlación ponder–sorpresa | — | -0,2703 |
| Correlación ponder–entropía | — | -0,0933 |
| Correlación ponder–CE | — | -0,0629 |
| Soliton layers | `pr_p_rel < 0,35` | [0, 1, 4, 14] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 72,18 M parámetros en fp32, aproximadamente 0,29 GB de pesos; en fp16, unos 0,14 GB. El repo ocupa 0,9 GB, lo que sugiere pesos en fp32 más estados del optimizador u otros artefactos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 (12 GB) o superior cubre holgadamente el modelo. Para reproducir el entrenamiento completo conviene una GPU con al menos 16-24 GB (RTX 4090, A100).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM.
- Opciones de despliegue: al ser un checkpoint PyTorch con arquitectura propia (`aeon_best.pt`), no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI. Requiere cargar el código de DuoNeural/AEON y ejecutar inferencia en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AEON-72M (este) | 72,18 M | 2048 | Apache 2.0 | Hugging Face (repo 0,9 GB) | Arquitectura no euclídea experimental |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face, ampliamente soportado | Transformer estándar, ecosistema maduro |
| Pythia-70M | 70 M | 2048 | Apache 2.0 | Hugging Face, vLLM/llama.cpp | Suite de interpretabilidad con checkpoints intermedios |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face, múltiples runtimes | Mayor escala, no directamente comparable en tamaño |

La comparación de rendimiento frente a estos modelos no está disponible en la información proporcionada; solo se conocen las perplejidades de AEON sobre WikiText-103.

## Limitaciones y advertencias

- El autor declara explícitamente que el checkpoint es un artefacto científico experimental y no un modelo de producción; no debe desplegarse en entornos reales.
- Entrenado únicamente sobre WikiText-103, un corpus enciclopédico en inglés; no se declaran idiomas soportados ni capacidades multilingües.
- Sin ajuste por instrucciones, RLHF ni DPO: no es adecuado para tareas de seguimiento de instrucciones, diálogo o agentes.
- Ausencia de benchmarks estándar (MMLU, HumanEval, GSM8K) impide comparar su calidad general frente a alternativas.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de modelado puro sobre Wikipedia, reproducirá sesgos del corpus.
- Compatibilidad limitada: al no usar safetensors ni GGUF y requerir código propio, la integración con herramientas estándar (vLLM, llama.cpp, Ollama, TGI) no está soportada.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y la falta de evaluación desaconsejan cualquier uso en producción.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta), lo que reduce la confianza en la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SigmaCreature/aeon-e13-lr2e4-wt103
- Repositorio de código y logs: https://github.com/DuoNeural/AEON
- Dataset WikiText-103: no disponible como enlace en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
