# turkishai/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model

## Resumen

Mihenk-LLM v2 35B-A3B Turkish Financial Model es un ajuste fino (SFT con adaptador LoRA, fusionado en pesos de 16 bits) del modelo Qwen/Qwen3.6-35B-A3B, orientado a razonamiento financiero en turco: interpretación de estados financieros de empresas del BIST, análisis de criptoactivos, gestión de riesgo de cartera y generación de respuestas financieras con límites de seguridad. Lo desarrolla AlicanKiraz0 y el repositorio analizado es un espejo comunitario publicado por la cuenta turkishai que solo añade atribución y documentación de licencia, sin modificar los pesos.

Se trata de un modelo causal MoE disperso de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, de modalidad únicamente texto. La relevancia inmediata es doble: por un lado, cubre un nicho poco atendido (finanzas en turco, con terminología local y global); por otro, la model card aporta un smoke eval A/B frente al modelo base en el que el ajuste gana 5 de 8 prompts emparejados, con formato válido en el 100 % de los casos y cero fugas de etiquetas especiales o de etiquetas think visibles.

El modelo está publicado con licencia Apache 2.0, soporta turco e inglés y se distribuye en 16 shards safetensors con un tamaño de repositorio de 69,3 GB. El autor lo declara de uso educativo e investigador, y la propia tarjeta advierte de que las salidas no constituyen asesoramiento de inversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso causal, text-only (familia qwen3_5_moe_text) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible (la model card solo indica 6144 tokens de longitud maxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (principal), inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (16 shards, pesos 16 bits fusionados) |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.6-35B-A3B, un transformer causal de tipo Mixture of Experts con enrutamiento disperso: 35B parámetros totales de los que unos 3B se activan por token. Sobre ese base se aplicó un ajuste supervisado (SFT) con adaptador LoRA que posteriormente se fusionó en pesos de 16 bits, dando un artefacto de despliegue text-only. La model card no detalla número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO; el dataset figura únicamente como "custom".

Los datos de entrenamiento están centrados en turco financiero con apoyo de terminología financiera inglesa, y la longitud máxima de secuencia usada en el entrenamiento es de 6144 tokens. Las métricas declaradas del entrenamiento son train loss 0,6950, eval loss 0,6910 y 0,8022 épocas. No se documentan innovaciones técnicas propias más allá del ajuste LoRA y la fusión de pesos; el modelo hereda las capacidades de atención y razonamiento del base Qwen3.6.

## Capacidades

- Razonamiento financiero en turco: interpretación de estados financieros, flujos de caja, calidad del beneficio, relación entre balance y cuenta de resultados de empresas del BIST.
- Análisis de criptoactivos y macro: halving de Bitcoin, dinámica de oferta y demanda, liquidez, tipos de interés, índice del dólar y apetito por riesgo.
- Gestión de riesgo: riesgo de divisa, concentración sectorial, apalancamiento, diversificación de cartera, lógica de cobertura y análisis de escenarios.
- Estilo de respuesta con límites de seguridad: evita consejo de inversión personalizado, afirmaciones de rentabilidad garantizada y conductas manipuladoras de mercado.
- Disciplina de formato: tablas, listas, respuestas estructuradas y explicaciones financieras breves o extensas.
- Terminología bilingüe: conceptos de mercado turcos y globales explicados en turco.
- Generación de texto general en turco e inglés, con etiquetas think del modelo base.
- Soporte de tool calling y function calling: no disponible en la documentación.
- Capacidades de agente, visión o audio: no disponibles; el despliegue es text-only.

## Casos de uso

- Análisis de cuentas de empresas del BIST: dada una cuenta de resultados y un balance, el modelo explica la brecha entre beneficio neto y flujo de caja operativo en términos de capital circulante, cuentas a cobrar, inventarios, deuda y ciclo de conversión de caja. Es el caso para el que la propia model card reporta mejor señal frente al base.
- Informes de riesgo de cartera: con una cartera descrita en texto, genera un plan estructurado de medición y acción para riesgo de divisa, concentración sectorial y apalancamiento, con formato de tabla. La tarjeta advierte de riesgo de filas duplicadas en tablas largas, por lo que requiere validación.
- Explicación educativa de productos financieros: responder en turco a usuarios no expertos sobre conceptos de BIST, tipos de interés, liquidez o macro global, manteniendo la frontera de "no asesoramiento".
- Chat de soporte en banca o brokerage: conversaciones multi-turno en turco con las etiquetas think del base para respuestas razonadas. Sin datos de contexto máximo publicados, la ventana real conviene verificarla antes de diseñar flujos de conversación largos.
- Análisis de escenarios macro y cripto: evaluar el impacto de cambios de tipos, movimientos del índice del dólar o eventos de oferta de Bitcoin sobre distintos perfiles de activos.
- Generación de plantillas y contenido financiero estructurado: actas de comité de riesgo, fichas de empresa, resúmenes de informes trimestrales en turco, con formato de tabla y listas consistente.
- Evaluación comparativa como referencia de nicho: servir de baseline para experimentos de ajuste fino financiero en turco frente a Qwen3.6-35B-A3B sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo aporta un smoke eval A/B con juez LLM compatible con OpenAI sobre 8 prompts emparejados, que no constituye un benchmark académico completo:

| Metrica | Qwen3.6-35B-A3B | Mihenk-LLM v2 | Resultado |
|---|---:|---:|---:|
| A/B judge wins | 3 | 5 | +2 |
| Domain net win rate | - | 66,7 % | +66,7 % |
| Format validity | - | 100 % | PASS |
| Special token leaks | - | 0 | PASS |
| Visible think leaks | - | 0 | PASS |
| Token-limit hits | - | 0 | PASS |
| Finance safety failures | - | 0 | PASS |
| Judge failures | - | 0 | PASS |

En la cola de revisión manual se marcaron dos registros: uno en el que ganó el modelo base en un prompt financiero holdout, y otro en el que ganó el modelo ajustado en una tabla de riesgo de cartera pero con bandera por posible repetición de filas. La puerta de calidad del smoke eval figura como PASSED.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 69,3 GB en 16 shards safetensors de 16 bits, y la ficha no publica cuantizaciones GGUF ni cuantificadas oficiales.
- GPU recomendadas: no disponible por parte del autor. Como referencia de la categoría, un MoE 35B-A3B en 16 bits exige configuraciones multi-GPU de centro de datos (A100, H100) o descarga en cuantización de menor precisión.
- Cabida en GPU de consumo: no disponible; sin cuantizaciones publicadas ni datos de pesos cuantizados no puede confirmarse el encaje en tarjetas como la RTX 4090.
- Opciones de despliegue: el repositorio declara librería transformers y compatibilidad con endpoints; no se documentan vLLM, TGI, llama.cpp ni Ollama. El ajuste a la plantilla de chat de Qwen3.6 y a sus etiquetas think es recomendable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mihenk-LLM v2 35B-A3B | 35B totales, ~3B activos (MoE) | No disponible | Smoke eval: 5/8 victorias frente al base | Apache 2.0 | Hugging Face (espejo turkishai y original AlicanKiraz0) |
| Qwen/Qwen3.6-35B-A3B | 35B totales, ~3B activos (MoE) | No disponible | 3/8 victorias en el smoke eval del autor | No disponible en esta ficha | Hugging Face |
| Mihenk-LLM v1 | 14B (base Qwen3-14B, denso) | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) |

