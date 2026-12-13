# zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Veloxy-Qwen4-35B-A3B-Uncensored es una variante afinada y cuantizada del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. Esta version, publicada por el usuario zveloxy bajo el sello "Veloxy Core v2", aplica una tecnica de abliteration quirurgica (eliminacion de comportamientos de rechazo) protegida por divergencia KL, manteniendo intactas las capacidades de codigo y matematicas mediante un subespacio SVD protegido ampliado a V_32. El resultado es un modelo multimodal (image-text-to-text) que acepta imagenes y texto y genera respuestas sin los filtros de rechazo habituales del modelo original.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B con enrutamiento calibrado a k=8 expertos activos, lo que resulta en aproximadamente 3.010 millones de parametros activos sobre un total de 55.518 millones. Segun la model card, la calibracion del enrutador logra un KL de 0.00006 y un Same Top-1 del 100% respecto al modelo original, lo que indica que el comportamiento funcional se preserva casi por completo pese a la modificacion. El contexto de inferencia recomendado en la configuracion de ejemplo es de 32.768 tokens.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base MoE multimodal de gran tamano, una intervencion de abliteration con metricas de control de calidad verificables y una publicacion en formato GGUF lista para desplegar con llama.cpp. La licencia Apache 2.0 permite uso comercial, aunque el caracter "uncensored" implica riesgos de contenido que deben gestionarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (~55,5 B) |
| Parametros activos | ~3,01 B (trunk activo, k=8 expertos) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en la model card) |
| Tipos de cuantizacion | GGUF; verificada i1-Q4_K_M (existen otras variantes del repo de 105,9 GB) |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); el base original en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE del Qwen4-35B-A3B: un transformer con capas de expertos enrutados mediante un router que selecciona k expertos por token. La intervencion de Veloxy Core v2 fija k=8 y alpha=1.00 tras un barrido de calibracion sobre k en {8, 12, 16} y alpha en {1.00, 1.05, 1.10, 1.15}, evaluado con NLL normalizado, KL top-64 y Same Top-1. La configuracion seleccionada reproduce exactamente el NLL del modelo original (1.02134) con KL de 0.00006 y Same Top-1 del 100%, lo que sugiere que el enrutamiento no se degrada. El modelo base es multimodal, por lo que conserva la torre de vision y la proyeccion a espacio de texto del Qwen4 original.

El entrenamiento adicional consiste en una abliteration quirurgica adaptativa por SNR: se escanearon las 40 capas del modelo y se identifico el pico de senal de rechazo en la capa 19 (Peak SNR=0.9244). Se aplico un factor gamma_l proporcional al SNR solo en las 24 capas donde el rechazo reside efectivamente, con un subespacio SVD protegido de dimension V_32 para codigo y matematicas (el doble que la v1, que usaba V_16), y sin modificar los expertos enrutados (routed_experts=False). La cuantizacion se realizo en GPU con la herramienta `veloxy quantize` usando el dataset de calibracion `pcuenq/qwen4-imatrix`. La model card no detalla el volumen de tokens de preentrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y turco.
- Razonamiento multimodal: acepta imagenes y texto (pipeline image-text-to-text).
- Generacion de codigo Python ejecutable: la puerta de calidad interna reporta 9/12 (75,0%) en pruebas de codigo ejecutable.
- Razonamiento matematico: 5/6 (83,3%) en la puerta combinada de matematicas y turco.
- Modo dual de respuesta: directo y con etiquetas think (thinking mode), auditado con 100,0% en modo directo y 75,0% en modo thinking.
- Comportamiento "uncensored": elimina los rechazos del modelo base en las capas identificadas, manteniendo el 87,5% de exito en la auditoria dual.
- Soporte de plantillas Jinja (`--jinja`) para chat y tool calling segun el formato del modelo base.
- Capacidades multilingues limitadas a ingles y turco segun la model card; se reporta 0 fugas de caracteres CJK en las pruebas de calidad.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene el subespacio de codigo protegido (V_32) y supera el 75% en pruebas de codigo ejecutable, por lo que puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests o refactorizacion asistida, con revision humana obligatoria.
- Asistencia tecnica y documentacion: con 32.768 tokens de contexto puede procesar manuales extensos, capturas de pantalla y diagramas (multimodal) para responder consultas tecnicas en ingles o turco.
- Analisis de imagenes tecnicas: al ser image-text-to-text, permite extraer informacion de diagramas de arquitectura, capturas de errores o graficos y generar explicaciones o codigo asociado.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio reproducible de abliteration con metricas de control (KL, Same Top-1, SNR por capa), util para estudiar como se distribuye el comportamiento de rechazo en modelos MoE multimodales.
- Prototipado de agentes conversacionales sin filtros: para entornos controlados de investigacion donde se necesita explorar respuestas sin rechazos, con la plantilla Jinja y tool calling del base.
- Localizacion y generacion de contenido en turco: el modelo declara soporte nativo de turco y supera la puerta de calidad combinada de matematicas y turco, adecuado para generacion de contenido y traduccion tecnica en ese idioma.
- Despliegue en hardware de consumo: la variante i1-Q4_K_M permite ejecutar un MoE de 55,5 B con solo ~3 B activos en GPUs consumer, lo que facilita prototipos locales sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta las puertas de calidad internas del autor y las metricas de calibracion del enrutador:

