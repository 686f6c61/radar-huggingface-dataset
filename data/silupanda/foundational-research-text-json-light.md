# silupanda/foundational-research-text-json-light

## Resumen

`foundational-research-text-json-light` es un adaptador rsLoRA sobre el modelo multimodal `unsloth/gemma-4-E4B-it` (Gemma 4 E4B, familia Gemma de Google) especializado en extracción de JSON estructurado a partir de imágenes de documentos. Lo desarrolla el autor independiente silupanda en lo que denomina la versión "v5 Apex", una iteración centrada en documentos del mundo real y multilingües. Resuelve un problema concreto: convertir facturas, recibos, tablas financieras y formularios escaneados en JSON validado contra un esquema, sin necesidad de pipelines OCR separados.

El adaptador tiene 165,2 millones de parámetros entrenables (rango 64, alpha 128) y se almacena en BF16 con un peso de 315 MB, tras congelar y eliminar la torre de audio no utilizada del modelo base. Emplea visión nativa con presupuesto de área de píxeles (hasta 3456 px de lado largo, unos 1120 tokens de visión) y se entrenó sobre 20 conjuntos de datos que suman 6536 vistas, de las cuales el 89,9 % son documentos reales.

Su relevancia actual radica en dos modos de extracción: un "modo canónico de 8 claves" y un "modo de esquema personalizado dinámico" en el que se pasa cualquier plantilla JSON en inferencia y el modelo rellena los campos con abstención explícita mediante `null`. Además cubre 7 idiomas más CJK, documentos multipágina y escritura manuscrita, lo que lo sitúa como una alternativa ligera a pipelines OCR + LLM en tareas de document AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador rsLoRA sobre transformer multimodal Gemma 4 E4B (visión + lenguaje) |
| Parametros totales | 165,2 M entrenables en el adaptador (tamaño total del modelo base no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se procesan hasta 1120 tokens de visión por imagen; contexto de texto del modelo base no especificado) |
| Tipos de cuantizacion | BF16 (pesos del adaptador almacenados sin pérdida); otras cuantizaciones no disponibles |
| Idiomas soportados | 7 idiomas en XFUND (zh, ja, de, fr, es, it, pt) más CJK; lista completa no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador rsLoRA (rank-stabilized LoRA) de rango 64 y alpha 128 montado sobre `unsloth/gemma-4-E4B-it`, un transformer multimodal de la familia Gemma 4 que combina una torre de visión con un decodificador de lenguaje. El adaptador entrena 165,2 M de parámetros y congela la torre de audio del modelo base, lo que reduce el tamaño del artefacto de 368,8 MB a 315 MB en BF16 sin pérdida de capacidades visuales ni lingüísticas. La visión opera con presupuesto de área de píxeles (2,58 M px, hasta 3456 px de lado largo), lo que permite procesar recibos alargados en proporción 1:3 sin el colapso a 261 tokens que sufría la versión anterior.

El entrenamiento se organiza en tres etapas: SFT multi-capacidad (eval_loss 0,10324), un DPO+RPO multimodal anclado con hard negatives (r=80) y un GRPO multi-etapa con tests unitarios de olmOCR 2 (r=96). Una puerta automática de no regresión detectó deriva en la recuperación de formularios mixtos en las etapas 2A/2B (66,54 % → 59,42 %) y promovió automáticamente el checkpoint de la etapa 1 SFT con un compuesto de 0,8428. Los datos provienen de 20 conjuntos (CORD-v2, FUNSD+, XFUND, FinTabNet, PubTabNet, IAM-line, WildReceipt, formularios sintéticos de faxes, escaneos degradados, sellos, letra pequeña y documentos rotados, entre otros). Se menciona el uso de xgrammar para salida estructurada y de Unsloth en el pipeline de entrenamiento.

## Capacidades

- Extracción de JSON estructurado validado contra esquema a partir de imágenes de documentos.
- OCR multilingüe con cobertura de 7 idiomas (chino, japonés, alemán, francés, español, italiano, portugués) más CJK.
- Modo de esquema personalizado dinámico: acepta cualquier plantilla JSON en inferencia y rellena los campos, con abstención explícita mediante `null`.
- Modo canónico de 8 claves para extracción estandarizada de documentos comerciales.
- Procesamiento de documentos multipágina mediante costura unificada (92,64 % Soft F1 en documentos de 2 páginas).
- Reconocimiento de escritura manuscrita, incluida cursiva humana real y páginas manuscritas de smartphone.
- Extracción de tablas financieras (SEC 10-K) y científicas (PubMed) en HTML, con manejo de `rowspan` y celdas partidas.
- Manejo de documentos degradados: faxes, escaneos de baja calidad, sellos, letra pequeña y texto rotado.
- Salida estrictamente conforme a JSON (100 % de adherencia reportada en los benchmarks).
- Capacidad conversacional y de image-text-to-text heredada del modelo base Gemma 4 E4B.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Automatización de cuentas por pagar: el modelo extrae importes, fechas, proveedores y totales de facturas escaneadas directamente a JSON, integrándose en un ERP sin pipeline OCR intermedio. Su rendimiento en Invoices-Donut (99,27 % Soft / 95,14 % Exact) lo hace adecuado para este flujo.
- Digitalización de recibos de comercio minorista: con visión de área presupuestada procesa recibos fotografiados y alargados (proporción 1:3) que otros modelos colapsan; útil en apps de gestión de gastos y reembolsos.
- Procesamiento de formularios administrativos: el modo de esquema personalizado permite definir un JSON con los campos exactos del formulario y obtener abstención `null` cuando un campo no aparece, lo que facilita la validación posterior.
- Extracción de tablas financieras de informes 10-K: convierte tablas HTML de documentos regulatorios en estructuras parseables para análisis financiero automatizado, con soporte de `rowspan` y celdas multiparte.
- Digitalización de archivos históricos manuscritos: reconoce cursiva humana y formularios manuscritos, útil para proyectos de archivo y patrimonio documental que necesitan transcripción estructurada.
- Procesamiento multilingüe de documentos fiscales: cubre facturas y formularios en siete idiomas europeos y asiáticos, adecuado para empresas con operaciones transfronterizas que reciben documentos en varios idiomas.
- Extracción de tablas científicas de PubMed: convierte tablas de artículos en JSON/HTML estructurado para minería de literatura y bases de datos de investigación.
- Digitalización de documentos multipágina: la costura multipágina permite procesar contratos o expedientes de varias páginas como una unidad, útil en gestión documental legal y seguros.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (Soft F1 / Exact Match), comparando v4 Ultimate con v5 Apex:

