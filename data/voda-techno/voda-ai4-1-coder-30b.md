# VoDa-Techno/VoDa-AI4.1-Coder-30b

## Resumen

VoDa-AI4.1-Coder-30b es una distribucion en formato GGUF de la linea "VoDa AI 4.1" (en cirilico, "ВоДа ИИ 4.1") publicada por el usuario VoDa-Techno en Hugging Face. La model card la presenta como un asistente conversacional y de programacion en ruso, construido sobre una base denominada "Muse Glimmer 1.5 30B" segun el system prompt incluido en el Modelfile de ejemplo, con soporte declarado de vision, uso de herramientas y modo de razonamiento.

El repositorio pesa 17,4 GB y contiene pesos cuantizados Q4_K_S en GGUF, mas un archivo proyector multimodal (`mmproj.gguf`) cuando esta presente. Los metadatos del Hub indican 27.854.794.240 parametros en los pesos completos, coherente con la denominacion comercial "30b". La licencia declarada es Apache 2.0 y el unico idioma listado es el ruso.

Su relevancia practica es limitada pero concreta: es un artefacto empaquetado para ejecucion local con Ollama, con un Modelfile funcional que fija plantilla, sistema y parametros de muestreo. No obstante, la ausencia total de documentacion tecnica (sin longitud de contexto, sin datos de entrenamiento, sin benchmarks, con 0 descargas y 0 likes en el momento de la consulta) obliga a tratarlo como un modelo no auditado y no apto para produccion sin evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida del linaje declarado "Muse Glimmer 1.5 30B"; detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 segun metadatos del Hub |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (GGUF, archivo `VoDa-AI4.1-Coder-30b-Q4_K_S.gguf`); no se listan otras variantes |
| Idiomas soportados | ruso (`language: ru`); el prompt de sistema es en ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

Datos adicionales del repositorio: tamano 17,4 GB, pipeline no disponible, tags `gguf`, `ru`, `endpoints_compatible`, `region:us`, `conversational`. Creado y actualizado el 1 de enero de 2027.

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna mas alla de lo que sugiere el Modelfile: el campo `RENDERER glimmer-1.5` y el prompt de sistema mencionan "Muse Glimmer 1.5 30B" como base. Se trata, por tanto, de un modelo de lenguaje autoregresivo de la familia transformer, del que se desconoce el numero de capas, dimensiones de atencion, uso de atencion agrupada, mecanismos de atencion lineal o hibridos, o si emplea decodificacion especulativa.

Tampoco hay informacion sobre el corpus de entrenamiento (tokens, composicion, proporcion de codigo frente a texto general), ni sobre procesos de ajuste fino supervisado, RLHF o DPO. El Modelfile incluye una directiva `DRAFT` apuntando a un blob de Ollama, lo que indica el uso de un modelo borrador para decodificacion especulativa en la distribucion de Ollama, pero no aporta informacion sobre el entrenamiento del modelo principal. La model card no documenta datos de preentrenamiento ni evaluaciones intermedias.

## Capacidades

- Generacion de texto conversacional en ruso, con un prompt de sistema orientado a asistencia tecnica general.
- Generacion de codigo: la model card se autodenomina "Coder" y el prompt de sistema solicita "soluciones funcionales con comentarios", aunque no se aportan ejemplos ni evaluaciones de codigo.
- Modo de razonamiento declarado en el Modelfile mediante la capacidad `thinking` y la instruccion de "pensar en profundidad antes de responder" (etiquetas think gestionadas por el renderer `glimmer-1.5`).
- Uso de herramientas: la capacidad `tools` esta declarada en el Modelfile, con parser `glimmer`; no se documenta el esquema exacto de function calling.
- Vision: la capacidad `vision` esta declarada y se referencia un proyector `VoDa-AI4.1-Coder-30b-mmproj.gguf`, lo que implica soporte multimodal imagen-texto, sin especificar resolucion ni arquitectura del encoder.
- Ejecucion local mediante Ollama con plantilla simple `{{ .Prompt }}` (sin plantilla de chat multi-turno estructurada en el ejemplo).

## Casos de uso

