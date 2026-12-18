# Vaibahv/Blender-BPY-2B

## Resumen

Blender-BPY-2B es un adaptador LoRA de 42 MB (bundle de 61 MB) entrenado sobre el modelo base Qwen/Qwen3.5-2B para generar scripts Python de Blender (bpy) ejecutables y multicomponente a partir de especificaciones en lenguaje natural. Lo desarrolla el autor Vaibahv mediante la plataforma Adaption AutoScientist, con un enfoque de generacion de activos 3D procedurales orientado a Blender 5.3.0.

El modelo resuelve un problema concreto: convertir descripciones textuales de objetos o escenas en codigo bpy que se ejecuta sin errores en modo headless, produce geometria no degenerada con materiales asignados y queda apoyado en el plano Z = 0. Es relevante porque permite pipelines de generacion de activos 3D programaticos en hardware de consumo (16 GB de Apple Silicon o portatiles con una sola GPU), sin depender de modelos de difusion 3D ni de servicios en la nube.

Al ser un adaptador PEFT sobre un modelo de 2B de parametros, la huella de almacenamiento es minima (0,1 GB en el repositorio) y la inferencia es viable en equipos modestos. La evaluacion independiente del autor reporta una tasa de exito de ejecucion en Blender del 50,0% en el conjunto held-out, frente al 0,0% del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B (Qwen3_5ForConditionalGeneration) |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=32; 96 tensores lora_B no nulos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar de transformers/MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 42 MB; bundle de 61 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 cargado en transformers mediante AutoModelForImageTextToText (clase Qwen3_5ForConditionalGeneration), lo que implica que el modelo base es multimodal texto-imagen y que el adaptador se engancha sobre los pesos del language_model. El ajuste es un LoRA supervisado con r=16, alpha=32, dropout=0,05, weight_decay=0,01, 2 epocas, learning rate 8e-5 y scheduler coseno, con 96 tensores lora_B no nulos distribuidos en las proyecciones q/k/v/o y gate/up/down. El entrenamiento se realizo con Adaption AutoScientist (metodo instruction, target_win_rate=0,85, max_iterations=2, run de 61 minutos y 44 segundos).

El dataset consta de 1.181 pares instruccion-script verificados por ejecucion, repartidos en 8 categorias: architecture (221), electronics (103), environment (101), furniture (324), household (110), mechanical (107), scifi (115) y vehicles (100). Cada ejemplo paso por un gate de verificacion en Blender 5.3.0 headless (--background --factory-startup) con cinco criterios: AST de Python valido sin imports prohibidos de sistema operativo o red, ejecucion limpia sin excepciones, al menos 2 objetos mesh con 24 vertices y 12 caras totales, al menos un material asignado con sockets ShaderNodeBsdfPrincipled de Blender 5.3, y bounds 3D no degenerados centrados horizontalmente (|cx|, |cy| <= 0,75 m) y apoyados cerca de Z = 0 (|min_z| <= 0,20 m). La convergencia de entrenamiento paso de una perdida de 0,5708 en el paso 1 a 0,1777 en el paso 48, con eval_loss final de 0,2150 y norma de gradiente de 0,747 a 0,155. El autor reporta una win rate frente al modelo base de 0,9956 (99,56%).

## Capacidades

- Generacion de codigo Python para la API bpy de Blender 5.3.0, con scripts multicomponente y ejecutables en modo headless.
- Generacion procedural de geometria 3D mediante primitivas multiples y bmesh, orientada a CAD y props.
- Asignacion de materiales con ShaderNodeBsdfPrincipled y sockets compatibles con Blender 5.3.
- Cumplimiento de restricciones geometricas: bounds no degenerados, centrado horizontal y apoyo en Z = 0.
- Cobertura de 8 dominios de activos: arquitectura, electronica, entorno, mobiliario, hogar, mecanica, ciencia ficcion y vehiculos.
- Exportacion programatica a formatos .glb, .gltf y .obj dentro de pipelines de Blender.
- Capacidades heredadas del modelo base Qwen3.5-2B (generacion de texto y vision, segun la clase Qwen3_5ForConditionalGeneration), aunque el ajuste se orienta exclusivamente a generacion de scripts bpy.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado en la model card).

## Casos de uso

