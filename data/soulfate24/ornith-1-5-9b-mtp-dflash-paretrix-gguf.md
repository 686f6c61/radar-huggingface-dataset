# Soulfate24/Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF

## Resumen

Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo Ornith-1.5-9B, desarrollado por ornith-ai y cuantizado por el usuario Soulfate24 mediante su suite Paretrix. El modelo base es un transformer de 8.953.803.264 parámetros (aproximadamente 9B) orientado a generación de texto y conversación, con capacidades de visión declaradas en las etiquetas del repositorio. Esta ficha se centra en la versión cuantizada publicada en GGUF, que incluye una variante MTP (multi-token prediction) pensada para decodificación especulativa sin necesidad de un modelo draft externo.

La relevancia de esta publicación radica en su enfoque de cuantización híbrida: en lugar de aplicar una única familia de bits a toda la red, Paretrix mueve cada clase de tensor de forma aislada y mide su impacto contra los logits de referencia en BF16, para después planificar cada nivel mediante un problema de mochila exacto. El resultado son escalones con nombres como Fidelity-48pc, Precision-42pc, Nano-27pc o Pico-24pc, que buscan dominar estrictamente a las cuantizaciones uniformes estándar de llama.cpp (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx) en el régimen de veredicto declarado (contexto 4096, temperatura 0).

El repositorio ocupa 328,2 GB e incluye tanto el modelo principal como el módulo draft DFlash y la variante MTP. La licencia es MIT, lo que facilita el uso comercial, aunque la model card no detalla los idiomas soportados ni los datos de entrenamiento originales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); variante con MTP y modulo draft DFlash |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona configuracion de KV cache para "el mayor contexto posible" y un regimen de veredicto medido a 4096 tokens |
| Tipos de cuantizacion | Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc (hibridas Paretrix); referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp); repo etiquetado tambien como transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Ornith-1.5-9B (tipo de atención, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO). Lo que sí documenta la model card es la capa de cuantización: Paretrix es una suite empírica y activation-aware que parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, la mueve individualmente a cada tipo de cuantización midiendo la desviación frente a los logits BF16. Con esas celdas de medida, un problema de mochila exacto planifica cada escalón y un duelo en el régimen de veredicto decide si el plan sustituye al campeón previo. La suite reporta 25 dominaciones estrictas de Pareto.

La variante MTP incorpora multi-token prediction como mecanismo de decodificación especulativa integrado: según la model card, funciona por sí sola y no debe ejecutarse junto a un draft DFlash o DSpark simultáneamente. La configuración recomendada para MTP es KV cache en q5_1 y draft cache en q8_0, lo que maximiza la ventana de contexto disponible y mantiene o mejora la velocidad cuando el contexto está muy cargado. El repositorio incluye además la referencia al módulo DFlash (ornith-ai/Ornith-1.5-9B-DFlash) como draft separado para la versión no MTP.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Capacidades de visión declaradas en las etiquetas del repositorio (tag vision), aunque la model card no detalla su alcance.
- Decodificación especulativa mediante MTP integrado en la variante MTP.
- Decodificación especulativa mediante modelo draft externo DFlash en la variante no MTP.
- Cuantización híbrida por clases de tensor con escalones calibrados para distintos presupuestos de memoria.
- Compatibilidad con llama.cpp y con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes, multilingüismo o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: los escalones Nano-27pc (4793 MiB) y Pico-24pc (4306 MiB) permiten ejecutar un modelo de 9B en tarjetas con 8 GB de VRAM, con pérdidas de perplejidad medidas de +0,0549 y −0,2782 respectivamente frente a la referencia.
- Servidores con presupuesto de memoria medio: Quality-36pc (6255 MiB) y Compact-33pc (5766 MiB) ofrecen un equilibrio entre fidelidad y tamaño para instancias con 12-16 GB de VRAM, con KLD de 0,0252 y 0,0348.
- Máxima fidelidad en estaciones de trabajo: Fidelity-48pc (8212 MiB) reduce el tamaño un 10% respecto a Q8_0 stock manteniendo un KLD de 0,0115, adecuado para tareas donde la degradación por cuantización debe ser mínima.
- Inferencia de baja latencia con contexto largo: la variante MTP con KV cache q5_1 y draft cache q8_0 está pensada para cargar contextos grandes sin penalización de velocidad, útil en asistentes conversacionales de sesiones prolongadas.
- Evaluación comparativa de cuantizaciones: los datos de PPL, KLD, RMS Δp y top-p permiten a un equipo elegir el escalón óptimo para su hardware sin reejecutar la calibración.
- Integración en pipelines llama.cpp: el formato GGUF y la build de referencia (llama.cpp build 12420) facilitan el despliegue en entornos de producción ya basados en llama.cpp.
- Prototipado con decodificación especulativa: la variante MTP permite experimentar con multi-token prediction sin gestionar un segundo modelo draft.

## Benchmarks y rendimiento

