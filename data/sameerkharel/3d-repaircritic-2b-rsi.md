# sameerkharel/3D-RepairCritic-2B-RSI

## Resumen

3D-RepairCritic-2B-RSI es un modelo de vision-lenguaje de 2.000 millones de parametros afinado por el usuario de Hugging Face sameerkharel sobre la base unsloth/Qwen3.5-2B. Su proposito es actuar como critico de reparaciones de mallas 3D generadas en Blender: recibe una imagen (render de la escena o de la malla) y texto, y evalua si la reparacion propuesta es correcta, detectando errores y justificando el veredicto.

El modelo forma parte de una familia de tres tamanos (0.8B, 2B y 4B) entrenada mediante un proceso de auto-mejora iterativa (RSI, recursive self-improvement) que combina SFT, GRPO/GSPO y RLVR con recompensas verificables. La version 2B se presenta como el punto de equilibrio de la familia: ocupa aproximadamente 1,6 GB en cuantizacion Q4 con el proyector multimodal, lo que permite ejecutarlo en hardware de borde o en GPU de consumo.

Es relevante porque documenta un caso practico de recuperacion tras un colapso de ventaja cero en GRPO (zero-advantage collapse) en tareas de vision, y porque ofrece un critico especializado y ligero para pipelines de reparacion automatica de mallas 3D, un nicho con pocos modelos publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-2B; detalles internos de atencion no disponibles |
| Parametros totales | 2B (aproximado, segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF (con BF16-mmproj), segun el repo GGUF enlazado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal, 0,8 GB) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 con capacidad de entrada imagen-texto. Sobre esa base se aplico un proceso de entrenamiento en cinco generaciones documentado en la model card: Gen 0 es el modelo base sin tocar; Gen 1 es un SFT balanceado a alta resolucion; Gen 2 aplica GSPO (variante de GRPO) con RSI-1; Gen 3 usa un oraculo 50/50; y Gen 4, la version final, combina un re-anclaje SFT con GSPO estrictamente balanceado 50/50 sobre vision.

El entrenamiento utiliza RLVR (reinforcement learning with verifiable rewards) con recompensas verificables sobre escenas 3D, y los datasets empleados son sameerkharel/3D-RepairCritic-Dataset y sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset. La model card destaca un diagnostico de colapso de ventaja cero en GRPO durante las generaciones 2 y 3 (falsos positivos del 100% en modo solo-imagen) y su recuperacion en la Gen 4 mediante re-anclaje SFT. No se especifican el numero de tokens de entrenamiento ni la composicion detallada de los datasets.

## Capacidades

- Evaluacion critica de reparaciones de mallas 3D a partir de imagenes renderizadas y texto.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento en modo solo-imagen y modo completo (imagen mas contexto textual), segun las metricas de la model card.
- Generacion de texto conversacional en ingles.
- Entrenado con tecnicas de RL verificable (GRPO/GSPO/RLVR) orientadas a juicios binarios o categorizados sobre reparaciones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Validacion automatica en pipelines de reparacion de mallas: tras un paso de auto-reparacion en Blender (por ejemplo, relleno de agujeros o correccion de normales), el modelo recibe el render resultante y emite un veredicto sobre si la reparacion es correcta, permitiendo filtrar iteraciones antes de exportar el asset.
- Control de calidad en activos 3D para videojuegos: integrado en un pipeline de CI que renderiza cada malla entregada y usa el critico para detectar artefactos geometricos o de tela antes de la revision humana.
- Asistente de depuracion para artistas tecnicos: el modelo actua como critico conversacional que explica por que una reparacion concreta falla, aprovechando el modo imagen-texto y su entrenamiento en juicios de reparacion.
- Filtrado de datos de entrenamiento: usar el critico para etiquetar pares (malla danada, malla reparada) en la construccion de datasets de reparacion 3D, reduciendo el coste de anotacion manual.
- Despliegue en borde o en estaciones de trabajo modestas: con ~1,6 GB en Q4_K_M y proyector multimodal BF16, puede ejecutarse via llama-server en equipos sin GPU dedicada o con GPU de consumo, sirviendo como servicio local de critica dentro de Blender o de un pipeline de escritorio.
- Evaluacion comparativa de algoritmos de reparacion: el modelo sirve como juez automatico para comparar dos metodos de reparacion sobre el mismo conjunto de escenas, dado que su salida es un juicio estructurado y reproducible.
- Monitorizacion de regresiones en herramientas de modelado: ejecutar el critico sobre un conjunto fijo de escenas (las 280 escenas bloqueadas que usa el autor) para detectar si una nueva version de una herramienta de reparacion empeora resultados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 280 escenas no vistas (n = 280). Las columnas "Img-Only" y "Full" indican modo solo-imagen y modo con contexto textual completo; "FP" es tasa de falsos positivos.

