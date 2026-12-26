# tahadhiab/hasm-decide-mobile

## Resumen
hasm-decide-mobile es un modelo de decisión y clasificación calibrada presentado como un "paquete móvil" independiente de unos 137 millones de parámetros, vinculado al proyecto Hasm_decide del autor tahadhiab. Se deriva del modelo de embeddings multilingüe silma-ai/silma-embedding-matryoshka-v0.1 mediante ajuste con LoRA (r=16 sobre query/key/value), lo que indica que parte de una pila de embeddings/encoder reutilizada para una tarea concreta de decisión con salida probabilística.

El modelo está orientado a textos en árabe (con especial atención a variantes yemeníes según las etiquetas de la model card) e inglés, y su rasgo diferencial es la ingeniería de calibración: el autor reporta métricas de ECE (0,0198), FAR (0,0333) y tasa de flip (0,0000) sobre un conjunto de 300 muestras árabes, junto con una "puerta de paridad" de cuantización que rechaza explícitamente la variante ONNX INT8 dinámica por degradar la calibración y la precisión.

Se encuentra en estado de borrador privado (v0.3) con 0 descargas registradas en el momento de la consulta, por lo que es relevante más como referencia de metodología de exportación ONNX con control de calibración que como componente listo para producción. El artefacto publicado es ONNX en FP32; no se publica el binario INT8 rechazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de un modelo de embeddings (silma-ai/silma-embedding-matryoshka-v0.1) con adaptadores LoRA (r=16 en query/key/value) |
| Parametros totales | ~137 millones (citado en la model card como "~137M mobile decision pack") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX FP32 (publicado); ONNX INT8 dinámico evaluado y rechazado por la puerta de paridad; FP16 y INT8 estático calibrado previstos para v0.3.1 |
| Idiomas soportados | Árabe (ar, con etiqueta específica "yemeni") e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La model card describe un ajuste comparativo entre dos configuraciones: LoRA con rango 16 aplicado a los módulos query/key/value, que obtuvo un `dev_composite` de 0,9723, frente a un ajuste "head-only" que obtuvo 0,8348. El modelo ganador reconstruye un paquete independiente de ~137M parámetros sobre el modelo base silma-ai/silma-embedding-matryoshka-v0.1, un modelo de embeddings multilingüe con capacidad de truncamiento tipo Matryoshka, lo que abre la puerta a reducir dimensionalidad en despliegue móvil aunque no se detalla la dimensión efectiva usada.

El entrenamiento se evalúa sobre el conjunto `hasm_eval_ar_v01.jsonl` (n=300), centrado en árabe, con partición de desarrollo para la selección. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni hiperparámetros de optimización. La innovación destacable no está en la arquitectura sino en el control de exportación: una puerta de paridad que exige que la conversión a ONNX reproduzca la salida FP32 de PyTorch (diferencia máxima de probabilidad 6e-6, sin flips en 300 muestras) y que bloquea la publicación de binarios cuantizados que degraden ECE o la precisión.

## Capacidades
- Tarea principal de decisión/clasificación con puntuación probabilística calibrada (tres o más categorías según se deduce de Macro-F1 y FAR reportados; el número exacto de clases no está disponible).
- Calibración de probabilidades verificada: ECE de 0,0198 en el conjunto de evaluación árabe, útil para umbrales de confianza.
- Rechazo de falsos positivos controlado: FAR de 0,0333 en n=300.
- Estabilidad numerica en la exportacion: tasa de flip 0,0000 y error maximo de 6e-6 entre ONNX FP32 y PyTorch FP32.
- Multilingüe limitado a árabe (con foco yemení) e inglés.
- No consta soporte de tool calling, function calling, razonamiento multi-paso ni modo "thinking".
- No consta capacidad de generación de texto libre ni de visión o audio: el pipeline y la naturaleza de embeddings indican un modelo de clasificación/puntuación, no un generador.

## Casos de uso
- Enrutado de peticiones en atención al cliente árabe: usar la probabilidad calibrada del modelo como umbral para decidir si una consulta se responde automáticamente o se escala a un agente humano, aprovechando el ECE de 0,0198 para fijar el umbral con riesgo controlado.
- Filtrado de contenido en dialectos yemeníes árabes: clasificar publicaciones antes de su publicación en una plataforma comunitaria, usando el FAR de 0,0333 como garantía de baja tasa de bloqueo erróneo.
- Bandeja de entrada de peticiones administrativas: clasificar solicitudes escritas en árabe e inglés y enrutarlas a la cola correcta en un sistema de gestión interna.
- Triaje en aplicaciones de salud pública sobre móvil: despliegue ONNX de ~137M parámetros en Android/iOS para clasificar síntomas o mensajes entrantes sin conexión a red.
- Detección de intención en asistentes de voz en árabe: sustituir un clasificador de intenciones entrenado ad hoc por esta cabeza calibrada y usar la confianza para decidir si se activa el ASR completo.
- Control de calidad en pipelines de moderación: ejecutar el modelo como pre-filtro en el borde (edge) y solo enviar al servidor los casos en la banda de probabilidad intermedia, reduciendo coste de inferencia.
- Auditoría de paridad en despliegues heterogéneos: usar el informe ONNX FP32 vs PyTorch FP32 como plantilla de verificación en un pipeline de CI que compare salidas numéricas antes de promocionar un artefacto a producción.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / condicion |
|---|---|---|
| dev_composite (LoRA r=16, q/k/v) | 0,9723 | Desarrollo |
| dev_composite (head-only) | 0,8348 | Desarrollo |
| Accuracy | 0,8967 | hasm_eval_ar_v01.jsonl, n=300, ONNX FP32 |
| Macro-F1 | 0,8767 | hasm_eval_ar_v01.jsonl, n=300, ONNX FP32 |
| ECE | 0,0198 | hasm_eval_ar_v01.jsonl, n=300, ONNX FP32 |
| FAR | 0,0333 | hasm_eval_ar_v01.jsonl, n=300, ONNX FP32 |
| Flip rate (ONNX FP32 vs PyTorch FP32) | 0,0000 (0/300) | n=300 |
| Max prob diff (ONNX FP32 vs PyTorch FP32) | 6e-6 | n=300 |
| ONNX Dynamic INT8 vs ONNX FP32 | Rechazado: flip_rate 0,3500, ECE 0,2131, acc 0,6300 | n=300 |