- Asistencia de programacion local en entornos rusoparlantes: el modelo puede responder consultas de codigo con comentarios en ruso desde una estacion de trabajo sin conexion usando Ollama y el GGUF Q4_K_S, adecuado si el equipo dispone de 16-24 GB de VRAM.
- Prototipado de agentes con tool calling: el Modelfile declara `CAPABILITY tools` y un parser `glimmer`, por lo que puede integrarse en un bucle de agente basico (lectura de archivos, ejecucion de comandos) siempre que se valide el formato exacto de llamada a herramientas.
- Analisis de imagenes en flujo local: el proyector multimodal permitiria describir capturas de pantalla o diagramas tecnicos, util en soporte interno, aunque la ausencia de documentacion obliga a pruebas previas de calidad.
- Tareas de razonamiento multi-paso con modo thinking: escenarios de descomposicion de problemas (planificacion de refactorizaciones, diagnostico de errores) aprovechando la capacidad `thinking` del renderer, con verificacion humana del resultado.
- Base para evaluacion comparativa interna: al ser Apache 2.0 y estar en GGUF, sirve como punto de partida para pruebas A/B frente a otros modelos de ~30B en tareas de codigo en ruso antes de adoptar una solucion en produccion.
- Generacion de documentacion tecnica en ruso a partir de codigo: el modelo puede redactar comentarios y guias a partir de fragmentos de codigo, aprovechando el prompt de sistema que exige respuestas estructuradas y sin relleno.
- Fine-tuning o adaptacion con LoRA: la licencia Apache 2.0 permite derivados comerciales; el GGUF no es el formato ideal para entrenar, por lo que seria necesario obtener pesos en safetensors (no disponibles en este repositorio) o convertir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en Q4_K_S: aproximadamente 16-18 GB solo para pesos (17,4 GB de repo, con proyector opcional adicional), mas overhead de contexto KV; en la practica, entre 18 y 24 GB para contextos moderados.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_S con contexto corto; A6000 (48 GB) o A100/H100 para contextos largos o batch mayor. No cabe en GPUs consumer de 8-12 GB en Q4_K_S.
- Despliegue: Ollama es la via documentada (etiqueta `beebosofficial/VoDa-AI4.1:Pro-30b` e importacion manual con `Modelfile`); llama.cpp es compatible por el formato GGUF. vLLM y TGI no estan documentados para este artefacto.
- Decodificacion especulativa: el Modelfile incluye una directiva `DRAFT` con un blob local, lo que sugiere soporte de draft model en Ollama para acelerar la generacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VoDa-AI4.1-Coder-30b | 27,85B (metadatos) | no disponible | Apache 2.0 | GGUF en Hugging Face, Ollama | Sin benchmarks ni documentacion tecnica |
| Qwen2.5-Coder-32B | 32B | 128K (segun documentacion del modelo) | Apache 2.0 | Safetensors y GGUF, ampliamente distribuido | Referencia habitual para codigo open source de ~30B |
| DeepSeek-Coder-V2-Lite | 16B totales / 2,4B activos (MoE) | 128K (segun documentacion del modelo) | Licencia propia de DeepSeek | Safetensors y GGUF | Alternativa MoE con menor huella de VRAM en activacion |
| Codestral 25.01 | no disponible publicamente | 256K (segun documentacion del modelo) | Licencia no comercial Mistral | Pesos con acceso bajo registro | No apto para uso comercial sin acuerdo |

La comparacion es estructural: VoDa-AI4.1-Coder-30b no publica metricas que permitan situarlo en rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentacion de entrenamiento: no hay evidencia publicada de calidad en codigo, matematicas o razonamiento.
- Repositorio sin traccion (0 descargas, 0 likes en el momento de la consulta) y creado el mismo dia de la consulta: no existe validacion por parte de la comunidad.
- El prompt de sistema se autopromociona ("el asistente mas fuerte de la compania VoDa") y afirma "gratis y sin restricciones", lo que es marketing y no una garantia tecnica; puede inducir respuestas complacientes.
- Idioma: solo se declara ruso; el rendimiento en castellano y en otros idiomas no esta documentado y probablemente sea degradado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin medirlo empiricamente.
- El Modelfile de ejemplo usa `TEMPLATE {{ .Prompt }}`, sin plantilla de chat multi-turno ni separadores de rol; el comportamiento conversacional dependera del renderer `glimmer-1.5` del cliente y debe validarse.
- La directiva `DRAFT` apunta a una ruta local de Windows (`C:\Users\ВоДа\...`) que no existira en otros sistemas; habria que eliminarla o sustituirla.
- Riesgo de alucinacion no medido; cualquier uso en produccion debe acompanarse de validacion automatica de salidas, especialmente en codigo ejecutable.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia real de los pesos ("Muse Glimmer 1.5 30B") no esta verificada con enlaces al modelo base, lo que puede comprometer la trazabilidad legal.
- No se ofrecen pesos en safetensors, lo que limita el fine-tuning directo y el despliegue en vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4.1-Coder-30b
- Etiqueta de Ollama referenciada en la model card: `beebosofficial/VoDa-AI4.1:Pro-30b` (no se proporciona URL directa)
- Repositorio o paper del modelo base "Muse Glimmer 1.5 30B": no disponible
- Los resultados de busqueda web obtenidos (Vodafone, VODA Canada, VODA Tek, Wikipedia, video de YouTube) no guardan relacion con este modelo y no se incluyen.
