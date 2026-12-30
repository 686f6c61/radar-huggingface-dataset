# PyRin/muse-glimmer-1.5-pyrin-custom-v9

## Resumen

muse-glimmer-1.5-pyrin-custom-v9 es una cuantización GGUF de precisión mixta, creada por el usuario PyRin, del modelo Muse-Glimmer-1.5-30B en su variante Unbound (sin censura). El modelo original lo desarrolla meta-models, y la variante Unbound la publica nokeepai. El objetivo de esta versión cuantizada es comprimir el modelo de 30B (27.854.794.240 parámetros reales según los metadatos del Hub) por debajo de los 10 GB (9,950 GB / 9,267 GiB, con 8,550 GiB de pesos efectivos en GPU) manteniendo una ventana de contexto de 1.048.576 tokens (1M) y capacidades de visión, todo ello en una GPU consumer de 16 GB (RTX 5080 Blackwell, sm_120a).

La arquitectura subyacente es un transformer de 52 capas con un diseño híbrido de atención: 13 capas Global NoPE (sin codificación posicional) intercaladas con 39 capas Local SWA (atención de ventana deslizante). El modelo es multimodal (pipeline image-text-to-text), con un codificador visual ViT-G/14 de 50 capas sin podar. Esta cuantización aplica una asignación por capas (Pareto-WCE) que protege especialmente las capas Global NoPE, críticas para la recuperación de información en contextos largos.

