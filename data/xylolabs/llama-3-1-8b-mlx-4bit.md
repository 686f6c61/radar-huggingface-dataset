# Xylolabs/Llama-3.1-8B-MLX-4bit

## Resumen

Llama-3.1-8B-MLX-4bit es una cuantizacion de 4 bits del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs y lista para usarse con la libreria `mlx-lm` de Apple Silicon. No es un modelo nuevo, sino una distribucion optimizada del transformer denso de 8.000 millones de parametros de Meta, con cuantizacion mixta afin de 4/6 bits en formato safetensors compatible con MLX.

Su relevancia practica reside en que permite ejecutar el modelo base (no la variante instruct) en equipos con GPU integrada de Apple, reduciendo el peso en disco hasta 4,64 GB con una perdida de fidelidad medible y acotada frente al modelo BF16 de referencia. Incluye una metodologia de optimizacion de pesos por capas en dos pasadas (OBS) y documenta la divergencia KL y la tasa de coincidencia top-1 frente al original.

Las capacidades son las del propio Llama 3.1 8B base: generacion de texto autoregresiva en modo completado, sin ajuste de instrucciones. No incorpora por tanto modo chat nativo, aunque puede adaptarse con un prompt de sistema o una plantilla de conversacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada en la ficha; corresponde al modelo base (128.000 tokens segun Llama 3.1) |
| Tipos de cuantizacion | 4/6 bits mixtos, afin de grupo 64 (6 bits en 8 capas `mlp.down_proj` y 8 capas `self_attn.v_proj`; 4 bits en el resto de capas lineales, embeddings y `lm_head`); escalas, sesgos y normas en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx-lm`) |
| Tamano del repositorio | 4,7 GB |
| Descargas | 339 |
| Me gusta | 0 |
| Fecha de creacion | 2026-12-01 |
| Fecha de actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

La arquitecura es la del transformer decoder-only denso de Llama 3.1 8B, con atencion por query agrupada y capas de normalizacion RMSNorm, tal como en el modelo base de Meta. Sobre esos pesos, Xylolabs aplica una cuantizacion afin mixta de 4 y 6 bits con tamano de grupo 64, reservando la mayor precision a capas especialmente sensibles (`mlp.down_proj` y `self_attn.v_proj`), y manteniendo escalas, sesgos y normas en bfloat16 para preservar la estabilidad numerica.

La cuantizacion se realiza mediante una optimizacion de segundo orden por capas en dos pasadas (OBS, incluyendo `lm_head`), calibrada sobre 192 secuencias de texto de 1024 tokens. El artefacto resultante ocupa 4,64 GB. No se indica si el modelo base recibio RLHF, DPO ni ajustes adicionales, ni se publican detalles sobre la composicion del dataset de preentrenamiento de Llama 3.1.

## Capacidades

- Generacion de texto por completado autoregresivo en ingles; el autor no documenta lista de idiomas.
- Razonamiento, codigo y matematicas heredados del modelo base Llama 3.1 8B, sin ajuste especifico de chat.
- No es un modelo de instrucciones: requiere un prompt de sistema o plantilla conversacional externa para comportarse como asistente.
- Sin soporte documentado de tool calling ni function calling nativo en esta distribucion.
- Sin capacidades de vision, audio ni agentes multietapa documentadas en la ficha.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (version recomendada 0.32.2).

## Casos de uso

- Prototipado local en Mac: ejecutar un Llama 3.1 8B en ordenadores con GPU integrada de Apple, sin GPU dedicada, usando `mlx_lm.generate` para generar texto orientado a tareas de completado.
- Investigacion de cuantizacion: usar este check como referencia para medir el compromiso entre tamano (4,64 GB) y calidad (KL 0,0377 en WikiText-2 frente a BF16) al comparar metodos de compresion.
- Completado de texto en editores: integrar el modelo en herramientas de escritura o IDE en macOS para autocompletar parrafos en ingles con latencia baja y sin salida a la nube.
- Extraccion y resumen en pipelines locales: procesar documentos confidenciales en estaciones Apple donde no se permite enviar datos a servicios externos.
- Base para ajuste fino con LoRA: partir de una cuantizacion oficial de Llama 3.1 8B como checkpoint ligero y adaptarlo a dominios concretos antes de distribuir.
- Demos academicas y evaluacion de agentes en portatil: servir el modelo mediante `mlx-lm` como backend para experimentos de prompting y plantillas de conversacion externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad frente al modelo BF16 de referencia.

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Llama-3.1-8B-MLX-4bit | 4,64 GB | 0,037686 | 90,66 % | 0,025261 | 91,38 % |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8,54 GB | 0,000610 | 98,190 % | 0,000529 | 98,390 % |

Las mediciones se realizan frente a `meta-llama/Llama-3.1-8B@d04e592b` en BF16, con 80 bloques de 512 tokens de WikiText-2 y 40 bloques de 512 de texto retenido, usando el token BOS 128000 por bloque. La divergencia KL mide la diferencia de distribuciones; la tasa top-1 indica la coincidencia de la token predicho entre la version cuantizada y el original.

## Requisitos de hardware

- Tamano de pesos: 4,64 GB en safetensors MLX de 4 bits; el repositorio ocupa 4,7 GB.
- Ejecucion objetivo: Apple Silicon con GPU Metal (serie M1, M2, M3, M4). El repositorio no publicado una estimacion de memoria unificada, pero con el peso a 4,64 GB cabe sin problema en equipos de 16 GB de memoria unificada; en 8 GB queda muy justo por el estado de la caché KV y la sobrecarga de MLX.
- No se publica requisito de GPU NVIDIA; el formato MLX es especifico de Apple.
- Despliegue: `mlx-lm` (version recomendada `0.32.2`), con el comando `mlx_lm.generate`. No hay soporte directo documentado para vLLM, llama.cpp, Ollama ni TGI en esta distribucion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.1-8B-MLX-4bit | 8.000 M | No documentado; base de 128 K | MLX safetensors, 4,64 GB | Llama 3.1 Community | Cuantizacion 4/6 bits mixta para Apple Silicon |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8.000 M | No documentado; base de 128 K | MLX safetensors, 8,54 GB | Llama 3.1 Community | 8 bits, mayor fidelidad (KL 0,00061) |
| Xylolabs Llama-3.1-8B-GGUF | 8.000 M | No documentado; base de 128 K | GGUF, tamano no disponible | Llama 3.1 Community | Alternativa para llama.cpp y Ollama |
| meta-llama/Llama-3.1-8B | 8.000 M | 128.000 tokens | BF16 fuerza original | Llama 3.1 Community | Referencia de calidad y metrica de evaluacion |

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no responde de forma fiable como asistente conversacional sin un prompt de sistema o una plantilla externa.
- La cuantizacion a 4/6 bits introduce divergencia respecto al BF16: en WikiText-2 la coincidencia top-1 baja al 90,66 %, lo que puede afectar a tareas de precision como generacion de codigo o razonamiento largo.
- La model card no detalla sesgos ni limitaciones idiomaticas; los sesgos de Llama 3.1 se heredan del modelo original.
- Riesgo de alucinacion no evaluado ni cuantificado en la ficha del autor.
- Licencia Llama 3.1 Community con Acceptable Use Policy; el uso comercial esta sujeto a condiciones, y las redistribuciones de trabajo derivado deben incluir avisos y cumplir esos terminos.
- Solo disponible en formato MLX; no es desplegable en vLLM, TGI ni llama.cpp sin reconversion a otro formato.
- No se documenta la longitud de contexto efectiva tras la cuantizacion; el cabecera no verifica parametros ni tamano de pesos mas alla de lo indicado en la ficha.
- El repositorio tiene un numero bajo de descargas (339) y ningun "me gusta", lo que reduce la trazabilidad de su uso real.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Cuantizacion 8 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Cuantizacion GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Guia de model zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
