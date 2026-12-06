# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario roger33303 en Hugging Face. Por el nombre y las etiquetas del repositorio, se trata de un fine-tuning derivado de la familia gpt-oss-20b de OpenAI, orientado a cubrir carencias (gap) en materia del Reglamento europeo de IA (EU AI Act). El autor no documenta la procedencia exacta del modelo base: la model card indica "fine-tuned version of None", por lo que el modelo origen no queda identificado de forma explicita.

El repositorio contiene pesos en formato safetensors (28,3 GB) generados con la libreria TRL (version 1.14.2) sobre Transformers 5.24.1, PyTorch 2.11.0+cu130 y Datasets 5.0.1. Las etiquetas incluyen `sft`, `trl`, `halo`, `hf_jobs` y `endpoints_compatible`, lo que sugiere que el entrenamiento se ejecuto en la infraestructura de trabajos de Hugging Face y que el artefacto esta pensado para desplegarse mediante Inference Endpoints.

La relevancia del modelo es limitada por su estado: cero descargas, cero likes, sin licencia declarada, sin idiomas especificados y sin resultados de evaluacion publicados. Se trata de un experimento de ajuste fino mas que de un modelo listo para produccion, y cualquier uso requiere validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de gpt-oss-20b segun el nombre; arquitectura del base no confirmada en la informacion) |
| Parametros totales | no disponible (el nombre sugiere 20B en el modelo base; no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license", sin texto legal) |
| Formato de pesos | safetensors (adaptador LoRA y artefactos de entrenamiento; 28,3 GB en el repositorio) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. El nombre del repositorio referencia gpt-oss-20b, lo que apunta a un transformer de la familia gpt-oss de OpenAI con aproximadamente 20.000 millones de parametros, pero la model card no confirma esta base ni detalla si se trata de un modelo denso o con mezcla de expertos. Tampoco se especifica la dimension del adaptador LoRA (rango, alpha, modulos objetivo) ni si los pesos publicados son unicamente el adaptador o una fusion con el modelo base; el tamano del repositorio (28,3 GB) es compatible con pesos completos en precision de 16 bits para un modelo de ese orden.

El entrenamiento se realizo con SFT mediante TRL 1.14.2, sin que se documenten el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni tecnicas de optimizacion como decodificacion especulativa o atencion lineal. La etiqueta `eu-ai-act-gap` sugiere que los datos de entrenamiento se orientaron a cubrir requisitos de transparencia, documentacion o comportamiento exigidos por el Reglamento europeo de IA, pero no se aporta evidencia del contenido ni del volumen del corpus utilizado.

## Capacidades

- Generacion de texto conversacional: la model card incluye un ejemplo de uso con `pipeline("text-generation")` sobre mensajes con rol de usuario.
- Ajuste supervisado orientado a requisitos del EU AI Act: segun el nombre del repositorio, el entrenamiento buscaria cubrir carencias normativas, aunque no se detalla que comportamientos concretos se han reforzado.
- Compatibilidad con Inference Endpoints: la etiqueta `endpoints_compatible` indica que el artefacto puede desplegarse en la infraestructura gestionada de Hugging Face.
- Razonamiento y codigo: no disponible; no se documentan capacidades especificas mas alla de la generacion de texto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede cargarse con `transformers.pipeline` y `device_map="auto"` para experimentar con generacion de texto multi-turno en entornos de desarrollo, aunque su falta de evaluacion publica limita su uso mas alla de pruebas.
- Investigacion sobre cumplimiento del EU AI Act: el ajuste SFT parece orientado a reforzar comportamientos de transparencia o documentacion; un equipo legal-tecnico podria usarlo como base para comparar respuestas frente a requisitos normativos, siempre con revision humana.
- Evaluacion de adaptadores LoRA: el repositorio sirve como ejemplo de flujo completo TRL + Hugging Face Jobs, util para equipos que quieran replicar el pipeline de SFT con las mismas versiones de framework.
- Despliegue en Inference Endpoints para pruebas internas: la etiqueta `endpoints_compatible` permite levantar un endpoint gestionado y medir latencia y calidad antes de decidir una integracion mayor.
- Generacion de texto en tareas de bajo riesgo: borradores, resumenes o respuestas a preguntas frecuentes en un entorno controlado, con supervision humana y sin exponer datos sensibles.
- Base para posteriores ajustes: al ser un adaptador SFT, puede servir como punto de partida para tecnicas adicionales (DPO, RLHF) o para fusionar con el modelo base y comparar comportamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~20B en el base, la inferencia en FP16 requeriria del orden de 40 GB de VRAM; en cuantizacion de 8 bits, unos 20-22 GB; en 4 bits, unos 11-13 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este artefacto.
- GPU recomendadas: no disponibles. Para un modelo de ese orden se suelen emplear A100 40/80 GB, H100 80 GB o L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantizacion.
- Cabe en consumer GPU: probablemente con cuantizacion de 4 u 8 bits en GPUs de 24 GB, aunque no hay confirmacion del autor ni variantes cuantizadas publicadas.
- Opciones de despliegue: transformers (segun la model card), Inference Endpoints (etiqueta `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6 | no disponible (~20B segun nombre) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador SFT sin evaluacion publica |
| gpt-oss-20b (OpenAI) | ~20B (segun denominacion) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base presumible; requiere verificacion |
| Alternativas de ~20B open source | variable | variable | variable | variable | No se dispone de datos suficientes para una comparacion rigurosa |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa fiable con modelos alternativos.

## Limitaciones y advertencias

- Ausencia de licencia: la model card indica "licence: license" sin texto legal, por lo que no se puede determinar si el uso comercial esta permitido. No debe utilizarse en produccion sin aclarar este punto con el autor.
- Modelo base no identificado: la model card reza "fine-tuned version of None", de modo que no se puede verificar la procedencia, los terminos de uso ni las obligaciones de atribucion del modelo original.
- Sin evaluacion publicada: no hay benchmarks, ni resultados de MMLU, HumanEval, GSM8K u otras pruebas, ni comparaciones con el modelo base.
- Sin idiomas declarados: se desconoce el soporte multilingue real y la calidad en castellano.
- Riesgo de alucinacion: al ser un ajuste SFT sin evaluacion, no hay garantias sobre la fidelidad factual de las respuestas.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni procesos de mitigacion de sesgos.
- Contexto no especificado: se desconoce la ventana de contexto efectiva, lo que impide planificar casos de uso con documentos largos.
- Madurez: cero descargas y cero likes; el repositorio es un experimento reciente (creado y actualizado el 6 de diciembre de 2026) sin validacion por parte de la comunidad.
- Requisitos de hardware no documentados: no hay guia oficial de VRAM ni de despliegue, lo que aumenta el riesgo de fallos en integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de TRL (SFT): https://huggingface.co/docs/trl/sft_trainer
- Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
- Hugging Face Inference Endpoints: https://huggingface.co/docs/inference-endpoints
- Reglamento europeo de IA (EU AI Act): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