| Generacion | Real+Cloth Img-Only | Real+Cloth Full | Proc 200 Img-Only | Proc 200 Full |
|---|---|---|---|---|
| Gen 0: Qwen3.5-2B sin tocar | 26,2% (21,4% FP) | 6,2% (28,6% FP) | 19,4% (20,0% FP) | 24,3% (37,8% FP) |
| Gen 1: SFT alta resolucion | 38,8% (0,0% FP) | 88,3% (0,0% FP) | 42,2% (0,0% FP) | 83,7% (0,0% FP) |
| Gen 2: RSI-1 GSPO | 49,2% (100,0% FP) | 98,3% (0,0% FP) | 63,5% (100,0% FP) | 89,8% (0,0% FP) |
| Gen 3: RSI-2 oraculo 50/50 | 50,0% (100,0% FP) | 95,8% (0,0% FP) | 64,0% (100,0% FP) | 90,3% (0,0% FP) |
| Gen 4: SFT re-anclaje + GSPO 50/50 | 68,8% (21,4% FP) | 92,1% (0,0% FP) | 79,0% (4,4% FP) | 87,1% (0,0% FP) |

Comparativa dentro de la familia (mismas 280 escenas):

| Modelo | Huella Q4 + mmproj | Real+Cloth Img-Only | Real+Cloth Full | Proc 200 Img-Only | Proc 200 Full |
|---|---|---|---|---|---|
| 3D-RepairCritic-0.8B-RSI | 702 MB | 67,5% | 93,8% | 64,3% | 77,2% |
| 3D-RepairCritic-2B-RSI | ~1,6 GB | 68,8% | 92,1% | 79,0% | 87,1% |
| 3D-RepairCritic-4B-v2.0-GSPO | 3,50 GB | 97,5% | 100,0% | 94,2% | 98,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en Q4_K_M con proyector multimodal BF16; el repo principal en safetensors ocupa 0,8 GB en disco (pesos en precision reducida o parcial).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; tambien ejecutable en CPU mediante llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) con margen amplio. Tambien en dispositivos de borde tipo Raspberry Pi o mini-PC, segun el enfoque edge-ai declarado por el autor.
- Opciones de despliegue: llama.cpp / llama-server (comando documentado: `llama-server -hf sameerkharel/3D-RepairCritic-2B-RSI-GGUF:Q4_K_M --port 8080`), Ollama y otros runners compatibles con GGUF. vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Real+Cloth Full) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-2B-RSI | 2B | no disponible | 92,1% | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| 3D-RepairCritic-0.8B-RSI | 0,8B | no disponible | 93,8% | no disponible | Hugging Face |
| 3D-RepairCritic-4B-v2.0-GSPO | 4B | no disponible | 100,0% | no disponible | Hugging Face |
| Qwen3.5-2B (base) | 2B | no disponible | 6,2% en la tarea | no disponible | Hugging Face (unsloth/Qwen3.5-2B) |

No se conocen modelos publicos comparables fuera de esta familia para la tarea especifica de critica de reparaciones de mallas 3D en Blender.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles; no hay soporte multilingue declarado.
- Riesgo de falsos positivos en modo solo-imagen: la Gen 4 reporta un 21,4% de FP en Real+Cloth Img-Only y un 4,4% en Proc 200 Img-Only. En modo completo (con contexto textual) los FP son del 0,0% en las metricas publicadas, pero el rendimiento baja ligeramente respecto a la Gen 3 (92,1% frente a 95,8% en Real+Cloth Full).
- El modelo es un critico especializado en reparaciones de mallas 3D; no es un modelo de proposito general y su comportamiento fuera de ese dominio no esta documentado.
- La evaluacion se limita a 280 escenas bloqueadas del propio autor; no hay validacion independiente ni benchmarks estandar publicados.
- La model card documenta un colapso de ventaja cero en GRPO durante las generaciones 2 y 3, lo que indica sensibilidad del entrenamiento RL a la distribucion de recompensas; cualquier reentrenamiento o ajuste fino deberia tenerlo en cuenta.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar las condiciones del modelo base Qwen3.5-2B, cuya licencia no se detalla en la informacion disponible.
- El repo tiene 0 descargas y 1 like en el momento de la consulta; es un modelo reciente y sin adopcion comunitaria documentada.
- No se especifican la longitud de contexto ni los detalles de arquitectura interna (tipo de atencion, capas, cabezas), lo que limita la planificacion de despliegues con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-2B-RSI
- GGUF (Q4_K_M, Q8_0 + BF16-mmproj): https://huggingface.co/sameerkharel/3D-RepairCritic-2B-RSI-GGUF
- Miembro 0.8B de la familia: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI
- Miembro 4B de la familia: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Dataset principal: https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-Dataset
- Dataset RealMesh-Cloth: https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
