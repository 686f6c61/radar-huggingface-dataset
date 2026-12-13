# shreyakommuri/sys1-extract-qwen3.5-4b-v3

## Resumen

sys1-extract-qwen3.5-4b-v3 es un ajuste fino mediante LoRA (fusionado en los pesos finales) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario shreyakommuri. Su proposito es especializar al modelo base en una tarea concreta: la extraccion de JSON guiado por esquema (schema-guided JSON extraction) a partir de textos largos como correos electronicos, facturas y extractos bancarios procesados por OCR, o transcripciones de llamadas.

El modelo conserva la arquitectura y el tamano del Qwen3.5-4B original, con 4.539.265.536 parametros segun los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa aproximadamente 9,3 GB, lo que es coherente con pesos en precision completa o media para un modelo de este tamano.

Su relevancia radica en que aborda un caso de uso muy frecuente en produccion (convertir texto no estructurado en datos estructurados validables) mediante un modelo pequeno que puede desplegarse con vLLM igual que el modelo base. El autor recomienda desactivar el modo de razonamiento (thinking) y emplear decodificacion JSON guiada, lo que sugiere un diseno orientado a baja latencia y salida determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, familia qwen3_5) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, por lo que hereda su arquitectura transformer y su tokenizador. Sobre esa base se aplico un ajuste fino con LoRA orientado a la extraccion de JSON guiado por esquema, y los adaptadores se fusionaron en los pesos finales, de modo que el resultado se carga como un modelo unico sin necesidad de gestionar adaptadores separados.

Segun la model card, el entrenamiento se realizo exclusivamente con datos sinteticos, cubriendo dominios como correos electronicos, facturas y extractos bancarios con OCR y transcripciones de llamadas. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. La innovacion principal no reside en la arquitectura sino en la especializacion: el modelo esta pensado para funcionar con decodificacion JSON guiada (guided JSON decoding) y con el modo de razonamiento desactivado, lo que reduce la latencia y evita divagaciones en la salida.

## Capacidades

- Extraccion de JSON guiado por esquema a partir de texto libre largo.
- Procesamiento de correos electronicos, facturas y extractos bancarios con OCR y transcripciones de llamadas.
- Generacion de salida estructurada compatible con decodificacion JSON guiada.
- Funcionamiento con el modo de razonamiento (thinking) desactivado, orientado a respuestas directas.
- Carga con vLLM de forma equivalente al modelo base.
- Capacidades generales de generacion de texto y comprension lectora heredadas de Qwen3.5-4B (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto OCR de una factura y devuelve un JSON con campos como emisor, CIF, fecha, base imponible, IVA y total, validable contra un esquema fijo.
- Procesamiento de extractos bancarios: convierte lineas de movimientos en una lista estructurada de transacciones (fecha, concepto, importe, saldo) para su ingesta en sistemas contables.
- Clasificacion y extraccion en correos electronicos: identifica entidades y campos relevantes (remitente, pedido, incidencias) en bandejas de entrada automatizadas.
- Analisis de transcripciones de llamadas: extrae acuerdos, datos de contacto y motivos de llamada en formato JSON para CRM.
- Pipelines de automatizacion documental: integrado con vLLM y decodificacion guiada, sirve como paso de normalizacion en flujos ETL donde la salida debe ajustarse a un esquema.
- Prototipado rapido de agentes de extraccion: al ser un modelo de 4B bajo Apache 2.0, permite experimentar en local o en una sola GPU antes de escalar a modelos mayores.
- Generacion de datos sinteticos etiquetados: puede reutilizarse para producir pares texto-JSON en dominios similares a los de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, alrededor de 9 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits, en torno a 5-6 GB; en 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM en produccion; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: si, especialmente con cuantizacion de 8 o 4 bits en tarjetas con 12-24 GB de VRAM.
- Opciones de despliegue: vLLM (recomendado por el autor, igual que el modelo base), llama.cpp/Ollama para entornos locales, TGI como alternativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-qwen3.5-4b-v3 | 4,54 B | no disponible | Extraccion JSON guiada por esquema | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Alternativas especializadas en extraccion JSON de ~4B | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento en documentos reales con ruido, formatos atipicos u OCR de baja calidad puede degradarse.
- Riesgo de alucinacion: aunque la decodificacion JSON guiada restringe el formato, el modelo puede inventar valores si el campo no aparece en el texto.
- Especializado en extraccion: no debe emplearse como modelo generalista de conversacion o razonamiento sin evaluar su degradacion respecto al base.
- Idiomas soportados no documentados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Longitud de contexto no especificada; para textos muy largos hay que verificar el limite real del modelo base.
- Requiere desactivar el modo thinking y usar decodificacion guiada para obtener el comportamiento previsto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo con cero descargas y cero likes en el momento de la ficha: sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreyakommuri/sys1-extract-qwen3.5-4b-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
