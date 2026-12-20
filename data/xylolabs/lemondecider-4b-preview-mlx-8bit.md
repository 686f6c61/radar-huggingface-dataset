# Xylolabs/LemonDecider-4B-preview-MLX-8bit

## Resumen

LemonDecider-4B-preview-MLX-8bit es una cuantizacion en 8 bits (grupal, `group_size=64`, esquema afín) del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs para ejecutarse en Apple Silicon mediante el framework MLX. No es un modelo generativo al uso: es un clasificador de decisiones que responde preguntas tipadas sobre un texto o un estado JSON estructurado, devolviendo probabilidades calibradas de eleccion, una probabilidad si/no (`noul`) o una puntuacion ordinal, todo en un unico pase hacia delante y sin generar texto de respuesta.

El backbone subyacente es Qwen3.5-4B en su variante hibrida (atencion lineal combinada con atencion completa periodica), sobre el que se anade una cabeza lineal de lectura sobre el estado oculto final con hasta 255 opciones. El modelo admite 262.144 tokens por pregunta (plantilla incluida) y entre 1 y 255 opciones, y trabaja exclusivamente con texto y JSON estructurado, sin imagenes ni video.

Su relevancia practica radica en que sustituye a un bucle de chat por una inferencia determinista y calibrada: ideal para enrutado, moderacion, extraccion de intencion o clasificacion multi-etiqueta en pipelines de produccion. Esta build concreta de Xylolabs pesa 4,47 GB (8,50 bits efectivos por peso) y conserva, segun el autor, un 100 % de acuerdo top-1 con el modelo BF16 original sobre 75 peticiones de decision en ingles, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B hibrido (atencion lineal + atencion completa periodica) con cabeza lineal de decision sobre el estado oculto final (hasta 255 opciones) |
| Parametros totales | No disponible (el nombre indica 4B; el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida); 1-255 opciones por pregunta; 1-256 preguntas |
| Tipos de cuantizacion | 8 bits, `group_size=64`, afín (MLX); builds hermanas de 6 y 4 bits |
| Idiomas soportados | No disponible en la model card; los benchmarks de cuantizacion cubren EN, ZH y KO |
| Licencia | Apache 2.0 (pesos del backbone); protocolo de decision bajo MIT |
| Formato de pesos | safetensors (MLX), archivo `model.safetensors` de 4,47 GB; runtime Python `lemondecider_mlx.py` sin PyTorch |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en configuracion hibrida: alterna capas de atencion lineal con capas de atencion completa periodicas, estas ultimas no causales y con SDPA. Sobre el estado oculto del ultimo token no de relleno se aplica una cabeza lineal de lectura (readout) que produce distribuciones sobre hasta 255 opciones. Los pesos estan en BF16 en el modelo original y el postprocesado de probabilidades se realiza en FP32. Cada pregunta se renderiza con el protocolo incluido y se responde de forma independiente; si una peticion excede el limite de contexto se lanza un error en lugar de truncar silenciosamente.

La cuantizacion de esta build es afín de 8 bits con `group_size=64`, aplicada por Xylolabs sobre el checkpoint `7f64d78cc66e` de inclusionAI/LemonDecider-4B-preview, con un runtime MLX independiente (`lemondecider_mlx.py`) que no requiere PyTorch. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni de atencion lineal propias mas alla de la arquitectura heredada del backbone.

## Capacidades

- Clasificacion de decisiones tipada en tres modos: `choice` (eleccion entre 1-255 opciones con probabilidades, opcion seleccionada y confianza en [0, 1]), `noul` (probabilidad de respuesta afirmativa si/no) y `score` (puntuacion ordinal sobre una lista ordenada de 2-255 descripciones, con nivel esperado y distribucion).
- Procesamiento de estado de entrada como cadena, lista o objeto JSON, con hasta 256 preguntas por peticion, cada una viendo el estado completo.
- Inferencia en un unico pase hacia delante sin generacion de texto ni bucle de chat, lo que aporta determinismo y baja latencia.
- Contexto muy largo: hasta 262.144 tokens por pregunta, con error explicito en lugar de truncado.
- Capacidad multilingue: la model card no declara idiomas, pero los benchmarks de cuantizacion incluyen peticiones en ingles, chino y coreano.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo esta disenado para decisiones puntuales, no para planificacion.
- Capacidades especiales: sin vision, audio ni modo de razonamiento extendido; solo texto y JSON estructurado.

## Casos de uso

