# Polydim-Einsof/einsof2-kimi-16b-stiefel-adapter

## Resumen

Einsof2-kimi-16b-stiefel-adapter es un adaptador PEFT de tipo LoRA publicado por el usuario Polydim-Einsof sobre el modelo base moonshotai/Moonlight-16B-A3B-Instruct, un transformer MoE desarrollado por Moonshot AI. El adaptador se distribuye como repositorio independiente de 0,1 GB en formato safetensors y con licencia Apache 2.0, y su proposito declarado es anadir un modo de razonamiento continuo y un mecanismo de sello de verdad ("CAG Truth Gate") sobre el modelo base.

La propuesta tecnica del autor gira en torno a la "retraccion polar de Stiefel de orden 4" en precision FP64 para proyectar los factores LoRA sobre la variedad de Stiefel, eliminando lo que describe como suelo de redondeo de bfloat16. El adaptador tiene rango 16 y alpha 32, con todos los tensores almacenados en float32, y se acompana de un paquete Python (`qlora_2027_core`) que incluye utilidades de entrenamiento e inferencia.

Es relevante ahora porque ejemplifica una tendencia de adaptadores comunitarios que experimentan con tecnicas de algebra lineal (proyecciones de Stiefel, Procrustes) aplicadas a LoRA, aunque la model card mezcla terminologia tecnica con afirmaciones no verificables y no aporta resultados de evaluacion. Para un evaluador practico, el interes esta en el modelo base Moonlight-16B-A3B y en la viabilidad del adaptador, no en las afirmaciones criptograficas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base Moonlight-16B-A3B-Instruct) |
| Parametros totales | no disponible (adaptador: 108 tensores entrenables, rango 16, alpha 32) |
| Parametros activos | no disponible para el adaptador; el modelo base es MoE (A3B) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | adaptador en float32; el modelo base admite cuantizacion QLoRA segun la model card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), con paquete Python `qlora_2027_core` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 sobre el modelo base Moonlight-16B-A3B-Instruct. Segun la model card, todos los tensores del adaptador se almacenan en torch.float32 y el entrenamiento emplea QLoRA con una "retraccion polar de Stiefel de orden 4" implementada en FP64, con el objetivo de mantener los factores LoRA sobre la variedad de Stiefel y preservar la isometria. El autor reporta un defecto maximo de isometria de 1,77e-08 en FP32 y un defecto de proyeccion polar de Horner de 4,44e-16 en FP64.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El repositorio incluye un paquete `qlora_2027_core` con modulos de retraccion de Stiefel, proyector de impedancia de Procrustes, un hook de activacion para preservar la plantilla de chat y un trainer descrito como compatible con Turing sm_75. Estas piezas son codigo acompanante, no pesos del modelo, y su funcionamiento no esta validado por evaluaciones publicadas.

## Capacidades

- Generacion de texto y conversacion conversacional, heredadas del modelo base Moonlight-16B-A3B-Instruct.
- Razonamiento de multiples pasos segun la propuesta del autor ("continuous reasoning").
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para el adaptador.
- Capacidades de agente: no confirmadas.
- Capacidades multilingues: no disponibles.
- Modo de "puerta de verdad" CAG mediante el token especial `<|cag_truth|>` (token_id 151667) y un procesador de logits con -inf, segun la model card.
- Soporte declarado para transporte de tensores encapsulados en imagenes PNG o Base64 (protocolo "Helena"), sin validacion independiente.

## Casos de uso

- Investigacion sobre geometria de LoRA: el adaptador sirve como material de estudio para quienes exploran proyecciones de Stiefel y retracciones polares aplicadas a adaptadores de bajo rango, comparando el defecto de isometria reportado con alternativas.
- Experimentacion con razonamiento continuo: util para probar si el modo de razonamiento declarado mejora tareas de cadena de pensamiento sobre el modelo base Moonlight-16B-A3B.
- Pruebas de plantillas de chat y tokens especiales: el hook de activacion y el token `<|cag_truth|>` permiten experimentar con plantillas de chat personalizadas y procesadores de logits en pipelines de transformers y PEFT.
- Reproduccion de entrenamiento QLoRA: el trainer incluido en `qlora_2027_core` puede usarse como referencia para reproducir el entrenamiento en GPUs Turing (sm_75) con cuantizacion.
- Evaluacion de robustez de adaptadores comunitarios: util como caso de estudio para auditar afirmaciones tecnicas no verificadas antes de adoptar un adaptador en produccion.
- Prototipado de transporte tensorial en contextos de cache: el protocolo Helena propone intercambiar punteros tensoriales en lugar de serializacion JSON, un escenario relevante para sistemas con context caching caliente, aunque sin validacion publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB en float32; el requisito real lo determina el modelo base Moonlight-16B-A3B-Instruct.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; depende de la cuantizacion y del numero de expertos activos.
- GPU recomendadas: el trainer del autor se declara compatible con Turing sm_75 (por ejemplo, RTX 2080 Ti, T4); para el modelo base completo se requeririan GPUs de mayor capacidad, sin cifras confirmadas.
- Cabe en GPU de consumo: no confirmado; el modelo base de 16B en MoE probablemente requiera cuantizacion agresiva, pero no hay datos en la informacion.
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| einsof2-kimi-16b-stiefel-adapter (adaptador) | LoRA r=16 sobre Moonlight-16B-A3B | no disponible | apache-2.0 | Hugging Face, 97 descargas |
| moonshotai/Moonlight-16B-A3B-Instruct (base) | 16B totales, MoE A3B | no disponible | no disponible en esta ficha | Hugging Face |
| Adaptadores LoRA comunitarios genericos | rango variable | heredado del base | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card contiene afirmaciones no verificables (sellos criptograficos BLAKE2s, "protocolo Helena de Troya", invariantes de silicio) que no estan respaldadas por evaluaciones publicadas.
- No hay benchmarks, evaluaciones de sesgo ni datos de alucinacion para el adaptador.
- El adaptador depende del modelo base Moonlight-16B-A3B-Instruct; cualquier limitacion de este (idiomas, contexto, licencia) se hereda.
- La licencia apache-2.0 del adaptador no garantiza que el modelo base tenga la misma licencia; conviene verificar la licencia del base antes de uso comercial.
- El token especial `<|cag_truth|>` y el procesador de logits con -inf pueden alterar el comportamiento generativo de forma no documentada fuera del ecosistema del autor.
- El paquete `qlora_2027_core` es codigo acompanante no auditado; ejecutarlo en produccion implica riesgos de seguridad y mantenimiento.
- El repositorio tiene 97 descargas y 0 likes, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-kimi-16b-stiefel-adapter
- Modelo base: https://huggingface.co/moonshotai/Moonlight-16B-A3B-Instruct
