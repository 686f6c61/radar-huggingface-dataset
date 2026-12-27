# Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit es una cuantizacion en 8 bits, en formato MLX y safetensors, del modelo instructivo Qwen2.5-7B-Instruct de Alibaba Qwen. El desarrollo de la cuantizacion corresponde a Xylolabs y esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX y, en particular, mlx-lm. El modelo resuelve el despliegue local de un LLM de 7B con calidad cercana al original BF16 en equipos Mac con memoria unificada de 16 GB o mas.

La ficha tecnica del autor reporta una divergencia KL media de 0,001391 y una tasa de coincidencia top-1 del 97,76 % frente a la referencia BF16 en WikiText-2, con un repositorio de 8,09 GB de pesos. Es relevante ahora porque permite ejecutar en portatiles y equipos de sobremesa Apple un modelo conversacional de 7B con cuantizacion afin de grupo 64 y normas, escalas y sesgos en BF16, sin recurrir a servidores remotos.

El modelo base es un transformer decoder-only de 7B parametros con contexto nativo de hasta 32K tokens en Qwen2.5-7B-Instruct, licencia Apache 2.0, y soporte multilingue amplio segun la documentacion del modelo original. Esta version cuantizada hereda las capacidades del modelo base, aunque la informacion proporcionada no detalla la lista de idiomas ni resultados de benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizada en MLX |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens en el modelo base; el autor indica 8K en equipos de 16 GB y 32K en 24 GB o mas |
| Tipos de cuantizacion | 8-bit affine con grupo g=64; normas, escalas y sesgos en BF16. Variante 4-bit OBS disponible en otro repo |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base declara soporte multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 8,1 GB; pesos de 8,09 GB |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only con atencion por query-group (GQA), normalizacion RMSNorm y RoPE, entrenado por Alibaba Qwen con datos multilingues y de codigo. La informacion proporcionada no incluye el numero exacto de tokens de entrenamiento, la composicion del dataset ni el detalle de las fases de ajuste (SFT, RLHF o DPO) del modelo base.

La aportacion de Xylolabs es una cuantizacion post-entrenamiento para MLX en 8 bits con cuantizacion affine de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor compara esta variante con una cuantizacion OBS en 4 bits: frente al 8-bit, el 4-bit reduce el tamano a 4,39 GB pero empeora la divergencia KL en WikiText-2 de 0,001391 a 0,036836 y la coincidencia top-1 del 97,76 % al 91,01 %. La cuantizacion 8-bit conserva una fidelidad muy alta respecto a la referencia BF16, con 0,001103 de KL y 98,23 % de top-1 en prose reservada.

## Capacidades

- Generacion de texto conversacional en modo instruct, con plantilla de chat de Qwen2.5.
- Razonamiento de multiples pasos y generacion de codigo segun las capacidades del modelo base Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingues segun la documentacion de Qwen2.5-7B-Instruct; el detalle de idiomas no figura en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm, con cuantizacion de 8 bits afin.
- Calidad cercana a BF16 medida por divergencia KL y coincidencia top-1 en WikiText-2 y prose reservada.
- No se declara vision, audio ni modo de pensamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar un chatbot de 7B en MacBook Air o Mac mini con 16 GB de memoria unificada usando mlx-lm y una ventana de 8K tokens, con calidad cercana al BF16.
- Desarrollo asistido por codigo en portatil: usar el soporte de tool calling y la calidad del modelo base para autocompletado, explicacion de codigo y refactorizacion sin enviar el codigo a la nube.
- Automatizacion de agente local: encadenar pasos con function calling en pipelines de scripts sobre Mac, con ventana de 32K en equipos de 24 GB o mas para mantener el historial de herramientas.
- Analisis de documentos largos en equipo de escritorio: resumir y responder preguntas sobre documentos de hasta 32K tokens en MacBook Pro o Mac Studio con 32K de contexto habilitado.
- Prototipado de aplicaciones con MLX: integrar el modelo en apps Python de mlx-lm para demos y pruebas de concepto en Apple Silicon antes de pasar a produccion.
- Evaluacion y comparacion de cuantizaciones: usar el 8-bit junto con la variante 4-bit del mismo autor para medir el compromiso entre tamano (8,09 GB frente a 4,39 GB) y fidelidad (KL 0,0014 frente a 0,0368 en WikiText-2).
- Generacion de texto multilingue en local: aprovechar el soporte multilingue del modelo base en tareas de redaccion y traduccion ejecutadas en el dispositivo.

## Benchmarks y rendimiento

La informacion proporcionada incluye datos de fidelidad frente a la referencia BF16, no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prose reservada KL | Prose reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64) | 8,09 GB | 0,001391 | 97,76 % | 0,001103 | 98,23 % |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,036836 | 91,01 % | 0,023599 | 92,93 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: los pesos ocupan 8,09 GB; en Apple Silicon se usan en memoria unificada, por lo que se recomienda al menos 16 GB para la ventana de 8K y 24 GB o mas para 32K.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta disenado para el chip de Apple (M1/M2/M3/M4). No se soporta en GPU NVIDIA o AMD mediante MLX.
- Cabe en equipos de consumo Apple: MacBook Air / Mac mini con 16 GB (contexto 8K), MacBook Pro / Mac mini con 24 GB, 36 GB, 48 GB y 64 GB (contexto 32K), Mac Studio con 128 GB y Mac Studio Ultra con 256 GB (contexto 32K).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit --prompt "Hello"`), con guia adicional en modelzoo.xylolabs.com. No se declaran compatibilidades con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7B | Hasta 32K (8K en 16 GB) | MLX safetensors, 8-bit affine g=64, 8,09 GB | Apache 2.0 | Hugging Face (273 descargas, 0 likes) |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit (OBS) | 7B | Hasta 32K | MLX safetensors, 4-bit OBS, 4,39 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32K | BF16 safetensors | Apache 2.0 | Hugging Face |

Frente al modelo base BF16, la version 8-bit reduce el espacio en disco a 8,09 GB con una coincidencia top-1 del 97,76 % en WikiText-2. Frente a la variante 4-bit del mismo autor, el 8-bit consume el doble de espacio pero multiplica por 26 la fidelidad en KL (0,001391 frente a 0,036836).

## Limitaciones y advertencias

- El formato MLX solo es utilizable en Apple Silicon; no sirve para servidores NVIDIA, Linux con GPU dedicada ni despliegues en contenedor sin chip Apple.
- Al ser una cuantizacion de 8 bits, introduce una pequena divergencia frente al BF16 (KL 0,001391 en WikiText-2), que puede acumularse en cadenas de razonamiento o tool calling largas.
- La ventana de contexto util se reduce a 8K en equipos con 16 GB de memoria unificada, pese a que el modelo base admite 32K.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible; la calidad en tareas concretas no esta validada de forma independiente.
- La lista de idiomas soportados no se detalla en la ficha del modelo; las capacidades multilingues dependen del modelo base.
- No se documentan sesgos especificos de la cuantizacion; persisten los sesgos conocidos del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion propio de un modelo de 7B, agravado por la cuantizacion en tareas de hechos y matematicas.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; no hay restricciones adicionales de tipo research-only, pero deben cumplirse las condiciones de la licencia del modelo base.
- El recuento de parametros de la metadata no esta verificado segun la propia plataforma; las estimaciones de memoria deben basarse en el tamano de pesos de 8,09 GB, no en el conteo de parametros.
- El modelo esta orientado a inferencia generativa de texto; no incluye vision, audio ni agentes autonomos gestionados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante 4-bit OBS: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Guia del modelo en Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): disponible en el repositorio de Hugging Face del modelo
