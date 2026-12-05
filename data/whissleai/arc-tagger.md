# WhissleAI/arc-tagger

## Resumen

arc-tagger es un modelo de etiquetado de tokens (token classification) desarrollado por WhissleAI, diseñado para operar sobre flujos de reconocimiento automático del habla (ASR) en tiempo real. A diferencia de un modelo generativo, se trata de un cabezal de clasificación que asigna etiquetas a cada token de una transcripción, cubriendo tareas como reconocimiento de entidades nombradas (NER), detección y redacción de información personal identificable (PII), clasificación de intención e identificación de actos de diálogo (dialogue acts). Su orientación a *streaming* lo hace adecuado para pipelines de voz en producción donde la latencia importa.

Con 11,3 millones de parámetros, el modelo es deliberadamente compacto: está pensado para ejecutarse junto a un sistema ASR sin añadir coste computacional significativo. Se distribuye en formatos PyTorch, ONNX y safetensors, lo que facilita su despliegue tanto en servidores como en entornos con aceleración específica vía ONNX Runtime.

Es relevante ahora porque combina en un único cabezal varias tareas de post-procesado de voz que habitualmente requieren modelos separados (NER, PII, intent, dialogue act), y porque su licencia CC-BY-NC-4.0 y su acceso restringido (gated) condicionan su uso a escenarios de investigación y evaluación no comercial. El modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para token classification (detalle de capas y dimensiones no disponible) |
| Parametros totales | 11.333.175 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch, ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 (uso no comercial) |
| Formato de pesos | pytorch, onnx, safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su naturaleza de modelo de clasificacion de tokens basado en transformer. El tamano (11,3 M de parametros) sugiere un encoder compacto, probablemente derivado de un modelo tipo BERT pequeno o de una arquitectura propia optimizada para inferencia de baja latencia. La presencia de pesos en ONNX apunta a un diseno orientado al despliegue en produccion con *streaming*, donde el modelo procesa fragmentos incrementales de transcripcion ASR.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco se documenta el esquema exacto de etiquetas ni el vocabulario BIO/BILOU empleado.

## Capacidades

- Etiquetado de tokens sobre transcripciones ASR: asignacion de etiquetas a nivel de token para NER, PII, intencion y actos de dialogo.
- Deteccion y redaccion de PII: identificacion de informacion personal identificable para su enmascaramiento o eliminacion en flujos de voz.
- Reconocimiento de entidades nombradas (NER): extraccion de entidades en texto transcrito.
- Clasificacion de intencion (intent): asignacion de intencion a nivel de utterance o secuencia.
- Identificacion de actos de dialogo (dialogue-act): etiquetado de la funcion comunicativa de cada turno.
- Procesamiento en streaming: disenado para operar sobre flujos ASR incrementales.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio nativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Redaccion de PII en centros de contacto: el modelo etiqueta entidades sensibles (nombres, telefonos, direcciones) en la transcripcion ASR en tiempo real para que un modulo posterior las enmascare antes de almacenar la conversacion.
- Enrutamiento de llamadas por intencion: a partir de la transcripcion parcial, el cabezal de intent permite dirigir la llamada al agente o cola adecuada sin esperar al final del turno.
- Analitica de dialogo en post-llamada: el etiquetado de dialogue acts permite segmentar conversaciones y medir estructura de interaccion (pregunta, respuesta, objecion) en lotes.
- Extraccion de entidades para CRM: el NER sobre transcripciones alimenta campos estructurados (producto, ubicacion, fecha) en el sistema de registro.
- Cumplimiento y auditoria: la deteccion sistematica de PII en flujos de voz ayuda a verificar politicas de privacidad y retencion de datos.
- Investigacion en procesamiento de habla: su tamano reducido y su salida a nivel de token lo hacen util como componente evaluable en estudios de ASR con post-procesado conjunto.
- Preprocesado para asistentes de voz: combinado con un ASR, permite construir un pipeline de comprension de lenguaje hablado ligero para comandos y consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 dado el tamano del modelo (11,3 M de parametros); en FP16 o INT8 el consumo es marginal.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (formato ONNX incluido), y servidores de inferencia compatibles con token-classification; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera latencia de milisegundos por fragmento en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| WhissleAI/arc-tagger | 11,3 M | no disponible | Token classification multi-tarea (NER, PII, intent, dialogue act) | cc-by-nc-4.0 | Gated |
| Modelos NER genericos tipo BERT-base (p. ej. dslim/bert-base-NER) | ~110 M | 512 tokens | NER | MIT / Apache-2.0 | Abierto |
| Modelos de redaccion PII especializados (p. ej. openai/privacy-filter) | no disponible | no disponible | Deteccion de PII | no disponible | no disponible |
| Modelos de dialogue act (p. ej. roberta-base variantes) | ~125 M | 512 tokens | Clasificacion de actos de dialogo | MIT | Abierto |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo en benchmarks publicos, por lo que la eleccion frente a alternativas debe basarse en la cobertura de tareas y en las restricciones de licencia.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Solo ingles: no soporta otros idiomas segun la model card.
- Dependencia del ASR: la calidad del etiquetado esta condicionada por los errores de transcripcion del sistema ASR subyacente.
- Riesgo de alucinacion y falsos positivos/negativos en la deteccion de PII, con implicaciones de privacidad si se usa como unica capa de redaccion.
- No se documentan sesgos conocidos ni evaluaciones de robustez por dominio o acento.
- No se especifican la longitud de contexto ni el esquema de etiquetas, lo que dificulta la integracion sin inspeccion previa del modelo.
- Para produccion, conviene validar el modelo en el dominio concreto (call center, asistente, etc.) y combinarlo con reglas deterministas para PII critica.

## Enlaces

- Hugging Face: https://huggingface.co/WhissleAI/arc-tagger
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
