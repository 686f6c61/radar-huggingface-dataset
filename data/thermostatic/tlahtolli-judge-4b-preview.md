# Thermostatic/tlahtolli-judge-4b-preview

## Resumen

Tlahtolli-Judge-4B (Preview) es un modelo juez pairwise antisimétrico desarrollado por Thermostatic para evaluar y reordenar traducciones en náhuatl mexicano vivo. No es un modelo de traducción generativa al uso, sino un cross-encoder que recibe un par de candidatos de traducción (ES↔NAH, EN↔NAH) y estima cuál es mejor, con la propiedad de antisimetría exacta: la probabilidad de que A supere a B más la de que B supere a A suma 1, eliminando el sesgo de posición. Se inicializa desde `Thermostatic/tlahtolli-qe-4b-preview` (versión v1.5 S125) y se entrena sobre comparaciones residuales `SEL32_OOF`.

El modelo se construye sobre el backbone `Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview` (un Qwen 3.5 de 4B con adaptadores rsLoRA r=32, alpha=64) más una cabeza MLP comparativa en FP32. Su relevancia radica en que aborda un problema poco cubierto: la estimación de calidad y el reranking de traducciones en una lengua indígena de bajos recursos, donde los modelos generativos generales fallan y las métricas automáticas tradicionales tienen poco poder discriminativo.

El repositorio es de tamaño reducido (0,1 GB), coherente con un artefacto de adaptadores y cabeza de clasificación más que con pesos completos. La licencia es Apache 2.0 y soporta náhuatl, español e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder pairwise sobre backbone Qwen 3.5 de 4B con adaptadores rsLoRA (r=32, alpha=64) y cabeza MLP comparativa en FP32 |
| Parámetros totales | 4B (backbone); adaptadores y cabeza en `adapter_4b.safetensors` y `best_head.pt` |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Náhuatl (nah), español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores) y `.pt` (cabeza MLP) |
| Tamaño del repositorio | 0,1 GB |
| Pipeline | translation (quality estimation / reranking) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder pairwise: procesa conjuntamente un par de traducciones candidatas y produce una estimación comparativa, en lugar de una puntuación absoluta. Se inicializa desde `Thermostatic/tlahtolli-qe-4b-preview` (v1.5 S125) y se entrena sobre comparaciones residuales `SEL32_OOF`, lo que indica un esquema de out-of-fold para evitar fugas de información. La innovación central es la antisimetría exacta: `P(A > B) + P(B > A) = 1`, que elimina el sesgo de posición típico de los jueces LLM cuando se evalúan pares en orden fijo.

El backbone es Qwen 3.5 de 4B con adaptadores rsLoRA (r=32, alpha=64) y una cabeza MLP comparativa en FP32 (`best_head.pt`). No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de las comparaciones `SEL32_OOF` y la evaluación sobre `Meta BOUQuET dev` y `AmericasNLP`. No se menciona RLHF ni DPO.

## Capacidades

- Estimación de calidad de traducción (QE) para pares ES↔NAH y EN↔NAH.
- Juicio pairwise: dado un par de traducciones candidatas, determina cuál es mejor, con antisimetría exacta y sin sesgo de posición.
- Reranking de candidatos: reordena un conjunto de traducciones generadas por otro sistema.
- Evaluación automática de sistemas de traducción en náhuatl, útil como métrica complementaria a chrF/chrF++.
- Soporte multilingüe limitado a los tres idiomas declarados (nah, es, en).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Reranking en pipelines de traducción ES→NAH: dado un conjunto de candidatos generados por un modelo de traducción, el juez los reordena y selecciona el mejor, mejorando métricas como chrF++ en la dirección `->NAH`.
- Reranking EN→NAH: análogo al anterior para la dirección inglés-náhuatl, donde la escasez de datos hace crítico filtrar candidatos de baja calidad.
- Evaluación automática de sistemas de MT: sustituir o complementar métricas superficiales como chrF con un juicio aprendido específico para náhuatl, útil en ciclos de desarrollo de modelos de traducción.
- Control de calidad en producción editorial: filtrar traducciones automáticas antes de revisión humana, priorizando los pares con mayor incertidumbre del juez.
- Investigación en lenguas de bajos recursos: usar el modelo como componente de evaluación en experimentos de MT para náhuatl, donde las métricas estándar tienen poca sensibilidad.
- Selección de datos de entrenamiento: emplear el juez para puntuar y filtrar pares de traducción sintéticos o ruidosos antes de incorporarlos a un corpus de entrenamiento.
- Comparación A/B de versiones de un sistema de traducción: el juez permite comparar dos sistemas sobre el mismo conjunto de frases con una métrica orientada a calidad.

