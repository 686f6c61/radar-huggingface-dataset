# quan186/hoi-thi-ai-2026-vlm-v1

## Resumen

hoi-thi-ai-2026-vlm-v1 es un adaptador LoRA (QLoRA NF4) publicado por el usuario quan186 sobre el modelo base Qwen/Qwen2-VL-2B-Instruct, un modelo vision-language de 2.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador se ha entrenado para tareas de image-text-to-text en el contexto de una competicion de ingenieria de IA (Hoi thi Ky thuat AI 2026), con enfasis en el procesamiento de documentos y facturas en vietnamita e ingles. El repositorio tiene un tamano de 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

El entrenamiento se realizo con QLoRA en cuantizacion NF4, aplicando adaptadores de rango 16 y alpha 32 sobre las capas de atencion y MLP del transformer. Segun la model card, el ajuste consistio en 60 pasos ejecutados localmente en una GPU RTX 4050, un regimen muy corto que sugiere un ajuste ligero orientado a una tarea concreta mas que a una especializacion profunda. Los datos de entrenamiento combinan documentos sinteticos vietnamita-ingles generados por el autor con 60 muestras del dataset InvoiceOCR-Synth de Qazi et al. (CC BY 4.0).

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de adaptador de bajo coste para extraccion de informacion de documentos en un modelo VLM pequeno, con licencia no declarada y sin resultados de benchmarks publicos mas alla de un archivo local-metrics.json referenciado pero no incluido en la informacion disponible. No debe confundirse con un modelo fundacional: es un delta de pesos que requiere el modelo base Qwen2-VL-2B-Instruct para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA NF4) sobre transformer vision-language Qwen2-VL-2B-Instruct |
| Parametros totales | no disponible (adaptador; el modelo base tiene 2.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2-VL-2B-Instruct) |
| Tipos de cuantizacion | NF4 durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Capas adaptadas | atencion del LLM y MLP |
| Pasos de entrenamiento | 60 |
| Hardware de entrenamiento | RTX 4050 (local) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen2-VL-2B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2-VL-2B-Instruct, un transformer multimodal que combina un codificador visual con un decoder de lenguaje de 2.000 millones de parametros. Qwen2-VL emplea atencion con escalado dinamico de resolucion para procesar imagenes de distinto tamano y soporta entrada intercalada de imagen y texto. El adaptador LoRA modifica exclusivamente las proyecciones de atencion y las capas MLP del componente de lenguaje, dejando intacto el codificador visual.

El entrenamiento se realizo con QLoRA en precision NF4, con rango 16 y alpha 32, durante 60 pasos sobre una RTX 4050. Los datos combinan documentos sinteticos vietnamita-ingles creados por el autor, organizados en dos formatos de tarea, y 60 muestras del dataset InvoiceOCR-Synth de Qazi et al. bajo licencia CC BY 4.0. Se reservaron seis muestras de referencia proporcionadas por los organizadores y disenos holdout para evaluacion. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa; el ajuste es un SFT ligero supervisado. La model card menciona que el adaptador se recargo con Transformers/PEFT y se evaluo localmente, con resultados en un archivo local-metrics.json que no se incluye en la informacion disponible.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) sobre el modelo base Qwen2-VL-2B-Instruct.
- Extraccion de informacion estructurada de documentos, con enfasis en facturas y formularios, segun el dataset de entrenamiento.
- Procesamiento bilingue vietnamita-ingles en el dominio de documentos.
- Respuesta a prompts con plantilla que incluye un esquema `{schema}` para la tarea de la Parte 1 de la competicion.
- Capacidades heredadas del modelo base: descripcion de imagenes, respuesta a preguntas visuales y OCR basico, aunque el adaptador solo refuerza el dominio de documentos.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en agente.
- No se documenta modo thinking, audio ni video.

## Casos de uso

