# permissive-models/multilingual-esg-classification-small

## Resumen

multilingual-esg-classification-small es un modelo de clasificación de texto desarrollado por permissive-models que asigna una frase de un comunicado empresarial o de una noticia financiera a uno de cuatro pilares ESG: `environmental`, `social`, `governance` o `none`. El modelo juzga el tema principal de la frase, no el sector de la empresa, y está afinado a partir de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT multilingüe.

El modelo cuenta con 140.643.076 parámetros y cubre ocho idiomas (inglés, alemán, francés, español, italiano, portugués, neerlandés y japonés), aunque el japonés solo dispone de frases sintéticas de entrenamiento y carece de conjunto de test. Se distribuye bajo licencia Apache-2.0, lo que permite uso comercial, modificación y redistribución sin coste, y está publicado en formatos safetensors y ONNX, con compatibilidad declarada con Text Embeddings Inference y endpoints.

Su relevancia práctica reside en la combinación de tamano reducido (adecuado para inferencia en CPU y GPU de consumo), cobertura multilingüe real en siete idiomas europeos y una licencia permisiva poco habitual en el nicho de clasificación ESG, donde predominan modelos propietarios o con restricciones de uso. Existe además una variante mayor, `permissive-models/multilingual-esg-classification-base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, fine-tune de jhu-clsp/mmBERT-small) |
| Parametros totales | 140.643.076 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, ja (japonés solo con datos sintéticos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT orientado a texto multilingüe. La tarea es de clasificación de secuencia con cuatro etiquetas de salida (environmental, social, governance, none). El repositorio ocupa 1,2 GB e incluye pesos en safetensors y ONNX, lo que facilita el despliegue tanto en pipelines de transformers como en entornos de inferencia optimizados.

Los datos de entrenamiento y evaluación proceden de comunicados de empresas y noticias financieras en siete idiomas. Las etiquetas del conjunto de test se definen como aquellas en las que coinciden dos modelos open-weight, y los documentos de test son retenidos de la misma fuente que los de entrenamiento. El japonés se entrena únicamente con frases sintéticas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de una tarea de clasificación supervisada, no se espera un ajuste por preferencias.

## Capacidades

- Clasificación de una frase en uno de cuatro pilares ESG: environmental, social, governance o none.
- Determinación del tema principal de la frase, independientemente del sector de la empresa.
- Cobertura multilingüe con texto real de entrenamiento en inglés, alemán, francés, español, italiano, portugués y neerlandés.
- Soporte de japonés limitado a frases sintéticas de entrenamiento, sin conjunto de test.
- Salida de etiqueta única por secuencia (clasificación, no generación).
- Compatibilidad con Text Embeddings Inference y endpoints declarada en los tags del repositorio.
- No dispone de tool calling, razonamiento multi-paso, visión ni modo de pensamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Clasificación de comunicados de prensa corporativos: el modelo procesa cada frase de un comunicado y etiqueta su pilar ESG, permitiendo agregar después el perfil ESG de la empresa por proporción de frases en cada categoría.
- Monitorización de noticias financieras multilingües: al cubrir siete idiomas europeos, un mismo pipeline puede filtrar titulares en alemán, francés o español y detectar menciones ambientales o de gobernanza sin traducir previamente.
- Enriquecimiento de bases de datos de sostenibilidad: clasificación por lotes de frases extraídas de informes y comunicados para poblar campos de pilar ESG en un data warehouse.
- Filtrado previo en due diligence: descarte rápido de frases irrelevantes (etiqueta none) antes de un análisis más profundo con modelos mayores o revisión humana.
- Señalización en herramientas de análisis de inversiones: etiquetado automático de flujos de noticias para alertar sobre cambios de gobernanza (por ejemplo, renovaciones de consejo) o compromisos ambientales.
- Preprocesado para pipelines de RAG o búsqueda: clasificar fragmentos documentales por pilar ESG para permitir búsquedas filtradas por temática en un corpus multilingüe.
- Moderación y triaje en plataformas de información financiera: separar contenido con carga ESG relevante del ruido informativo antes de la revisión editorial.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de evaluacion | Idioma | Accuracy | Macro F1 |
|---|---|---|---|
| Comunicados, etiquetas por consenso de dos modelos (7 idiomas) | multi | 0,9617 | 0,8319 |
| Comunicados, etiquetas por consenso (de) | de | 0,9742 | 0,7819 |
| Comunicados, etiquetas por consenso (en) | en | 0,9764 | 0,8611 |
| Comunicados, etiquetas por consenso (es) | es | 0,9632 | 0,9440 |
| Comunicados, etiquetas por consenso (fr) | fr | 0,9488 | 0,7860 |
| Comunicados, etiquetas por consenso (it) | it | 0,9587 | 0,8559 |
| Comunicados, etiquetas por consenso (nl) | nl | 0,9689 | 0,7673 |
| Comunicados, etiquetas por consenso (pt) | pt | 0,9280 | 0,6561 |
| ESG-EN (frases de informes de sostenibilidad, etiquetadas por personas) | en | 0,6620 | 0,6579 |
| ESG Spanish Events (titulares financieros, etiquetados por una persona) | es | 0,6989 | 0,7028 |

La diferencia entre los conjuntos de etiquetas por consenso de modelos y los conjuntos etiquetados por personas es notable: la accuracy cae de valores superiores al 92 % a alrededor del 66-70 % en datos humanos. Esto sugiere que parte del rendimiento en los conjuntos de consenso refleja el acuerdo con los modelos anotadores más que con el juicio humano.

## Requisitos de hardware

- VRAM estimada para inferencia: con 140,6 millones de parámetros, en fp32 ocupa aproximadamente 0,56 GB de pesos; en fp16 alrededor de 0,28 GB. La VRAM total necesaria es inferior a 1-2 GB incluyendo activaciones y overhead.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 está sobredimensionada para este modelo. Es viable en GPUs de consumo modestas (GTX 1650, RTX 3060) e incluso en CPU.
- Cabe holgadamente en cualquier GPU de consumo; el cuello de botella será el throughput, no la memoria.
- Opciones de despliegue: transformers, Text Embeddings Inference (declarado en los tags), ONNX Runtime para los pesos ONNX, y servidores de inferencia compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| multilingual-esg-classification-small | 140,6 M | no disponible | 8 (7 con datos reales) | Apache-2.0 | Clasificación ESG de 4 clases, pesos safetensors y ONNX |
| multilingual-esg-classification-base | no disponible | no disponible | no disponible | no disponible | Variante mayor del mismo autor, citada en la model card |
| jhu-clsp/mmBERT-small | no disponible | no disponible | multilingüe | no disponible | Modelo base sin afinado para ESG |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- El modelo clasifica el tema principal de una frase, no el comportamiento ESG real de la empresa ni su sector; no debe interpretarse como una evaluación de sostenibilidad.
- Los conjuntos de test de mayor rendimiento usan etiquetas por consenso de dos modelos, no juicio humano; en conjuntos etiquetados por personas la accuracy baja al 66-70 %, lo que indica riesgo de sobreajuste a los anotadores automáticos.
- Los documentos de test proceden de la misma fuente que los de entrenamiento, lo que puede inflar las métricas respecto a datos completamente nuevos.
- El japonés solo se entrena con frases sintéticas y no tiene conjunto de test; su calidad real es incierta.
- El rendimiento en portugués es el más bajo de los idiomas europeos (Macro F1 de 0,6561 en el conjunto de consenso).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en frases ambiguas o con múltiples temas ESG.
- No se documentan sesgos específicos ni la composición del dataset de entrenamiento, lo que dificulta auditar posibles sesgos sectoriales o geográficos.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el autor incluye un descargo de responsabilidad en la model card que conviene revisar antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/permissive-models/multilingual-esg-classification-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante mayor: https://huggingface.co/permissive-models/multilingual-esg-classification-base
- Conjunto ESG-EN: https://huggingface.co/datasets/nowzero/ESG-EN
- Conjunto ESG Spanish Events: https://huggingface.co/datasets/DReggio/esg-spanish-events
