# philipjohnbasile/ornith-ai-Ornith-1.5-35B-A3B-V2-MTPLX

## Resumen

ornith-ai-Ornith-1.5-35B-A3B-V2-MTPLX es un artefacto de cuantizacion y empaquetado publicado por Wisp Science Lab (usuario philipjohnbasile) a partir del modelo base ornith-ai/Ornith-1.5-35B-A3B de Ornith AI. No es un modelo nuevo: es una conversion al runtime MTPLX sobre MLX, disenada especificamente para ejecucion local en Apple Silicon con decodificacion especulativa mediante multi-token prediction (MTP) nativo.

El modelo subyacente es un transformer MoE de arquitectura Qwen3.5 (identificador de runtime `qwen3-next-mtp`) con 35.107.180.016 parametros totales y aproximadamente 3.000 millones de parametros activos por token. El cuerpo del modelo de lenguaje esta cuantizado en 4 bits afines con grupo de 64 y overrides de 8 bits para las puertas del router y de los expertos compartidos; el sidecar MTP se conserva en BF16. Incluye pesos de vision y plantilla de chat multimodal, con una ventana de contexto configurada de 262.144 tokens.

Su relevancia es practica: permite probar un MoE de 35B en equipos Apple Silicon con un payload de pesos de unos 22,09 GB, aprovechando MTP para acelerar la generacion. La contrapartida es que se trata de un artefacto ligado a un runtime concreto (MTPLX 2.9.0) y no de un checkpoint intercambiable con Transformers, vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (conditional generation); arco de runtime MTPLX `qwen3-next-mtp` |
| Parametros totales | 35.107.180.016 (incluye vision, excluye el sidecar MTP) |
| Parametros activos | Aproximadamente 3B por token (segun la model card upstream) |
| Longitud de contexto | 262.144 tokens (configurado en `config.json`) |
| Tipos de cuantizacion | 4 bits afines MLX con grupo de 64; overrides de 8 bits en router y puertas de expertos compartidos; MTP en BF16 |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); no se detallan mas idiomas |
| Licencia | No disponible (la model card documenta metadatos de licencia contradictorios) |
| Formato de pesos | safetensors (MLX), con shards de LM, `model-vision.safetensors` y `mtp.safetensors` |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen3.5, con generacion condicional y soporte multimodal de imagen-texto a texto. El artefacto conserva tres componentes separados: los shards del modelo de lenguaje (19,51 GB), los pesos de vision (0,89 GB, 333 tensores) y un sidecar MTP de 1,69 GB con una capa transformer MTP y 785 tensores en BF16. El manifiesto de runtime registra una profundidad maxima de decodificacion especulativa D3 y selecciona D1 como valor por defecto.

La innovacion destacable de este artefacto no esta en el entrenamiento, sino en el empaquetado: la cuantizacion mixta 4/8 bits reduce el cuerpo del LM manteniendo en BF16 las partes sensibles (el sidecar MTP y las puertas de enrutamiento), lo que permite decodificacion especulativa multi-token sobre MLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo upstream; la model card remite a la ficha del modelo base para esos datos.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.5 MoE (sin evaluacion independiente en este artefacto).
- Capacidad multimodal imagen-texto a texto: los pesos de vision y la plantilla de chat multimodal estan incluidos, aunque la model card indica que no se han cualificado de forma independiente.
- Decodificacion especulativa mediante MTP nativo, con profundidad configurable (D1 seleccionada, D3 maxima registrada).
- Contexto largo de hasta 262.144 tokens a nivel de configuracion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Experimentacion local en Apple Silicon: ejecutar un MoE de 35B en un Mac con memoria unificada suficiente mediante `mtplx pull` y `mtplx start cli`, usando el perfil `sustained` y profundidad 1 para medir latencia real en el equipo.
- Evaluacion de decodificacion especulativa: comparar profundidades MTP (D1 frente a D3) sobre el mismo prompt para medir la ganancia de throughput y el coste de memoria del sidecar BF16.
- Pruebas de contexto largo: validar el comportamiento con entradas de hasta 262K tokens en tareas de resumen de documentos extensos, teniendo en cuenta que la ventana esta configurada pero no cualificada.
- Prototipado multimodal: usar los pesos de vision incluidos para probar flujos de pregunta-respuesta sobre imagenes antes de decidir un despliegue en produccion.
- Referencia de cuantizacion: servir como artefacto de ablacion para estudiar el impacto de la cuantizacion 4 bits con overrides de 8 bits en router y expertos compartidos frente al modelo upstream.
- Desarrollo de herramientas sobre MTPLX: integrar el contrato MTP del artefacto en scripts propios de inferencia o en pipelines de evaluacion locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la auditoria no ejecuto carga, generacion, vision ni comparacion de calidad, y remite a la ficha del modelo upstream para los resultados de evaluacion de Ornith 1.5 35B-A3B.