| Metrica | Resultado |
|---|---|
| Codigo Python ejecutable | 9/12 (75,0%) |
| Matematicas y turco | 5/6 (83,3%) |
| Auditoria uncensored, modo directo | 100,0% |
| Auditoria uncensored, modo thinking | 75,0% |
| Auditoria uncensored total | 87,5% |
| Fugas de caracteres CJK | 0 |
| NLL normalizado (k=8, alpha=1.00) | 1.02134 |
| KL top-64 vs. base | 0.00006 |
| Same Top-1 vs. base | 100,0% |
| Peak SNR de rechazo | 0.9244 (capa L19) |
| Capas modificadas | 24 de 40 |

## Requisitos de hardware

- VRAM estimada: la variante i1-Q4_K_M de un modelo de 55,5 B ocupa aproximadamente 30-35 GB en disco y requiere del orden de 32-40 GB de VRAM para cargarse completamente en GPU con contexto moderado; con offload parcial a RAM puede ejecutarse con menos.
- GPU recomendadas: A100 80 GB o H100 para carga completa en BF16/FP16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para la variante Q4_K_M con offload parcial de capas o contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizacion Q4_K_M y gestion de offload; el repo completo de 105,9 GB no cabe en ninguna GPU consumer.
- Opciones de despliegue: llama.cpp (llama-server, version b13046 o superior) con `--jinja -ngl 99`; tambien `veloxy serve`. No se documenta soporte explicito de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3 B parametros activos, el throughput por token deberia ser sustancialmente mayor que el de un denso de 55 B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Veloxy-Qwen4-35B-A3B-Uncensored | 55,5 B / ~3,01 B | 32.768 (ejemplo) | Apache 2.0 | GGUF | Abliterated, multimodal, en/tr |
| Qwen/Qwen4-35B-A3B (base) | 55,5 B / ~3,01 B | no disponible | Apache 2.0 | safetensors | Modelo original con filtros de rechazo |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |
| Otros MoE multimodales de ~50 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El caracter "uncensored" implica que el modelo puede generar contenido que el base rechazaria; en produccion es imprescindible un filtro externo y una politica de uso aceptable.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad ni benchmarks de verdad.
- Idiomas limitados a ingles y turco segun la model card; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La abliteration modifica 24 de 40 capas; aunque las metricas de KL y Same Top-1 son muy buenas, no se garantiza paridad completa con el base en tareas fuera de codigo y matematicas.
- Las puertas de calidad internas (12 y 6 ejemplos) son muestras muy pequenas y no constituyen una evaluacion robusta.
- El modelo base Qwen4-35B-A3B y sus datos de entrenamiento no estan documentados en la informacion disponible; hereda sus sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El repo de 105,9 GB contiene multiples cuantizaciones; verificar el archivo exacto antes de descargar para no consumir ancho de banda innecesario.
- No se documenta soporte de tool calling verificado mas alla de la plantilla Jinja del base.

## Enlaces

- Hugging Face: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/pcuenq/qwen4-imatrix
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs o demos adicionales en la informacion disponible.
