# tpn-reports/ralph-crowns-tpn-report

## Resumen

Ralph crowns (SN40) es un informe de evaluación independiente publicado por TPN (third-party evaluation) sobre cuatro variantes cuantizadas de Qwen3-8B, denominadas "crowns" y distribuidas por RalphLabsAI. El repositorio no contiene pesos propios, sino la documentación y los resultados de benchmarks comparando estas cuantizaciones entre sí, contra el modelo base Qwen/Qwen3-8B y contra cuantizaciones estándar de llama.cpp (Q4_K_M, Q3_K_M, Q2_K, IQ2_XXS) generadas por la comunidad. El informe se ejecutó en TPN Bench (Bittensor SN65) los días 9 y 15-18 de diciembre de 2026, y su versión 2 añade control de runtime, benchmarks multilingües y métricas KL.

La relevancia del informe reside en su rigor metodológico: separa el efecto de la cuantización del efecto del runtime mediante un control Q8_0 en llama.cpp, empareja cada crown con la cuantización estándar de tamaño más cercano y reporta intervalos de confianza al 95% en todos los resultados. Qwen3-8B tiene 8.000 millones de parámetros, arquitectura transformer con contexto de 32.768 tokens y capacidades de razonamiento multilingüe; las crowns lo comprimen hasta 1,16 GB (binary) frente a los 16,4 GB del bf16 original.

El dato más destacado: sub4 (4,61 GB) conserva el 98% de la puntuación MMLU-Pro del base (61,1 frente a 62,0), el 100% de IFEval y el 99% de Global-MMLU-Lite, con un tamaño de archivo comparable al Q4_K_M estándar (5,03 GB) al que iguala en IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, base Qwen/Qwen3-8B); cuantizaciones GGUF propietarias denominadas "crowns" (sub4, sub2, ternary, binary) |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (Qwen3-8B base) |
| Tipos de cuantizacion | Crowns: sub4 (4,61 GB), sub2 (2,94 GB), ternary (2,51 GB), binary (1,16 GB). Referencia estándar: Q8_0 (8,71 GB), Q4_K_M (5,03 GB), Q3_K_M (4,12 GB), Q2_K (3,28 GB), IQ2_XXS (2,49 GB) |
| Idiomas soportados | Multilingüe (evaluado en 15 idiomas mediante Global-MMLU-Lite; MGSM para razonamiento matemático multilingüe; Hindi pendiente de KL) |
| Licencia | No disponible |
| Formato de pesos | GGUF (las crowns); el repositorio solo contiene el informe, no los pesos |
| Revision base | Qwen/Qwen3-8B @ b968826d |
| Repo de las crowns | RalphLabsAI/ralph-crowns @ 4c4d9ecb |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3-8B, es un transformer denso de 8.000 millones de parámetros con 32.768 tokens de contexto, desarrollado por Alibaba Qwen. El informe no describe el entrenamiento de Qwen3-8B (datos, tokens, RLHF/DPO) ni el proceso de cuantización específico de las crowns; se limita a documentar que las crowns son archivos GGUF producidos por RalphLabsAI y verificados por SHA-256 frente al manifiesto `crowns.json` publicado por Ralph en la revisión fijada.

Las innovaciones metodológicas del informe son de evaluación, no de arquitectura: (1) control de runtime mediante Qwen3-8B en Q8_0 sobre llama.cpp, que reproduce las puntuaciones del base en vLLM dentro de los intervalos de confianza (KL medio de 0,0018), descartando el runtime como variable; (2) emparejamiento de cada crown con la cuantización estándar de tamaño más cercano; (3) métrica KL dividida por fuente (pool propio de Ralph y conjunto fuera de muestra); (4) benchmarks multilingües Global-MMLU-Lite (15 idiomas) y MGSM, con KL en hindi pendiente.

## Capacidades

- Generación de texto y razonamiento (evaluado con MMLU-Pro: 61,1 en sub4, 62,0 en el base).
- Seguimiento de instrucciones (IFEval prompt strict: 81,9 en sub4, 81,7 en el base).
- Conocimiento multilingüe (Global-MMLU-Lite, 15 idiomas; sub4: 62,5 frente a 63,3 del base).
- Razonamiento matemático multilingüe (MGSM: sub4 64,9; base 71,2).
- Razonamiento con etiquetas think: Qwen3-8B soporta modo pensamiento; el informe no evalúa esta capacidad de forma específica.
- La crown binary no incluye chat template, por lo que no puede ejecutar IFEval ni pipelines que requieran plantilla de conversación.