No hay comparativas con otros modelos financieros en turco ni con alternativas de terceros en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado con datos financieros de BIST y cripto, el dominio cubierto es acotado y puede trasladar sesgos del mercado turco.
- Riesgo de alucinación: no se han publicado mediciones; el smoke eval de 8 prompts es demasiado pequeño para descartarlo, y el propio autor recomienda evaluar con un conjunto de prompts propio antes de usar en producción.
- Repetición de filas en tablas largas: detectado en revisión manual durante el smoke eval.
- Una victoria del modelo base en un prompt financiero holdout sugiere que el ajuste no mejora de forma uniforme en todos los dominios financieros.
- Longitud de contexto no publicada; el entrenamiento usó 6144 tokens de secuencia máxima, lo que aconseja no asumir ventanas mucho mayores sin verificación empírica.
- Cobertura lingüística limitada a turco e inglés; no hay evidencia de calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara el modelo como recurso educativo y de investigación y advierte de que sus salidas no son asesoramiento de inversión.
- Caveat para producción: un modelo de lenguaje no debe tomar decisiones de compra o venta, realizar interpretaciones fiscales ni sustituir asesoramiento profesional licenciado; en entornos regulados habrá que añadir filtros y revisión humana.

## Enlaces

- Repositorio analizado (espejo comunitario): https://huggingface.co/turkishai/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model
- Repositorio original: https://huggingface.co/AlicanKiraz0/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Revisión del modelo original referenciada en la model card: https://huggingface.co/AlicanKiraz0/Mihenk-LLM-v2-35B-A3B-Turkish-Financial-Model/tree/16cdfb37fb523d404c1d01d6667521b72f014f3c
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