| Benchmark | n docs | v4 Ultimate (Soft / Exact) | v5 Apex (Soft / Exact) | JSON estricto | Ganancia |
|---|---|---|---|---|---|
| CORD-v2 oficial (recibos alargados) | 100 | 96,05 % / 92,52 % | 96,81 % / 93,45 % | 100,0 % (0 fallbacks) | +0,76 / +0,93 pp |
| FUNSD oficial (formularios escaneados) | 47 | 71,05 % / 55,22 % | 75,50 % / 57,40 % | 100,0 % (0 fallbacks) | +4,45 / +2,18 pp |
| FUNSD+ oficial (0 % fuga) | 50 | 58,53 % / 50,75 % | 70,12 % / 62,47 % | 100,0 % (1 fallback) | +11,59 / +11,72 pp |
| Invoices-Donut oficial | 26 | no disponible | 99,27 % / 95,14 % | no disponible | no disponible |
| SROIE zero-shot | 50 | no disponible | 89,61 % / 72,00 % | no disponible | no disponible |
| SROIE zero-shot con esquema personalizado | 50 | no disponible | 97,11 % / 82,50 % | no disponible | +11,00 / +15,00 pp frente a v4 |
| WildReceipt | 50 | no disponible | 87,42 % Soft | no disponible | no disponible |
| XFUND 7 idiomas | no disponible | 46,21 % / 34,66 % | 71,64 % / 55,63 % | no disponible | +25,43 / +20,97 pp |
| FinTabNet | 50 | no disponible | 92,13 % / 87,43 % | no disponible | +3,19 / +5,99 pp |
| PubTabNet | 50 | no disponible | 78,99 % / 71,97 % | no disponible | +3,35 / +8,24 pp |
| Documentos multipágina | no disponible | no disponible | 92,64 % Soft | no disponible | no disponible |

La tabla completa de la model card (558 documentos) aparece truncada en la información disponible; los valores de v3 y de algunas filas no se han podido recuperar.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 315 MB en BF16; el modelo base Gemma 4 E4B debe cargarse adicionalmente. El total depende del tamaño del base (no especificado en la información), pero un adaptador de este tamaño sugiere un modelo base de escala pequeña-media.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del adaptador, se espera que quepa en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: probablemente, aunque no confirmado; no hay datos de VRAM total.
- Opciones de despliegue: PEFT (librería indicada), con mención de Unsloth y xgrammar para salida estructurada; vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros adaptador | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| foundational-research-text-json-light v5 | Gemma 4 E4B | 165,2 M | no disponible | apache-2.0 | Document-to-JSON con esquema dinámico |
| foundational-research-text-json-light v4 Ultimate | Gemma 4 E4B | no disponible | no disponible | apache-2.0 | Versión anterior del mismo autor |
| Donut (modelo OCR-free de referencia) | Swin + BART | no disponible | no disponible | MIT (referencia) | Document parsing OCR-free |
| Modelos OCR + LLM genéricos (p. ej. Tesseract + LLM) | — | — | variable | variable | Pipeline en dos etapas |

No se dispone de comparativas con otros adaptadores de la misma categoría en la información proporcionada; los datos de Donut y de pipelines genéricos son referencias de contexto y no cifras de benchmark comparables extraídas de la model card.

## Limitaciones y advertencias

- Los benchmarks publicados son del propio autor y no han sido verificados de forma independiente; conviene tratarlos con cautela.
- El modelo es un adaptador: requiere cargar el modelo base `unsloth/gemma-4-E4B-it`, cuyas condiciones de licencia y uso deben respetarse además de la licencia apache-2.0 del adaptador.
- La información sobre sesgos, alucinación y comportamiento fuera de dominio no está documentada en la model card.
- La cobertura lingüística se limita a los 7 idiomas de XFUND más CJK; otros idiomas no están validados.
- La longitud de contexto de texto no está especificada, lo que dificulta planificar documentos multipágina largos.
- El autor indica que la versión se publica a título personal y no representa a ningún empleador.
- La puerta de no regresión detectó deriva en formularios mixtos en etapas posteriores al SFT, lo que sugiere que el rendimiento puede variar entre tipos de documento.
- No hay datos publicados de latencia, throughput ni VRAM total, lo que limita la planificación de despliegue en producción.
- El repositorio tiene 64 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/silupanda/foundational-research-text-json-light
- Código de entrenamiento, notebooks y audit log: https://github.com/SiluPanda/foundational-research/tree/main/text-json-light
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Conjuntos de datos citados (selección): https://huggingface.co/datasets/naver-clova-ix/cord-v2, https://huggingface.co/datasets/konfuzio/funsd_plus, https://huggingface.co/datasets/FrancophonIA/XFUND, https://huggingface.co/datasets/apoidea/fintabnet-html, https://huggingface.co/datasets/apoidea/pubtabnet-html
