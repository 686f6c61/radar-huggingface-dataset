# netprojects/CCORE-Web-Coder-4B-MLX-8bit

## Resumen

CCORE-Web-Coder-4B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo ccore/CCORE-Web-Coder-4B, un modelo de generacion de paginas web completas entrenado a partir de Qwen3.5-4B-Base. Lo publica netprojects (Paris Michalas) como conversion MLX del original de ccore, orientada a ejecucion local en Macs con memoria unificada. El modelo recibe un brief de diseno breve y devuelve una pagina React completa, y ademas acepta entrada de imagen (pipeline image-text-to-text).

El modelo base fue entrenado sobre 3.500 briefs de diseno emparejados con paginas React completas del dataset publico CCORE-Web-Designs. Esta build de 8 bits ocupa 5,1 GB en disco (5,2 GB de repositorio) y esta pensada para ejecutarse en un Mac de 8 GB. Frente a la build de 6 bits, mantiene una concordancia top-1 del 98,6 % con la conversion bf16 de referencia (KL de 0,0019), lo que la hace la opcion de mayor fidelidad de las dos publicadas.

Su relevancia practica es acotada pero clara: permite generar paginas web completas de forma local en hardware Apple Silicon sin GPU dedicada, con soporte de modo de razonamiento activado por defecto (etiquetas think) y una ventana de salida amplia, ya que una pagina completa suele requerir unos 20.000 tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3.5-4B-Base; pipeline image-text-to-text) |
| Parametros totales | no disponible (el nombre indica 4B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien build de 6 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Se sabe que ccore/CCORE-Web-Coder-4B fue entrenado desde Qwen3.5-4B-Base sobre 3.500 briefs de diseno emparejados con paginas React completas procedentes del dataset publico CCORE-Web-Designs. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta entradas de imagen ademas de texto.

Esta build concreta es una cuantizacion MLX en 8 bits convertida desde la revision `2a2d622` del modelo original. El autor reporta una concordancia top-1 del 98,6 % con su conversion bf16 de referencia y una divergencia KL de 0,0019, medidas sobre 12 prompts de 96 tokens en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de paginas web completas en React a partir de un brief de diseno breve.
- Entrada multimodal: acepta imagenes junto con el texto (pipeline image-text-to-text, con `--image` en mlx_vlm).
- Modo de razonamiento activado por defecto mediante etiquetas think antes de responder.
- Generacion de codigo orientada a web (HTML, CSS, React) con salidas largas de hasta ~20.000 tokens.
- Conversacional (tag `conversational`).
- No hay informacion disponible sobre tool calling, function calling, soporte de agentes, capacidades multilingues ni otras modalidades (audio).

## Casos de uso

- Generacion de landing pages locales: a partir de un brief corto (por ejemplo, "landing page para una panaderia griega con hero, menu, horario y formulario de contacto"), el modelo produce la pagina React completa, ejecutable en un Mac de 8 GB sin GPU dedicada.
- Prototipado rapido de interfaces web: permite iterar sobre briefs de diseno en local antes de pasar a un entorno de desarrollo, aprovechando el modo de razonamiento para planificar la estructura de la pagina.
- Generacion de codigo a partir de capturas o mockups: al aceptar imagen como entrada, puede usarse para convertir una referencia visual en una implementacion React.
- Automatizacion de maquetas para agencias o freelancers: integrable en un servidor compatible con OpenAI (`mlx_vlm.server`) para servir peticiones desde herramientas internas.
- Evaluacion de modelos de codigo en Apple Silicon: util como banco de pruebas local para comparar builds de 6 y 8 bits en tareas de generacion web.
- Educacion y demos: ejecucion en portatiles Mac para demostrar generacion de codigo web sin infraestructura en la nube.

## Benchmarks y rendimiento

La model card del modelo original no publica resultados de benchmarks. La unica metrica disponible es la fidelidad de la cuantizacion frente a la conversion bf16:

| Build | Tamano | Concordancia top-1 con bf16 | KL | Memoria Mac sugerida |
|---|---|---|---|---|
| MLX-6bit (recomendada) | 4,1 GB | 97,2 % | 0,0097 | 8 GB |
| MLX-8bit (esta build) | 5,1 GB | 98,6 % | 0,0019 | 8 GB |

Medido sobre 12 prompts de 96 tokens en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: 5,1 GB en disco; el autor indica que cabe en un Mac de 8 GB de memoria unificada.
- GPU: orientado a Apple Silicon (MLX); no hay datos para GPU NVIDIA o AMD.
- Cabe en consumer hardware de Apple Silicon; no se especifican modelos concretos de Mac compatibles mas alla del MacBook Pro M5 Max usado en las pruebas.
- Despliegue: `mlx-vlm` (generacion CLI y servidor compatible con OpenAI), con tags para `mlx-lm` y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/CCORE-Web-Coder-4B-MLX-8bit | no disponible (nombre indica 4B) | no disponible | MLX 8 bits | Apache-2.0 | Esta build; 98,6 % de concordancia con bf16 |
| netprojects/CCORE-Web-Coder-4B-MLX-6bit | no disponible (nombre indica 4B) | no disponible | MLX 6 bits | Apache-2.0 | 4,1 GB; 97,2 % de concordancia; recomendada por el autor |
| ccore/CCORE-Web-Coder-4B | no disponible (nombre indica 4B) | no disponible | no disponible | Apache-2.0 | Modelo original sin cuantizar para MLX |

No se dispone de informacion sobre otros modelos comparables de generacion web en el material proporcionado.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks de tarea del modelo original; el rendimiento real en generacion web no esta cuantificado.
- Riesgo de alucinacion en codigo y contenido no evaluado en la informacion disponible.
- El modo de razonamiento esta activado por defecto y una pagina completa puede consumir unos 20.000 tokens de salida; con un limite de 8K la generacion puede cortarse antes de cerrar el HTML.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- La cuantizacion introduce divergencia respecto al bf16 (98,6 % de concordancia top-1 en la prueba del autor), por lo que puede degradar casos limite.
- Requiere hardware Apple Silicon y la libreria mlx-vlm (probado con 0.7.11); no es portable a otros ecosistemas sin reconversion.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a ccore.
- El recuento de parametros no esta verificado; no debe inferirse VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/CCORE-Web-Coder-4B-MLX-8bit
- Modelo base: https://huggingface.co/ccore/CCORE-Web-Coder-4B
- Build de 6 bits: https://huggingface.co/netprojects/CCORE-Web-Coder-4B-MLX-6bit
- Dataset: https://huggingface.co/datasets/ccore/CCORE-Web-Designs
- Autor de la conversion: https://netprojects.com
