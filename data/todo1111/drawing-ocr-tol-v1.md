# todo1111/drawing-ocr-tol-v1

## Resumen

drawing-ocr-tol-v1 es un sistema de OCR especializado en planos de ingeniería mecánica, desarrollado por el usuario todo1111 y publicado en Hugging Face. No se trata de un único modelo, sino de un pipeline de tres etapas que combina detección de objetos, un modelo de enlace y un modelo de lectura basado en Qwen3.5-2B. Su objetivo concreto es extraer texto con tolerancias dimensionales (por ejemplo, `Φ35 -0.01/-0.03` o `20 +0.02/0`) y tolerancias geométricas de imágenes de planos técnicos, devolviendo cajas delimitadoras, tipo de elemento y el texto leído.

El sistema resuelve un problema específico del sector CAD y manufactura: la lectura automática de cotas con tolerancias, que los OCR genéricos suelen confundir o fragmentar. Para ello, la etapa de detección usa RF-DETR Small en variante OBB (132 MB), la etapa de enlace emplea ConvNeXt-Tiny (111 MB) para unir cajas fragmentadas, y la etapa de lectura utiliza un Qwen3.5-2B afinado (4.4 GB) que procesa recortes en rejillas de 4×4.

El modelo es relevante por su enfoque de dominio muy vertical y por reportar métricas internas notables en tolerancias dimensionales. Sin embargo, se trata de una publicación con cero descargas y cero likes, licencia no declarada explícitamente y entrenamiento exclusivamente sintético, lo que limita su madurez para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 etapas: RF-DETR Small OBB (detección) + ConvNeXt-Tiny (enlace) + Qwen3.5-2B afinado (lectura) |
| Parametros totales | No disponible (el lector es Qwen3.5-2B; detector y enlazador no declaran recuento) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors y .pth/.pt sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (la model card está en japonés y el dominio es técnico; no se declaran idiomas) |
| Licencia | No disponible (la model card indica que los modelos base son Apache-2.0, pero no se declara licencia propia) |
| Formato de pesos | safetensors, .pth (detector), .pt (enlazador) |
| Tamano del repositorio | 4.7 GB |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