- Prototipado rapido de activos 3D: a partir de una descripcion textual ("una mesa de comedor de madera con cuatro patas"), el modelo genera un script bpy que crea la geometria, le asigna material y la apoya en Z = 0, listo para ejecutarse en Blender 5.3.0 headless.
- Pipelines de exportacion automatizada: el script generado puede ejecutarse en lote con --background --factory-startup y exportar cada activo a .glb, .gltf o .obj, integrándose en flujos de CI/CD de contenido 3D.
- Generacion de mobiliario y props para escenas de videojuego o arquitectura: la categoria furniture (324 ejemplos) y architecture (221 ejemplos) del dataset respaldan la generacion de piezas con materiales Principled BSDF compatibles con Blender 5.3.
- Creacion de activos de ciencia ficcion y vehiculos para previsualizacion: las categorias scifi (115) y vehicles (100) permiten generar conceptos geometricos rapidos antes de un modelado manual detallado.
- Educacion y documentacion tecnica de bpy: el modelo produce codigo comentado y estructurado que sirve como ejemplo de uso de primitivas, bmesh y nodos de material en Blender 5.3.
- Automatizacion en hardware de consumo: al ser un adaptador de 42 MB sobre un modelo de 2B, puede ejecutarse en portatiles con 16 GB de Apple Silicon o una sola GPU, habilitando generacion de activos 3D sin infraestructura en la nube.
- Generacion de activos para entornos de simulacion o robotica: las categorias mechanical (107), electronics (103) y environment (101) permiten crear geometria de referencia para escenas simuladas con bounds controlados.

## Benchmarks y rendimiento

Evaluacion local independiente del autor con mlx-lm y Blender 5.3.0 headless:

| Split / Modelo | N | Syntax & Import Pass | Blender 5.3 Exec & Geom Pass | Avg Objs (Pass) | Avg Verts (Pass) |
|---|---:|---:|---:|---:|---:|
| Held-Out — Base Qwen/Qwen3.5-2B | 32 | 50,0% (16/32) | 0,0% (0/32) | 0,0 | 0,0 |
| Held-Out — Blender-BPY-2B | 32 | 93,75% (30/32) | 50,0% (16/32) | 8,5 | 756,9 |
| Unseen OOD — Blender-BPY-2B | 10 | 90,0% (9/10) | 40,0% (4/10) | 22,5 | 390,0 |

El modelo base no fue evaluado por separado en los 10 prompts OOD sin solapamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA de 42 MB sobre un modelo base de 2B, la huella dominante es la del modelo base (del orden de 4-6 GB en bfloat16, estimacion orientativa no confirmada en la model card).
- GPU recomendadas: no disponible. El autor menciona ejecucion en 16 GB de Apple Silicon y portatiles con una sola GPU.
- Cabe en GPU de consumo: si, segun el autor, en equipos con 16 GB de memoria unificada (Apple Silicon) o una unica GPU de portatil.
- Opciones de despliegue: transformers + peft (carga y fusion con merge_and_unload o el script scripts/merge_lora.py del repositorio de GitHub); evaluacion local realizada con mlx-lm; ejecucion de los scripts generados con Blender 5.3.0 en modo --background --factory-startup.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea bpy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blender-BPY-2B (este) | Adaptador LoRA sobre 2B | No disponible | 50,0% exec pass (held-out, N=32) | Apache 2.0 | Hugging Face, GitHub, Kaggle |
| Base Qwen/Qwen3.5-2B | 2B | No disponible | 0,0% exec pass (held-out, N=32) | No disponible en la informacion | Hugging Face |
| Alternativas especificas de generacion bpy | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables especializados en generacion de scripts bpy en la informacion proporcionada. La unica comparativa documentada es frente al modelo base sin ajustar, donde el adaptador mejora la tasa de ejecucion en Blender del 0,0% al 50,0% y la tasa de sintaxis e imports del 50,0% al 93,75%.

## Limitaciones y advertencias

- Casos limite de API: el mayor modo de fallo de ejecucion restante (7 de 16 fallos en runtime en held-out) consiste en pasar una secuencia de 5 elementos a un socket RGBA de 4 elementos del Principled BSDF, lo que provoca un ValueError.
- Ejecucion no equivale a ensamblaje: la verificacion determinista en Blender garantiza sintaxis, compatibilidad de API y apoyo en Z = 0, pero no impone contacto espacial ni orientacion correcta de cada subcomponente; algunas ejecuciones validas presentan piezas flotantes o mal orientadas.
- Estilo de malla: el modelo esta orientado a geometria CAD y props con primitivas multiples y bmesh, no a escultismo organico de alto poligonaje ni a texturizado con UV painting.
- Idioma: solo ingles declarado; las instrucciones en castellano no estan cubiertas por el entrenamiento.
- Dependencia de version: los scripts generados apuntan a Blender 5.3.0 y a los sockets de ShaderNodeBsdfPrincipled de esa version; pueden fallar en versiones anteriores o posteriores.
- Riesgo de alucinacion de API: aunque el ajuste reduce errores, el modelo puede generar llamadas a funciones bpy inexistentes o argumentos incorrectos, por lo que se recomienda ejecutar siempre el gate de verificacion en headless antes de usar los activos.
- Licencia: Apache 2.0 para el adaptador; el uso comercial esta permitido, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B, no detallada en la informacion disponible.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor no reporta evaluaciones por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Vaibahv/Blender-BPY-2B
- GitHub: https://github.com/Vaibhav9535/Blender-BPY-2B
- Kaggle: https://www.kaggle.com/models/vaibhavg9535/blender-bpy-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
