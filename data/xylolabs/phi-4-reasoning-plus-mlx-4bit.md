# Xylolabs/Phi-4-reasoning-plus-MLX-4bit

## Resumen

Phi-4-reasoning-plus-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs para ejecucion en Apple Silicon mediante la libreria MLX de Apple. El modelo base es un transformer causal del tipo Phi-4 orientado a razonamiento (tags `phi3` en Hugging Face, `text-generation` y `conversational`), y esta version conserva el peso completo en safetensors cuantizados y un pipeline de generacion de texto en mlx-lm.

Su relevancia practica es la reduccion de huella frente al checkpoint BF16: el repositorio ocupa 8,6 GB (8,57 GB segun la propia ficha) frente a los 15,58 GB de la variante 8 bits del mismo autor, lo que permite cargar el modelo en equipos con 16 GB de memoria unificada y ventanas de 8K, o 24-128 GB con ventanas de 32K. La cuantizacion no es uniforme: combina grupos de 4, 6 y 8 bits con escala affine de grupo 64 y normas, escalas y sesgos en BF16, lo que reduce la degradacion respecto a una cuantizacion 4 bits ingenua.

La ficha del autor reporta fidelidad frente a la referencia BF16 medida con divergencia KL media y acuerdo top-1 en WikiText-2 y prosa reservada, con 93,26 por ciento de top-1 en WikiText-2 y KL de 0,01966. No se publican idiomas soportados en la metadata del repositorio, aunque el modelo base esta orientado a ingles y multilingue parcial; ese dato figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Phi-4 (tags `phi3`), cuantizacion MLX 4-bit con mezcla 4/6/8 bits y affine de grupo 64 |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 8K con 16 GB de memoria unificada; hasta 32K con 24 GB o mas (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit MLX (OBS, mixed 4/6/8-bit affine g=64, normas/escalas/sesgos en BF16); existe variante 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 8.6 GB (ficha del autor: 8.57 GB) |
| Libreria | mlx-lm |
| Modelo base | microsoft/Phi-4-reasoning-plus (commit 69baf852) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Phi-4-reasoning-plus de Microsoft, un transformer causal de solo decoder disenado para tareas de razonamiento con cadenas de pensamiento extensas. Xylolabs aplica cuantizacion MLX con asignacion de precision mixta: los pesos se dividen en grupos de 64 con escalas y sesgos affine en BF16, y se combinan niveles de 4, 6 y 8 bits segun la sensibilidad de cada capa (enfoque OBS, optimal brain sparsity/quantization). Las normas, escalas y sesgos se mantienen en BF16.

No se detalla en la ficha el numero de tokens de entrenamiento, la composicion del corpus ni si el modelo base empleo RLHF o DPO. Si se indica que el modelo tiene fases de razonamiento y las etiquetas del modelo base en Hugging Face apuntan a un uso conversacional con capacidad de pensamiento extendido. La cuantizacion no reentrena pesos: es post-entrenamiento, y la validacion se hace midiendo divergencia KL y acuerdo top-1 frente al checkpoint BF16 en WikiText-2 y en prosa reservada.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento de multiples pasos mediante cadenas de pensamiento extendidas, herencia directa de Phi-4-reasoning-plus.
- Generacion y comprension de codigo, dado el diseno del modelo base.
- Resolucion de problemas matematicos y logicos.
- Contexto de 8K a 32K segun memoria unificada disponible.
- Compatibilidad con procesadores y plantillas Phi-3/Phi-4 en mlx-lm.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Razonamiento local en Mac: ejecutar Phi-4-reasoning-plus en un MacBook Air con 16 GB mediante mlx-lm para tareas de analisis de texto, resumen y respuesta a preguntas sin depender de la nube.
- Asistente de codigo en portatil: carga en 24 GB o mas con contexto de 32K para revisar ficheros completos, generar tests y explica codigo legado, aprovechando la naturaleza de razonamiento del base model.
- Prototipado de agentes en Apple Silicon: usar el servidor local de mlx-lm para construir pipelines de razonamiento multi-paso en entornos de desarrollo con privacidad de datos.
- Resolucion de problemas matematicos y logicos: el modelo base destaca en razonamiento; la cuantizacion 4-bit mantiene 93,26 por ciento de acuerdo top-1 en WikiText-2, suficiente para ejercicios de competicion de dificultad media.
- Evaluacion de pipelines de razonamiento antes de desplegar en produccion: el modelo 4-bit sirve como banco de pruebas economico frente a variantes 8-bit o BF16 para medir calidad de salida.
- Despliegue edge/offline: entornos sin red, con 8,57 GB de disco y 16 GB de memoria unificada, pueden servir un modelo de razonamiento completo para analisis de documentos de hasta 8K tokens.
- Investigacion sobre cuantizacion: reproduccion y comparacion de metricas KL frente a BF16 en escenarios reales de inferencia, comparando con la variante 8-bit del mismo autor.

## Benchmarks y rendimiento

Datos de cuantizacion publicados por el autor (divergencia KL media frente a BF16 y acuerdo top-1):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (esta version) | 8,57 GB | 0,01966 | 93,26 % | 0,01127 | 95,00 % |
| Xylolabs MLX 8-bit | 15,58 GB | 0,00067 | 98,35 % | 0,00045 | 98,73 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: 8,57 GB de pesos en 4-bit; con overhead de runtime y KV cache, 16 GB cubren contexto de 8K.
- MacBook Air / Mac mini 16 GB: 4-bit con 8K de contexto.
- MacBook Pro / Mac mini 24 GB: 4-bit con 32K de contexto.
- MacBook Pro / Mac Studio 36, 48, 64, 128 y 256 GB: 4-bit con 32K de contexto.
- GPU: la cuantizacion MLX esta disenada para Apple Silicon; no se soporta en CUDA sin reempaquetado.
- Despliegue: mlx-lm (pip install -U mlx-lm) y mlx_lm.generate; no aplica vLLM, TGI o llama.cpp tal cual.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Disco: ~8,6 GB por copia del modelo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (KL / top-1) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Phi-4-reasoning-plus MLX 4-bit | 8,57 GB | 8K-32K | 0,01966 / 93,26 % (WikiText-2) | MIT | Hugging Face |
| Xylolabs Phi-4-reasoning-plus MLX 8-bit | 15,58 GB | 8K-32K | 0,00067 / 98,35 % (WikiText-2) | MIT | Hugging Face |
| microsoft/Phi-4-reasoning-plus (BF16) | no disponible | no disponible | Referencia | MIT | Hugging Face |

La unica comparacion cuantitativa disponible es la del par 4-bit frente a 8-bit del propio autor. Para otros modelos de razonamiento similares no hay datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit pierde ~5 puntos de acuerdo top-1 frente a 8-bit en WikiText-2 (93,26 % frente a 98,35 %) y aumenta la divergencia KL en un factor aproximadamente 29 (0,01966 frente a 0,00067).
- Destinado exclusivamente a Apple Silicon con MLX: no se puede cargar en CUDA, ROCm o CPU convencional sin convertir el formato.
- El contexto maximo practico depende de la memoria unificada; en 16 GB se reduce a 8K.
- No se documentan idiomas soportados; se recomienda tratar el modelo como orientado a ingles salvo validacion propia.
- Riesgo de alucinacion inherente a los modelos de razonamiento con cadenas de pensamiento largas: las respuestas pueden parecer mas seguras de lo que son.
- La licencia MIT se hereda del base model; verificar condiciones del modelo base microsoft/Phi-4-reasoning-plus en produccion.
- No hay soporte documentado de tool calling, vision ni audio.
- La model card menciona etiquetas think para fases de razonamiento; en produccion conviene filtrar su contenido antes de mostrarlo al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-mlx-4bit/
- mlx-lm (Apple): https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit/blob/main/BENCHMARKS.md