El sistema es un pipeline en cascada de tres componentes. La primera etapa es un detector RF-DETR Small en variante OBB (oriented bounding box) que localiza cajas de elementos, tablas y filas de tolerancias de dos niveles; requiere un commit específico de RF-DETR con soporte OBB (PR #921, no fusionado) que el autor fija en `requirements.txt`. La segunda etapa es un clasificador ConvNeXt-Tiny que decide si dos cajas cercanas pertenecen al mismo elemento, permitiendo recomponer cajas partidas por los límites de teselas. La tercera etapa es un Qwen3.5-2B afinado que recibe recortes agrupados en rejillas de 4×4 (16 recortes por llamada) y devuelve tipo y texto de cada elemento; para elementos de tolerancia dimensional (`tol`, `fit`, `limit_dim`) se realiza una relectura ampliada.

El entrenamiento se realizó íntegramente con planos sintéticos generados a partir de piezas de Zero-to-CAD (versión de dibujo v21 para el detector, v23 para el lector). El enlazador se entrenó con aproximadamente 35.000 pares de cajas etiquetadas como misma/diferente, con un tiempo de entrenamiento de alrededor de un minuto. No se documentan número de tokens, composición del dataset, ni fases de RLHF o DPO. La innovación técnica destacable es la estrategia de lectura por rejillas 4×4 y la relectura selectiva de tolerancias, que reduce el número de llamadas al modelo de lenguaje.

## Capacidades

- Detección de elementos en planos de ingeniería mecánica: cotas, tolerancias dimensionales, tolerancias geométricas, datos, tablas, notas, rugosidad, roscas, soldaduras y tratamientos.
- Lectura de texto con tolerancias en formatos como `20 +0.02/0` y `Φ35 -0.01/-0.03`.
- Clasificación de cada elemento en tipos predefinidos (`tol`, `fit`, `limit_dim`, `gdt`, `datum`, `dim`, `dia`, `radius`, `angle`, `chamfer`, `hole`, `thread`, `rough`, `note`, `title`, `bom`, `revision`, `spec_table`, `general_tol`, `view`, `balloon`, entre otros).
- Salida estructurada en JSON con cajas normalizadas (0-1) y texto literal.
- Fusión de cajas fragmentadas mediante modelo de enlace.
- Relectura ampliada específica para tolerancias dimensionales.
- Visualización de cajas detectadas mediante la opción `--viz`.
- No se declaran capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos de planos: procesar lotes de imágenes de planos mecánicos para extraer cotas y tolerancias a JSON estructurado, facilitando su incorporación a sistemas PLM o ERP.
- Control de calidad dimensional automatizado: comparar las tolerancias leídas del plano con las mediciones de inspección para detectar desviaciones antes de fabricar.
- Generación de BOM y tablas de especificaciones: el modelo reconoce tablas (`bom`, `spec_table`, `title`, `revision`) y devuelve su contenido como cadena JSON, útil para poblar bases de datos de componentes.
- Asistencia a ingenieros en revisión de planos: resaltar visualmente con `--viz` las tolerancias dimensionales (rojo), geométricas y datos (azul) y el resto (verde) para revisión humana.
- Extracción de tolerancias geométricas para verificación GD&T: aunque la precisión reportada es del 84,4 %, puede usarse como primer paso con revisión humana en flujos de verificación de tolerancias geométricas.
- Integración en pipelines de fabricación bajo pedido: dado un plano recibido de un cliente, extraer automáticamente cotas y tolerancias para estimar costes o generar órdenes de mecanizado.
- Enriquecimiento de datasets CAD: convertir planos existentes en pares imagen-texto estructurado para entrenar otros modelos o para búsqueda semántica sobre planos.

## Benchmarks y rendimiento

Datos reportados por el autor sobre una evaluación interna de 120 planos con anotación humana:

| Metrica | Resultado |
|---|---|
| Tolerancias dimensionales (144 elementos) | 100 % (144/144) con texto correcto |
| Tolerancias geométricas (64 elementos) | 84,4 % con texto correcto |
| F1 end-to-end en todos los elementos | 89,6 |
| Precisión de texto en todos los elementos | 96,4 |
| F1 de detección | 92,9 |

Advertencias del propio autor: el umbral de enlace (0,9) y la relectura de tolerancias dimensionales se ajustaron sobre esos mismos 120 planos, por lo que el 100 % en tolerancias dimensionales probablemente no se generalice a planos nuevos. La evaluación no se ha publicado de forma independiente ni se compara con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el lector Qwen3.5-2B en bf16 requiere aproximadamente 4,4 GB de pesos más overhead; el detector y el enlazador son ligeros (132 MB y 111 MB). En total, un despliegue con vLLM necesita del orden de 8-12 GB de VRAM para el lector con margen para KV cache.
- GPU recomendadas: A100 para el rendimiento reportado (4-12 s por plano con vLLM). GPUs sin soporte bf16 como la T4 requieren `DTYPE=half bash serve_vllm.sh`.
- GPU de consumo: no se confirma explícitamente, pero por tamaño del lector (2B) cabría en RTX 4090, RTX 3090 o similares con 12-24 GB de VRAM; el autor no lo valida.
- Opciones de despliegue: vLLM 0.32.0 (recomendado, Linux + NVIDIA GPU, puerto 8001) o transformers directamente (Mac, Windows, CPU; aproximadamente 5 veces más lento). Para acelerar el lector Qwen3.5 se sugiere instalar `flash-linear-attention` y `causal-conv1d`.
- Latencia: 4-12 s por plano en A100 con vLLM (detección y enlace ~1 s, lectura con 3-10 llamadas). Con transformers, 20-30 s por plano en A100.
- El detector requiere un commit específico de RF-DETR con soporte OBB (PR #921, no fusionado), fijado en `requirements.txt`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de OCR de planos en la información proporcionada. Se indican alternativas genéricas de la misma categoría, sin comparación cuantitativa:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-ocr-tol-v1 | Pipeline OCR dominio específico | Qwen3.5-2B + RF-DETR + ConvNeXt | No disponible | No disponible | Hugging Face (repo privado según la model card) |
| OCR genéricos multimodales (p. ej. Qwen2.5-VL, InternVL) | VLM generalistas | 2B-72B | 32k-128k | Apache-2.0 / varias | Hugging Face |
| Detectores de texto (p. ej. PaddleOCR, EasyOCR) | OCR clásico | No aplica | No aplica | Apache-2.0 / MIT | Repos públicos |

La comparación cuantitativa con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético (planos generados desde Zero-to-CAD); el rendimiento en planos reales de otras fuentes puede degradarse.
- El 100 % en tolerancias dimensionales se midió sobre los mismos 120 planos usados para ajustar umbrales y relectura; el propio autor advierte que bajará en planos nuevos.
- Tolerancias geométricas con precisión del 84,4 %, insuficiente para uso autónomo sin revisión humana.
- Licencia no declarada explícitamente para el modelo propio; los modelos base son Apache-2.0, pero la licencia del conjunto y de los pesos afinados no se especifica. Riesgo para uso comercial.
- Repositorio descrito como privado en las instrucciones de descarga (`hf auth login`), aunque la ficha indica acceso público; verificar disponibilidad real.
- Dependencia de un commit no fusionado de RF-DETR (PR #921) para el detector OBB, lo que complica la reproducibilidad y el mantenimiento.
- Sin datos publicados sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de planos mecánicos.
- Riesgo de alucinación en la lectura de texto: el lector es un modelo de lenguaje y podría generar texto plausible pero incorrecto en recortes ambiguos; no se documentan medidas de calibración de confianza.
- Rendimiento dependiente de la calidad de la imagen: el pipeline normaliza el lado largo a 2400 px y procesa en teselas de 896 px, por lo que planos de baja resolución o muy densos pueden perder elementos.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/todo1111/drawing-ocr-tol-v1
- RF-DETR (modelo base del detector): https://github.com/roboflow/rf-detr
- PR #921 de RF-DETR (soporte OBB, no fusionado): https://github.com/roboflow/rf-detr/pull/921
- Qwen3.5 (modelo base del lector): no disponible en la información proporcionada
- Zero-to-CAD (generador de planos sintéticos): no disponible en la información proporcionada
- vLLM: https://github.com/vllm-project/vllm
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
