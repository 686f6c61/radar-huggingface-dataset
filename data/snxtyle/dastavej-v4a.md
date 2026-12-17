# snxtyle/dastavej-v4a

## Resumen

dastavej-v4a es un adaptador LoRA de tipo PEFT publicado por el usuario snxtyle sobre el modelo base krutrim-ai-labs/Chitrapathak-2, un modelo de visión-lenguaje de la familia Qwen2.5-VL con 3.000 millones de parámetros. Su propósito es convertir páginas escaneadas de documentos administrativos de la India (avisos, licitaciones, listas de festivos, notificaciones de expropiación) en un documento HTML bien formado que preserve la estructura de tabla, incluyendo `rowspan`, `colspan` y tablas anidadas.

El adaptador se publica como un único artefacto autocontenido: no requiere apilar otros adaptadores intermedios, aunque su entrenamiento parte de un adaptador previo interno (`05132`) y no del modelo base sin ajustar. Cubre tres idiomas índicos: guyaratí (gu), maratí (mr) y bengalí (bn). El repositorio ocupa 0,3 GB y contiene 59,9 millones de parámetros entrenables sobre 112 módulos objetivo con rango 32.

Su relevancia es acotada y conviene leerla con honestidad: la propia model card documenta una mejora estructural pequeña (TEDS de 0,5758 a 0,5977 sobre un panel independiente de 50 páginas) y advierte explícitamente de que no resuelve el reconocimiento de caracteres en guyaratí ni las tablas anidadas. Es una pieza de investigación más que un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL 3B (modelo base krutrim-ai-labs/Chitrapathak-2) |
| Parametros totales | No disponible para el adaptador; 59,9 M entrenables (504 tensores, 112 módulos objetivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card advierte de que una página de 2560×3618 consume unos 11,7 k tokens de visión y no cabe en 8192 tokens |
| Tipos de cuantizacion | No disponible (entrenamiento en bf16, pesos del adaptador en fp32, aptos para fusionar) |
| Idiomas soportados | gu (guyaratí), mr (maratí), bn (bengalí) |
| Licencia | krutrim-community-license-agreement-version-1.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), librería peft |

Datos adicionales del adaptador: rango r=32, α=64, dropout 0,05, SHA-256 de `adapter_model.safetensors` igual a `d6dbe531c00c49bb91961adbfc74a85a2de9e3b40435b88ab120e9fee1d13e6b`.

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre un modelo de visión-lenguaje Qwen2.5-VL de 3B, que procesa la imagen de la página y genera directamente la secuencia HTML. La tarea objetivo es `full_html_task_D`: una única página produce un único documento HTML completo, no Markdown ni texto plano. El adaptador se entrenó sobre 274 registros de página completa durante 1 época, con tasa de aprendizaje 2e-6, semilla 3408, `max_side` 1280, precisión bf16 y una sola GPU H100.

La composición del conjunto de entrenamiento combina 180 páginas de replay general (las páginas HTML del adaptador padre, para evitar regresión), 60 páginas de tablas anidadas (generadas y con relleno de huecos) y 34 pares de contraste estructural como negativos duros. En total, 53 registros contienen anidamiento, 138 contienen celdas combinadas y hay 126 familias de topología distintas. El reparto por idioma es mr 103, gu 90, bn 81. La procedencia del adaptador es la cadena Chitrapathak-2 → 05132 → dastavej-v4a, con una similitud coseno de 0,9996 respecto al padre y un cambio de peso relativo de aproximadamente el 2 %.

## Capacidades

- Reconstrucción de páginas escaneadas como HTML completo, con una sola salida por página.
- Preservación de `rowspan` y `colspan` en celdas combinadas.
- Emisión de tablas `<table>` anidadas cuando una celda contiene una tabla interior, aunque con precisión muy baja según la evaluación del autor.
- Reconocimiento de texto en gujaratí, maratí y bengalí sobre documentos impresos con tablas muy regladas y de varias columnas.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con prompt fijo de inferencia: "Reconstruct the document as HTML."
- Capacidad conversacional heredada del modelo base, aunque el adaptador está especializado en la tarea de reconstrucción HTML.
- No dispone de soporte documentado de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Digitalización de avisos oficiales: el modelo recibe el escaneo de un aviso administrativo y devuelve HTML con la tabla de fechas o plazos intacta, lo que permite indexar el contenido en un buscador interno sin perder la relación entre celdas.
- Extracción de licitaciones y contratos públicos: las tablas de partidas y presupuestos con celdas combinadas se reconstruyen con `rowspan`/`colspan`, facilitando la conversión posterior a CSV o JSON mediante un parser HTML.
- Listas de festivos y calendarios administrativos: páginas de una sola tabla con muchas filas se convierten a HTML válido que puede renderizarse o exportarse a PDF sin rediseño manual.
- Notificaciones de expropiación de tierras: documentos con encabezados jerárquicos y tablas de parcelas se transforman en HTML semántico para archivo digital con trazabilidad de la estructura original.
- Pipeline de OCR documental en maratí y bengalí: el adaptador se integra en un flujo de preprocesado que normaliza páginas a 1280 px de lado y ejecuta inferencia con `max_new_tokens` de 8192, generando HTML que después se valida con un parser.
- Evaluación comparativa de topologías de tabla: los 34 pares de contraste estructural del conjunto de entrenamiento permiten construir pruebas de regresión que detecten si el modelo confunde tablas visualmente parecidas pero con topología distinta.
- Prototipado de asistentes de consulta sobre documentos administrativos: combinado con el modelo base conversacional, el HTML generado puede servir como contexto estructurado para responder preguntas sobre plazos y partidas.