No hay comparación publicada con modelos de terceros en la información disponible.

## Requisitos de hardware
- Modelo de ~137M parámetros: en FP32 ocupa aproximadamente 0,55 GB solo en pesos; el repositorio declara 0,6 GB totales, coherente con el artefacto ONNX FP32.
- En FP16 el espacio de pesos bajaría a unos 0,27 GB y en INT8 a unos 0,14 GB, aunque solo la variante FP32 está publicada y avalada por la puerta de paridad.
- Cabe en cualquier GPU consumer con más de 1 GB de VRAM (GTX 1650 4 GB, RTX 3060, RTX 4090) con enorme margen; en la práctica es un modelo de CPU/móvil.
- Recomendado para despliegue en CPU con ONNX Runtime, tanto en servidores ligeros como en dispositivos Android/iOS y Raspberry Pi; GPU no necesaria.
- Opciones de despliegue: ONNX Runtime (formato publicado). vLLM, TGI, llama.cpp y Ollama no aplican, ya que es un modelo de clasificación/embeddings en ONNX, no un generador con decodificación de tokens.
- No se publican cifras de latencia ni throughput. Por tamaño (137M, ONNX FP32), la inferencia por muestra en CPU moderna debería situarse en el orden de decenas de milisegundos, pero es una estimación no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahadhiab/hasm-decide-mobile | ~137M | No disponible | Decisión/clasificación calibrada (ar, en) | Apache 2.0 | ONNX FP32 en Hugging Face; 0 descargas |
| silma-ai/silma-embedding-matryoshka-v0.1 | No disponible | No disponible | Embeddings multilingües (Matryoshka) | No disponible | Modelo base en Hugging Face |
| Clasificadores de intención árabes basados en BERT (p. ej. familias CAMeLBERT/AraBERT) | ~110M-135M | 512 tokens típicamente | Clasificación de texto en árabe | Variable (MIT/Apache según variante) | Amplia disponibilidad |
| Modelos de moderación multilingües tipo encoder pequeños | 100M-300M | Variable | Clasificación de contenido | Variable | Disponible |

La comparación cuantitativa de rendimiento con alternativas no está disponible: el autor solo reporta métricas internas sobre su propio conjunto de evaluación árabe, no resultados de benchmarks públicos (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo).

## Limitaciones y advertencias
- Estado "Private Draft" (v0.3): el propio autor lo etiqueta como borrador sujeto a puerta de paridad, con 0 descargas y actualización reciente; no debe tratarse como versión estable.
- La evaluación se limita a 300 muestras en árabe (`hasm_eval_ar_v01.jsonl`); la generalización a otros dominios, longitudes o al inglés no está medida, pese a declarar soporte de inglés.
- El sesgo hacia árabe yemení puede traducirse en menor rendimiento en otras variantes del árabe (magrebí, egipcio, golfo) o en árabe estándar moderno; no hay datos desagregados por dialecto.
- La cuantización INT8 dinámica está explícitamente rechazada (ECE 0,2131, accuracy 0,6300, flip rate 0,3500): no usar ese binario aunque circule, y no asumir que una cuantización posterior mantendrá la calibración sin revalidar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí riesgo de clasificación errónea silenciosa: la salida es una probabilidad, y la calibración medida puede degradarse fuera de la distribución de evaluación.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo base silma-ai/silma-embedding-matryoshka-v0.1 debe verificarse por separado, ya que su licencia no figura en la información disponible.
- La model card no documenta el número de clases, el esquema de etiquetas ni el formato exacto de entrada/salida ONNX, lo que impide integrarlo sin inspeccionar el artefacto.
- No hay datos de latencia, throughput ni consumo energético en dispositivo móvil, pese a la orientación "mobile" del paquete.

## Enlaces
- Hugging Face: https://huggingface.co/tahadhiab/hasm-decide-mobile
- Repositorio del proyecto Hasm_decide: https://github.com/tahadeab-ai/Hasm_decide
- Modelo base: https://huggingface.co/silma-ai/silma-embedding-matryoshka-v0.1
- Badge de descargas (API de Hugging Face): https://huggingface.co/api/models/tahadhiab/hasm-decide-mobile