- Extraccion de campos de facturas en vietnamita e ingles: el adaptador se entreno con muestras de InvoiceOCR-Synth y documentos sinteticos bilingues, por lo que puede usarse para poblar un esquema JSON a partir de una imagen de factura, siempre que se proporcione el esquema en el prompt.
- Digitalizacion de formularios y albaranes en entornos con documentacion mixta vietnamita-ingles: el modelo base aporta OCR visual y el adaptador refuerza el formato de salida estructurado.
- Prototipado rapido en GPU de consumo: al ser un adaptador de 0,1 GB sobre un VLM de 2.000 millones, puede desplegarse en una RTX 4050 o equivalente para pruebas de concepto de extraccion documental.
- Evaluacion comparativa de tecnicas QLoRA: sirve como referencia de ajuste ligero (60 pasos, rango 16) para experimentos academicos sobre adaptadores de bajo coste en VLMs.
- Clasificacion y enrutado de documentos: el modelo puede etiquetar el tipo de documento o extraer la cabecera antes de derivar a un pipeline especializado, usando el contexto visual del modelo base.
- Base para fine-tuning posterior en un dominio concreto: al ser un adaptador PEFT, puede combinarse o continuar entrenandose con datos propios sin reentrenar el modelo completo.
- Demostracion docente de un pipeline image-text-to-text con PEFT y Transformers, dado el bajo coste de entrenamiento documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un archivo local-metrics.json con puntuaciones y tamano de muestra, pero su contenido no se incluye en los datos proporcionados. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de OCR o extraccion documental comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2-VL-2B-Instruct en FP16 requiere aproximadamente 4-5 GB; en cuantizacion de 4 bits puede bajar a unos 2-3 GB. El adaptador anade un delta minimo (0,1 GB).
- GPU recomendadas: RTX 4050 (usada para el entrenamiento), RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en FP16 y en tarjetas con 4 GB en cuantizacion de 4 bits, aunque la resolucion dinamica de imagen del modelo base incrementa el uso de memoria con imagenes grandes.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador sobre el modelo base), vLLM con soporte de adaptadores LoRA, y llama.cpp/Ollama solo si se dispone de una conversion GGUF del modelo base compatible con vision, que no se documenta en este repositorio.
- Latencia y throughput: no disponibles. El entrenamiento en RTX 4050 durante 60 pasos sugiere un coste de ajuste bajo, pero no se aportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hoi-thi-ai-2026-vlm-v1 (este) | adaptador sobre 2B | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador LoRA especifico para documentos vi/en |
| Qwen/Qwen2-VL-2B-Instruct | 2B | no disponible en la informacion | no disponible en la informacion | Hugging Face, ampliamente usado | Modelo base sin ajuste; capacidades generales de VLM |
| Otros VLM de ~2B (p. ej. variantes de PaliGemma o SmolVLM) | ~2B | no disponible | no disponible | Hugging Face | Alternativas de la misma categoria; no se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido. La licencia del modelo base Qwen2-VL-2B-Instruct debe verificarse por separado.
- Entrenamiento muy corto (60 pasos) y dataset pequeno (documentos sinteticos mas 60 muestras de InvoiceOCR-Synth): alta probabilidad de sobreajuste al formato de la competicion y baja generalizacion a documentos reales.
- Dominio limitado: el adaptador esta orientado a documentos vietnamita-ingles y a un esquema de prompt concreto; su rendimiento fuera de ese formato no esta documentado.
- Riesgo de alucinacion en la extraccion de campos: al ser un VLM de 2B, puede inventar valores numericos o fechas en facturas cuando la imagen es de baja calidad.
- Idiomas: solo se declaran vietnamita e ingles; no hay evidencia de soporte para castellano ni otros idiomas en el adaptador.
- Sin benchmarks publicos: no se puede verificar la calidad frente al modelo base ni frente a alternativas.
- Dependencia del modelo base: el repositorio solo contiene el adaptador; requiere descargar Qwen/Qwen2-VL-2B-Instruct y cargarlo con Transformers/PEFT.
- Advertencia de seguridad: el contenido de la model card es material de referencia del autor y no debe interpretarse como instrucciones de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quan186/hoi-thi-ai-2026-vlm-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Dataset InvoiceOCR-Synth de Qazi et al.: https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Transformers: https://huggingface.co/docs/transformers
