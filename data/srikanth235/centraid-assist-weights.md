# srikanth235/centraid-assist-weights

## Resumen

Centraid Assist v8 Weights (etiquetado por el autor como "Variant A+") es un paquete de pesos publicado por el usuario srikanth235 en Hugging Face, pensado para desplegar un asistente local en dispositivo ("on-device"). No se trata de un modelo entrenado desde cero, sino de una combinacion de tres artefactos: una cuantizacion GGUF del modelo base Qwen/Qwen3.5-0.8B, un proyector de vision en F16 y un adaptador LoRA de rango 16 orientado al enrutamiento de herramientas (tool routing).

La relevancia del paquete esta en su enfoque "local-first": el conjunto completo ocupa aproximadamente 0,7 GB en el repositorio y esta disenado para ejecutarse en hardware modesto, con el modelo base cuantizado en Q4_0 para las capas transformer y Q4_K para los embeddings. El adaptador LoRA se aplica sobre el modelo base para tareas de asistencia estructurada, mientras que el proyector de vision anade capacidad multimodal.

El modelo base subyacente es Qwen3.5-0.8B, de la familia Qwen, con licencia Apache 2.0. El autor reporta una evaluacion interna de 180 casos con un 95,00 % de coincidencia exacta estricta (Strict EM) y un 100 % de validez gramatical, aunque se trata de datos autodeclarados sin verificacion independiente. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B) + adaptador LoRA + proyector de vision multimodal |
| Parametros totales | 10.223.616 (segun safetensors del repositorio); el modelo base Qwen3.5-0.8B tiene un tamano nominal de 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (capas transformer), Q4_K (embeddings `token_embd.weight`), F32 (normas), F16 (proyector de vision y LoRA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres artefactos: base, proyector mmproj y LoRA) |

## Arquitectura y entrenamiento

El paquete se compone de tres ficheros GGUF. El primero es el modelo base Qwen3.5-0.8B cuantizado: las capas transformer (`blk.*`) se mantienen en Q4_0 sin modificar respecto a la conversion upstream, el peso de embeddings atados (`token_embd.weight`) se recuantiza a Q4_K (lo que segun el autor ahorra unos 121 MiB frente a los embeddings Q8_0 de serie) y las normas quedan en F32. El segundo es un proyector de vision multimodal en F16 (`Qwen3.5-0.8B-mmproj-F16.gguf`), procedente de la conversion de unsloth. El tercero es un adaptador LoRA de rango 16 con alpha 32 en F16, etiquetado como "tool-routing LoRA" y con la linea de linaje `centraid.*` marcada en la cabecera GGUF.

No se dispone de informacion sobre el dataset de entrenamiento del adaptador LoRA, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. La model card no detalla el proceso de ajuste mas alla de describir el LoRA como orientado al enrutamiento de herramientas y a la asistencia estructurada. La innovacion tecnica destacable es la combinacion de cuantizacion mixta (Q4_0 en capas, Q4_K en embeddings) con un proyector de vision separado y un LoRA de bajo rango, todo empaquetado para inferencia local con llama.cpp.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-0.8B; el autor indica que con el LoRA desactivado se mantienen intactas las capacidades de razonamiento e instrucciones del modelo original.
- Enrutamiento de herramientas (tool routing) mediante el adaptador LoRA de rango 16, orientado a la seleccion y ejecucion de funciones estructuradas.
- Capacidad multimodal de vision a traves del proyector F16, con soporte para imagenes PNG reales segun la evaluacion del autor.
- Salida estructurada con validez gramatical (el autor reporta un 100 % de validez gramatical en su benchmark interno).
- Manejo de esquemas mutables no vistos (el autor reporta 4/4 en "Unseen Schema Mutation").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en dispositivo: el paquete completo cabe en menos de 1 GB, por lo que puede desplegarse en moviles, portatiles o dispositivos embebidos con llama.cpp para un asistente que funcione sin conexion y sin enviar datos a la nube.
- Enrutamiento de herramientas en agentes: el LoRA de tool routing permite que el modelo seleccione funciones o APIs concretas a partir de la peticion del usuario, adecuado para pipelines de automatizacion donde se necesita una capa de decision ligera.
- Procesamiento de documentos con imagenes: el proyector de vision F16 permite extraer informacion de capturas, formularios o PNGs reales, util para digitalizacion de recibos o extraccion de campos en entornos con recursos limitados.
- Cumplimiento de esquemas estrictos: la validez gramatical reportada y el manejo de esquemas mutables lo hacen apto para generar JSON o estructuras de datos validables en integraciones de backend.
- Asistencia conversacional con contexto privado: el autor reporta cero fugas de datos en su evaluacion de privacidad ("Locker leaks"), lo que lo hace candidato para asistentes que manejan informacion sensible en local.
- Prototipado rapido de asistentes: al ser un bundle de tres ficheros GGUF con licencia Apache 2.0, permite montar un prototipo funcional de asistente multimodal en pocos minutos con llama.cpp u Ollama.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card, sin verificacion independiente:

| Benchmark | Resultado |
|---|---|
| Real-Member Benchmark (180 casos) | 171/180 (95,00 % Strict EM) |
| Exec EM | 96,11 % |
| Slot F1 | 0,9678 |
| Grammar Valid | 100,0 % |
| Real-PNG Multimodal (S10) | 5/5 |
| Unseen Schema Mutation (S11) | 4/4 (100 %) |
| Privacy / Security | 0 fugas |
| Vault Q&A & Generic Chat (LoRA OFF) | 0 fugas IR |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el bundle completo (base Q4_0/Q4_K + proyector F16 + LoRA F16) suma aproximadamente 630 MiB en disco, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien es viable en CPU pura mediante llama.cpp.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1650 e inferiores), asi como en dispositivos moviles y SBC.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (previa importacion del Modelfile), y cualquier runtime compatible con GGUF y LoRA. vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Centraid Assist v8 (este) | 0,8B base + LoRA | no disponible | Apache 2.0 | GGUF | Bundle con vision y tool routing |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin adaptador ni vision |
| Qwen3.5-0.8B-GGUF (ggml-org) | 0,8B | no disponible | Apache 2.0 | GGUF | Conversion upstream sin LoRA |
| Qwen3.5-0.8B-GGUF (unsloth) | 0,8B | no disponible | Apache 2.0 | GGUF | Incluye proyector mmproj F16 |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de modelos alternativos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El repositorio no registra descargas ni likes, lo que sugiere que el paquete no ha sido validado por la comunidad.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de entrenamiento del LoRA.
- Riesgo de alucinacion inherente a un modelo de 0,8B de parametros; la capacidad de razonamiento complejo es limitada por el tamano.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- El LoRA esta especializado en tool routing y asistencia estructurada; su uso fuera de ese dominio puede degradar el rendimiento respecto al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las condiciones del modelo base y de los artefactos upstream.
- El paquete depende de la compatibilidad de llama.cpp con el formato GGUF y la cabecera de linaje del LoRA; versiones antiguas del runtime podrian no cargarlo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/srikanth235/centraid-assist-weights
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Conversion GGUF upstream (ggml-org): https://huggingface.co/ggml-org/Qwen3.5-0.8B-GGUF
- Conversion GGUF upstream (unsloth, con mmproj): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
