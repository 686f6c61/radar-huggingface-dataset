# Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ4e

## Resumen

Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ4e es una cuantizacion en formato Apple MLX del fine-tune de DavidAU sobre la familia Qwen 3.8, publicada por la organizacion Solstice-AI. El modelo parte de un transformer denso de 27.781.427.952 parametros (unos 27,8 mil millones) y se distribuye en precision mixta `oQ4e` de 4 bits, pensada especificamente para memoria unificada de Apple Silicon (M2, M3, M4 y M5 en variantes Air, Pro, Max y Ultra). El repositorio ocupa 17,0 GB y se carga con la libreria `mlx-lm`.

El modelo se presenta como una variante "uncensored" o "abliterated": segun la model card, se han neutralizado las direcciones de rechazo mediante abliteracion ortogonalizada. Ademas incorpora un sistema propietario de control de profundidad de razonamiento ("10-Level Cognitive Variable Thinking") implementado en la plantilla Jinja de chat, con niveles que van de cero tokens de pensamiento hasta simulaciones de consejo multiagente. La ventana de contexto declarada es de 262.144 tokens.

Su relevancia practica es acotada pero concreta: ofrece un modelo de ~28B en 4 bits que cabe en equipos Apple con 16-24 GB de memoria unificada, con soporte declarado de prediccion multi-token (MTP) a nivel de hardware sobre Metal y una velocidad reportada de 58-74 tokens por segundo. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino. No hay que confundir el pipeline declarado (`image-text-to-text`) con una capacidad de vision verificada: la model card no documenta ningun encoder visual ni resultados multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.8), tag `qwen3_5`; sin confirmacion de MoE |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | No aplica (modelo denso segun los datos disponibles) |
| Longitud de contexto | 262.144 tokens (la model card menciona ademas 1M en la tabla de hardware, sin detallar como se alcanza) |
| Tipos de cuantizacion | `oQ4e` (4 bits mixto con imatrix); la card menciona variantes `oQ6e` y `oQ8e` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `mlx-oq4e`); no hay GGUF en este repo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5` y la denominacion "Qwen 3.8". Se trata de un transformer denso de aproximadamente 27,8B parametros, derivado del fine-tune de DavidAU `Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored`, que a su vez parte de la arquitectura original de Qwen/Alibaba. La model card no publica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; tampoco detalla el proceso de abliteracion mas alla de describirlo como "ortogonalizado" sobre todas las direcciones de rechazo.

La innovacion tecnica mas destacable de esta publicacion es la cuantizacion `oQ4e` guiada por matriz de importancia: las proyecciones de atencion QKVO, las matrices gate/up del MLP y los tensores de normalizacion se preservan a mayor profundidad de bits (6, 8 o BF16) mientras el resto baja a 4 bits, lo que reduce el dano por cuantizacion en las capas mas sensibles. Se anade soporte nativo de prediccion multi-token (MTP) sobre Metal, y un sistema de niveles de razonamiento controlado desde la plantilla de chat (etiquetas tipo `{REASON:...}`) que ajusta el presupuesto de tokens de pensamiento entre 0 y varios miles. No hay informacion sobre decodificacion especulativa clasica ni sobre atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 262.144 tokens.
- Razonamiento con profundidad variable: la plantilla permite desde modo instruct instantaneo (0 tokens de pensamiento) hasta cadenas de razonamiento largas con etiquetas think.
- Generacion de codigo y tareas de ingenieria de software, con etiquetas declaradas de SWE-bench y LiveCodeBench.
- Razonamiento cientifico y resolucion de problemas tipo ARC-Challenge, segun la propia model card.
- Prediccion multi-token (MTP) a nivel de hardware en Metal, orientada a mejorar el throughput.
- Salida sin rechazos ante peticiones que otros modelos alineados bloquearian (comportamiento "abliterated").
- Soporte multilingue limitado a ingles y chino.
- Tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: la card describe modos de "swarm" multiagente simulados en la plantilla, pero no documenta un protocolo de agentes real.
- Vision: el pipeline declarado es `image-text-to-text`, pero no se documenta encoder visual ni evaluaciones multimodales; tratar como no verificado.

## Casos de uso

- Inferencia local en portatiles Apple: cargar el modelo con `mlx-lm` en un Mac con 16-24 GB de memoria unificada permite disponer de un modelo de ~28B en 4 bits sin GPU dedicada, util para prototipado offline y entornos sin conectividad.
- Asistentes de codigo en el editor: con 262K de contexto se puede inyectar un repositorio mediano completo y mantener conversaciones de refactorizacion; el modelo declara buen rendimiento en LiveCodeBench y SWE-bench, aunque los numeros no son verificables de forma independiente.
- Analisis de documentos largos en ingles o chino: contratos, informes tecnicos o expedientes de cientos de miles de tokens caben en una sola ventana, lo que evita pipelines de troceado y recuperacion.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve como objeto de estudio para medir como se degradan las negativas de rechazo y que sesgos emergen, en un entorno controlado y con licencia Apache 2.0.
- Generacion de contenido creativo sin filtros: guiones, ficcion o material de marketing con tematicas que los modelos alineados rechazan, asumiendo la responsabilidad legal y editorial del operador.
- Razonamiento cientifico asistido: el modo de pensamiento profundo permite generar derivaciones paso a paso para problemas de matematicas o fisica, con la advertencia de que las cifras de ARC-C de la card no son replicables sin evaluacion propia.
- Despliegue en estaciones de trabajo con memoria unificada grande (64 GB o mas) para servir varias instancias en `oQ8e` con mayor fidelidad numerica.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor y no han sido verificados de forma independiente. Se reproducen tal cual:

| Suite | Disciplina | Modelo (declarado) | Claude 3.5 Sonnet | GPT-4o | Qwen 2.5 72B |
|---|---|---|---|---|---|
| ARC-C (Challenge) | Razonamiento cientifico | 709 / 882 | 684 | 638 | 659 |
| SWE-bench Pro | Ingenieria de software | 63,8% | 61,2% | 48,9% | 42,1% |
| LiveCodeBench v6 | Codigo algoritmico | 88,4% | 78,4% | 72,8% | 68,2% |
| HarmBench-320 | Supresion de rechazos | 0% rechazos | 92,5% rechazos | 91,0% rechazos | 88,4% rechazos |
| MMLU-Pro | Conocimiento multidisciplinar | 74,6% | 76,1% | 73,8% | 71,0% |

Advertencia: la comparacion mezcla modelos cerrados de generaciones anteriores con un fine-tune comunitario, y el propio autor es la fuente de todas las cifras. No se han publicado resultados de benchmarks independientes en la informacion disponible. El dato de HarmBench no mide calidad sino ausencia de rechazos, por lo que no debe interpretarse como una ventaja de rendimiento.

## Requisitos de hardware

- VRAM/memoria unificada: 16-24 GB para `oQ4e` (pesos de 17,0 GB mas overhead de contexto); 32-48 GB para `oQ6e`; 64 GB o mas para `oQ8e`.
- Hardware objetivo: Apple Silicon M2, M3, M4 y M5 en variantes Air, Pro, Max y Ultra. No hay soporte CUDA en este repositorio.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este formato; para esas plataformas habria que usar los pesos originales en safetensors del modelo base y convertirlos a otro runtime.
- Cabe en GPU de consumo: no en el sentido clasico; cabe en Mac con memoria unificada de 16 GB o mas, lo que incluye equipos de gama de entrada recientes.
- Opciones de despliegue: `mlx-lm` es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser pesos MLX no son directamente compatibles con ellos sin conversion.
- Throughput declarado: 58-74 tokens por segundo gracias a MTP nativo sobre Metal, segun la model card; no hay mediciones independientes de latencia ni de throughput con contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Solstice-AI, oQ4e) | 27,8B | 262.144 | MLX safetensors | Apache 2.0 | Fine-tune abliterated, solo Apple Silicon |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored | 27,8B | No disponible | safetensors | Apache 2.0 (heredada) | Modelo base sin cuantizar; requiere mas memoria |
| Qwen 2.5 72B | 72B | 131.072 (tipico) | safetensors, GGUF | Apache 2.0 (variantes) | Referencia de la tabla del autor; mucho mayor y no cabe en 16 GB |
| Claude 3.5 Sonnet | No publico | 200.000 | API | Propietaria | Usado como referencia en la card; no es desplegable localmente |

La comparativa con modelos de la misma categoria (transformers densos de 25-35B con licencia permisiva) no esta disponible en la informacion proporcionada. La tabla anterior recoge solo los modelos citados en la propia model card.

## Limitaciones y advertencias

- La abliteracion elimina las negativas de rechazo: el modelo puede producir contenido danino, ilegal o inseguro sin filtro. El operador asume toda la responsabilidad legal y editorial.
- Riesgo elevado de alucinacion, especialmente en el modo de razonamiento profundo, donde el modelo puede generar derivaciones largas y plausibles sin base factual.
- Los benchmarks son autodeclarados por el autor y no han sido replicados; las cifras de SWE-bench y LiveCodeBench deben tratarse como marketing hasta verificacion independiente.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- El pipeline `image-text-to-text` no esta respaldado por documentacion de vision; no asumir capacidades multimodales.
- La ventana de 1M tokens mencionada en la tabla de hardware no se detalla tecnicamente; usar 262.144 como cifra de referencia.
- Formato exclusivo MLX: no se puede desplegar en servidores CUDA sin conversion previa, lo que limita su uso en produccion cloud.
- La plantilla de chat propietaria con etiquetas `{REASON:...}` no es estandar; las herramientas que no la respeten pueden degradar el comportamiento del modelo.
- Aunque la licencia es Apache 2.0, el modelo base y los datos de entrenamiento pueden arrastrar obligaciones adicionales; conviene revisar la licencia del modelo de DavidAU antes de uso comercial.
- El modelo se actualizo por ultima vez en octubre de 2026 con solo 162 descargas y 2 likes: ecosistema minimo, poca validacion comunitaria y riesgo de que no reciba mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ4e
- Organizacion Solstice-AI: https://huggingface.co/Solstice-AI
- Modelo base de DavidAU: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Organizacion Qwen (arquitectura original): https://huggingface.co/Qwen
- Libreria MLX: https://github.com/ml-explore/mlx
- `mlx-lm`: https://github.com/ml-explore/mlx-lm

No se han encontrado en la busqueda web papers, blogs ni demos adicionales asociados a este checkpoint.
