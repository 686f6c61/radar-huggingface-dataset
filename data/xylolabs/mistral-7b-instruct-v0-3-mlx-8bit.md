# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-8bit es una cuantizacion en 8 bits del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion con la libreria mlx-lm en hardware Apple Silicon. No se trata de un modelo nuevo, sino de una conversion de pesos orientada a inferencia eficiente en Mac, manteniendo el tokenizador y la plantilla de chat originales.

El modelo base es un transformer decoder-only denso de 7.248.023.552 parametros, con la ventana de contexto extendida a 32.768 tokens que introdujo la version v0.3 de Mistral. Esta cuantizacion concreta emplea precision 8-bit afin (tamano de grupo 64) con escalas, sesgos y normalizaciones en bfloat16, lo que da un peso de repositorio de 7,7 GB.

Su relevancia es practica: permite ejecutar un modelo instructivo de 7B con contexto largo en un Mac sin necesidad de GPU dedicada, con una divergencia KL muy baja respecto a la referencia BF16 (0,000540 en WikiText-2 y 0,000732 en texto retenido), lo que indica una degradacion de calidad minima frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Mistral 7B) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base v0.3) |
| Tipos de cuantizacion | 8-bit afin, group size 64, escalas/sesgos/normas en bfloat16; existe variante 4-bit del mismo autor |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero el autor no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (no GGUF en este repo; hay repo GGUF separado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 7B Instruct v0.3: un transformer decoder-only denso con atencion de ventana deslizante (sliding window attention) y 32.768 tokens de contexto. El modelo original fue entrenado por Mistral AI y posteriormente ajustado por instrucciones; no se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO en la fase de alineamiento.

Esta publicacion de Xylolabs no entrena el modelo: convierte los pesos originales (referencia mistralai/Mistral-7B-Instruct-v0.3@c170c708) a MLX y los cuantiza a 8 bits con cuantizacion afin por grupos de 64 elementos. La innovacion tecnica relevante es la propia cuantizacion: mantiene tokenizador y plantilla de chat intactos y conserva escalas, sesgos y capas de normalizacion en bfloat16 para minimizar la perdida de fidelidad, con divergencia KL y acuerdo top-1 medidos frente a una referencia BF16 en formato GGUF.

## Capacidades

- Generacion de texto conversacional e instructiva, con soporte de plantilla de chat.
- Razonamiento de proposito general y respuesta a instrucciones multi-turno.
- Generacion de codigo y resolucion de tareas de matematicas a nivel de modelo de 7B.
- Ventana de contexto de 32.768 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades multilingues heredadas del modelo base (sin lista oficial declarada en esta ficha).
- No se declara soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se declara modo de razonamiento extendido (thinking mode) ni etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: ejecutable con mlx-lm en Apple Silicon, permite un chatbot privado sin conexion a servicios en la nube, aprovechando los 32.768 tokens de contexto para conversaciones largas.
- Procesamiento de documentos extensos: resumen y extraccion de informacion de contratos, informes o articulos que quepan en la ventana de contexto, con inferencia en el propio portatil.
- Generacion y revision de codigo en el editor: integracion en flujos de desarrollo locales para autocompletado, explicacion de funciones y refactorizacion, sin enviar codigo a terceros.
- Prototipado rapido de aplicaciones de IA: validacion de prompts y plantillas de chat en local antes de desplegar en infraestructura mayor, gracias a la fidelidad de la cuantizacion 8-bit.
- Educacion y experimentacion: uso en entornos docentes o de investigacion donde se necesita un modelo instructivo de referencia con licencia permisiva y bajo coste de hardware.
- Clasificacion y etiquetado de texto por lotes: tareas de extraccion de entidades o categorizacion ejecutadas en local sobre corpus moderados, priorizando privacidad.
- Base para ajuste fino ligero: al conservar el tokenizador y la plantilla originales, sirve como punto de partida para LoRA u otros ajustes sobre MLX.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Texto retenido KL | Texto retenido top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 7,70 GB | 0,000540 | 98,60% | 0,000732 | 98,65% |
| MLX 4-bit | 4,20 GB | 0,021049 | 93,50% | 0,025143 | 93,57% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 7,7 GB de pesos mas overhead de ejecucion; en la practica conviene disponer de 10-12 GB de memoria unificada para contexto largo.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPU NVIDIA en este formato.
- Cabe en equipos consumer Apple con 16 GB o mas de memoria unificada; en configuraciones de 8 GB el contexto util queda muy limitado.
- Despliegue: mlx-lm (version 0.32.2 indicada por el autor) con `mlx_lm.generate`; para otros entornos existe la variante GGUF del mismo autor (llama.cpp, Ollama, etc.).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit | 7,25B | 32.768 | MLX safetensors 8-bit | Apache 2.0 | Objetivo Apple Silicon; KL 0,000540 en WikiText-2 |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit | 7,25B | 32.768 | MLX safetensors 4-bit | Apache 2.0 | 4,20 GB; mayor degradacion (KL 0,021049) |
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | 7,25B | 32.768 | GGUF | Apache 2.0 | Compatible con llama.cpp/Ollama y GPU NVIDIA |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | 7,25B | 32.768 | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; mayor huella de memoria |

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 7B, puede generar afirmaciones incorrectas con aparente seguridad, especialmente en tareas factuales o de matematicas complejas.
- Sesgos: hereda los sesgos del dataset de entrenamiento del modelo base, no documentados en esta ficha.
- Idiomas: el autor no declara lista de idiomas soportados; el rendimiento fuera del ingles puede ser desigual.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el aviso NOTICE y las condiciones del modelo base de Mistral AI.
- Plataforma: el formato MLX limita el uso a Apple Silicon; para otros entornos hay que recurrir a la variante GGUF o al modelo original.
- Cuantizacion: aunque la perdida es minima en 8-bit, no es identica al modelo BF16; para tareas de alta sensibilidad conviene validar contra la referencia.
- Contexto: aunque la ventana es de 32.768 tokens, el rendimiento en contextos muy largos puede degradarse y el consumo de memoria crece con la longitud.
- Produccion: no hay garantias de soporte, mantenimiento ni benchmarks de capacidad publicados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
