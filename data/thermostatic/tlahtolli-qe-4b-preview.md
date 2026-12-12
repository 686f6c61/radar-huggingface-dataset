# Thermostatic/tlahtolli-qe-4b-preview

## Resumen

Tlahtolli-QE-4B es un estimador de calidad neuronal (quality estimator) y modelo de recompensa (reward model) sin referencia, condicionado por dialecto, para el náhuatl mexicano vivo. Lo desarrolla el usuario Thermostatic y se construye como un adaptador rsLoRA (r=32, alpha=64) más una cabeza MLP escalar en FP32 sobre el modelo base `Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview`. Resuelve el problema de evaluar y reordenar traducciones automáticas hacia y desde náhuatl sin disponer de traducciones de referencia, algo crítico en lenguas de bajos recursos donde los corpus paralelos son escasos.

La propuesta es relevante porque ataca dos frentes habituales en evaluación de traducción: la dependencia de referencias (reference-free) y la falta de robustez frente a ataques adversariales o hipótesis degeneradas. Según la model card, el modelo alcanza un 99,00 % en auditoría semántica de casos no vistos ES->NAH y un 99,77 % de defensa frente a 3.000 ataques adversariales, además de mejorar el reranking de sistemas externos como ByT5-Large.

El modelo está en estado preview, con fecha de creación de diciembre de 2026, licencia Apache 2.0 y soporte declarado para náhuatl, español e inglés. El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA más una cabeza ligera sobre un modelo base de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador rsLoRA (r=32, alpha=64) + cabeza MLP escalar FP32 sobre Qwen3.5-4B |
| Parametros totales | 4B (modelo base); tamaño del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Náhuatl (nhe, azz, nlv, nhw, nhi, nci), español, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería comet; repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo se compone de un adaptador rsLoRA de rango 32 y alpha 64 sobre el modelo base `Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview`, más una cabeza MLP escalar en FP32 que produce una puntuación de calidad. Es un estimador sin referencia (reference-free) y condicionado por dialecto, lo que permite evaluar hipótesis de traducción sin necesidad de una traducción de referencia y discriminando entre las variantes de náhuatl soportadas.

La model card reporta validación en conjuntos de exposición cero y sin oráculo (zero-exposure, zero-oracle) sobre Meta BOUQuET dev, con pruebas contrafactuales de inversión de fuente e hipótesis, auditoría de espejo SSA-88, y una auditoría adversarial anti-hack de 3.000 ataques. También se documenta una prueba de transferencia entre familias con ByT5-Large, sin ascendencia Qwen. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Estimación de calidad de traducción sin referencia (reference-free quality estimation).
- Modelo de recompensa para reranking de hipótesis de traducción.
- Condicionamiento por dialecto de náhuatl (nhe, azz, nlv, nhw, nhi, nci).
- Detección de hipótesis degeneradas y defensa frente a ataques adversariales (copia exacta, bucles de repetición, copia híbrida).
- Evaluación contrafactual de sensibilidad a la fuente y a la hipótesis.
- Transferencia entre familias de modelos: reranking de sistemas externos como ByT5-Large.
- Soporte multilingüe declarado para náhuatl, español e inglés.
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reranking de sistemas de traducción automática hacia y desde náhuatl: el modelo puntúa las hipótesis de un sistema generador (por ejemplo, ByT5-Large con beam=8) y selecciona la mejor, con una mejora reportada de +0,36 en el caso de ByT5-Large.
- Evaluación de calidad en producción sin referencias: permite monitorizar la calidad de traducciones en entornos donde no existen traducciones de referencia, usando la puntuación escalar del modelo como métrica automática.
- Control de calidad por dialecto: al estar condicionado por variedad, puede filtrar o priorizar salidas según la variante de náhuatl objetivo (nhe, azz, nlv, nhw, nhi, nci).
- Filtrado de datos para creación de corpus: usar la puntuación de calidad para descartar pares de traducción de baja calidad antes de incorporarlos a un corpus de entrenamiento.
- Detección de salidas degeneradas en pipelines de traducción: la auditoría adversarial reportada permite usar el modelo como filtro frente a copias, bucles y copias híbridas.
- Modelo de recompensa en ajuste por preferencias: al ser un reward model, puede emplearse para puntuar candidatos en procesos de optimización o selección de salidas.
- Evaluación comparativa de sistemas de traducción: usar las puntuaciones para comparar distintos sistemas o configuraciones de decodificación sobre el mismo conjunto de entrada.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Auditoría semántica Meta BOUQuET dev, ES->NAH contrafactual (n=603) | 99,00 % (vs XLM-R-Large 48,8 %) |
| Auditoría semántica Meta BOUQuET dev, NAH->ES contrafactual (n=603) | 99,17 % (vs XLM-R-Large 55,1 %) |
| Espejo 2x2 misma variedad, cambio de fuente (n=756) | 99,47 % (752/756) |
| Tlahtolli-Contrast espejo SSA-88 | 96,6 % (85/88) vs chrF++ 31,8 % y LM ciego a fuente 0,0 % |
| Auditoría adversarial anti-hack (3.000 ataques) | 99,77 % de defensa (0/250 copia exacta, 0/250 bucle, 1/250 copia híbrida) |
| Reranking ByT5-Large beam=8 (zero-shot, solo Tlahtolli-QE-4B) | ALL 29,19 -> 29,55 (+0,36) |
| Reranking solo Tlahtolli-QE-4B (sin MBR ni heurísticas) | 34,49 dev / 33,54 test bloqueado Meta BOUQuET |
| Reranking combinado SEL32_DIRECTIONAL_OOF | 35,66 dev / 34,94 test bloqueado Meta BOUQuET (+1,60 sobre Qwen4-35B-A3B MBR@8) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 0,3 GB, pero el modelo base es de 4B y su huella en memoria dependerá del formato de pesos y la cuantización, que no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `comet`; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tlahtolli-QE-4B | 4B (base) | no disponible | QE sin referencia y reward model para náhuatl | Apache 2.0 | Hugging Face (preview) |
| XLM-R-Large | no disponible | no disponible | Modelo multilingüe usado como referencia comparativa en la model card | no disponible | no disponible |
| ByT5-Large | no disponible | no disponible | Sistema de traducción evaluado con reranking por Tlahtolli-QE-4B | no disponible | no disponible |
| Qwen4-35B-A3B | 35B (MoE, 3B activos) | no disponible | Sistema de traducción usado como referencia comparativa | no disponible | no disponible |

Los datos de XLM-R-Large, ByT5-Large y Qwen4-35B-A3B provienen únicamente de las comparaciones incluidas en la model card; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Modelo en estado preview: la model card lo etiqueta explícitamente como preview, por lo que su estabilidad y soporte a largo plazo no están garantizados.
- Cobertura lingüística limitada: solo se declaran náhuatl (seis variantes), español e inglés; no hay evidencia de generalización a otras lenguas.
- Dependencia del modelo base: al ser un adaptador sobre `neuraltranslate-nahuatl-qwen3.5-4b-preview`, hereda las limitaciones y sesgos de dicho modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un estimador de calidad, el riesgo se traslada a puntuaciones mal calibradas más que a texto generado.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base sobre el que se aplica el adaptador.
- Ausencia de datos de contexto, cuantización y formato de pesos: dificulta planificar el despliegue en producción.
- Los benchmarks reportados son autoinformados por el autor y se centran en el dominio de traducción náhuatl; no hay validación independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Modelo base: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
