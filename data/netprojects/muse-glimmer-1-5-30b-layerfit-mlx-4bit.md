# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit es una cuantizacion de 4 bits del modelo denso Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, adaptada por NetProjects para ejecutarse en Apple Silicon mediante MLX y mlx-vlm. El modelo original esta orientado a programacion y tareas de agente, con razonamiento ajustable (niveles low, medium, high y xhigh) y una ventana de contexto de hasta 1M de tokens. Esta variante anade capacidad de vision (image-text-to-text) y soporte de tool calling.

La relevancia de este build radica en que reduce el modelo a 17,4 GB, lo que permite ejecutarlo en Macs con 32 GB o 48 GB de memoria unificada. La cuantizacion emplea la receta LayerFit v3 de NetProjects con retroalimentacion de error GPTQ, que mejora la fidelidad respecto a una conversion directa a 4 bits: la divergencia KL frente al BF16 baja de 0,142 a 0,100 en documentos de evaluacion. El encoder de vision conserva los pesos 4-bit y 8-bit originales de Meta.

El modelo se publica bajo licencia Apache 2.0 con la politica de uso de Meta, y se distribuye en formato safetensors para MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Muse Glimmer 1.5) con encoder de vision |
| Parametros totales | 30B (segun nombre del modelo y model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 4-bit (GPTQ + LayerFit v3); encoder de vision en 4-bit y 8-bit originales de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso adicional de Meta) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 es un modelo denso de 30B parametros desarrollado por Meta Superintelligence Labs, disenado para tareas de codigo y flujos de agente. Incorpora un modo de razonamiento privado con cuatro niveles de esfuerzo (`reasoning_effort`: low, medium, high y xhigh) y una ventana de contexto de hasta 1M tokens. La version 1.5 cambia el orden en que se leen las posiciones de imagen respecto a la 1.0, lo que requiere una version especifica de mlx-vlm.

El entrenamiento original (datos, tokens, uso de RLHF o DPO) no esta detallado en la informacion proporcionada. La innovacion tecnica de este build concreto es LayerFit v3: NetProjects busca el rango de redondeo de cada grupo de pesos segun la importancia de cada entrada sobre texto de muestra, aplica redondeo con retroalimentacion de error (GPTQ) y evalua si asignar mas bits a ciertas capas ayuda. En Muse Glimmer 1.5, 4 bits uniformes resultaron optimos. El error de redondeo se corrige en los pesos posteriores, lo que reduce la KL de 0,142 (4-bit directo) a 0,100. No requiere runtime personalizado: es un build MLX estandar.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, medium, high, xhigh).
- Generacion de codigo, orientada especialmente a tareas de programacion y flujos de agente.
- Entrada de imagen (image-text-to-text) con encoder de vision.
- Tool calling / function calling.
- Razonamiento multi-paso y soporte de agentes.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Modo de razonamiento privado (etiquetas think) generado antes de la respuesta final.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar funciones, revisar codigo y explicar errores directamente en un MacBook con 32 GB o mas, sin enviar datos a la nube, gracias a su naturaleza MLX y su tamano de 17,4 GB.
- Analisis de capturas de pantalla y errores: con entrada de imagen, puede interpretar screenshots de errores o interfaces y proponer soluciones, integrado en un flujo de desarrollo local.
- Agentes de codigo con tool calling: su soporte de function calling y razonamiento multi-paso permite encadenar llamadas a herramientas (ejecucion de tests, lectura de archivos) en pipelines de desarrollo.
- Procesamiento de documentos extensos: la ventana de hasta 1M tokens permite resumir o consultar repositorios, contratos o documentacion tecnica larga en una sola pasada.
- Servidor compatible con OpenAI en local: mediante `mlx_vlm server` se puede exponer el modelo en el puerto 8000 y conectar clientes existentes para prototipado de aplicaciones.
- Razonamiento matematico asistido: los resultados de GSM8K (194/200 en este build) indican buena capacidad para problemas aritmeticos de varios pasos, util en tutoria o validacion de calculos.
- Automatizacion de tareas de agente en entornos Apple Silicon: al ser un build nativo de MLX, encaja en flujos donde la privacidad y la latencia local son prioritarias.