La model card publica métricas de calidad de cuantización medidas en el régimen de veredicto (contexto 4096, temperatura 0). PPL y ΔPPL se calculan frente a la referencia; los valores marcados con † presentan una perplejidad inferior a la de referencia, lo que refleja el efecto de la cuantización sobre la distribución de probabilidad.

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 9086 | 8,9612 | +0,0426 | 0,0109 | 2,77% | 97,8% |
| Fidelity-48pc | 8212 | 8,9772 | +0,0585 | 0,0115 | 2,67% | 97,4% |
| Precision-42pc | 7224 | 9,0196 | +0,1010 | 0,0151 | 3,23% | 96,4% |
| Q6_K-imx (stock) | 7018 | 8,6603† | −0,2584 | 0,0271 | 4,02% | 95,6% |
| Quality-36pc | 6255 | 8,8420† | −0,0766 | 0,0252 | 3,76% | 95,0% |
| Q5_K_M-imx (stock) | 6194 | 8,7361† | −0,1825 | 0,0308 | 4,00% | 94,7% |
| Compact-33pc | 5766 | 8,7798† | −0,1389 | 0,0348 | 4,85% | 93,5% |
| Mini-30pc | 5277 | 8,8869† | −0,0318 | 0,0464 | 5,45% | 92,1% |
| IQ4_XS-imx (stock) | 5016 | 9,2510 | +0,3324 | 0,0705 | 6,74% | 91,0% |
| Nano-27pc | 4793 | 8,9736 | +0,0549 | 0,0606 | 6,47% | 90,6% |
| Pico-24pc | 4306 | 8,6405† | −0,2782 | 0,1213 | 8,76% | 86,9% |
| IQ3_M-imx (stock) | 4262 | 8,9775 | +0,0588 | 0,1724 | 10,73% | 84,9% |
| Femto-21pc | 3804 | 9,1593 | +0,2406 | 0,1809 | 10,99% | 82,9% |

No se han publicado en la información disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin KV cache): desde 3804 MiB (Femto-21pc) hasta 9086 MiB (Q8_0 stock); los escalones intermedios van de 4306 a 8212 MiB.
- GPU recomendadas por escalón: Femto-21pc y Pico-24pc caben en GPU de consumo de 8 GB; Nano-27pc y Mini-30pc en 8-12 GB; Compact-33pc, Quality-36pc y Precision-42pc en 12-16 GB; Fidelity-48pc y Q8_0 en 16-24 GB.
- GPU de datacenter (A100, H100) no son necesarias para los pesos, pero permiten contextos mayores y mayor paralelismo; la model card no ofrece cifras de throughput para estos aceleradores.
- Opciones de despliegue: llama.cpp (build de referencia 12420), con soporte GGUF nativo; la etiqueta transformers indica compatibilidad de librería, pero el formato principal es GGUF.
- Configuración de KV cache recomendada para MTP: q5_1 para KV y q8_0 para draft cache, orientada a maximizar contexto con velocidad igual o mejor bajo carga.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Ornith-1.5-9B (Paretrix GGUF) | 8,95B | no disponible | GGUF | MIT | Cuantización híbrida con MTP y draft DFlash |
| Ornith-1.5-9B (base) | 8,95B | no disponible | safetensors (presumible) | MIT | Modelo original de ornith-ai |
| Ornith-1.5-9B-DFlash | no disponible | no disponible | no disponible | MIT (heredada del base) | Modulo draft para decodificacion especulativa |
| Cuantizaciones uniformes llama.cpp (Q6_K-imx, IQ4_XS-imx, IQ3_M-imx) | 8,95B | no disponible | GGUF | MIT | Referencias stock incluidas en la tabla de la model card |

No se dispone de información sobre otros modelos de 9B comparables (por ejemplo, de otras familias) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del propio Ornith-1.5-9B y a las cuantizaciones uniformes de referencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación de seguridad del modelo base.
- No se especifican los idiomas soportados; el rendimiento multilingüe es desconocido.
- La longitud de contexto no se declara explícitamente; solo se infiere del régimen de veredicto (4096) y de las recomendaciones de KV cache.
- Los escalones de cuantización agresiva (Pico-24pc, Femto-21pc) presentan KLD elevado (0,1213 y 0,1809) y top-p reducido (86,9% y 82,9%), lo que puede degradar tareas sensibles a la distribución de probabilidad.
- La variante MTP no debe ejecutarse simultáneamente con un draft DFlash o DSpark; hacerlo puede producir un comportamiento incorrecto.
- El repositorio ocupa 328,2 GB, lo que exige espacio de almacenamiento considerable si se descargan todos los escalones.
- Aunque la licencia es MIT, conviene verificar la licencia del modelo base en el enlace indicado por el autor antes de un uso comercial.
- El modelo tiene solo 1 like y 14.733 descargas en el momento de la consulta; la validación comunitaria es limitada.
- No hay resultados de benchmarks de capacidad publicados, por lo que la calidad real en tareas downstream no está cuantificada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Modulo draft DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Suite de cuantizacion Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
