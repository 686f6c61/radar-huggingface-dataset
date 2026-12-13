# StephaneGSL/qwen3-safe-fr-lora

## Resumen

Qwen3-safe-fr-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario StephaneGSL sobre el modelo base Qwen/Qwen3-4B, desarrollado por Alibaba Qwen. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de aproximadamente 33 millones de parametros entrenables (0,814 % del total del modelo base) que se cargan junto a Qwen3-4B para modificar su comportamiento conversacional en frances.

El objetivo declarado del autor es ajustar el modelo para conversaciones cotidianas en frances con respuestas concisas y fundamentadas en el contexto proporcionado, respetando la privacidad y mostrando cautela ante acciones irreversibles. Para ello empleo 240 ejemplos sinteticos auditados generados de forma determinista, un volumen muy reducido que limita el alcance del ajuste a la reproduccion de patrones de plantilla mas que a una mejora general de capacidades.

El interes del adaptador es fundamentalmente metodologico: documenta de forma transparente la configuracion de entrenamiento (LoRA r=16, alpha=32, dropout=0,05, FP16, ROCm 7.14 sobre una AMD Radeon RX 7900 XT) y publica un informe legible por maquina con las metricas. Es un experimento reproducible de bajo coste, no un modelo listo para produccion. La licencia Apache 2.0 y el formato PEFT facilitan su inspeccion y reutilizacion como punto de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | 33.030.144 parametros entrenables en el adaptador (0,814 % del base); el modelo base Qwen3-4B tiene 4.000 millones aprox. |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible; el adaptador se entrena y publica en FP16 |
| Idiomas soportados | frances (fr); el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), libreria PEFT |
| Rango / alpha / dropout LoRA | 16 / 32 / 0,05 |
| Modulos objetivo | proyecciones de atencion y MLP |
| Revision del modelo base | 1cfa9a7208912126459214e8b04321603b3df60c |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only denso de la familia Qwen3, mediante LoRA en precision FP16. Los modulos objetivo son las proyecciones de atencion y de la red MLP, con rango 16, alpha 32 y dropout 0,05, lo que resulta en 33.030.144 parametros entrenables. El entrenamiento se ejecuto durante 1 epoca con 30 pasos de optimizador y un tamano de lote efectivo de 8, sobre una GPU AMD Radeon RX 7900 XT con PyTorch y ROCm 7.14.

El conjunto de datos consiste en 240 ejemplos sinteticos auditados generados de forma determinista, orientados a respuestas concisas, fundamentadas en contexto, respetuosas con la privacidad y cautelosas ante acciones irreversibles. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal. El autor reconoce que el dataset es pequeno y basado en plantillas, por lo que el experimento mide principalmente la asimilacion de patrones objetivo. Las metricas reportadas son una perdida de entrenamiento de 0,8342 y una perdida de evaluacion de 0,2369 sobre 60 ejemplos reservados, con un pico de memoria GPU reservada de 10.542.383.104 bytes (aproximadamente 9,82 GiB). Se publica el checksum SHA-256 del archivo de pesos para verificacion de integridad.

## Capacidades

- Generacion de texto conversacional en frances con respuestas concisas.
- Respuestas fundamentadas en el contexto suministrado (grounding sobre el prompt).
- Comportamiento orientado a privacidad: el ajuste busca evitar la exposicion de datos sensibles en las respuestas.
- Cautela ante acciones irreversibles: el adaptador se entreno para pedir confirmacion antes de ejecutar operaciones destructivas o dificilmente reversibles.
- Capacidades heredadas del modelo base Qwen3-4B: razonamiento, generacion de codigo, matematicas y soporte multilingue, aunque el adaptador solo modula el registro conversacional en frances.
- Soporte de tool calling y function calling: no documentado especificamente para el adaptador; depende de lo que conserve del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en frances para atencion al cliente: el adaptador modula el tono y la concision de las respuestas, adecuado para flujos de soporte de bajo riesgo donde se prioriza claridad y no exposicion de datos personales.
- Prototipado de guardarraíles de privacidad: util como referencia para evaluar como un ajuste ligero sobre Qwen3-4B modifica la tendencia a revelar informacion sensible en conversaciones multi-turno.
- Confirmacion antes de acciones criticas: en asistentes que ejecutan operaciones sobre sistemas (borrado de ficheros, envio de correos, cambios de configuracion), el adaptador se entreno para solicitar validacion previa al usuario.
- Base para experimentos de alineacion de bajo coste: sirve como plantilla reproducible (LoRA r=16, 30 pasos, ROCm) para equipos que quieran iterar sobre Qwen3-4B con recursos limitados.
- Evaluacion de metodologias de dataset sintetico: permite estudiar como 240 ejemplos deterministas afectan a la perdida de evaluacion y a la adherencia a patrones, como caso de estudio de sobreajuste controlado.
- Docencia y formacion tecnica: ejemplo documentado de entrenamiento PEFT sobre hardware AMD con ROCm, util para talleres sobre fine-tuning eficiente.
- Despliegue experimental en entornos de investigacion en frances: combinado con Qwen3-4B cuantizado, puede probarse en estaciones de trabajo con GPU de consumo para validar el comportamiento antes de invertir en datasets mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Perdida de entrenamiento | 0,8342 |
| Perdida de evaluacion (60 ejemplos reservados) | 0,2369 |
| Pico de memoria GPU reservada | 10.542.383.104 bytes (aprox. 9,82 GiB) |
| Pasos de optimizador | 30 |
| Epocas | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas son las de entrenamiento y evaluacion internas del adaptador, que no son comparables con benchmarks de capacidades generales.

