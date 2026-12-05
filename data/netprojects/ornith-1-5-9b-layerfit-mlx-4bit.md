# netprojects/Ornith-1.5-9B-LayerFit-MLX-4bit

## Resumen

Ornith-1.5-9B-LayerFit-MLX-4bit es una cuantizacion de 4 bits del modelo Ornith-1.5-9B (desarrollado por el equipo Ornith), publicada por NetProjects y optimizada especificamente para Apple Silicon mediante la tecnica LayerFit. El modelo original es un transformer de 9.400 millones de parametros orientado a tareas de codigo y agentes, con soporte multimodal de entrada texto e imagen y una ventana de contexto que no se detalla en la informacion disponible.

La relevancia de esta build radica en su estrategia de cuantizacion: en lugar de asignar el mismo numero de bits a todas las capas, LayerFit mide la sensibilidad de cada componente (atencion, bloques de atencion lineal, MLP, embeddings y cabeza de salida) y distribuye el presupuesto de bits donde mas reduce el error. Segun la model card, con el mismo tamano en disco que una cuantizacion estandar de 4 bits, la build LayerFit alcanza un 90,0% de acuerdo top-1 con bf16 frente al 87,6% de la estandar, y reduce la divergencia KL un 38% (0,0628 frente a 0,1006).

El resultado es un paquete de 5,9 GB en disco que se ejecuta en Macs con 16 GB de memoria unificada, con licencia MIT y compatibilidad con mlx-vlm y mlx-lm, lo que permite desplegarlo localmente como servidor compatible con OpenAI para agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y atencion completa (derivada de qwen3_5), multimodal texto-imagen |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixta por capa (LayerFit); existe build de 3 bits del mismo autor |
| Idiomas soportados | no disponible (la model card menciona pasajes multilingues en el harness de evaluacion) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (repo de 6,0 GB) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea una arquitectura transformer que combina bloques de atencion completa con bloques de atencion lineal, segun se deduce de la descripcion de LayerFit, que distingue explicitamente entre "attention", "linear-attention blocks" y "MLP" en cada capa. El tag qwen3_5 sugiere una base arquitectonica de la familia Qwen 3.5. El modelo es multimodal de entrada (image-text-to-text) y esta orientado a tareas de codigo y agentes.

Sobre el entrenamiento del modelo original no se proporciona informacion en la documentacion disponible: no se detallan el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de esta build es LayerFit, un procedimiento de busqueda por capa que mide la degradacion de cada componente a baja precision y asigna mas bits a las partes mas sensibles dentro de un presupuesto de tamano fijo. La receta exacta se publica en `layerfit-recipe.json`. El modelo piensa antes de responder por defecto, usando etiquetas think.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento previo activado por defecto (etiquetas think).
- Generacion y edicion de codigo, con enfasis declarado en tareas de agente de programacion.
- Entrada de imagenes: procesa texto e imagen (pipeline image-text-to-text), con soporte para pasar imagenes mediante `--image` en mlx_vlm.
- Soporte de agentes: la model card incluye un servidor compatible con OpenAI pensado para agentes de codigo.
- Capacidades multilingues: el harness de evaluacion de LayerFit emplea pasajes en varios idiomas, aunque no se enumeran los idiomas soportados.
- Integracion con LM Studio y mlx-lm, ademas de mlx-vlm.
- Muestreo recomendado para codigo: temperatura 0,6, top_p 0,95, top_k 20.

## Casos de uso

