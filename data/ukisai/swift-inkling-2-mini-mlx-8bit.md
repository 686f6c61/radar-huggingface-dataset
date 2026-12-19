# ukisai/Swift-Inkling-2-Mini-MLX-8bit

## Resumen

Swift-Inkling-2-Mini-MLX-8bit es una cuantizacion en formato MLX de 8 bits (cuantizacion afín, group size 64) del modelo Swift-Inkling-2-Mini, desarrollado por ukisai. Se trata de un derivado del modelo Inkling-2-Mini de Thinking Machines orientado a razonamiento eficiente: segun la model card, reduce el numero de tokens de razonamiento en un 58,6 % manteniendo una perdida inferior al 1 % en rendimiento, lo que se traduce en aceleraciones de hasta x2,4 en varias tareas.

El modelo es multimodal de tipo image-text-to-text y esta pensado para ejecutarse en el ecosistema Apple MLX (Apple Silicon), con pesos en safetensors cuantizados a 8 bits. Su relevancia actual radica en que ofrece una alternativa de razonamiento "comprimido" que evita bucles de sobrepensamiento (reasoning loops sin salida) y reduce el coste computacional de la inferencia en tareas de codigo y razonamiento.

La informacion publicada sobre arquitectura interna, numero de parametros y contexto es limitada; el repositorio ocupa 18,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: inkling2_loop) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afín (group size 64) en MLX; la model card menciona tambien 4-bit en las etiquetas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `inkling2_loop`, que sugiere un diseno basado en bucles de iteracion (loop) sobre el modelo base Inkling-2-Mini de Thinking Machines. El proceso de entrenamiento descrito se centra en la eficiencia del razonamiento: el equipo identifico que tokens estaban asociados a "sobrepensamiento patologico" y los penalizo sin recompensar directamente la longitud reducida del razonamiento. Con esa premisa entrenaron un modelo que despues uso como profesor para una destilacion on-policy contextual, logrando trazas de razonamiento mas cortas y menos errores de bucle de razonamiento.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO. La cuantizacion aplicada en esta variante es afín de 8 bits con group size 64 sobre los pesos no-expertos, en formato nativo MLX.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Razonamiento eficiente con trazas mas cortas: reduccion del 58,6 % en tokens de razonamiento respecto al base, con perdida inferior al 1 %.
- Menos errores de sobrepensamiento (bucles de razonamiento sin salida).
- Capacidad de procesar entradas de imagen y texto conjuntamente.
- No se documenta soporte explicito de tool calling, function calling ni modo agente multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento sobre codigo en entornos Apple Silicon: el modelo puede integrarse en flujos de trabajo locales en macOS con MLX para tareas de generacion y revision de codigo, aprovechando la aceleracion x2,4 y la reduccion de tokens de razonamiento.
- Asistentes locales multimodales: al aceptar imagen y texto, puede usarse en aplicaciones de escritorio para describir capturas, extraer informacion de imagenes o responder preguntas sobre documentos escaneados sin salir del dispositivo.
- Evaluacion de problemas de programacion competitiva: la model card menciona LiveCodeBench v6 como ejemplo de prompt, lo que lo hace adecuado para experimentos de razonamiento sobre problemas algorítmicos.
- Prototipado de agentes de razonamiento: la reduccion de bucles de sobrepensamiento lo hace util en pipelines donde el coste por token de razonamiento es critico.
- Investigacion en destilacion y eficiencia de razonamiento: sirve como referencia para estudiar tecnicas de compresion de trazas de pensamiento.
- Despliegue en portatiles Apple: con cuantizacion 8-bit y formato MLX, puede ejecutarse en equipos con memoria unificada moderada para tareas de inferencia interactiva.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre Inkling 2 Mini y Swift Inkling 2 Mini, pero los valores numericos de la tabla no estan disponibles en la informacion proporcionada. Los datos cualitativos indicados son:

| Metrica | Resultado |
|---|---|
| Reduccion de tokens de razonamiento | 58,6 % menos |
| Perdida de rendimiento | < 1 % |
| Aceleracion en varias tareas | x2,4 |
| Protocolo de evaluacion | 5 semillas (0-4) por modelo, configuraciones en github.com/UkisAI/Benchmark_configs |

No se han publicado resultados numericos de benchmarks concretos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 18,1 GB, pero no se debe inferir el tamano del modelo ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (M1/M2/M3/M4) con memoria unificada.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: MLX (libreria nativa); la model card enlaza variantes GGUF y GSQ-RCO-GGUF del modelo base, lo que permite despliegue con llama.cpp/Ollama en esas variantes, aunque no para esta cuantizacion MLX concreta.
- Latencia y throughput: no disponibles; se menciona una aceleracion x2,4 frente al modelo base en varias tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-MLX-8bit | no disponible | no disponible | 58,6 % menos tokens de razonamiento, <1 % perdida | Apache 2.0 | Hugging Face (MLX) |
| Inkling-2-Mini (base) | no disponible | no disponible | Referencia de comparacion | no disponible | Hugging Face (safetensors, GGUF, GSQ-RCO-GGUF) |
| Swift-Inkling-2-Mini | no disponible | no disponible | Base del derivado eficiente | Apache 2.0 | Hugging Face (safetensors) |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- La cuantizacion a 8 bits puede introducir degradacion adicional respecto al modelo en BF16, aunque la model card afirma que la perdida global es inferior al 1 %.
- El formato MLX limita el despliegue a entornos Apple Silicon; para otros hardware sera necesario usar las variantes GGUF del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE enlazado en el repositorio.
- El recuento de parametros no esta verificado y no debe inferirse el tamano a partir del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-8bit
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Variante GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Variante GSQ-RCO: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Web del autor: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-8bit/blob/main/LICENSE