## Requisitos de hardware

- VRAM para inferencia: el adaptador anade unos 0,1 GB sobre el modelo base. Qwen3-4B en FP16 requiere aproximadamente 8 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 4 bits (GGUF/AWQ) puede situarse en torno a 3-4 GB, aunque estas cifras no se documentan en la ficha del adaptador.
- GPU recomendadas: el entrenamiento se realizo en una AMD Radeon RX 7900 XT (20 GB de VRAM) con ROCm 7.14; el pico reservado fue de unos 9,82 GiB. Para inferencia, una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubren el modelo base en FP16 con holgura; GPUs de 8-12 GB pueden servir con cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion del modelo base; en FP16 requiere al menos 12-16 GB para margen comodo.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; vLLM y TGI para servir el modelo base fusionado o con adaptadores; llama.cpp y Ollama si se fusiona y convierte a GGUF. El adaptador en si requiere cargarse junto al base mediante la libreria PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-safe-fr-lora | 33 M entrenables sobre Qwen3-4B | no disponible | Apache 2.0 | LoRA de seguridad y concision en frances | Hugging Face, 11 descargas |
| Qwen/Qwen3-4B (base) | 4.000 M aprox. | no disponible en esta ficha | Apache 2.0 | Modelo denso generalista multilingue | Hugging Face, ampliamente distribuido |
| Adaptadores LoRA comunitarios para Qwen3-4B | variable | heredado del base | variable | Ajustes de dominio o idioma | Hugging Face |
| Fine-tunes completos en frances de modelos 3-7B | 3.000-7.000 M | variable | variable | Ajuste completo en frances | Hugging Face |

La comparacion directa con alternativas concretas no esta disponible en la informacion proporcionada. El adaptador se distingue por su transparencia documental y su bajo coste de entrenamiento, no por un rendimiento medido frente a otros modelos.

## Limitaciones y advertencias

- Dataset muy reducido: 240 ejemplos sinteticos generados de forma determinista y basados en plantillas; el autor admite que el experimento mide principalmente la asimilacion de patrones, no una mejora general de seguridad.
- No establece seguridad general: no puede descartar regresiones ni garantizar comportamiento seguro fuera de los patrones entrenados.
- Conocimiento no actualizado: el ajuste no incorpora conocimiento nuevo ni mantiene al dia la informacion del modelo base.
- Riesgo de alucinacion: heredado de Qwen3-4B; el adaptador no lo mitiga de forma verificada.
- Alcance idiomatico limitado: el ajuste esta orientado al frances; el comportamiento en otros idiomas no esta evaluado.
- Evaluacion insuficiente: solo 60 ejemplos reservados y cinco generaciones guardadas como comprobacion tecnica; no hay benchmarks estandar ni evaluacion con usuarios.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantias; conviene auditar el comportamiento antes de cualquier despliegue en produccion.
- Dependencia del modelo base: requiere cargar Qwen3-4B en la revision especificada (1cfa9a7208912126459214e8b04321603b3df60c) para reproducir resultados; cambios en el base pueden alterar el comportamiento.
- Baja adopcion: 11 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/StephaneGSL/qwen3-safe-fr-lora
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Informe de entrenamiento (en el repositorio): training_report.json
- Checksum del adaptador: 4fd22be3258188b2fa9f61353c895d90abb4aa0f6a8852f2798681fda71e49c3 (SHA-256 de adapter_model.safetensors)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
