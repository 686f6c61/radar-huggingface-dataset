# Sec365/sec365-textil-1.5b

## Resumen

Sec365 Textil 1.5B es un ajuste fino (LoRA fusionado) de Qwen2.5-1.5B-Instruct desarrollado por Sec365 Tecnologia em Ciberseguranca Ltda., especializado en inteligencia logistica del sector textil y disenado para despliegue 100 % on-premise. No es un asistente generalista: su identidad, reglas y vocabulario textil estan grabados en los pesos, de modo que el conocimiento especifico del negocio viaja con el modelo y no depende de un prompt largo.

El modelo parte de una base de 1.500 millones de parametros con arquitectura transformer tipo Qwen2 y una ventana de contexto de 32.768 tokens en la configuracion original, aunque el entrenamiento se realizo con secuencias de 2.048 tokens y la documentacion recomienda inferir con `num_ctx` 8.192 en Ollama. El entrenamiento emplea aproximadamente 30.000 ejemplos sinteticos generados sin API externa, con vocabulario real textil anonimizado extraido de ficheros Parquet.

Su relevancia practica radica en el enfoque de privacidad por diseno: los pesos no contienen datos de cliente (pedidos, cantidades, referencias), que se inyectan en tiempo de ejecucion mediante RAG por instalacion. Esto evita fugas de datos entre clientes y permite operar en un almacen sin conexion a internet, a cambio de una licencia no comercial y de una evaluacion cuantitativa no publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1,5 mil millones (base Qwen2.5-1.5B; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en la base Qwen2.5; entrenado con secuencia maxima de 2.048 tokens; `num_ctx` recomendado de 8.192 en Ollama |
| Tipos de cuantizacion | bf16 (safetensors fusionado) y GGUF Q8 (Ollama) |
| Idiomas soportados | portugues (pt) |
| Licencia | CC-BY-NC-4.0 (uso no comercial con atribucion) |
| Formato de pesos | safetensors (bf16, 2,9 GB) y GGUF Q8 |

## Arquitectura y entrenamiento

Se parte de `unsloth/Qwen2.5-1.5B-Instruct` (Apache-2.0), un transformer decodificador con atencion causal y RMSNorm, y se aplica LoRA con rango 16, alpha 16 y dropout 0 sobre todas las proyecciones de atencion y MLP (q, k, v, o, gate, up, down). El entrenamiento se ejecuta en 4 bits con gradient checkpointing sobre una RTX 3060 de 12 GB en un tiempo estimado de 1-2 horas, con semilla 42, y el adaptador se fusiona posteriormente en pesos bf16 de 16 bits.

El pipeline de datos consta de cuatro etapas: `extrair_vocab_textil.py` extrae un vocabulario textil real y anonimizado (tipos de tejido, composiciones, porcentajes como explique de ejemplo "60%PES"); `gerar_dataset.py` construye unas 200 semillas a partir de identidad, reglas y conocimiento curado; `augmentar_dataset.py` escala hasta unos 30.000 ejemplos diversos usando un modelo local `qwen2.5:7b`, sin API externa y con deduplicacion; y `qa_adversarial.py` genera pruebas adversariales. No se documenta uso de RLHF ni DPO. Los parametros de inferencia recomendados son temperature 0.3, top_p 0.9 y una instruccion explicita de responder solo con el contexto recuperado y no inventar.

## Capacidades

- Generacion de texto conversacional en portugues centrada en vocabulario, composiciones y reglas del sector textil.
- Identidad fija embebida en los pesos (asistente de logistica textil de Sec365 para el sistema de almacen de Urbano Textil), sin necesidad de system prompt largo.
- Integracion con RAG: el modelo esta condicionado para responder unicamente con el contexto recuperado en tiempo de ejecucion.
- Consultas sobre nomenclatura de tejidos y porcentajes de composicion, apoyadas en un vocabulario anonimizado real.
- Soporte de chat multi-turno mediante plantilla de conversacion Qwen (role system/user/assistant).
- Ejecucion 100 % on-premise con modelos locales, sin dependencia de APIs externas.
- Capacidades heredadas de la base Qwen2.5-1.5B-Instruct (codigo, matematicas basicas, tool calling), no verificadas ni evaluadas por los autores para este ajuste.
- Capacidad de vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Atencion al operario de almacen: un asistente en planta que responde consultas sobre composiciones textiles ("que significa 60%PES") desde un terminal sin conexion, con respuestas en portugues y baja latencia por el tamano reducido del modelo.
- Clasificacion y enriquecimiento de referencias de producto: normalizar descripciones libres de tejidos y separar tipo de tejido y composicion antes de registrarlas en el sistema de gestion, usando el vocabulario textil real con el que fue entrenado.
- Consulta documental asistida por RAG: responder preguntas sobre fichas tecnicas, normativa interna o procedimientos de almacen recuperando fragmentos por instalacion y forzando al modelo a citar solo el contexto recuperado.
- Soporte de trazabilidad y control de stock: interpretar preguntas operativas sobre ubicaciones y lotes combinando el modelo con datos de inventario inyectados en contexto, sin que esos datos residan en los pesos.
- Despliegue en entornos aislados: instalacion completamente offline en almacenes o fabricas sin acceso a internet, donde un modelo de 1,5B cabe en una GPU de gama media o incluso en CPU con cuantizacion Q8.
- Asistente de formacion interna: responder dudas frecuentes de nuevos empleados sobre terminologia y procedimientos textiles, con la limitacion de validar las respuestas contra la documentacion oficial.
- Filtrado previo de consultas: actuar como primera capa en un pipeline de atencion, enrutando consultas fuera de dominio hacia otros sistemas antes de invocar modelos mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado cuantitativamente; el pipeline incluye pruebas adversariales (`qa_adversarial.py`), pero el repositorio no publica resultados.

## Requisitos de hardware

- VRAM estimada: el `model.safetensors` fusionado en bf16 ocupa 2,9 GB (tamano del repositorio: 3,1 GB), por lo que la inferencia en bf16 requiere del orden de 3,5-4 GB de VRAM incluyendo el contexto; la variante GGUF Q8 es algo menor.
- GPU recomendadas: una RTX 3060 de 12 GB fue la hardware usada para el entrenamiento y es sobrada para inferencia; tambien es valida cualquier GPU consumer con 6 GB o mas (RTX 2060, RTX 3050, RTX 4060). En A100 o H100 el modelo esta infrautilizado y no aporta ventajas.
- Cabe en GPU consumer: si, sin problemas, en GPUs con 6 GB o mas; con cuantizacion Q8 tambien es viable en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card), Ollama con el GGUF Q8 exportado y el resto del ecosistema compatible con Qwen2.5 (llama.cpp, vLLM, TGI).
- Latencia y throughput: no disponibles; no se publican mediciones. El entrenamiento sobre 30.000 ejemplos en una RTX 3060 took 1-2 horas, dato que da una idea del coste de ajuste, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 Textil 1.5B | ~1,5B (base Qwen2.5-1.5B) | 32.768 (base), entrenado a 2.048, `num_ctx` 8.192 | No evaluado | CC-BY-NC-4.0 | Hugging Face (178 descargas) |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 | Benchmarks publicados por Qwen | Apache-2.0 | Hugging Face, ampliamente disponible |
| Modelos especializados 1-2B de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo de referencia natural es su propia base, Qwen2.5-1.5B-Instruct: comparte tamano y arquitectura, pero Sec365 Textil anade vocabulario y comportamiento de dominio textil a cambio de perder cobertura generalista, restringirse al portugues y cambiar a una licencia no comercial. No se han identificado en la informacion disponible otros ajustes finos comparables del mismo nicho.