- Enrutado de tickets de soporte: se envia el texto del ticket como `state` y varias preguntas `choice` (intencion, departamento, prioridad) en una sola peticion; el modelo devuelve probabilidades calibradas que permiten aplicar umbrales de confianza antes de escalar a un humano.
- Moderacion de contenido: una pregunta `noul` por cada politica (por ejemplo, "el mensaje contiene acoso?") devuelve la probabilidad afirmativa, lo que simplifica el diseno de umbrales y evita parsear texto generado.
- Extraccion de intencion en agentes conversacionales: antes de invocar una herramienta, el orquestador consulta al modelo con una pregunta `choice` sobre la accion a ejecutar y usa la opcion seleccionada como entrada del enrutador; su contexto de 262.144 tokens permite incluir el historial completo sin truncar.
- Evaluacion de calidad de documentos largos: con el limite de 262.144 tokens, se pueden clasificar contratos, informes o expedientes completos con preguntas `score` para puntuar riesgo, urgencia o completitud sobre escalas ordinales.
- Analisis de estado estructurado en back-office: al aceptar JSON como `state`, se pueden lanzar preguntas sobre campos concretos de un pedido o una reclamacion (por ejemplo, si el cliente ha reportado dano) sin construir prompts en lenguaje natural.
- Clasificacion multi-etiqueta por lotes: hasta 256 preguntas por peticion permiten evaluar decenas de criterios sobre el mismo texto en un solo pase, adecuado para pipelines de anotacion o auditoria.
- Despliegue local en portatiles Apple Silicon: al estar cuantizado en MLX 8 bits y ocupar 4,47 GB, se puede ejecutar en un Mac con 16 GB o mas de memoria unificada sin GPU dedicada, lo que encaja en flujos de trabajo de desarrollo sin conexion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo PyTorch BF16 sobre 75 peticiones de decision reservadas en EN, ZH y KO, mas `example.json`:

| Cuantizacion | Tamano | KL de decision | Acuerdo top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| Xylolabs MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| Xylolabs MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo de pesos ocupa 4,47 GB; el autor indica que requiere Apple Silicon con 16 GB o mas de memoria unificada. La memoria total en ejecucion sera superior al tamano del archivo por el overhead del runtime MLX y del contexto.
- GPU recomendadas: Apple Silicon (serie M) con MLX >= 0.24. No se documenta soporte para GPU NVIDIA en esta build; el modelo base original usa `--device cuda:0` en PyTorch, pero esta cuantizacion es especifica de MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada. Alternativas mas ligeras: build de 6 bits (3,42 GB) y de 4 bits (2,53 GB).
- Opciones de despliegue: runtime MLX incluido (`lemondecider_mlx.py`), con dependencias `mlx`, `numpy`, `tokenizers`, `jinja2` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build. El modelo base original se carga con `modeling_lemondecider.LemonDeciderForDecisionClassification` y `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs LemonDecider-4B-preview MLX 8-bit | 4B (no verificado) | 262.144 tokens | safetensors + MLX | Apache 2.0 (pesos) / MIT (protocolo) | 4,47 GB, 8,50 bpw efectivos |
| Xylolabs LemonDecider-4B-preview MLX 6-bit | 4B (no verificado) | 262.144 tokens | safetensors + MLX | Apache 2.0 / MIT | 3,42 GB, KL 0,000278 |
| Xylolabs LemonDecider-4B-preview MLX 4-bit | 4B (no verificado) | 262.144 tokens | safetensors + MLX | Apache 2.0 / MIT | 2,53 GB, KL 0,005883 |
| inclusionAI/LemonDecider-4B-preview (BF16) | 4B (no verificado) | 262.144 tokens | PyTorch, `trust_remote_code` | Apache 2.0 / MIT | Modelo de referencia sin cuantizar |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del backbone ni del dataset de entrenamiento.
- Riesgo de alucinacion: el modelo no genera texto libre, por lo que no produce alucinaciones en el sentido habitual; el riesgo se traslada a la calibracion de probabilidades y a la seleccion de opciones, que debe validarse con umbrales de confianza.
- Limitaciones de contexto e idioma: el limite es de 262.144 tokens por pregunta y las peticiones que lo exceden fallan con error en lugar de truncarse; la model card no declara idiomas soportados, y los benchmarks solo cubren EN, ZH y KO, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: pesos bajo Apache 2.0 y protocolo de decision bajo MIT, ambos permisivos para uso comercial; debe revisarse el archivo `NOTICE` heredado de inclusionAI/LemonDecider-4B-preview.
- Caveats para produccion: esta build es especifica de MLX y Apple Silicon, sin soporte documentado para CUDA; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo; el runtime aplica plantilla de chat y temperatura, por lo que no deben anadirse manualmente ni dividir probabilidades por temperatura; el modelo solo admite texto y JSON, sin imagenes ni video; la version es "preview" y la model card no garantiza estabilidad de API.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Build hermana 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Build hermana 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-mlx-8bit/
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio XylolabsInc/tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit/blob/main/BENCHMARKS.md
- Metricas por tamano: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit/blob/main/accuracy-by-size.csv