## Benchmarks y rendimiento

Evaluación sobre un panel estructural independiente de 50 páginas, nunca visto en entrenamiento, comparando el adaptador con su padre `05132`:

| Metrica | Padre 05132 | dastavej-v4a | Delta |
|---|---:|---:|---:|
| TEDS | 0,5758 | 0,5977 | +0,0219 |
| TEDS-S (estructura) | 0,6486 | 0,6610 | +0,0124 |
| topology F1 | 0,7088 | 0,7264 | +0,0176 |
| text-to-cell assignment | 0,5788 | 0,5981 | +0,0193 |
| table count exact | 0,9400 | 0,9200 | −0,0200 |
| colspan F1 | 0,0786 | 0,0583 | −0,0203 |
| rowspan F1 | 0,0000 | 0,0000 | 0,0000 |
| exact nested placement | 0,0769 | 0,0769 | 0,0000 |
| false nesting (menor es mejor) | 0,0000 | 0,0200 | +0,0200 |

Detalle adicional del panel (n=50): block F1 de 0,9019 y completeness de 0,8921. La model card no publica resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base es de 3B parámetros en bf16, lo que sitúa la inferencia en torno a los 6-8 GB de VRAM antes de contar con las activaciones de visión; el adaptador añade 59,9 M de parámetros entrenables.
- GPU recomendadas: el entrenamiento se realizó en una sola H100. Para inferencia, cualquier GPU con al menos 8-12 GB de VRAM es candidata, aunque no hay cifras publicadas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que se respete la resolución de 1280 px de lado.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `PeftModel` de la librería peft, tal como muestra el ejemplo de la model card. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que a temperatura 0 la familia no es bit-reproducible en serving por lotes (la misma página ha puntuado 34×4 y 32×4), por lo que las diferencias pequeñas no deben interpretarse como reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dastavej-v4a | LoRA de 59,9 M sobre base de 3B | No disponible | OCR + HTML estructural para gu, mr, bn | krutrim-community-license-agreement-version-1.0 | Hugging Face, 0 descargas, 0 likes |
| krutrim-ai-labs/Chitrapathak-2 (base) | 3B (Qwen2.5-VL) | No disponible | Modelo visión-lenguaje para documentos índicos | krutrim-community-license-agreement-version-1.0 | Hugging Face |
| Adaptador padre 05132 | No disponible | No disponible | HTML-SFT previo, 5.132 exposiciones | No disponible | Interno, no publicado |
| Qwen2.5-VL 3B (familia original) | 3B | No disponible | Visión-lenguaje generalista | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks cruzados con alternativas fuera de la comparación con el adaptador padre incluida en la model card.

## Limitaciones y advertencias

- No corrige el reconocimiento de caracteres en guyaratí, que la propia model card señala como el punto más débil de esta familia de modelos.
- No resuelve las tablas anidadas: la métrica de colocación exacta de anidamiento se mantiene en 0,0769 y no mejora respecto al padre.
- `rowspan F1` es 0,0000 tanto en el padre como en el adaptador; las celdas combinadas verticales no se detectan.
- `colspan F1` empeora de 0,0786 a 0,0583 y la tasa de anidamiento falso sube de 0,0000 a 0,0200.
- Regresión en el recuento exacto de tablas: de 0,9400 a 0,9200.
- La evidencia se limita a un panel estructural de 50 páginas y 2 páginas reales verificadas a mano; no es un benchmark de producción.
- La resolución es no monótona: en una página en maratí, 2560 px produjo una rejilla correcta de 25×5 donde 1280 px dio 24×3, mientras que en otra página 1280 px fue correcto (2×8) y 2560 px degradó a 8×11. Hay que barrer resoluciones por tipo de documento.
- El prompt debe ser exactamente "Reconstruct the document as HTML."; instrucciones más largas provocan un desajuste entre entrenamiento e inferencia y alteran la longitud de salida y el número de tablas.
- Páginas de 2560×3618 consumen unos 11,7 k tokens de visión y no caben en un contexto de 8192 tokens; mantener el lado en 1280 px o ampliar el contexto.
- A temperatura 0 la familia no es bit-reproducible en serving por lotes, por lo que no deben leerse como reales las diferencias pequeñas.
- La licencia es la Krutrim Community License Agreement versión 1.0; las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el enlace de licencia.
- Riesgo de alucinación en la reconstrucción de texto no cubierto por la evaluación publicada; no hay datos de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snxtyle/dastavej-v4a
- Modelo base Chitrapathak-2: https://huggingface.co/krutrim-ai-labs/Chitrapathak-2
- Licencia: https://huggingface.co/krutrim-ai-labs/Chitrapathak-2/blob/main/LICENSE.md
