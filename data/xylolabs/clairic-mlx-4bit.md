# Xylolabs/clairic-MLX-4bit

## Resumen

Clairic MLX 4-bit es una conversión cuantizada a 4 bits en formato MLX del modelo Cloudflare/clairic, un modelo multimodal de 27B parámetros desarrollado por Cloudflare. El modelo original convierte un estado (texto o JSON) junto con un esquema de campos tipados en respuestas estructuradas, y está especializado en extracción de información, estimación numérica y predicción de series temporales. Esta versión, publicada por Xylolabs, está pensada para ejecutarse en hardware Apple Silicon mediante la librería mlx-lm.

La conversión elimina la torre de visión y la cabeza de scoring del modelo original, por lo que se trata de un modelo únicamente de texto. Los pesos ocupan 17,9 GB en el repositorio y el modelo cuenta con 26.895.993.856 parámetros totales según los safetensors. La arquitectura subyacente es la de Qwen3.8-27B, sobre la que Cloudflare construyó Clairic.

La relevancia de esta ficha radica en que permite ejecutar localmente en un Mac un modelo de 27B especializado en extracción estructurada con una pérdida de fidelidad moderada respecto al modelo BF16 de referencia: la divergencia KL media frente al modelo de texto en BF16 es de 0,0121 en WikiText-2 y de 0,0792 en datos de chat, con una concordancia top-1 del 94,8 % y del 91,5 % respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B) |
| Parametros totales | 26.895.993.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixta (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

El modelo base Clairic se construye sobre Qwen3.8-27B, un transformer denso de 27B parámetros. Cloudflare lo especializa para una tarea concreta: dado un estado de entrada (texto libre o JSON), imágenes opcionales y un mapa de nombres de campo con sus especificaciones de tipo, el modelo devuelve valores tipados (texto, números, fechas, listas, nulos), estimaciones con cuantiles y rutas de predicción. El modelo original incorpora además una cabeza de scoring que reporta confianza de extracción y probabilidad de nulo, así como información de truncamiento de entrada y uso de tokens. En la conversión MLX se eliminan tanto la torre de visión como esa cabeza de scoring, de modo que el resultado es un modelo de texto sin capacidades multimodales ni de puntuación.

El entrenamiento original de Clairic no está detallado en la información disponible: no se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión de Xylolabs aplica cuantización de 4 bits mixta sobre los pesos BF16 del modelo de texto, con verificación de fidelidad mediante divergencia KL y concordancia top-1 frente al modelo BF16 a 512 tokens de contexto. Según las notas del autor, los pesos de 4 bits se reemplazaron el 2026-12-02, mejorando la KL en WikiText-2 de 0,0306 a 0,0121 y en chat de 0,1298 a 0,0792.

## Capacidades

- Generación de texto y razonamiento sobre estados de entrada en texto o JSON.
- Extracción estructurada de campos tipados: texto, números con decimales, fechas, listas y valores nulos.
- Estimación numérica con cuantiles opcionales para valores inciertos.
- Predicción de series temporales con horizonte e intervalo configurables.
- Soporte de esquemas con instrucciones por campo y restricciones de tipo.
- En el modelo original: entrada de imágenes (PIL o base64) para extracción sobre documentos; esta capacidad no está presente en la conversión MLX.
- En el modelo original: scoring de confianza de extracción y probabilidad de nulo; eliminado en la conversión MLX.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas: se pasa el texto de la factura como estado y un esquema con campos como proveedor, total, fecha e ítems; el modelo devuelve valores tipados listos para insertar en una base de datos. Adecuado por su especialización en extracción con esquemas y su soporte de tipos numéricos y de fecha.
- Procesamiento de recibos y documentos financieros: en la versión original se pueden adjuntar imágenes del recibo; en la conversión MLX se usaría el texto extraído por OCR como estado de entrada, con campos de comercio y total.
- Relleno de formularios estructurados a partir de texto libre: dado un correo o nota y un esquema de campos, el modelo genera los valores correspondientes, útil para automatizar la entrada de datos en sistemas internos.
- Estimación de magnitudes con incertidumbre: declarando un rango para un campo numérico, el modelo devuelve estimaciones con cuantiles, aplicable a presupuestos aproximados o previsiones de demanda.
- Predicción de series temporales: con un estado que describe la serie y un horizonte e intervalo, el modelo genera rutas de predicción, útil para planificación de inventario o previsión de ventas.
- Ejecución local en Apple Silicon para prototipado: gracias al formato MLX y a los 17,9 GB de pesos, se puede desplegar en un Mac con memoria unificada suficiente para pruebas de extracción sin depender de la nube.
- Automatización de pipelines de datos semiestructurados: integrado en un script de Python con mlx-lm, el modelo puede procesar lotes de documentos y normalizar la salida a JSON tipado para su carga en un almacén de datos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las métricas de fidelidad de la cuantización frente al modelo BF16 de texto, a 512 tokens de contexto:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit mixta | 17,83 GB | 0,012139 | 94,765 % | 0,079188 | 91,510 % | 0,028625 | 94,412 % |
| MLX 8-bit | 28,58 GB | 0,001003 | 98,230 % | 0,009460 | 97,858 % | 0,001054 | 98,451 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos de 4 bits ocupan 17,83 GB, por lo que se necesita al menos esa cantidad más el espacio para el contexto y las activaciones; en la práctica, un Mac con 24 GB o más de memoria unificada es el mínimo razonable, y 32 GB o más ofrece margen.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (series M1/M2/M3/M4 Pro, Max y Ultra). El formato MLX no está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no aplica a GPU dedicadas convencionales por el formato MLX.
- Opciones de despliegue: mlx-lm 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-4bit | 26,9B | no disponible | MLX 4-bit | Apache 2.0 | Solo texto; sin torre de visión ni scoring |
| Xylolabs/clairic-MLX-8bit | 26,9B | no disponible | MLX 8-bit | Apache 2.0 | Mayor fidelidad (KL 0,0010 en WikiText-2), 28,58 GB |
| Cloudflare/clairic | 27B | no disponible | PyTorch/Transformers | Apache 2.0 | Modelo original multimodal con visión y scoring |
| Cloudflare/clairic-flash | no disponible | no disponible | no disponible | no disponible | Otro modelo de la familia Clairic |

## Limitaciones y advertencias

- La conversión elimina la torre de visión y la cabeza de scoring: no procesa imágenes ni devuelve confianza de extracción ni probabilidad de nulo.
- Es un modelo de solo texto; para documentos escaneados hay que aplicar OCR antes de la inferencia.
- La cuantización a 4 bits introduce degradación medible: KL de 0,0792 en datos de chat y concordancia top-1 del 91,5 %, inferior a la variante 8-bit.
- No se especifican los idiomas soportados; se desconoce el comportamiento en castellano y en otros idiomas distintos del inglés.
- No se dispone de la longitud de contexto, lo que limita la planificación para documentos largos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en campos numéricos y fechas sin validación posterior.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar el fichero NOTICE, que registra la revisión de origen y los cambios de pesos.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es portable a servidores con GPU NVIDIA sin reconversión.
- El modelo está especializado en extracción y estimación; su uso como chat general o generación creativa no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Modelo Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/clairic-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clairic-MLX-4bit/blob/main/LICENSE