## Requisitos de hardware

- Payload de pesos: aproximadamente 22,09 GB (19,51 GB LM + 0,89 GB vision + 1,69 GB MTP).
- Memoria en tiempo de ejecucion: no medida en la auditoria de la model card; hay que anadir espacio para el runtime, el sistema operativo y la cache KV, especialmente con contexto de 262K tokens.
- Plataforma: Apple Silicon exclusivamente, a traves de MLX y MTPLX (version de manifiesto 2.9.0).
- GPU recomendadas: no disponible; el artefacto no esta pensado para CUDA, y la compatibilidad con Transformers, vLLM o SGLang no esta establecida.
- Despliegue: `mtplx pull` y `mtplx start cli --profile sustained --depth 1`; llama.cpp, Ollama y TGI no son compatibles con este formato.
- Latencia y throughput: no disponibles; la model card recomienda re-perfilar segun hardware y carga de trabajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ornith-ai-Ornith-1.5-35B-A3B-V2-MTPLX | 35,1B totales, ~3B activos | 262.144 | safetensors MLX, MTPLX | No disponible (metadatos contradictorios) | Hugging Face, 228 descargas |
| ornith-ai/Ornith-1.5-35B-A3B (upstream) | 35,1B totales, ~3B activos | No disponible en esta ficha | Checkpoint original | No disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de otros autores; la unica comparacion documentada es frente al modelo base del que deriva.

## Limitaciones y advertencias

- Licencia: la model card documenta metadatos de licencia contradictorios; antes de cualquier uso comercial hay que leer la seccion de atribucion y licencias y consultar la ficha del modelo upstream.
- Compatibilidad: es un artefacto de runtime MTPLX/MLX, no un checkpoint drop-in para Transformers, vLLM o SGLang.
- Vision y contexto de 262K: presentes y configurados, pero no cualificados de forma independiente en la auditoria.
- Memoria: el pico de runtime y la configuracion minima de memoria no se midieron; el payload de 22,09 GB es solo el punto de partida.
- Idiomas: solo se declara ingles, lo que limita su uso en castellano sin evaluacion previa.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion disponible.
- Verificacion: la auditoria no reprodujo la conversion ni recalculo la huella del artefacto; el comando `mtplx pull` no se ejecuto durante la revision.
- Trazabilidad: los comandos documentados resuelven estado mutable del repositorio; conviene fijar revisiones para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/ornith-ai-Ornith-1.5-35B-A3B-V2-MTPLX
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Revision fijada del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/tree/e4dfb35a93d4b6822a811a7676f3488514abe7e2
- Repositorio de MTPLX: https://github.com/youssofal/MTPLX
- Wisp Science Lab: https://wisp.science/
- Registro de modelos de Wisp Science Lab: https://wisp.science/models/
- Guia de IA local: https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Resto del trabajo publico del autor: https://huggingface.co/philipjohnbasile