Es relevante porque demuestra que un modelo de 30B con contexto de 1M y visión puede ejecutarse íntegramente en 16 GB de VRAM con decodificación especulativa (DFlash-2) y sin derrame a memoria del host (0,0 MiB de spill), algo poco habitual en esta clase de modelos. No obstante, al derivar de una base "Unbound", no incluye capas de seguridad, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con atención híbrida: 13 capas Global NoPE + 39 capas Local SWA; codificador visual ViT-G/14 de 50 capas |
| Parametros totales | 27.854.794.240 (aprox. 27,85B; modelo base etiquetado como 30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF de precisión mixta: Q8_0, IQ4_XS, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS; normas en F32; embeddings y salida en Q4_K |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo principal de 9,950 GB más proyector multimodal Q8_0 de 2,055 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con 416 tensores de peso y 313 capas de normalización. La mitad de su diseño gira en torno a la combinación de 13 capas Global NoPE (en las capas L3, L7, L11, ..., L51) con 39 capas de atención de ventana deslizante local. Las capas Global NoPE son las responsables de la recuperación de información a larga distancia, por lo que esta cuantización las protege de forma explícita: `attn_q` en IQ3_S, `attn_k` y `attn_v` en Q8_0, `attn_output` en IQ4_XS y `attn_gate` en IQ2_S. Las capas locales usan cuantizaciones más agresivas (hasta IQ2_XXS en `attn_gate` y `ffn_gate`). El modelo incorpora además un codificador visual ViT-G/14 de 50 capas sin podar (809 tensores, coincidencia total verificada con el original Unbound).

Esta versión se obtiene por conversión directa desde el BF16 de `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, sin recuantizar a partir de otro GGUF, mediante una matriz de importancia (imatrix) calculada sobre 417 tensores con varios dominios (inglés, japonés, código, razonamiento y plantillas de chat) y una asignación Pareto-WCE. El modelo base original procede de `meta-models/Muse-Glimmer-1.5-30B`; la información disponible no detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO. La variante Unbound elimina las capas de seguridad del modelo original.

Una innovación destacable es el soporte para decodificación especulativa mediante el borrador DFlash-2 (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, 1,884 GB), que se combina con el motor Strata (parches 0001–0012) para exprimir las unidades tensor de Blackwell (sm_120a). La cuantización también está diseñada para que el motor estándar de llama.cpp funcione sin modificaciones.

## Capacidades

- Generación de texto en japonés e inglés.
- Razonamiento y conversación multiturno con ventana de contexto de hasta 1.048.576 tokens.
- Comprensión de imágenes mediante el codificador visual ViT-G/14 (pipeline image-text-to-text), ejecutable en CPU (`--vision-mode cpu`) con consumo de VRAM nulo.
- Capacidades de código y matemáticas (el modelo base está entrenado con datos de código y razonamiento, según la imatrix multdominio).
- Modo conversacional (etiqueta `conversational`).
- Decodificación especulativa compatible con DFlash-2 para acelerar la inferencia.
- Respuestas sin filtros de seguridad por heredar la base Unbound, orientado a casos de uso que requieren baja censura (incluida la categoría "cyber", según el autor).
- El calling de herramientas y el razonamiento agente no están confirmados explícitamente en la información disponible.

## Casos de uso

- **Resumen y análisis de documentos largos en japonés**: el modelo opera con hasta 1M tokens de contexto y 42,6 t/s de decodificación en 504K tokens (RTX 5080), lo que permite resumir contratos, informes o artículos extensos sin truncar.
- **Asistentes de atención al cliente en japonés**: conversaciones multiturno con contexto muy largo donde el usuario recupera información de mensajes anteriores; el modelo mantiene coherencia gracias a las capas Global NoPE protegidas.
- **Análisis de documentación técnica con imágenes**: combinación del codificador visual (Q8_0, ejecutable en CPU) con el LLM para extraer información de capturas, diagramas o documentos escaneados en pipeline image-text-to-text.
- **Generación y revisión de código en inglés**: uso como asistente de desarrollo con ventana de contexto amplia para trabajar sobre repositorios completos o archivos extensos.
- **Investigación de seguridad y pruebas de robustez (red teaming)**: al no incluir capas de seguridad, es útil para evaluar el comportamiento de modelos sin restricciones en entornos de laboratorio cerrados y auditados.
- **Generación de contenido creativo en japonés e inglés**: escritura de ficción, guiones o guiones de videojuegos con instrucciones no censuradas, siempre dentro de marcos legales y con moderación propia.
- **Prototipado de agentes locales con contexto masivo**: integración en pipelines de razonamiento local con llama.cpp o Strata en hardware consumer sin depender de API en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas propias de perplejidad, VRAM y velocidad:

| Metrica (RTX 5080 16 GB, Windows 11) | Valor |
|---|---|
| Perplejidad (45 chunk, escalas v5 → v9) | 5,0063 → 4,9648 |
| Ganancia de decodificación frente a v5 | +1% a +10,5% |
| Prefill (16K / 64K / 128K / 256K / 504K, japonés) | 4.944 / 3.846 / 2.956 / 2.154 / 1.422 pp/s |
| Decode (16K / 64K / 128K / 256K / 504K, japonés) | 84,5 / 59,3 / 55,9 / 61,9 / 42,6 t/s |
| VRAM real en serve_1m con Elastic-64K y patches M1/S1/S2/S4 | 13.408 MiB (2.570 MiB libres de 16.303 MiB) |
| VRAM real en serve_1m con preasignación completa (--elastic 0) | 15.522 MiB (456 MiB libres) |
| Tiempo de carga | 8,9 a 9,2 s |

La tabla de resultados de esta ficha corresponde a las mediciones del autor y no a benchmarks públicos estandarizados, por lo que no son comparables con resultados de terceros.

## Requisitos de hardware

- **VRAM estimada**: 8,550 GiB de pesos efectivos en GPU (el resto de pesos, como embeddings, reside en RAM del host, 0,705 GiB). En las configuraciones medidas, el consumo real de VRAM oscila entre 13.408 MiB y 15.538 MiB con 1M de contexto, según use Elastic-64K o preasignación completa.
- **GPU recomendadas**: RTX 5080 (Blackwell, sm_120a, 16 GB) es el objetivo de diseño; las optimizaciones del motor Strata (parches 0001–0012) son específicas de Blackwell. También funciona en llama.cpp en otras GPU por cuantización estándar, aunque el autor no proporciona datos de rendimiento para ellas.
- **¿Cabe en GPU consumer?**: sí, en una RTX 5080 de 16 GB, con 456 a 2.570 MiB libres según configuración. No se han publicado mediciones en GPU de 8, 12 o 24 GB.
- **Opciones de despliegue**: motor Strata `muse-strata-vram16gb-blackwell` (recomendado por el autor), llama.cpp estándar, y el framework HF/vLLM no se menciona como soportado. El proyector visual se puede ejecutar en CPU (`--vision-mode cpu`).
- **Latencia y throughput**: prefill de 1.422 pp/s y decode de 42,6 t/s con 504K tokens de contexto; 84,5 t/s con 16K tokens. Tiempo de carga de 8,9 a 9,2 s. La decodificación especulativa DFlash-2 añade aceleración cuantificada como +1% a +10,5 % frente a la v5.
- **Almacenamiento**: archivo del LLM de 9,950 GB + proyector visual de 2,055 GB + borrador DFlash-2 de 1,884 GB (opcional).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| muse-glimmer-1.5-pyrin-custom-v9 | 27,85B | 1M | Texto + imagen | Apache-2.0 | GGUF cuantizado para 16 GB VRAM; base Unbound sin censura |
| Muse-Glimmer-1.5-30B (base) | aprox. 30B | no disponible en la informacion | Texto + imagen | Apache-2.0 | Original de meta-models; mayor tamaño de pesos y requisitos de VRAM |
| Muse-Glimmer-1.5-30B-Unbound | aprox. 30B | no disponible en la informacion | Texto + imagen | Apache-2.0 | Variante sin capas de seguridad; origen de esta cuantización |
| muse-glimmer-1.5-pyrin-custom-v5 | no disponible (aprox. 10,973 GB en disco) | 1M | Texto + imagen | Apache-2.0 | Versión anterior del mismo autor; PPL 5,0063 y 1,023 GB más grande |

## Limitaciones y advertencias

- **Ausencia de filtros de seguridad**: el modelo se deriva de la variante Unbound y responde a instrucciones peligrosas o de alto riesgo sin moderación. No debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- **Idiomas limitados**: oficialmente solo japonés e inglés; el rendimiento en castellano u otros idiomas no está confirmado.
- **Riesgo de alucinación**: como todos los modelos de esta familia, no hay mitigaciones documentadas específicas; las tareas de precisión factual requieren verificación externa.
- **Mediciones solo en RTX 5080**: no hay datos de rendimiento en otros modelos de GPU, por lo que el despliegue en hardware distinto queda sin cifras verificadas.
- **Cuantización agresiva en capas locales**: el uso de IQ2_XXS en gate de capas SWA puede introducir degradación perceptible en tareas concretas que el autor no cuantifica.
- **Licencia y responsabilidad**: Apache-2.0 permite uso comercial, pero el uso de un modelo sin censura traslada al operador toda la responsabilidad legal y regulatoria.
- **Dependencia del motor Strata para las optimizaciones máximas**: el rendimiento medido se obtiene con parches específicos; en llama.cpp estándar el rendimiento sería distinto y no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/PyRin/muse-glimmer-1.5-pyrin-custom-v9
- Versión anterior del autor: https://huggingface.co/PyRin/muse-glimmer-1.5-pyrin-custom-v5
- Modelo base Unbound: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio oficial de GGUF y borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Motor de optimización (Strata para Blackwell 16 GB): https://github.com/PyRin-c/muse-strata-vram16gb-blackwell