- Agente de codigo en local sobre Mac: el modelo puede ejecutarse como servidor compatible con OpenAI (`mlx_vlm.server`) y conectarse a herramientas de agente que consuman esa API, aprovechando sus resultados declarados en SWE-bench Verified (70,6) para tareas de resolucion de issues.
- Asistencia de programacion en el IDE: con 5,9 GB en disco y 16 GB de memoria recomendados, se puede mantener cargado en un MacBook para autocompletado, refactorizacion y explicacion de codigo sin conexion a la nube.
- Automatizacion de tareas de terminal: su puntuacion en Terminal-Bench 2.1 (46,2) lo hace adecuado para agentes que ejecutan comandos y validan resultados en entornos de shell.
- Generacion de codigo a partir de capturas o diagramas: al aceptar entrada de imagen, permite transformar mockups, diagramas de arquitectura o capturas de error en codigo o explicaciones.
- Prototipado de pipelines de CI/CD: puede integrarse en scripts que revisan diffs, generan pruebas o resumen cambios, ejecutandose en hardware Apple ya disponible en el equipo de desarrollo.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye la receta LayerFit y datos comparativos frente a cuantizacion estandar, lo que lo convierte en un caso de estudio reproducible para investigar tecnicas de cuantizacion mixta.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: un servidor local con mlx-vlm puede dar servicio a varios desarrolladores sin coste de API.

## Benchmarks y rendimiento

Resultados publicados por el equipo Ornith para el modelo base a precision completa:

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified (OpenHands) | 70,6 |
| Terminal-Bench 2.1 (Terminus-2) | 46,2 |
| SWE-bench Pro | 47,5 |
| NL2Repo | 32,4 |

Comparativa de cuantizacion publicada por NetProjects (mismo tamano, mismo test, contra la conversion bf16 en MLX del propio autor):

| Build | Acuerdo top-1 con bf16 | Error KL | GSM8K (20) |
|---|---|---|---|
| Estandar 4 bits | 87,6% | 0,1006 | 19/20 |
| LayerFit 4 bits | 90,0% | 0,0628 | 17/20 |

El harness emplea pasajes reservados en varios idiomas y GSM8K con el modo de pensamiento desactivado, medido en un MacBook Pro M5 Max el 28 de noviembre de 2026.

## Requisitos de hardware

- VRAM/memoria unificada: 16 GB recomendados para la build de 4 bits (5,9 GB en disco); la build de 3 bits (4,8 GB) puede funcionar con 8 GB de forma ajustada o con 16 GB.
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX); probado en MacBook Pro M5 Max.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato MLX no esta pensado para CUDA.
- Despliegue: mlx-vlm (generacion y servidor compatible con OpenAI), mlx-lm y LM Studio. Probado con mlx-vlm 0.7.11.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B LayerFit MLX 4-bit | 9,4 B | no disponible | Codigo y agentes, multimodal, Apple Silicon | MIT | Hugging Face (143 descargas) |
| Ornith-1.5-9B LayerFit MLX 3-bit | 9,4 B | no disponible | Igual, menor huella (4,8 GB) | MIT | Hugging Face |
| Ornith-1.5-9B (original) | 9,4 B | no disponible | Codigo y agentes, multimodal, precision completa | MIT | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: el acuerdo top-1 con bf16 es del 90,0%, no del 100%, y en GSM8K la build LayerFit obtiene 17/20 frente a 19/20 de la cuantizacion estandar, por lo que no domina en todas las tareas.
- El formato MLX limita el uso a Apple Silicon; no es desplegable en GPUs NVIDIA ni en servidores x86 convencionales.
- No se detallan sesgos conocidos, riesgos de alucinacion especificos ni la lista de idiomas soportados; deben evaluarse empiricamente antes de produccion.
- La longitud de contexto no se especifica, lo que impide planificar cargas con prompts largos sin verificacion previa.
- El modo de pensamiento activado por defecto incrementa el consumo de tokens y la latencia; para tareas simples conviene desactivarlo.
- La licencia MIT permite uso comercial, pero la build no esta afiliada al equipo Ornith ni a DeepReinforce; LayerFit es una marca registrada de NetProjects.
- El modelo tiene un volumen de adopcion bajo (143 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Ornith-1.5-9B-LayerFit-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Ornith-1.5-9B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- NetProjects: https://netprojects.com
