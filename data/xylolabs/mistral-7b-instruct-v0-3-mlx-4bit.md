# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit es una cuantizacion en formato MLX (libreria `mlx-lm` de Apple) del modelo Mistral-7B-Instruct-v0.3 de Mistral AI. El autor de la conversion y la cuantizacion es Xylolabs, que publica una familia completa de versiones cuantizadas (3, 4, 6 y 8 bits) junto con una variante GGUF. El objetivo es ejecutar un modelo instructivo de 7.000 millones de parametros en hardware Apple Silicon con un consumo de memoria reducido a aproximadamente 4,2 GB.

La relevancia de esta version radica en su esquema de cuantizacion mixta 4/6 bits con optimizacion de pesos de segundo orden por capas, que reduce la divergencia KL frente al modelo BF16 de referencia hasta 0,021 en WikiText-2, un valor notablemente bajo para una cuantizacion de 4 bits. Mantiene el tokenizador y la plantilla de chat originales, por lo que es intercambiable con el modelo base en flujos de `mlx-lm`.

El modelo hereda las capacidades del Mistral-7B-Instruct-v0.3 original: generacion de texto, razonamiento, codigo y soporte de tool calling, con una ventana de contexto ampliada a 32.768 tokens respecto a las versiones anteriores de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es Mistral-7B; alcance de recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base v0.3 soporta 32.768 tokens) |
| Tipos de cuantizacion | Mixta 4/6 bits affine con group size 64: 6 bits en 8 capas `mlp.down_proj` y 8 capas `self_attn.v_proj`, 4 bits en el resto de lineales, embeddings y `lm_head`; escalas, sesgos y normas en `bfloat16` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`), libreria `mlx-lm` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer decoder-only denso de 7.000 millones de parametros con atencion de ventana deslizante en capas alternas (sliding window attention) y attention sink por token BOS, segun las caracteristicas publicas de la familia Mistral 7B. El modelo de referencia fue afinado para instrucciones por Mistral AI con datos de instrucciones y conversacion; los detalles exactos del dataset, numero de tokens y si hubo RLHF/DPO no se especifican en la informacion proporcionada.

Lo especifico de esta version es el proceso de cuantizacion: cuantizacion affine mixta 4/6 bits con group size 64, aplicada por Xylolabs. La distribucion de bits asigna precision superior (6 bits) a 16 matrices seleccionadas (8 `mlp.down_proj` y 8 `self_attn.v_proj`) y 4 bits al resto, incluyendo embeddings y `lm_head`. Los escalas, sesgos y normas se conservan en `bfloat16`. Los pesos cuantizados se optimizaron en dos pasadas con una tecnica de segundo orden tipo OBS (Optimal Brain Surgeon) capa a capa, incluyendo `lm_head`, sobre 192 secuencias de texto de 1.024 tokens. Se preservan el tokenizador y la plantilla de chat originales del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles y otros idiomas, con el rendimiento del modelo instructivo base.
- Generacion de codigo y resolucion de problemas matematicos basicos e intermedios, dentro del alcance del Mistral-7B-Instruct-v0.3.
- Soporte de tool calling / function calling (heredado del v0.3 de Mistral).
- Capacidad de seguir plantillas de chat multi-turno gracias a la preservacion de la plantilla original.
- Razonamiento en varios pasos encadenado mediante instrucciones (no dispone de modo de razonamiento explicito ni etiquetas think).
- Capacidades multilingues limitadas; el listado oficial de idiomas no esta disponible en la informacion proporcionada.
- Ejecucion en Apple Silicon mediante `mlx-lm`, con integracion directa en CLI y API de Python.

## Casos de uso

- Asistentes conversacionales locales en Mac con Apple Silicon: el modelo puede ejecutar conversaciones multi-turno enteramente en local con un uso aproximado de 4,2 GB de memoria unificada, lo que permite mantener el modelo residente en equipos con 8 GB o 16 GB de RAM unificada.
- Generacion de codigo asistida en equipos de desarrollo sin GPU dedicada: la cuantizacion 4/6 bits mantiene una concordancia top-1 del 93,5 % con el modelo BF16, suficiente para autocompletado, generacion de funciones y explicacion de codigo en herramientas de desarrollo locales.
- Prototipado rapido de aplicaciones LLM en macOS: la instalacion mediante `mlx-lm` y la API de generacion permiten integrar el modelo en scripts y cuadernos sin infraestructura de servidor, reduciendo el ciclo de iteracion de experimentos.
- Soporte de agentes y flujos con tool calling en local: al conservar la plantilla de chat y el soporte de function calling del v0.3, puede usarse como motor de agentes sencillos que invocan herramientas externas en entornos de escritorio.
- Clasificacion y extraccion de informacion sobre documentos: la ventana de contexto del modelo base (32.768 tokens) permite procesar informes o articulos largos para resumen y extraccion estructurada en pipelines locales de procesamiento por lotes.
- Educacion y formacion: sirve como modelo de referencia para demostrar cuantizacion, evaluacion de divergencia KL frente a BF16 y comparativas de calidad/tamano en cursos sobre despliegue eficiente de LLM.
- Inferencia privada con datos sensibles: al ejecutarse sin conexion en hardware del usuario, evita el envio de datos a terceros en escenarios como analisis de documentos internos o asistencia sobre bases de conocimiento privadas.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs corresponden a la calidad de la cuantizacion medida frente al mismo modelo en BF16 (`mistralai/Mistral-7B-Instruct-v0.3@c170c708`), con 80 fragmentos de 512 tokens de WikiText-2 y 40 fragmentos de 512 tokens de texto retenido, un token BOS por fragmento.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Texto retenido KL | Texto retenido top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este modelo) | 4,20 GB | 0,021049 | 93,50 % | 0,025143 | 93,57 % |
| Xylolabs MLX 6-bit | 5,957 GB | 0,001894 | 97,90 % | 0,000732* | 97,77 % |
| Xylolabs MLX 8-bit | 7,701360 GB | 0,000540 | 98,603 % | 0,000732 | 98,647 % |
| Xylolabs MLX 3-bit | 3,390 GB | 0,102687 | 86,45 % | 0,133357 | 84,07 % |

\*Valor tal como aparece en la tabla de la model card del autor; consulte `accuracy-by-size.csv` en el repositorio para el detalle completo.

No se han publicado en la informacion proporcionada resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para este modelo cuantizado.

## Requisitos de hardware

- VRAM/RAM unificada estimada en inferencia: aproximadamente 4,2 GB solo de pesos en esta cuantizacion de 4 bits; con el estado KV y overhead de ejecucion, prever entre 4,5 y 6 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX, como M1, M2, M3 y M4 y variantes Pro, Max y Ultra. Funciona en equipos con 8 GB de RAM unificada para secuencias cortas y es comodo en 16 GB.
- No esta disenado para GPU NVIDIA ni AMD: al estar en formato MLX, no puede cargarse directamente con vLLM, TGI ni llama.cpp. Para esas plataformas, el propio autor ofrece una variante GGUF (`Xylolabs/Mistral-7B-Instruct-v0.3-GGUF`).
- Opciones de despliegue: `mlx_lm.generate` (CLI) y la API de `mlx-lm` (Python), version de referencia `mlx-lm==0.32.2` segun el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit | 4,20 GB | 4/6 bits mixta | MLX safetensors | Apache 2.0 | Este modelo; KL WikiText-2 de 0,0210 |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit | 5,957 GB | 6 bits | MLX safetensors | Apache 2.0 | KL WikiText-2 de 0,00189; mayor calidad, 1,75 GB mas |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit | 7,70 GB | 8 bits | MLX safetensors | Apache 2.0 | KL WikiText-2 de 0,00054; cercano a BF16 |
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | No disponible | No disponible | GGUF | Apache 2.0 | Para llama.cpp y ecosistema GGUF en CPU/GPU |

No se dispone en la informacion proporcionada de comparativas frente a cuantizaciones de otros autores (por ejemplo, versiones GGUF de terceros) ni de benchmarks de tareas que permitan comparar el rendimiento funcional.

## Limitaciones y advertencias

- La evaluacion publicada mide fidelidad de cuantizacion (divergencia KL y concordancia top-1 frente a BF16), no calidad de tareas: no hay datos de MMLU, HumanEval ni GSM8K para esta version cuantizada.
- Con 4 bits, la concordancia top-1 del 93,5 % implica que aproximadamente uno de cada quince tokens no coincide con la prediccion del modelo BF16, lo que puede notarse en tareas de codigo o razonamiento sensible a tokens exactos.
- Restringido al ecosistema MLX y Apple Silicon: no es directamente utilizable en servidores NVIDIA, vLLM, TGI ni llama.cpp.
- Riesgo de alucinacion inherente a un modelo de 7.000 millones de parametros en tareas de conocimiento factual; conviene verificar salidas criticas.
- Sesgos conocidos del modelo base Mistral-7B-Instruct-v0.3 no documentados en la informacion proporcionada; no hay listado oficial de idiomas soportados en la ficha.
- La model card advierte de que el recuento de parametros no esta verificado; el tamano real de pesos debe contrastarse con el repositorio (4,2 GB).
- Licencia Apache 2.0: permite uso comercial y modificaciones, con obligacion de conservar avisos de licencia y de notificar cambios (vease `NOTICE` del repositorio).
- El modelo base es una version de instructivo sin modo de razonamiento explicito: no maneja cadenas de pensamiento largas tan bien como modelos posteriores de mayor tamano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia del Model Zoo del autor: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-4bit/
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos de precision en el repositorio: `accuracy-by-size.csv`, `BENCHMARKS.md` y `NOTICE` (incluidos en la pagina del modelo en Hugging Face)
