# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo660-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-grpo660-lora es un adaptador LoRA entrenado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El objetivo del entrenamiento es especializar un modelo muy pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador se entrena mediante Group Relative Policy Optimization (GRPO), partiendo directamente del modelo instructivo base, sin una fase previa de supervised fine-tuning.

El modelo es relevante porque demuestra que es posible especializar un modelo de 0,5B en una tarea concreta (function calling con abstención) en aproximadamente media hora de entrenamiento en una GPU de consumo, con ganancias medibles en exactitud de llamadas a herramientas (xLAM ETC pasa de 63,84% a 65,85%) y en deteccion de irrelevancia (de 66,93% a 67,74%). Es un caso de estudio de post-entrenamiento eficiente mas que un modelo de proposito general.

El repositorio contiene unicamente los pesos del adaptador (PEFT/LoRA), no el modelo completo. Debe cargarse sobre Qwen2.5-0.5B-Instruct. La licencia no esta declarada de forma explicita en la informacion disponible, lo que supone una limitacion importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento consiste en 660 actualizaciones de GRPO (Group Relative Policy Optimization) sobre el dataset uygarkurt/xlam-tool-calling-mixed, que combina datos de tool calling de xLAM. El proceso parte directamente del modelo instructivo base, sin fase de SFT intermedia, y se ejecuta con la herramienta Post-Training Lab del mismo autor.

La innovacion principal es el uso de GRPO como unica etapa de post-entrenamiento para una tarea estructurada, con un coste de 0,5 horas de bucle de entrenamiento (excluyendo carga de modelo, preparacion de datos y evaluacion externa). El entrenamiento busca dos comportamientos: generar llamadas a funciones con el formato correcto y abstenerse cuando ninguna herramienta ofrecida es pertinente.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato JSON a partir de un esquema de herramientas.
- Abstención ante herramientas irrelevantes: capacidad entrenada explicitamente para no forzar una llamada cuando ninguna herramienta encaja.
- Razonamiento multi-paso limitado, heredado del modelo base de 0,5B.
- Capacidades matematicas y de codigo basicas (ver benchmarks: MATH-500 14,00%, MMLU 42,20%).
- No soporta vision, audio ni modo thinking explicito.
- Capacidades multilingues limitadas: la model card declara solo ingles.

## Casos de uso

- Prototipado de agentes con tool calling en local: el adaptador permite experimentar con function calling estructurado en una GPU de consumo, ideal para validar disenos de esquemas de herramientas antes de escalar a modelos mayores.
- Enrutamiento de consultas con abstención: en un sistema de atencion al cliente, el modelo puede decidir si una consulta requiere invocar una herramienta (por ejemplo, consultar un pedido) o si debe responder directamente o derivar a un humano, gracias a su entrenamiento en relevancia e irrelevancia.
- Extraccion de parametros en pipelines de automatizacion: dado un esquema de funciones, el modelo genera la llamada con argumentos, util para tareas de extraccion estructurada de bajo coste.
- Filtrado previo en cascadas de modelos: usar este modelo de 0,5B como primera etapa para clasificar si una peticion necesita una herramienta, y derivar solo los casos positivos a un modelo mayor, reduciendo coste y latencia.
- Educacion e investigacion en post-entrenamiento: sirve como ejemplo reproducible de GRPO aplicado a tool calling en hardware de consumo, util para cursos y experimentos de RL.
- Pruebas de regresion de esquemas de herramientas: validar rapidamente si un cambio en la definicion de funciones provoca llamadas incorrectas o abstenciones erroneas.
- Despliegue en dispositivos con recursos muy limitados: al ser un adaptador sobre 0,5B, puede ejecutarse en CPU o GPUs de gama baja para tareas de clasificacion de intencion con llamada a herramienta.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; la primera fila es el modelo base, la segunda el adaptador GRPO):

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (base) | — | 42,04% | 15,80% | 26,80% | 63,84% | 90,03% | 50,28% | 77,78% | 66,93% | — |
| GRPO (este adaptador) | GRPO 660 | 42,20% | 14,00% | 25,69% | 65,85% | 91,91% | 49,77% | 77,78% | 67,74% | 0,5 |

Notas: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud del nombre de funcion. Las puntuaciones xLAM usan el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB; en cuantizacion de 4 bits, por debajo de 0,5 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), vLLM (soporte de adaptadores LoRA), TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento reportado es de 0,5 horas para 660 actualizaciones de GRPO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B | no disponible | Si, especializado con GRPO | no disponible | Hugging Face (adaptador) |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion | Si, generico | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion | Si, generico | Apache 2.0 (segun el modelo base) | Hugging Face |
| SmolLM2-360M-Instruct | 0,36B | no disponible en la informacion | Limitado | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma escala; los datos de rendimiento de los alternativos no se incluyen en la informacion proporcionada, por lo que no se comparan puntuaciones.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegar en produccion.
- Modelo de 0,5B: capacidad de razonamiento, matematicas y codigo muy limitada (MATH-500 14,00%, MMLU 42,20%); no apto para tareas complejas.
- Solo ingles declarado: el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion en argumentos de llamadas: aunque mejora la exactitud del nombre de funcion, los parametros generados pueden ser incorrectos.
- IFEval baja (25,69%) y ligero descenso respecto al base: el seguimiento de instrucciones estrictas es debil.
- BFCL Single-turn FC ligeramente inferior al base (49,77% frente a 50,28%): la mejora no es uniforme en todas las metricas.
- Es un adaptador, no un modelo completo: requiere cargar Qwen2.5-0.5B-Instruct y aplicar PEFT; el repositorio no incluye pesos fusionados.
- Entrenamiento corto (0,5 horas, 660 pasos): posible sobreajuste al dataset xLAM mixed y baja generalizacion a esquemas de herramientas fuera de distribucion.
- Sin datos de latencia ni throughput en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo660-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
