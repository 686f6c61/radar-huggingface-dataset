# suaaati/qwen3-0.6b-gst-invoice-header

## Resumen

El modelo `suaaati/qwen3-0.6b-gst-invoice-header` es un ajuste fino mediante LoRA de Qwen/Qwen3-0.6B, desarrollado por el usuario suaaati, orientado a una tarea muy concreta: la extraccion de campos estructurados (JSON) a partir del texto de cabecera de facturas indias con GST (Goods and Services Tax). El modelo recibe entre 80 y 200 palabras de texto escaneado, con posibles errores de OCR y etiquetas mezcladas en hindi e ingles, y devuelve un objeto JSON con los campos `doc_type`, `payment_mode`, `vendor_name`, `gstin`, `invoice_date` y `total_inr`, usando `null` cuando un campo no aparece en el texto.

Se trata de un artefacto de asignacion personal ("home-assignment artefact"), segun declara el propio autor, no de un extractor listo para produccion. Los datos de entrenamiento son 2.600 filas sinteticas generadas de forma artificial, lo que limita severamente su generalizacion a facturas reales. Aun asi, resulta relevante como ejemplo de ajuste fino eficiente de un modelo pequeno (596 millones de parametros) para una tarea de extraccion de informacion con salida JSON estricta, ejecutable en hardware muy modesto.

La arquitectura subyacente es la de Qwen3-0.6B, un transformer denso de la familia Qwen3, con licencia Apache 2.0. El adaptador LoRA se ha fusionado en los pesos base en fp16, y el adaptador original se distribuye por separado en la carpeta `lora_adapter/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) con ajuste fino LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp16; el modelo base admite cuantizaciones habituales de la comunidad) |
| Idiomas soportados | en, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 596 millones de parametros. Sobre el se aplico un ajuste fino con LoRA de rango r=16 y alpha=32 sobre las proyecciones q, k, v, o, gate, up y down. El entrenamiento consistio en 2 epocas sobre 2.600 filas sinteticas, con optimizador de tasa de aprendizaje 2e-4 con decaimiento coseno, precision mixta fp16 y ejecucion en una GPU Colab T4 gratuita. La perdida se calcula unicamente sobre los tokens de la respuesta, no sobre el prompt, lo que es la practica habitual en tareas de extraccion estructurada.

El adaptador resultante se fusiono en los pesos base en fp16 para producir el modelo publicado. La tarea esta formulada como generacion condicionada por un system prompt exacto (definido en `common.py` del repositorio de codigo del autor): el modelo espera ese prompt concreto y produce un unico objeto JSON como salida. No se menciona uso de RLHF, DPO ni decodificacion especulativa; la innovacion tecnica es la propia especializacion de un modelo minusculo para una tarea de extraccion con salida JSON validable.

## Capacidades

- Extraccion de informacion estructurada: genera un objeto JSON con los campos `doc_type`, `payment_mode`, `vendor_name`, `gstin`, `invoice_date` (formato YYYY-MM-DD) y `total_inr` (numerico).
- Manejo de ruido de OCR: entrenado con texto de escaneo que incluye errores tipicos de digitalizacion.
- Texto mixto hindi-ingles: soporta etiquetas y contenido en ambos idiomas dentro de la misma cabecera de factura.
- Valores nulos explicitos: devuelve `null` para campos ausentes en el texto de entrada.
- Generacion de texto conversacional basica, heredada del modelo base Qwen3-0.6B.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Prototipado de pipelines de digitalizacion de facturas: el modelo sirve para validar rapidamente un esquema JSON de extraccion antes de invertir en un extractor de mayor tamano o en un modelo comercial; su reducido tamano permite iterar en local sin coste de GPU.
- Prueba de concepto de OCR + extraccion en entornos con recursos limitados: al caber en GPUs de consumo, permite montar un prototipo completo de lectura de cabeceras de facturas GST en una estacion de trabajo.
- Generacion de datos sinteticos de prueba: dado que el autor entreno con datos sinteticos, el modelo puede usarse como referencia para comparar la calidad de otros generadores de datos de facturas en hindi e ingles.
- Investigacion sobre ajuste fino eficiente: constituye un ejemplo reproducible de LoRA sobre un modelo de 0,6B para extraccion de informacion, util para estudiar el efecto del rango, la tasa de aprendizaje y el enmascaramiento de perdida en tareas JSON.
- Evaluacion de robustez frente a errores de OCR: permite medir como degrada la extraccion cuando el texto de entrada contiene caracteres corruptos o etiquetas mezcladas de idioma.
- Demostracion educativa de formateo JSON estricto: util para ensenar tecnicas de prompting con system prompt fijo y validacion de salida estructurada en modelos pequenos.
- No se recomienda su uso en produccion con facturas reales sin un reentrenamiento con datos reales y una validacion exhaustiva, tal como advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en T4, A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada de los ultimos anos, e incluso en CPU con cuantizacion a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria nativa del repo), text-generation-inference (tag `text-generation-inference` presente), llama.cpp u Ollama mediante conversion a GGUF, y vLLM si se convierte el formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de decenas de milisegundos por peticion en GPU moderna, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suaaati/qwen3-0.6b-gst-invoice-header | 596 M | no disponible | Extraccion JSON de cabeceras GST (en/hi) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible en la informacion | Generacion de texto general | Apache 2.0 | Hugging Face |
| Otros extractores de facturas especializados | no disponible | no disponible | Extraccion de campos de facturas | variable | no disponible |

La comparacion con alternativas especializadas en extraccion de facturas no puede completarse con los datos disponibles; el unico comparable directo documentado es el modelo base Qwen3-0.6B, del que este se diferencia unicamente por el ajuste LoRA para la tarea GST.

## Limitaciones y advertencias

- Artefacto de asignacion: el propio autor declara que es un "home-assignment artefact, not a production extractor"; no debe desplegarse en produccion sin reentrenamiento y validacion.
- Datos sinteticos: los 2.600 ejemplos de entrenamiento son inventados, por lo que la generalizacion a facturas reales es incierta y probablemente pobre.
- Dependencia del system prompt: el modelo espera exactamente el system prompt usado en entrenamiento; variaciones en el prompt pueden degradar la salida.
- Riesgo de alucinacion: al ser un modelo pequeno entrenado con pocos datos, puede inventar valores de `gstin`, fechas o importes cuando el texto de entrada es ambiguo o incompleto.
- Cobertura linguistica limitada: solo se declaran ingles e hindi; no hay soporte documentado de otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo; el dominio esta restringido a documentos fiscales indios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la calidad del modelo no esta garantizada para ello; el autor no ofrece ninguna garantia.
- Sin benchmarks: no hay metricas publicadas de precision, recall o exactitud de campos, lo que impide evaluar su rendimiento de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suaaati/qwen3-0.6b-gst-invoice-header
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
