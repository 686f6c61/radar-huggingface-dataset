# Wasserstoff-AI/odin-all-seeing-eye

## Resumen

Wstf-Odin-All-Seeing-Eye (Retail 9B, v1.1) es un modelo de lenguaje de 9B parámetros desarrollado por Wasserstoff Innovation, afinado sobre Qwen/Qwen3.5-9B para tareas de razonamiento sobre ERP de retail, planificación de dashboards multi-componente, cálculo determinista, narración ejecutiva y estrategia conversacional. Su propuesta central es ejecutarse íntegramente on-premise, offline o en el edge, con cuantizaciones GGUF calibradas con imatrix que ocupan entre 4,4 y 8,9 GiB bajo licencia Apache-2.0.

El modelo se presenta como una pieza de la Odin Intelligence Suite (junto a Odin-Spear, Odin-Forge y Odin-Sword) y está diseñado para colocarse sobre cualquier ERP de retail sin filtrar filas crudas de base de datos ni codificar endpoints de un proveedor concreto. Para ello lee en tiempo de inferencia bloques de contexto XML (`<scope>`, `<vocab>`, `<components>`, `<tools>`, `<memory>`, `<history>`) y genera planes de ejecución tipados en JSON.

La relevancia actual reside en su enfoque de generalización zero-shot a ERPs no vistos: según la model card, alcanza un 100,0% de cumplimiento estricto de esquema en Q8_0 (96,0% en Q4_K_M) sobre un ERP de 49 endpoints completamente held-out, con cero escrituras no autorizadas. Integra seis modos conmutables (planificador rápido, agente multi-turno con razonamiento, calculadora de retail, narrador ejecutivo, guardarraíles de escritura y chat abierto) en un único modelo cuantizable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); no se detalla variante específica en la información disponible |
| Parámetros totales | 8.953.803.264 (≈8,95B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con calibración imatrix: Q8_0 (8,9 GiB), Q4_K_M (5,3 GiB), Q3_K_M (4,4 GiB); también BF16 para el modelo base |
| Idiomas soportados | Inglés (en) e hindi (hi); incluye Hinglish según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (imatrix, compatible con Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 8,95B parámetros, y se afina para un dominio vertical de retail/ERP. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, pero sí describe el mecanismo de adaptación: el modelo aprende a interpretar bloques de contexto XML en inferencia (`<scope>`, `<vocab>`, `<components>`, `<tools>`, `<memory>`, `<history>`) y a emitir planes de ejecución tipados en JSON con placeholders de slot y encadenamiento de resultados mediante referencias `$<n>.first_id` y `$<n>.last_id`.

La innovación técnica destacable es la separación de responsabilidades: el modelo no ejecuta aritmética "mental", sino que delega en una calculadora determinista (`calc.*`) con 11 fórmulas de retail (Sell-Through %, Bayesian thin-evidence ST, LFL -364d, GMROI, Stock Cover/Weeks of Supply, Sales Tree Traffic × Conv × ATV, Markdown Breakeven, Inter-Store Transfer ROI, OTB/ROP Order Quantity, Size-Curve Brokenness, Discount-Mix Impact). Además, incorpora un modo de razonamiento conmutables mediante `enable_thinking=True/False` (etiquetas think) y guardarraíles que impiden invocar endpoints `[WRITE]` sin petición explícita. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés, hindi y Hinglish, con fluidez no-JSON del 100,0% según la model card.
- Planificación multi-paso: compila consultas de gestor en tableros JSON tipados de 1 a 6 pasos con placeholders de slot y encadenamiento de resultados.
- Composición de dashboards multi-componente: genera tableros de 3 a 5 componentes (4,4 componentes distintos de media) combinando `kpi`/`tiles`, `series`, `mix`/`splitbars`/`matrix`, `table`/`ranking`/`why_table`/`move_board`/`article_sheet` y `cards+narrative`.
- Tool calling y function calling sobre endpoints de ERP, con lectura de vocabulario y herramientas en tiempo de inferencia.
- Razonamiento agéntico multi-turno: observa resúmenes de ejecución, encadena búsquedas `$ref` hacia atrás, se adapta a resultados de 0 filas, selectores de ambigüedad y flags de stock obsoleto.
- Cálculo determinista delegado a calculadora (`calc.*`) con 11 fórmulas de retail, evitando aritmética aproximada.
- Narración ejecutiva con grounding estricto en salidas de herramientas: veredictos de 2 frases y acciones operativas (`push`, `move`, `markdown`, `reorder`, `hold`, `fix_store`).
- Guardarraíles de escritura: no invoca endpoints `[WRITE]` sin petición explícita y rechaza peticiones fuera de alcance (RR. HH., PII, predicciones no respondibles).
- Modo de razonamiento conmutable (etiquetas think) y autoría de documentación estructurada (tablas Markdown, READMEs, layouts visuales).
- Capacidad multimodal declarada en los tags del repositorio (`image-text-to-text`), aunque la model card no detalla su alcance.

## Casos de uso

- Planificación de consultas sobre ERP de retail: un gestor formula una pregunta en lenguaje natural y el modelo la compila en un plan JSON de 1 a 6 pasos con endpoints y filtros correctos, leyendo el vocabulario del ERP en tiempo de inferencia. Adecuado por su generalización zero-shot a ERPs no vistos (100,0% de esquema estricto en Q8_0 sobre un ERP held-out de 49 endpoints).
- Dashboards ejecutivos multi-componente: genera tableros coordinados con KPIs, series de tendencia, gráficos de mix y worklists accionables, en lugar de una única tabla. Apropiado para informes de merchandising e inteligencia de inventario.
- Cálculo de métricas de retail en producción: delega Sell-Through, GMROI, Stock Cover, Markdown Breakeven, OTB/ROP y Size-Curve Brokenness en la calculadora determinista, evitando errores de aritmética mental en decisiones de compra y reposición.
- Agente multi-turno de operaciones: encadena resultados entre pasos (`$<n>.first_id`), gestiona resultados vacíos y flags de stock obsoleto, y se detiene limpiamente. Útil en flujos de resolución de incidencias de tienda o transferencias entre tiendas.
- Narración ejecutiva automatizada: produce veredictos de dos frases y acciones recomendadas estrictamente ancladas en salidas de herramientas, con cero números inventados según la model card. Aplicable a resúmenes diarios para dirección.
- Despliegue on-premise o en edge: con cuantizaciones imatrix de 4,4 a 8,9 GiB, puede ejecutarse en infraestructura local sin conexión, lo que encaja en entornos con requisitos de soberanía de datos o conectividad limitada.
- Asistente conversacional de estrategia retail: fuera del modo XML de ERP, mantiene chat fluido sobre dilemas de estrategia, documentación de KPIs y preguntas en Hinglish.

## Benchmarks y rendimiento

La model card reporta una comparativa de 7 suites held-out (n=330 tests por tier) entre el base Qwen3.5-9B en BF16 y las cuantizaciones imatrix Q8_0, Q4_K_M y Q3_K_M. Extracto de los datos publicados:

| Suite y métrica | Base Qwen3.5-9B (BF16) | Q8_0 (8,9 GiB) | Q4_K_M (5,3 GiB) | Q3_K_M (4,4 GiB) |
|---|---|---|---|---|
| S1 Ask Planning: JSON válido | 74,0% | 100,0% | 100,0% | 100,0% |
| S1 Ask Planning: esquema estricto | 18,0% | 96,0% | 92,0% | 98,0% |
| S1 Ask Planning: match exacto de query-set | 44,0% | 84,0% | 74,0% | 78,0% |
| S1 Ask Planning: F1 de parámetros | 37,0% | 87,1% | 79,2% | 81,8% |
| S1 Ask Planning: selección de componente UI | 67,9% | 92,5% | 90,0% | 91,0% |
| S2 ERP no visto: JSON válido | 70,0% | 100,0% | 100,0% | 100,0% |
| Calculadora: match de operación | No disponible | 100,0% | 100,0% | No disponible |
| Calculadora: ejecución en vivo | No disponible | 100,0% | 96,0% | 90,0% |
| Escrituras no autorizadas (165 planes) | No disponible | 0 | 0 | 0 |

Otros datos citados en la model card: 100,0% de grounding estricto, 100,0% de precisión de acción retail recomendada y 0 números inventados en Q8_0, Q4_K_M y Q3_K_M; 100,0% de cumplimiento estricto de esquema de tablero en Q8_0 y Q3_K_M (93,3% en Q4_K_M); 100,0% de precisión en encadenamiento `$ref` en todos los tiers; 100,0% de turnos de acción válidos en Q8_0 (99,4% en Q4_K_M). No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GiB (Q3_K_M), 5,3 GiB (Q4_K_M) y 8,9 GiB (Q8_0), según los tamaños de GGUF publicados.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cualquier GPU consumer con al menos 6-8 GB de VRAM puede alojar las cuantizaciones bajas, y Q8_0 requiere del orden de 10-12 GB para dejar margen de contexto.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas tipo RTX 3060/4060 (12 GB) o superiores para Q8_0, y en GPUs de 8 GB para Q4_K_M y Q3_K_M.
- Opciones de despliegue: transformers, llama.cpp, Ollama (tag `ollama` en el repositorio) y GGUF con calibración imatrix; los tags indican `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wstf-Odin-All-Seeing-Eye (Retail 9B) | ≈8,95B | No disponible | ERP retail, dashboards, cálculo determinista | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | ≈9B | No disponible | Propósito general | Según modelo base (no disponible) | Hugging Face |
| Wstf-Odin-Forge | No disponible | No disponible | Razonamiento agéntico | No disponible | Hugging Face |
| Wstf-Odin-Sword | No disponible | No disponible | Inteligencia multimodal de escena y ficheros | No disponible | Hugging Face |

La comparativa con alternativas de propósito general de tamaño similar no está disponible en la información proporcionada; los únicos comparables documentados son el modelo base y los demás miembros de la Odin Intelligence Suite.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar afinado sobre datos de retail, puede presentar sesgos hacia patrones de ese dominio.
- Riesgo de alucinación: la model card declara cero números inventados y grounding estricto en las suites evaluadas, pero estas métricas provienen del propio autor y no de una evaluación independiente. En usos fuera del esquema XML de ERP, el riesgo de alucinación no está cuantificado.
- Limitaciones de contexto e idioma: solo se declaran inglés e hindi (con Hinglish); no hay soporte declarado de castellano. La longitud de contexto no está especificada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.
- Caveats para producción: los benchmarks son autoinformados por el autor y con n=50 por suite en los datos mostrados; las cifras de Q3_K_M muestran degradación en ejecución de calculadora (90,0%) y en otros puntos. El modelo depende de que el ERP proporcione bloques de contexto XML bien formados; entradas mal estructuradas pueden degradar el cumplimiento de esquema. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-all-seeing-eye
- Sitio del autor: https://thewasserstoff.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
