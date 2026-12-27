# nexiloopofficial/nexi-juice-v5-8b-GGUF

## Resumen

NEXI Juice v5 (8B) es un ajuste fino de Qwen3-8B publicado por `nexiloopofficial`, especializado en la generación de páginas HTML completas y autocontenidas (maquetación, tipografía, paleta y copy) a partir de una instrucción de una línea. El modelo se distribuye únicamente en formato GGUF cuantizado Q4_K_M para llama.cpp, con el objetivo declarado de ejecutarse íntegramente en CPU sin GPU ni servicios en la nube.

Es la quinta iteración de la línea de diseño de NEXI (v1 → v2 → v3r2 → v4r4 → v5) y el primer salto a 8B desde el campeón anterior de 4B basado en Qwen3-4B-Instruct-2507. El ajuste se realizó con LoRA de rango 16 fusionado en los pesos base, entrenando exclusivamente con ejemplos renderizados en navegador y filtrados por calidad.

Su relevancia práctica reside en que demuestra que un modelo de 8B cuantizado a Q4_K_M (5,0 GB) puede generar landing pages, portfolios, editoriales, dashboards y tiendas completas en máquinas de 8-16 GB de RAM sin GPU, con métricas publicadas de contraste WCAG y evaluaciones multi-seed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3-8B) |
| Parametros totales | 8B (según modelo base Qwen3-8B; recuento del repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens en el ejemplo de uso publicado (n_ctx=8192); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | Q4_K_M (único fichero GGUF publicado) |
| Idiomas soportados | No disponible (la model card no lista idiomas; el base Qwen3 es multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Fichero publicado: `juice_v5_8b_ck225_q4km.gguf`, 5,0 GB (checkpoint 225, señalado como el mejor tras evaluar 150/225/300). Tamaño total del repositorio: 15,1 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso, y se ajusta mediante LoRA de rango 16 que posteriormente se fusiona en los pesos base. El entrenamiento se realizó con un pipeline de datos validados: cada ejemplo fue renderizado en navegador y superado un control de calidad antes de entrar en la mezcla de entrenamiento. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; la model card indica únicamente que el entrenamiento se centró exclusivamente en generación de diseño.

El resultado esperado del modelo es un documento con un especificación de diseño en JSON seguido de un `<html>` completo y autocontenido (CSS en línea, sin recursos externos, con media queries para responsividad y típicamente 150-200 palabras de copy real distribuido en varias secciones). La evaluación publicada compara los checkpoints 150, 225 y 300, con estadísticas multi-seed (2 semillas × 10 briefs × 20 generaciones por modelo) replicadas en dos máquinas distintas; el checkpoint 225 ganó el barrido, y los posteriores muestran un "acantilado de sobreajuste" documentado.

## Capacidades

- Generación de documentos HTML completos y autocontenidos a partir de un brief de una línea, con especificación de diseño previa en JSON.
- Diseño visual: maquetación, tipografía, paleta de colores y copy de marketing en secciones múltiples.
- Salida responsiva con media queries y CSS en línea, sin dependencias externas.
- Especialización en landing pages de SaaS y marketing, portfolios, editoriales, dashboards, e-commerce y briefs de SaaS.
- Inferencia en CPU mediante llama.cpp o llama-cpp-python, sin GPU.
- Formato conversacional compatible con `create_chat_completion` de llama-cpp-python.
- No es un modelo de chat general: la model card declara que fue entrenado exclusivamente en generación de diseño.
- Tool calling, function calling, capacidades de agente, visión, audio y modo thinking: no disponibles en la información publicada.

## Casos de uso

- Prototipado rápido de landing pages: a partir de un brief de una línea como "A landing page for a ceramicist's studio", el modelo devuelve una especificación JSON y un HTML completo que se puede abrir directamente en el navegador, útil para validar direcciones de diseño antes de invertir en desarrollo.
- Generación de portfolios personales: el modelo ha producido portfolios de diseñadores (por ejemplo, de diseño sonoro) con puntuaciones de rúbrica de 100 en la galería publicada; adecuado para creadores que necesitan una primera versión visual sin contratar diseño.
- Tiendas y catálogos simples: la model card cita un caso de storefront de cerámica con puntuación 97; el modelo genera secciones de producto, paleta y copy en un solo documento autocontenido.
- Dashboards y SaaS con tema oscuro: se han publicado ejemplos de SaaS en tema oscuro con puntuación 100, aprovechables como base para interfaces internas o demos comerciales.
- Generación de plantillas en pipelines de contenido: al emitir JSON de especificación antes del HTML, el modelo permite extraer y versionar la dirección de diseño por separado del marcado, facilitando la revisión y el control de cambios.
- Despliegue en entornos sin GPU: con 5,0 GB de pesos Q4_K_M y 6-7 GB de RAM en inferencia, encaja en máquinas de 8 GB (ajustado) y con holgura en 16 GB, lo que permite generar páginas en portátiles, servidores de CPU o entornos aislados sin acceso a la nube.
- Evaluación de calidad de contraste: la model card reporta una tasa de aprobación WCAG renderizada del 90,6% y un peor contraste del 60% (frente al 29% del campeón 4B anterior), lo que lo hace apto como generador inicial sujeto a revisión de accesibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica una evaluación propia multi-seed sobre briefs reservados, con temperatura 0,7, puntuación por rúbrica y medición de contraste sobre páginas renderizadas en navegador:

| Eje | Campeón anterior (4B v4r4) | NEXI Juice v5 (ck225) |
|---|---|---|
| Media de rúbrica | 89,1 | 89,1 (empate exacto, t emparejada = -0,02) |
| Tasa de aprobación de contraste WCAG (renderizado) | 85,5% | 90,6% |
| Peor contraste de página | 29% (catastrófico) | 60% |
| Páginas con violaciones de bucle de copy | 8/20 | 4/20 |
| Puntuaciones máximas | ~96 | dos 100 perfectos |

La replicación en una segunda máquina con las mismas semillas no mostró diferencias significativas entre checkpoints. La conclusión del autor es que v5 es una mejora de robustez, no de techo de calidad, a cambio de duplicar el tamaño del modelo respecto al campeón de 4B.

## Requisitos de hardware

- VRAM/RAM en inferencia: aproximadamente 6-7 GB con Q4_K_M; cabe ajustado en máquinas de 8 GB y con holgura en 16 GB.
- GPU recomendadas: no aplica como requisito; el modelo está orientado a CPU. No se publican tiempos de GPU ni VRAM específica para tarjetas concretas.
- Cabe en GPU consumer: no disponible (no se han publicado mediciones en GPU; el fichero GGUF permite ejecución en GPU con llama.cpp si hay VRAM suficiente, pero no se documenta).
- Opciones de despliegue: llama.cpp y llama-cpp-python (ejemplo oficial con `n_ctx=8192`, `n_threads=8`); compatible con etiquetas `llama.cpp` y `endpoints_compatible`.
- Latencia y throughput: la model card indica velocidad de decodificación igual o superior a lectura en CPU x86 modernas, con tok/s dependientes de núcleos y AVX2; no se dan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI Juice v5 (8B) | 8B denso | 8192 en uso publicado | Media de rúbrica 89,1; contraste 90,6%; 2x100 | Apache-2.0 | GGUF Q4_K_M |
| NEXI Juice v4r4 (4B) | 4B denso | No disponible | Media de rúbrica 89,1; contraste 85,5%; peor 29% | No disponible en la información | Campeón anterior de la línea |
| NEXI Juice v3r2 (2B) | 2B denso | No disponible | No disponible | No disponible en la información | Generación previa de la línea |
| Qwen/Qwen3-8B (base) | 8B denso | No disponible en la información | No disponible en la información | Apache-2.0 | Pesos safetensors en Hugging Face |

No se han identificado en la información disponible otros modelos comparables de generación de HTML especializados con métricas públicas propias.

## Limitaciones y advertencias

- Circularidad de copy residual: incluso las mejores páginas repiten frases literalmente entre secciones; solo aproximadamente el 9% de las generaciones brutas superan el validador de calidad más estricto, que el autor señala como la principal debilidad de la línea.
- Inflación de benchmarks de una sola generación: las puntuaciones de una sola tirada sobreestiman la realidad visual entre 5 y 8 puntos; el autor recomienda usar medición multi-seed.
- Especialización estrecha: entrenado exclusivamente en generación de diseño, no es un modelo de chat general.
- Contexto de ejemplo limitado a 8192 tokens: no consta el contexto nativo completo del modelo base y las páginas largas pueden exceder el límite práctico.
- Idiomas: no se documenta el soporte multilingüe del ajuste; las capacidades lingüísticas efectivas tras el fine-tune no están medidas.
- Sesgos: no se han publicado análisis de sesgos; al generar copy de marketing y paletas, existe riesgo de sesgos estéticos y de contenido no evaluados.
- Alucinación: el modelo genera copy y afirmaciones plausibles pero no verificadas; en briefs de marcas reales conviene revisar todo contenido factual.
- Licencia Apache-2.0: permite uso comercial, pero se hereda la licencia del base Qwen3-8B, que debe revisarse para cumplir sus términos.
- Recuento de parámetros sin verificar en el repositorio: el tamaño "8B" procede del modelo base declarado, no de una verificación independiente en el repo.
- Sobresaliente en el barrido: los checkpoints posteriores a 225 no mejoran y muestran sobreajuste, por lo que usar 225 es la única opción publicada.
- Accesibilidad: aunque la tasa de contraste WCAG supera el 90%, el peor caso publicado es del 60%, insuficiente para cumplimiento estricto; requiere revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-juice-v5-8b-GGUF
- Galería de ejemplos: https://huggingface.co/spaces/nexiloopofficial/nexi-design-gallery
- Informe de resultados (repositorio de training drivers): https://github.com/PupppyLoverr/NEXI-Models-Drivers/blob/main/docs/design-lab/V4_REPORT.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