## Limitaciones y advertencias

- La licencia CC-BY-NC-4.0 prohibe el uso comercial sin licencia adicional: a pesar del enfoque on-premise y de los tags de despliegue empresarial, los pesos no pueden explotarse comercialmente tal cual.
- Modelo de nicho: fuera del dominio textil y logistico del almacen las respuestas no estan garantizadas; la propia model card advierte que el modelo no es un asistente generico.
- Entrenado con unos 30.000 ejemplos sinteticos, algunos generados por otro modelo, lo que puede introducir sesgos y errores heredados del generador.
- No hay evaluacion cuantitativa publicada; las pruebas adversariales del pipeline no sustituyen a una bateria de benchmarks abierta.
- Riesgo de alucinacion en una pregunta operativa concreta si el contexto RAG no contiene la respuesta; la mitigacion depende de la instruccion explicita de no inventar y del temperature bajo.
- Idioma unico documentado (portugues); el comportamiento en castellano no esta garantizado y no disponemos de datos al respecto.
- Contexto de entrenamiento limitado a 2.048 tokens frente a los 32.768 de la base: los tramos largos del prompt no estuvieron expuestos durante el ajuste, por lo que la atencion a contextos superiores a 2.048 tokens debe validarse antes de produccion.
- Los datos de cliente no residen en los pesos por diseno; cualquier personalizacion debe llegar por RAG, y su calidad condiciona directamente la fiabilidad del modelo.
- El dato de parametros del repositorio no ha sido verificado, y las cifras de descargas (178) y likes (0) indican una adopcion muy temprana y poca validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-textil-1.5b
- DOI del repositorio: https://doi.org/10.57967/hf/12703
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia: https://creativecommons.org/licenses/by-nc/4.0/
- ORCID Delvek da Silva Venceslau de Sousa: https://orcid.org/0000-0002-4542-3926
- ORCID Allan Douglas Bento da Costa: https://orcid.org/0000-0002-7068-8889
- ORCID Kalleb Guimaraes Ferreira: https://orcid.org/0009-0006-6665-536X
- ORCID Keven Vinicius Santos da Costa: https://orcid.org/0009-0002-4479-1337
- ORCID Carlos Lucas Vieira Barbosa: https://orcid.org/0009-0007-7839-0749
- ORCID Caua Cavalcante Miranda: https://orcid.org/0009-0004-4840-0932
- ORCID Caio Vinicius da Silva Piedade: https://orcid.org/0009-0002-9263-4299
- ORCID Jaqueline de Cassia Rodrigues Correia: https://orcid.org/0009-0003-2352-5942
- ORCID Adiel Lucas Silva Almeida: https://orcid.org/0009-0008-9204-9122