## Benchmarks y rendimiento

Resultados del torneo Top-6 sobre `Meta BOUQuET dev` + `AmericasNLP` (2.100 frases, sin fuga de datos):

| Selector | ALL (chrF++) | ->NAH (Raw / INALI) | NAH-> | AMNLP (ChrF) |
|---|---:|---:|---:|---:|
| `SEL32_OOF` Top-1 baseline | 35,59 | 31,02 / 34,39 | 40,17 | 33,04 |
| `SEL32_OOF` + Tlahtolli-Judge-4B (BT regularizado, lambda=1.0) | 35,73 | 31,07 / 34,39 | 40,39 | 32,98 |
| `SEL32_OOF` + Tlahtolli-Judge-4B (Step 150, lambda=0,4) | 35,54 | 30,64 / 33,96 | 40,45 | 33,06 |

La mejora es modesta pero consistente en la dirección `NAH->` (40,17 → 40,39/40,45) y marginal en `->NAH`; en `AMNLP` el juez no mejora el baseline. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone es de 4B parámetros; en FP16 requiere aproximadamente 8-9 GB solo para pesos, más overhead de activaciones. No se especifican requisitos oficiales.
- GPU recomendadas: A100, H100 o L40S para throughput alto; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en cuantización de 8 bits; 16 GB o más en FP16.
- Opciones de despliegue: no se documentan en la información disponible; al ser un cross-encoder con cabeza MLP en `.pt`, requiere un wrapper de inferencia propio más que un servidor estándar tipo vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tlahtolli-Judge-4B (Preview) | 4B (backbone) + cabeza | No disponible | Juez pairwise QE/reranker para náhuatl | Apache 2.0 | Hugging Face |
| Tlahtolli-QE-4B (Preview) | 4B (backbone) | No disponible | Estimación de calidad (punto de partida) | Apache 2.0 | Hugging Face |
| NeuralTranslate-Nahuatl-Qwen3.5-4B (Preview) | 4B | No disponible | Traducción generativa ES↔NAH | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de evaluación/reranking, no un traductor: no genera traducciones por sí mismo.
- Las mejoras medidas sobre el baseline son pequeñas (por ejemplo, +0,22 en `NAH->` chrF++ con BT regularizado) y en `AMNLP` el juez no supera al baseline; conviene validar en el dominio concreto antes de adoptarlo.
- Entrenado específicamente para náhuatl mexicano vivo; su comportamiento fuera de ese ámbito lingüístico o en variantes dialectales no documentadas es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una versión "preview" y no se garantiza estabilidad de API ni de pesos.
- Riesgo de alucinación no aplica en el sentido generativo, pero el juez puede producir ordenaciones erróneas en pares de calidad similar o con errores sutiles.
- No se documentan sesgos conocidos ni limitaciones de contexto; el tamaño del repositorio (0,1 GB) sugiere que no incluye pesos completos del backbone, por lo que la reproducibilidad depende de los artefactos enlazados.
- Sin datos publicados sobre latencia, throughput ni requisitos oficiales de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-judge-4b-preview
- Modelo base de inicialización: https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Backbone de traducción: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