## Benchmarks y rendimiento

Datos publicados por NetProjects en la model card (MacBook Pro M5 Max, 128 GB, 19 de diciembre de 2026; comparacion frente al BF16 de Meta en MLX):

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 4-bit LayerFit (este build) | 17,4 GB | 93,1% | 87,9% | 0,100 | 194/200 | 18,8 GB |
| 4-bit con pesos INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |
| 3-bit LayerFit | 13,9 GB | 85,5% | 79,3% | 0,247 | 190/200 | 15,3 GB |

Las metricas de "mismo siguiente token" se midieron sobre 5.142 tokens generados por el BF16 en 32 prompts de chat y sobre 13.845 posiciones de documentos (prosa, codigo, matematicas y otros idiomas) no usados para construir el build. GSM8K se ejecuto con decodificacion greedy y respuesta directa, sin razonamiento privado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida en inferencia: 18,8 GB para este build de 4 bits (17,4 GB de pesos).
- Macs recomendados: 32 GB y 48 GB de memoria unificada para este build; 24 GB para el build de 3 bits (13,9 GB); 64 GB o mas para el de 8 bits (33,4 GB).
- No esta pensado para GPU NVIDIA; requiere Apple Silicon con MLX.
- Despliegue: mlx-vlm (libreria `mlx_vlm`) y servidor compatible con OpenAI mediante `python -m mlx_vlm server`. Requiere una version concreta de mlx-vlm (commit fe418e09) por el cambio en el orden de posiciones de imagen de la version 1.5.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias: PyTorch y torchvision solo para el procesador de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit (este build) | 30B denso, 4-bit (17,4 GB) | Hasta 1M tokens | Si | Apache 2.0 + politica de uso de Meta | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso, 8-bit (33,4 GB) | Hasta 1M tokens | Si | Apache 2.0 + politica de uso de Meta | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit | 30B denso, 3-bit (13,9 GB) | Hasta 1M tokens | Si | Apache 2.0 + politica de uso de Meta | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B (BF16 de Meta) | 30B denso | Hasta 1M tokens | Si | Apache 2.0 + politica de uso de Meta | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: el 87,9% de coincidencia en el siguiente token sobre documentos frente al BF16 y una KL de 0,100 implican degradacion medible en tareas sensibles.
- El modo de razonamiento privado consume tokens antes de la respuesta; con niveles high o xhigh hay que asignar un `max_tokens` amplio o la respuesta puede truncarse.
- La version 1.5 exige una version especifica de mlx-vlm (commit fe418e09); versiones anteriores pueden fallar con entradas de imagen.
- La licencia Apache 2.0 viene acompanada de la politica de uso de Meta, que anade restricciones adicionales al uso comercial.
- El modelo esta limitado a Apple Silicon/MLX; no es directamente desplegable en GPU NVIDIA sin reconversion.
- Idiomas soportados no confirmados; el comportamiento multilingue no esta documentado en la informacion disponible.
- Sesgos conocidos y tasas de alucinacion no documentados en la informacion proporcionada.
- El autor del build (NetProjects) no esta afiliado a Meta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Repositorio de NetProjects en Hugging Face: https://huggingface.co/netprojects
- mlx-vlm (commit requerido): https://github.com/Blaizzy/mlx-vlm/tree/fe418e09cfbade5e3629ef0c4b3961571c6c8ebf
- Paper GPTQ (Frantar et al., ICLR 2023): https://arxiv.org/abs/2210.17323
- Codigo original de GPTQ: https://github.com/IST-DASLab/gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- NetProjects: https://netprojects.com/
