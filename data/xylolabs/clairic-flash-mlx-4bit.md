# Xylolabs/clairic-flash-MLX-4bit

## Resumen

clairic-flash-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (framework MLX) del modelo multimodal Cloudflare/clairic-flash, publicada por Xylolabs. El modelo original es un modelo de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto, con una arquitectura etiquetada como qwen3_5 en los metadatos de Hugging Face. Esta version cuantizada reduce el peso del repositorio a 5,2 GB y esta pensada para ejecutarse en equipos con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal en portatiles y equipos de sobremesa de Apple sin GPU dedicada, con una perdida de calidad medida y documentada: la model card reporta una divergencia KL media de 0,028139 y una coincidencia top-1 del 92,67 % frente a la referencia en BF16 sobre WikiText-2. La cuantizacion emplea una calibracion Hessian OBS con precision mixta (4/6/8 bits, escalas y sesgos en BF16), lo que la hace mas cuidadosa que una cuantizacion uniforme.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y se integra con el ecosistema mlx-lm de Apple. No obstante, la informacion publicada es escasa en cuanto a parametros, datos de entrenamiento y benchmarks de tareas, por lo que muchos apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag de Hugging Face); transformer multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit con precision mixta 4/6/8 bits, calibracion Hessian OBS, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Cloudflare/clairic-flash mas alla del tag qwen3_5 y del pipeline image-text-to-text, lo que sugiere un transformer multimodal con codificador de vision y decodificador de lenguaje. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, no hay informacion publicada sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: se parte de la revision `36ad68b9` del modelo base y se aplica una cuantizacion post-entrenamiento con calibracion basada en el metodo OBS (Optimal Brain Surgeon) mediante informacion Hessiana, con asignacion mixta de precision (4, 6 y 8 bits) y grupos affine de tamano 64. Las normas, escalas y sesgos se mantienen en BF16 para preservar la precision numerica. La evaluacion de la cuantizacion se realiza midiendo divergencia KL media y coincidencia top-1 frente a la referencia BF16.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprension de imagenes combinada con instrucciones en lenguaje natural.
- Conversacion multi-turno, segun el tag `conversational`.
- Ventana de contexto de 32K tokens, adecuada para documentos largos o conversaciones extensas.
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Asistente multimodal local en portatil: un desarrollador puede ejecutar el modelo en un MacBook Air de 16 GB para describir capturas de pantalla, diagramas o fotos y mantener conversaciones de seguimiento gracias a la ventana de 32K tokens.
- Extraccion de informacion de documentos escaneados: el modelo puede recibir imagenes de facturas, formularios o recibos y devolver texto estructurado, sin enviar datos sensibles a la nube.
- Prototipado de aplicaciones de vision por computador con lenguaje natural: util para validar rapidamente pipelines image-text-to-text en entornos de desarrollo con hardware Apple antes de migrar a un despliegue en servidor.
- Accesibilidad: generacion de descripciones de imagenes y respuesta a preguntas sobre contenido visual para usuarios con discapacidad visual, ejecutandose de forma local y privada.
- Analisis de capturas de interfaz en QA de software: comparar estados de pantalla y responder preguntas sobre elementos visibles en la UI durante pruebas manuales.
- Educacion y demostraciones: uso en talleres o cursos para mostrar tecnicas de cuantizacion (OBS, precision mixta) y ejecucion local de modelos multimodales en MLX.
- Evaluacion comparativa de cuantizaciones: el par 4-bit/8-bit publicado por Xylolabs permite medir el impacto de la cuantizacion en tareas reales antes de elegir una configuracion de produccion.

## Benchmarks y rendimiento

La unica metrica publicada corresponde a la fidelidad de la cuantizacion frente a la referencia BF16, no a benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Tamano del modelo cuantizado | 5,14 GB |
| WikiText-2 KL media | 0,028139 |
| WikiText-2 top-1 | 92,67 % |
| Held-out prose KL media | 0,029051 |
| Held-out prose top-1 | 92,46 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 5,2 GB de pesos en 4 bits; con overhead de contexto de 32K se recomienda al menos 16 GB de memoria unificada.
- Equipos Apple recomendados segun la model card: MacBook Air / Mac mini (16 GB), MacBook Pro / Mac mini (24, 36, 48 GB), MacBook Pro / Mac Studio (64 GB), Mac Studio (128 GB), Mac Studio Ultra (256 GB), todos con contexto de 32K.
- GPU dedicadas (NVIDIA/AMD): no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon; para CUDA habria que usar el modelo base o una cuantizacion GGUF equivalente, no disponible en la informacion proporcionada.
- Cabe en GPU de consumo Apple: si, desde 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/clairic-flash-MLX-4bit --prompt "Hello"`; tambien disponible la variante 8-bit Xylolabs/clairic-flash-MLX-8bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-MLX-4bit | no disponible | 32K | 4-bit mixta (OBS) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/clairic-flash-MLX-8bit | no disponible | 32K | 8-bit | Apache 2.0 | Hugging Face, MLX |
| Cloudflare/clairic-flash (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento con modelos de la misma categoria (por ejemplo, otros modelos multimodales de 4-8 bits para Apple Silicon). No disponible.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos del modelo base ni sobre la composicion de sus datos de entrenamiento.
- Riesgo de alucinacion inherente a los modelos generativos; no se documenta ninguna mitigacion especifica.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles.
- La cuantizacion introduce una perdida medible (KL ~0,028, top-1 ~92,7 %), que puede afectar a tareas sensibles a la precision como OCR fino o razonamiento numerico.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a GPUs NVIDIA sin reconversion.
- El modelo esta marcado como `base_model_relation: quantized`; cualquier cambio en el modelo base no se refleja automaticamente en esta version.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling sin verificacion previa.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Cloudflare/clairic-flash por si anaden restricciones adicionales.

## Enlaces

- [Hugging Face: Xylolabs/clairic-flash-MLX-4bit](https://huggingface.co/Xylolabs/clairic-flash-MLX-4bit)
- [Modelo base: Cloudflare/clairic-flash](https://huggingface.co/Cloudflare/clairic-flash)
- [Variante 8-bit: Xylolabs/clairic-flash-MLX-8bit](https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit)
- [Guia de ejecucion en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/clairic-flash-mlx-4bit/)
- [Repositorio ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
