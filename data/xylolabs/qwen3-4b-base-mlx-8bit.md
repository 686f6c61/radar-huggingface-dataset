# Xylolabs/Qwen3-4B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo base Qwen3-4B-Base, desarrollado originalmente por el equipo Qwen de Alibaba. La ficha corresponde a un artefacto de pesos preparado por Xylolabs para su ejecución eficiente sobre Apple Silicon mediante la librería mlx-lm, no a un modelo entrenado desde cero. El modelo subyacente es un transformer decoder-only denso de aproximadamente 4.020 millones de parámetros, con una ventana de contexto nativa de 32.000 tokens según la model card del artefacto.

El interés de esta variante radica en su tamaño reducido (4,3 GB en disco) y en la fidelidad de la cuantización: según los datos publicados por el autor, la divergencia KL frente a la referencia BF16 en WikiText-2 es de 0,001638 con un top-1 del 97,18 %, y de 0,001325 con un top-1 del 97,52 % en el conjunto held-out. Son cifras que sitúan esta cuantización muy cerca del modelo original, a diferencia de la variante de 4 bits del mismo autor, cuyo KL sube a 0,024561.

Es relevante ahora porque permite desplegar un modelo base de 4B con contexto de 32K en portátiles y equipos de sobremesa con chip Apple (M1 en adelante) sin GPU dedicada, manteniendo una calidad de generación prácticamente indistinguible del original en tareas de continuación de texto y preentrenamiento. Al ser un modelo base, no incorpora alineación conversacional ni modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K, según model card del artefacto) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica también una variante de 4 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-Base, es un transformer decoder-only denso de la familia Qwen3, con atención causal estándar y sin mezcla de expertos. Esta ficha describe únicamente el proceso de cuantización: Xylolabs ha convertido los pesos BF16 originales a 8 bits en el formato nativo de MLX, preservando la estructura de capas y la ventana de contexto de 32K. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de post-entrenamiento (RLHF/DPO) del modelo base.

La innovación técnica del artefacto es la propia cuantización: el autor reporta métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2 y un conjunto held-out, lo que permite evaluar la pérdida de calidad de forma objetiva. La variante de 8 bits mantiene un KL de 0,001638 y un top-1 del 97,18 % en WikiText-2, mientras que la de 4 bits cae a un KL de 0,024561 y un top-1 del 91,70 %. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva y continuación de secuencias largas, propia de un modelo base.
- Razonamiento y conocimiento general derivados del preentrenamiento de Qwen3-4B-Base.
- Capacidad de código y matemáticas heredada del modelo base (no cuantificada en la información disponible).
- Soporte de contexto largo de hasta 32K tokens, adecuado para documentos extensos.
- No incorpora alineación conversacional ni plantilla de chat específica en esta variante base.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución nativa en Apple Silicon mediante mlx-lm.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.generate` en un portátil Apple Silicon para experimentar con generación de texto sin GPU dedicada, gracias a sus 4,3 GB de pesos y su contexto de 32K.
- Fine-tuning ligero sobre modelo base: usar esta cuantización como referencia de evaluación o como punto de partida para adaptaciones con LoRA en MLX, comparando la salida contra la variante BF16.
- Generación de documentación técnica: continuar y completar textos largos (manuales, especificaciones) aprovechando la ventana de 32K tokens para mantener coherencia en documentos extensos.
- Investigación en cuantización: emplear las métricas KL y top-1 publicadas para estudiar el impacto de la cuantización de 8 bits frente a 4 bits en modelos de 4B.
- Preprocesamiento y aumento de datos: generar corpus sintéticos o continuaciones de texto en pipelines de NLP que se ejecutan en hardware Apple.
- Evaluación comparativa de despliegue: medir latencia y throughput de mlx-lm frente a otras runtimes (llama.cpp, vLLM) en un mismo modelo de 4B.
- Educación y demostraciones: desplegar un modelo base de calidad cercana al original en talleres o demos sin infraestructura de GPU en la nube.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (fidelidad frente a referencia BF16):

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,001638 | 97,18 % | 0,001325 | 97,52 % |
| Xylolabs MLX 4-bit | 2,48 GB | 0,024561 | 91,70 % | 0,019352 | 93,04 % |

No se han publicado en la información disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) para este artefacto.

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 4,3 GB solo para los pesos en 8 bits; con overhead de contexto de 32K conviene reservar 8-12 GB de memoria unificada.
- GPU recomendadas: no aplica GPU dedicada; el artefacto está pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en consumer hardware: sí, en cualquier Mac con al menos 16 GB de memoria unificada; la model card lista configuraciones de 128, 256 y 512 GB.
- Opciones de despliegue: mlx-lm (recomendado por el autor); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,02B | 32K | MLX safetensors 8-bit | Apache-2.0 | Cuantización MLX para Apple Silicon |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,02B | 32K | MLX safetensors 4-bit | Apache-2.0 | Menor tamaño (2,48 GB), mayor pérdida (KL 0,0246) |
| Qwen/Qwen3-4B-Base | 4,02B | 32K | safetensors BF16 | Apache-2.0 | Modelo original sin cuantizar |

No se dispone en la información proporcionada de comparaciones con otros modelos de 4B de distintos autores.

## Limitaciones y advertencias

- Es un modelo base: no está alineado para conversación y puede producir contenido inapropiado o incoherente sin instrucciones de sistema adecuadas.
- Riesgo de alucinación inherente al preentrenamiento; no se han publicado evaluaciones de veracidad.
- La cuantización de 8 bits introduce una pérdida mínima pero no nula frente a BF16 (KL 0,001638 en WikiText-2).
- El formato MLX limita su uso a Apple Silicon; no es directamente cargable en runtimes CUDA estándar sin conversión.
- Idiomas soportados no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio por los cambios declarados por el autor.
- El repositorio tiene muy pocas descargas (100) y 0 likes; no hay evidencia de validación independiente de las métricas publicadas.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3-4B-Base-MLX-8bit](https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit)
- [Modelo base: Qwen/Qwen3-4B-Base](https://huggingface.co/Qwen/Qwen3-4B-Base)
- [Variante 4 bits: Xylolabs/Qwen3-4B-Base-MLX-4bit](https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit)
- [MLX (Apple)](https://github.com/ml-explore/mlx)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