## Casos de uso

- Despliegue en GPUs de consumo con VRAM limitada: sub4 (4,61 GB) permite servir Qwen3-8B con calidad casi idéntica al bf16 (98% en MMLU-Pro, 100% en IFEval) en tarjetas de 8-12 GB, donde el bf16 de 16,4 GB no cabe.
- Aplicaciones embebidas y edge con restricciones extremas de almacenamiento: binary (1,16 GB) y ternary (2,51 GB) caben en dispositivos con poca memoria, aunque con pérdida sustancial de calidad (58-60% de MMLU-Pro en binary y ternary frente al base); adecuadas solo para tareas de baja exigencia.
- Evaluación comparativa de cuantizaciones en pipelines de MLOps: el informe proporciona SHA-256 verificables y un protocolo reproducible (TPN Bench) que sirve de plantilla para auditar cuantizaciones propias antes de llevarlas a producción.
- Servicio multilingüe de bajo coste: sub2 (2,94 GB) mantiene el 84% de MMLU-Pro y el 89% de Global-MMLU-Lite; útil para clasificación o generación multilingüe en entornos con presupuesto de memoria ajustado.
- Selección de cuantización basada en datos: los pares crown-vs-stock del informe (sub4 vs Q4_K_M, sub2 vs Q2_K, ternary vs IQ2_XXS) permiten decidir qué formato usar según el tamaño objetivo y la métrica crítica (por ejemplo, sub4 iguala a Q4_K_M en IFEval con un 8% menos de tamaño).
- Inferencia local con llama.cpp en CPU o GPU híbrida: las crowns son GGUF compatibles con llama.cpp, lo que permite despliegue en estaciones sin GPU dedicada usando sub4 o sub2 según la RAM disponible.

## Benchmarks y rendimiento

Datos del informe (porcentajes; ± es el intervalo de confianza al 95%):

| Modelo | Tamaño | MMLU-Pro | IFEval | Global-MMLU-Lite | MGSM | KL medio vs Qwen3-8B |
|---|---|---|---|---|---|---|
| Qwen3-8B (base, bf16) | 16,4 GB | 62,0 ± 0,8 | 81,7 ± 3,3 | 63,3 ± 1,2 | 71,2 ± 1,6 | n/a |
| Q8_0 (control runtime) | 8,71 GB | 62,0 ± 0,8 | 81,7 ± 3,3 | 63,0 ± 1,2 | 69,2 ± 1,6 | 0,002 |
| Q4_K_M (stock) | 5,03 GB | 61,3 ± 0,8 | 81,9 ± 3,2 | 62,0 ± 1,2 | 68,9 ± 1,7 | 0,022 |
| sub4 (Ralph) | 4,61 GB | 61,1 ± 0,8 | 81,9 ± 3,2 | 62,5 ± 1,2 | 64,9 ± 1,7 | 0,027 |
| Q3_K_M (stock) | 4,12 GB | 58,1 ± 0,9 | 81,3 ± 3,3 | 60,6 ± 1,2 | 67,7 ± 1,7 | 0,078 |
| Q2_K (stock) | 3,28 GB | 52,3 ± 0,9 | 79,9 ± 3,4 | 56,9 ± 1,2 | 61,9 ± 1,7 | 0,206 |
| sub2 (Ralph) | 2,94 GB | 51,9 ± 0,9 | 75,0 ± 3,6 | 56,1 ± 1,2 | 60,5 ± 1,7 | 0,235 |
| ternary (Ralph) | 2,51 GB | 35,9 ± 0,8 | 51,4 ± 4,2 | 48,2 ± 1,2 | 35,7 ± 1,6 | 0,581 |
| IQ2_XXS (stock) | 2,49 GB | 29,0 ± 0,8 | 57,3 ± 4,2 | 43,0 ± 1,2 | 28,2 ± 1,6 | 0,637 |
| binary (Ralph) | 1,16 GB | 37,1 ± 0,8 | no ejecutado¹ | 45,3 ± 1,2 | 42,1 ± 1,7 | 0,655 |

¹ La crown binary no tiene chat template y IFEval lo requiere.

Control de runtime: Qwen3-8B en Q8_0 sobre llama.cpp coincide con el base bf16 en vLLM dentro de los intervalos (MMLU-Pro 62,0; IFEval 81,7; Global-MMLU-Lite 63,0; MGSM 69,2), confirmando que las diferencias del resto se deben a la cuantización.

