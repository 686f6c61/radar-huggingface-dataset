# purvanshh/drise-layoutlmv3-cord-funsd

## Resumen

DRISE LayoutLMv3 (CORD + FUNSD) es un modelo de clasificación de tokens derivado de `microsoft/layoutlmv3-base`, ajustado por el autor purvanshh para extraer pares clave-valor en documentos escaneados como recibos, facturas y formularios. El modelo etiqueta cada palabra obtenida por OCR con las categorías BIO `O`, `B-KEY`, `I-KEY`, `B-VALUE` e `I-VALUE`, y forma parte del pipeline DRISE, que lo combina con PaddleOCR y una capa determinista de posprocesamiento (normalización, validación y restricciones entre campos) para producir JSON estructurado.

El modelo es relevante en el nicho de la extracción de información documental porque ofrece una alternativa ligera (125 millones de parámetros, 501 MB en fp32 y 127 MB en ONNX int8) que cabe en CPU y se puede ejecutar sin GPU. La supervisión de KEY proviene de las preguntas de FUNSD y de los tokens `is_key` de CORD, mientras que VALUE se deriva de las respuestas de FUNSD y de las categorías de CORD.

Se trata de un modelo de nicho, con 33 descargas y sin likes en el momento de la consulta, publicado bajo licencia MIT. Su valor principal no está en métricas de token-level F1 aisladas (que el propio autor advierte que no son significativas en el split `katanaml/cord`), sino en su integración dentro de un pipeline con posprocesamiento, donde reduce la tasa de campos alucinados en un 21 % frente a un checkpoint comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LayoutLMv3 (transformer multimodal texto + layout + imagen) |
| Parametros totales | 125.330.821 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 (safetensors) e int8 dinámica (ONNX) |
| Idiomas soportados | principalmente inglés (recibos y formularios); no disponible lista formal |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32, 501 MB) y ONNX (int8, 127 MB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/layoutlmv3-base`, un transformer que combina embeddings de texto, embeddings de posición espacial (bounding boxes normalizadas a 0–1000) y parches de imagen de la página (224×224 píxeles). Sobre esa base se añade una cabeza de clasificación de tokens con cinco etiquetas: `O`, `B-KEY`, `I-KEY`, `B-VALUE` e `I-VALUE`. La entrada máxima es de 512 tokens, con `apply_ocr=False`, por lo que el OCR debe realizarse externamente (PaddleOCR en el pipeline DRISE).

El ajuste fino se realizó sobre los datasets `naver-clova-ix/cord-v2` y `nielsr/funsd`. La supervisión de KEY se extrae de las preguntas de FUNSD y de los tokens `is_key` de CORD; la de VALUE, de las respuestas de FUNSD y de las categorías de CORD. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor advierte que el F1 de validación de 0,8704 reportado durante el entrenamiento arrastra el mismo problema metodológico que el token-level F1 del split `katanaml/cord`: dicho split etiqueta el 99,6 % de los tokens como entidades y carece de etiquetas KEY, por lo que un baseline trivial que marca todo como VALUE obtiene un F1 de 0,996.

## Capacidades

- Etiquetado BIO de palabras OCR en cinco clases (`O`, `B-KEY`, `I-KEY`, `B-VALUE`, `I-VALUE`) para extracción de pares clave-valor.
- Procesamiento conjunto de texto, layout (bounding boxes) e imagen de la página.
- Extracción de campos en recibos, facturas y formularios, con nombres de campo resueltos por la tabla de alias y heurísticas de DRISE.
- Inferencia en CPU mediante ONNX int8 (127 MB), adecuada para despliegues sin GPU.
- Integración con `transformers >= 5` mediante `LayoutLMv3ForTokenClassification` y `LayoutLMv3Processor`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües limitadas: entrenado principalmente en inglés.
- No dispone de visión generativa ni audio; la imagen se usa solo como señal auxiliar de layout.

## Casos de uso

- Digitalización de recibos de gastos: el modelo etiqueta cada palabra del ticket como KEY o VALUE y, junto con el posprocesamiento de DRISE, genera JSON con importes, fechas y comercios para sistemas de contabilidad.
- Procesamiento de formularios administrativos: sobre documentos tipo FUNSD, identifica preguntas (KEY) y respuestas (VALUE) manuscritas o impresas, útil en ventanillas y back office.
- Automatización de cuentas por pagar: aunque las facturas están fuera del dominio principal, el modelo sirve como primer paso de extracción en pipelines que luego validan con reglas cruzadas (importe total frente a líneas, fechas coherentes).
- Extracción en entornos sin GPU: el ONNX int8 de 127 MB permite ejecutar la inferencia en CPU en servidores modestos o en el edge, con latencia compatible con lotes pequeños.
- Preprocesamiento para RAG documental: los pares clave-valor extraídos se indexan como metadatos estructurados que mejoran la recuperación sobre corpus de facturas y recibos.
- Auditoría y control de calidad: la menor tasa de campos alucinados (0,143 frente a 0,180 del checkpoint `jinhybr`) lo hace adecuado en flujos donde un campo inventado es más costoso que un campo omitido.
- Prototipado rápido de pipelines documentales: al ser MIT y ligero, permite experimentar con extracción key-value antes de invertir en modelos mayores o servicios comerciales.

## Benchmarks y rendimiento

Evaluación end-to-end del pipeline DRISE (201 documentos anotados entre facturas, recibos y formularios; test exacto de McNemar por documento):

| Sistema | Field F1 | Exact match | Hallucination |
|---|---:|---:|---:|
| Solo heurísticas de posprocesamiento, sin modelo | 0.576 | 6.0% | 0.168 |
| `jinhybr/OCR-LayoutLMv3-Invoice` + DRISE | 0.625 | 24.9% | 0.180 |
| Este modelo + DRISE | 0.623 | 24.4% | 0.143 |

Comparaciones estadísticas reportadas por el autor: frente a no usar modelo, 37 documentos mejor y 0 peor (p < 1e-10); frente al checkpoint `jinhybr`, sin diferencia significativa en exact match (0 frente a 1 documento, p = 1.0) pero con un 21 % menos de campos alucinados. Anular las bounding boxes no cambia el exact match de forma significativa (p = 1.0).

Token-level F1 en `katanaml/cord` (100 documentos, 2.358 tokens), que el autor advierte que no es una métrica significativa:

| Sistema | Token P | Token R | Token F1 |
|---|---:|---:|---:|
| Baseline: todo VALUE | 0.992 | 1.000 | 0.996 |
| Este modelo, PyTorch fp32 | 0.752 | 1.000 | 0.858 |
| Este modelo, ONNX int8 | 0.745 | 1.000 | 0.854 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para inferencia con batch pequeño; el ONNX int8 requiere alrededor de 127 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante); también A100, H100 o RTX 4090, aunque están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU), y potencialmente vLLM o TGI no aplican por ser un modelo de clasificación de tokens, no generativo.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; el tamaño reducido y la ventana de 512 tokens sugieren latencias de decenas de milisegundos por página en CPU, pero no hay dato verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Field F1 (DRISE) | Hallucination | Licencia |
|---|---:|---:|---:|---:|---|
| DRISE LayoutLMv3 (este) | 125 M | 512 tokens | 0.623 | 0.143 | MIT |
| `jinhybr/OCR-LayoutLMv3-Invoice` | no disponible | no disponible | 0.625 | 0.180 | no disponible |
| Heurísticas sin modelo | no aplica | no aplica | 0.576 | 0.168 | no aplica |

No se dispone en la información proporcionada de comparaciones con otros modelos de extracción documental (por ejemplo, Donut, LiLT o LayoutXLM) más allá de los sistemas evaluados en el pipeline DRISE.

## Limitaciones y advertencias

- Entrenado sobre recibos y formularios, mayoritariamente en inglés; las facturas quedan fuera del dominio principal.
- Ventana única de 512 tokens: los documentos largos se truncan y pierden información.
- Solo etiqueta KEY/VALUE; los nombres de campo provienen de la tabla de alias y heurísticas de DRISE, no del modelo.
- El token-level F1 en `katanaml/cord` no es una métrica válida para este modelo por el desbalance extremo del split y la ausencia de etiquetas KEY.
- Riesgo de alucinación de campos: la tasa medida es de 0,143, inferior a la de alternativas pero no nula.
- No se documentan sesgos específicos ni evaluación de robustez ante dominios distintos de recibos y formularios.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Requiere `transformers >= 5`, lo que puede limitar la compatibilidad con entornos con versiones anteriores.
- El OCR debe realizarse externamente; la calidad de la extracción depende de la calidad del OCR de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/purvanshh/drise-layoutlmv3-cord-funsd
- Repositorio DRISE: https://github.com/purvanshh/DRISE-experiments
- Modelo base: https://huggingface.co/microsoft/layoutlmv3-base
- Dataset CORD: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
- Split de evaluación `katanaml/cord`: https://huggingface.co/datasets/katanaml/cord
- Checkpoint comparado: https://huggingface.co/jinhybr/OCR-LayoutLMv3-Invoice
