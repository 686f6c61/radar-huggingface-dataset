# tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, a su vez derivado del modelo base Qwen4-35B-A3B de Qwen. La conversion la publica el usuario tuhoiisa y esta pensada para su ejecucion en Apple Silicon mediante la libreria mlx-vlm.

Se trata de un modelo multimodal de arquitectura MoE (mixture of experts) con vision y video, orientado a tareas agenticas, generacion de codigo y razonamiento, y con la capa de alineacion de seguridad relajada (variante "uncensored"). La cuantizacion 4-bit affine con group_size=64 reduce el checkpoint a unos 30.0 GiB repartidos en 7 shards safetensors, manteniendo el codificador de vision y el proyector en BF16 completo.

Su relevancia practica radica en que permite ejecutar un modelo de aproximadamente 35B parametros totales (con 3B activos, segun la nomenclatura A3B) en equipos con memoria unificada de 48 GB o superior, sin necesidad de GPU dedicada NVIDIA, algo hasta ahora reservado a estaciones de trabajo o entornos cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal con codificador de vision; la model card no detalla la arquitectura interna concreta |
| Parametros totales | 35B nominales segun la denominacion del modelo; recuento real no disponible |
| Parametros activos | 3B nominales segun la denominacion del modelo; recuento real no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64) para el modelo de lenguaje; codificador de vision y proyector en BF16. Existen variantes 6-bit (~42.9 GiB) y 8-bit (~55.8 GiB) del mismo autor, y una version BF16 del modelo base |
| Idiomas soportados | Ingles, chino y multilingue (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 7 shards; ~30.0 GiB totales; mmproj integrado en el checkpoint |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE multimodal, con etiqueta de pipeline image-text-to-text y soporte de vision y video segun los tags de la model card. El codificador de vision y el proyector se conservan en BF16 dentro del propio checkpoint, sin archivo mmproj separado, mientras que el cuerpo del modelo de lenguaje se cuantiza a 4 bits con cuantizacion affine y group_size=64. La conversion se realizo con la herramienta mlx-vlm.

Los datos de entrenamiento del modelo base Qwen4-35B-A3B no estan disponibles en la informacion proporcionada. La variante HauhauCS-Aggressive-BF16 corresponde a un ajuste o modificacion de pesos orientado a eliminar la capa de seguridad/alineacion del modelo original (variante uncensored), pero no se detallan los metodos, datasets ni numero de tokens empleados. No hay informacion disponible sobre uso de RLHF, DPO ni innovaciones tecnicas concretas de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (etiquetas think, segun los tags de la model card).
- Generacion y asistencia de codigo.
- Capacidades agenticas y multi-step reasoning.
- Comprension de imagen y texto (image-text-to-text) y soporte de video segun tags.
- Soporte multilingue con enfasis en ingles y chino.
- Capacidad de function calling / tool calling: no confirmada en la informacion disponible (los tags mencionan "agentic", pero no hay detalle tecnico).

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede integrarse en editores o extensiones de VS Code ejecutandose sobre Apple Silicon, aprovechando la ventaja de la cuantizacion 4-bit para mantener el modelo cargado en memoria unificada sin depender de la nube.
- Analisis de imagenes y diagramas tecnicos: al soportar image-text-to-text con el codificador de vision en BF16, puede describir capturas, diagramas de arquitectura o interfaces de usuario y generar explicaciones o codigo asociado.
- Prototipado de agentes locales: su orientacion agentica permite construir flujos de razonamiento multi-paso, aunque requiere validacion del soporte real de tool calling.
- Investigacion sobre alineacion y seguridad de modelos: la variante "uncensored" es util para estudios comparativos sobre el efecto de la capa de seguridad en una arquitectura MoE, siempre que se documente el marco etico del estudio.
- Asistencia conversacional privada en local: al ejecutarse en equipos Mac sin envio de datos a servicios externos, es adecuado para entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: las variantes 4-, 6- y 8-bit del mismo autor permiten medir el impacto de la cuantizacion en calidad, latencia y memoria en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB+ ; 64 GB+ recomendado para contextos largos (segun la model card).
- Tamano del checkpoint: ~30.0 GiB en 7 shards safetensors.
- Plataforma: orientado exclusivamente a Apple Silicon mediante MLX; no funciona nativamente en GPUs NVIDIA o AMD con este formato.
- Opciones de despliegue: mlx-vlm (CLI mlx_vlm.generate y API de Python), LM Studio (modo MLX) y oMLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual sin reconversion.
- Parametros de muestreo recomendados por el autor: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables con datos verificables en la informacion proporcionada. La comparativa mas directa posible es con las variantes del mismo autor:

| Modelo | Cuantizacion | Tamano del repo/checkpoint | Formato |
|---|---|---|---|
| tuhoiisa/...-MLX-4bit | 4-bit affine | ~30.0 GiB | MLX safetensors |
| tuhoiisa/...-MLX-6bit | 6-bit | ~42.9 GiB | MLX safetensors |
| tuhoiisa/...-MLX-8bit | 8-bit | ~55.8 GiB | MLX safetensors |
| HauhauCS/...-BF16 (base) | BF16 | no disponible | safetensors BF16 |

## Limitaciones y advertencias

- Modelo "uncensored": la capa de seguridad del modelo original esta reducida o eliminada de forma deliberada, lo que implica mayor riesgo de generar contenido inapropiado y hace obligatoria una capa de moderacion si se usa en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad del modelo cuantizado.
- La cuantizacion 4-bit puede degradar la calidad frente a BF16; el autor no documenta metricas de perdida de rendimiento.
- Limitaciones de contexto: no se especifica la longitud maxima soportada; conviene validar el contexto real en pruebas propias.
- Restriccion de plataforma: la cuantizacion MLX solo es funcional en Apple Silicon.
- Licencia Apache 2.0, permisiva para uso comercial, pero el uso de pesos derivados "uncensored" puede quedar fuera de las politicas de uso responsable de Qwen; conviene revisar las condiciones del modelo base antes de uso productivo.
- Datos de parametros no verificados: el recuento de parametros de Hugging Face no esta verificado y no se debe inferir tamano o VRAM a partir de el.
- Repositorio con muy baja adopcion (0 likes y 153 descargas en el momento de la ficha) y creado recientemente, sin validacion comunitaria.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-4bit
- Modelo base BF16 (HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 6-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-8bit
- Repositorio mlx-vlm (fork con soporte Qwen4): https://github.com/Neywa-Labs/mlx-vlm
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