Resultados de Global-MMLU-Lite por lengua: los datos del informe se cortan en la parte publicada; no hay cifras finales por idioma distintas de las mostradas en la tabla resumen, salvo la nota de que el KL en hindi está pendiente.

## Requisitos de hardware

- VRAM de inferencia por cuantización (estimada a partir del tamaño de archivo, que es el dato del informe): binary 1,16 GB; ternary 2,51 GB; sub2 2,94 GB; sub4 4,61 GB; más overhead de KV-cache y contexto.
- Cabe en GPUs de consumo: sub4 (4,61 GB) en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; sub2 (2,94 GB) y ternary (2,51 GB) en tarjetas de 4-8 GB; binary (1,16 GB) en cualquier GPU de 2 GB o superior.
- GPUs de datacenter: A100, H100 y L40S pueden servirlo sobradamente; el bf16 original requiere 16,4 GB de pesos más KV-cache.
- Opciones de despliegue: llama.cpp (formato GGUF, usado en la evaluación); vLLM sirvió el base bf16 en el informe; Ollama y TGI son soportados por el formato, aunque no aparecen en los datos disponibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Ralph crowns (sub4) | Q4_K_M estándar | Q2_K estándar | IQ2_XXS estándar |
|---|---|---|---|---|
| Tamaño | 4,61 GB | 5,03 GB | 3,28 GB | 2,49 GB |
| MMLU-Pro | 61,1 | 61,3 | 52,3 | 29,0 |
| IFEval | 81,9 | 81,9 | 79,9 | 57,3 |
| Global-MMLU-Lite | 62,5 | 62,0 | 56,9 | 43,0 |
| MGSM | 64,9 | 68,9 | 61,9 | 28,2 |
| KL medio | 0,027 | 0,022 | 0,206 | 0,637 |
| Licencia | no disponible | según Qwen3-8B | según Qwen3-8B | según Qwen3-8B |
| Disponibilidad | RalphLabsAI/ralph-crowns | mradermacher/Qwen3-8B-i1-GGUF | mradermacher/Qwen3-8B-i1-GGUF | mradermacher/Qwen3-8B-i1-GGUF |

Frente a IQ2_XXS de tamaño casi idéntico (2,51 frente a 2,49 GB), la crown ternary mejora MMLU-Pro en 6,9 puntos (35,9 frente a 29,0) y MGSM en 7,5 puntos (35,7 frente a 28,2). Frente a Q2_K (3,28 GB), sub2 (2,94 GB) empata en MMLU-Pro (51,9 frente a 52,3) con un 10% menos de tamaño pero pierde en IFEval (75,0 frente a 79,9).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos de Qwen3-8B, no evaluados en el informe.
- Riesgo de alucinación: no evaluado de forma directa; la métrica KL y los benchmarks de razonamiento indican degradación creciente en ternary y binary (KL 0,581 y 0,655), lo que implica mayor desviación respecto al modelo base.
- Contexto e idioma: el informe evalúa 15 idiomas en Global-MMLU-Lite; el KL en hindi está pendiente, por lo que la degradación multilingüe de las crowns no está cuantificada en todas las lenguas.
- Licencia: no disponible; las crowns derivan de Qwen3-8B y no se indica la licencia aplicable a los GGUF, lo que bloquea su uso comercial seguro hasta aclararlo.
- La crown binary no incluye chat template: no puede usarse para tareas conversacionales sin construir una plantilla manual.
- El repositorio informado no contiene pesos (tamaño 0.0 GB), solo el informe; las crowns deben descargarse de RalphLabsAI/ralph-crowns.
- Las cifras corresponden a una única réplica de eval (intervalos al 95%) y a fechas fijadas; versiones posteriores de las crowns pueden diferir.
- No hay datos de latencia o throughput; la evaluación no mide rendimiento en producción.

## Enlaces

- Hugging Face (informe): https://huggingface.co/tpn-reports/ralph-crowns-tpn-report
- Repositorio de las crowns: RalphLabsAI/ralph-crowns (revisión 4c4d9ecb)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B (revisión b968826d)
- Qwen3-8B GGUF oficial: https://huggingface.co/Qwen/Qwen3-8B-GGUF (revisión 7c41481f)
- Quants estándar de referencia: https://huggingface.co/mradermacher/Qwen3-8B-i1-GGUF (revisión e170064e)
- Plataforma de evaluación: https://bench.trueperformancenetwork.com (Bittensor SN65)
