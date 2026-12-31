# netprojects/Ornith-1.5-9B-LayerFit-MLX-4bit

## Resumen

Ornith-1.5-9B-LayerFit-MLX-4bit es una cuantizacion en 4 bits del modelo ornith-ai/Ornith-1.5-9B, un modelo de 9.000 millones de parametros orientado a tareas de codigo y agentes, realizada por NetProjects (Paris Michalas) para su ejecucion en Apple Silicon mediante MLX. La cuantizacion emplea LayerFit, una tecnica de busqueda por capa que asigna presupuestos de bits distintos a atencion, bloques de atencion lineal, MLP, embeddings y cabeza de salida segun la sensibilidad medida de cada componente, en lugar de aplicar una cuantizacion uniforme.

El resultado ocupa 5,9 GB en disco y acepta entrada de texto e imagen, con un pipeline image-text-to-text gestionado por mlx-vlm. Es relevante porque permite ejecutar un modelo de 9B con capacidades de agente y vision en Macs con 16 GB de memoria unificada, manteniendo una fidelidad al modelo bf16 superior a la de una cuantizacion 4-bit estandar segun las mediciones del autor de la conversion.

La ficha describe la cuantizacion, no el modelo original: los datos de arquitectura, entrenamiento y benchmarks del modelo base provienen de lo publicado por el equipo Ornith y de la model card de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atencion lineal (segun la model card de la conversion); detalles completos no disponibles |
| Parametros totales | 9B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con precision mixta por capa (LayerFit); existe tambien un build de 3 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

La model card de la conversion indica que el modelo base combina bloques de atencion con bloques de atencion lineal, y que LayerFit mide la degradacion de cada componente (atencion, bloques de atencion lineal, MLP por capa, embeddings y cabeza de salida) al reducir bits, para despues distribuir el presupuesto de cuantizacion donde mas ayuda. La receta exacta de asignacion de bits esta en el archivo `layerfit-recipe.json` del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card menciona que el modelo razona antes de responder mediante etiquetas think activadas por defecto, lo que sugiere un entrenamiento orientado a razonamiento, pero no se detallan los metodos. Los datos de evaluacion de LayerFit se midieron en un MacBook Pro M5 Max el 28 de noviembre de 2026, comparando los pesos cuantizados frente a una conversion bf16 en MLX del mismo autor.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think).
- Generacion y edicion de codigo, con orientacion especifica a tareas de agente de programacion.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, soporte `--image` en mlx_vlm).
- Uso como agente de codigo mediante servidor compatible con la API de OpenAI (`mlx_vlm.server`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local sobre Apple Silicon: el modelo puede ejecutarse como servidor OpenAI-compatible con `mlx_vlm.server` y conectarse a herramientas de agente de codigo (el modelo base reporta resultados en SWE-bench Verified con OpenHands), lo que permite automatizar tareas de reparacion de codigo sin salir del Mac.
- Asistente de programacion en el editor: con 5,9 GB en disco y 16 GB de memoria unificada recomendados, puede integrarse en LM Studio o en flujos mlx-lm para autocompletado y generacion de funciones, con muestreo sugerido de temperatura 0,6, top_p 0,95 y top_k 20.
- Revision de capturas y diagramas tecnicos: al aceptar entrada de imagen, sirve para describir capturas de error, interpretar diagramas de arquitectura o extraer texto de imagenes dentro de un flujo de desarrollo.
- Automatizacion de tareas de terminal: el modelo base reporta Terminal-Bench 2.1 con Terminus-2, por lo que la cuantizacion es candidata para agentes que ejecutan comandos en entornos controlados.
- Generacion de repositorios a partir de lenguaje natural: el modelo base reporta NL2Repo, lo que permite prototipar proyectos pequenos desde una descripcion textual en local.
- Evaluacion y experimentacion en investigacion: al ser una cuantizacion con receta reproducible (`layerfit-recipe.json`) y licencia MIT, es util para estudiar el impacto de la precision mixta por capa en modelos de 9B.
- Despliegue sin conexion en entornos con requisitos de privacidad: al ejecutarse integramente en local con MLX, evita enviar codigo propietario a servicios externos.

## Benchmarks y rendimiento

El autor de la conversion publica una comparacion entre cuantizacion 4-bit estandar y LayerFit 4-bit, medida frente a su conversion bf16 en MLX con pasajes reservados en varios idiomas y GSM8K con el modo de pensamiento desactivado:

| Prueba (mismo tamano) | Concordancia Top-1 con bf16 | Error KL | GSM8K (20) |
|---|---|---|---|
| 4-bit estandar | 87,6 % | 0,1006 | 19/20 |
| LayerFit 4-bit | 90,0 % | 0,0628 (38 % menor) | 17/20 |

Resultados publicados por el equipo Ornith para el modelo base a precision completa:

| Benchmark | Resultado | Entorno |
|---|---|---|
| SWE-bench Verified | 70,6 | OpenHands |
| Terminal-Bench 2.1 | 46,2 | Terminus-2 |
| SWE-bench Pro | 47,5 | no disponible |
| NL2Repo | 32,4 | no disponible |

No hay benchmarks publicados especificamente para esta cuantizacion 4-bit en SWE-bench ni en Terminal-Bench; los datos anteriores corresponden al modelo base en precision completa.

## Requisitos de hardware

- VRAM/memoria: 5,9 GB de pesos en disco; el autor recomienda 16 GB de memoria unificada en Mac. El build de 3 bits (4,8 GB) se sugiere para 8 GB (ajustado) o 16 GB.
- GPU recomendadas: Apple Silicon exclusivamente (MLX); probado en MacBook Pro M5 Max con mlx-vlm 0.7.11. No es ejecutable en GPU NVIDIA con este formato.
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm (`mlx_vlm.generate` y `mlx_vlm.server`), mlx-lm, LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-LayerFit-MLX-4bit (esta ficha) | 9B (no verificado) | no disponible | MLX safetensors | MIT | Solo Apple Silicon; 5,9 GB |
| netprojects/Ornith-1.5-9B-LayerFit-MLX-3bit | 9B (no verificado) | no disponible | MLX safetensors | MIT | 4,8 GB; menor fidelidad, menor huella |
| ornith-ai/Ornith-1.5-9B | 9B (no verificado) | no disponible | no disponible | MIT | Modelo base a precision completa; benchmarks publicados |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad frente a bf16: 90,0 % de concordancia Top-1 y 17/20 en GSM8K frente a 19/20 del 4-bit estandar, por lo que el rendimiento en tareas de razonamiento matematico puede degradarse.
- Los benchmarks de SWE-bench y Terminal-Bench corresponden al modelo base en precision completa, no a esta cuantizacion; no deben extrapolarse sin verificar.
- El modelo esta limitado a Apple Silicon: no hay pesos GGUF ni safetensors estandar para GPU NVIDIA en este repositorio.
- El recuento de parametros de 9B no esta verificado; no debe inferirse VRAM a partir del mismo.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este modelo.
- El modo de pensamiento activado por defecto incrementa el numero de tokens generados y la latencia; para tareas simples conviene desactivarlo.
- La licencia MIT permite uso comercial, pero el aviso del autor indica que la conversion no esta afiliada al equipo Ornith ni a DeepReinforce; LayerFit es marca registrada de NetProjects.
- El modelo base esta orientado a codigo y agentes; su comportamiento en dominios generales no esta documentado.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/netprojects/Ornith-1.5-9B-LayerFit-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Ornith-1.5-9B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- NetProjects: https://netprojects.com
