# Xylolabs/Llama-3.2-3B-MLX-8bit

## Resumen

Llama-3.2-3B-MLX-8bit es la cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo base meta-llama/Llama-3.2-3B, publicada por Xylolabs. Se distribuye como repositorio de 3,4 GB en safetensors y se ejecuta con la libreria mlx-lm sobre hardware Apple con memoria unificada. El modelo resuelve el despliegue local de un LLM de 3.000 millones de parametros en Macs sin GPU dedicada, manteniendo una fidelidad muy alta respecto a la referencia en BF16: divergencia KL media de 0,001035 y acuerdo top-1 del 97,68 % sobre WikiText-2.

La relevancia de esta variante radica en su cuantizacion afin de 8 bits con grupo de 64 (normas, escalas y sesgos en BF16), que reduce el peso a 3,41 GB con una perdida de calidad minima, frente a los 1,85 GB de la variante 4-bit OBS del mismo autor (KL 0,0359, top-1 90,18 %). El modelo hereda la licencia Llama 3.2 Community License y esta pensado para inferencia de texto en local, con soporte declarado de contexto de 32K en configuraciones desde 16 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado a 8 bits con MLX |
| Parametros totales | 3B (modelo base meta-llama/Llama-3.2-3B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base meta-llama/Llama-3.2-3B (revision `13afe512`), un transformer decoder-only de tipo Llama 3.2 con atencion por grupos (GQA) y tokenizador de Llama 3. Xylolabs no reentrena el modelo: convierte los pesos originales al formato MLX y aplica una cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision numerica. El repositorio incluye el aviso de modificacion en `NOTICE` y la licencia y politica de uso en `LICENSE.txt` y `USE_POLICY.md`.

No se dispone de informacion sobre los datos de entrenamiento del modelo base en la informacion proporcionada. La model card solo documenta la evaluacion de la cuantizacion: divergencia KL media y acuerdo top-1 frente a la referencia en BF16 sobre WikiText-2 y prosa reservada, con los resultados recogidos en la seccion de benchmarks.

## Capacidades

- Generacion de texto autoregresiva en local sobre Apple Silicon mediante mlx-lm.
- Razonamiento, codigo y matematicas heredados del modelo base Llama 3.2 3B (sin evaluacion especifica publicada para esta cuantizacion).
- Fidelidad de cuantizacion alta: 97,68 % de acuerdo top-1 con la referencia BF16 en WikiText-2.
- Ejecucion con contexto de hasta 32K segun la tabla de hardware de la model card.
- Compatibilidad con el flujo de mlx-lm (`mlx_lm.generate`), incluida la generacion de texto por linea de comandos.
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en MacBook Air o Mac mini con 16 GB de memoria unificada: el modelo cabe en 3,41 GB y la model card lo valida con contexto de 32K, lo que permite asistentes de escritura y resumen sin conexion.
- Prototipado de pipelines de generacion de texto en desarrollo: la libreria mlx-lm permite lanzar `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-MLX-8bit` en un comando para pruebas rapidas de prompts.
- Procesamiento de documentos largos en local: con 32K de contexto se pueden resumir o extraer informacion de contratos, informes o articulos sin enviar datos a la nube.
- Evaluacion comparativa de cuantizaciones: el autor publica la variante 4-bit OBS (1,85 GB) junto a esta 8-bit, lo que facilita medir el compromiso entre tamano y calidad (KL 0,001035 frente a 0,0359).
- Educacion e investigacion sobre cuantizacion: la model card documenta la metodologia (afin 8-bit, grupo 64, BF16 en normas) y los resultados de KL y top-1, util como caso de estudio reproducible.
- Generacion de codigo asistida en entornos locales sin GPU NVIDIA: al ejecutarse en MLX sobre memoria unificada, sirve como completado de codigo o explicacion de fragmentos en estaciones de trabajo Apple.
- Clasificacion y etiquetado de texto por lotes en local: el modelo puede procesar corpus moderados en Mac Studio con 128 GB o 256 GB sin coste de API.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin, g=64, BF16 en normas/escalas/sesgos) | 3,41 GB | 0,001035 | 97,68 % | 0,001092 | 97,64 % |
| Xylolabs MLX 4-bit (OBS) | 1,85 GB | 0,035929 | 90,18 % | 0,036630 | 88,92 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el repo ocupa 3,4 GB (pesos de 3,41 GB); la model card indica que cabe en equipos Apple desde 16 GB.
- Equipos validados por el autor: MacBook Air y Mac mini (16 GB), MacBook Pro y Mac mini (24, 36, 48 GB), MacBook Pro y Mac Studio (64 GB), Mac Studio (128 GB) y Mac Studio Ultra (256 GB), todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon.
- Despliegue: mlx-lm (`mlx_lm.generate`), con el prompt de arranque rapido de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Calidad de cuantizacion |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3B | 32K | MLX safetensors, 3,41 GB | Llama 3.2 Community | KL 0,001035; top-1 97,68 % en WikiText-2 |
| Xylolabs/Llama-3.2-3B-MLX-4bit (OBS) | 3B | no disponible | MLX safetensors, 1,85 GB | Llama 3.2 Community | KL 0,035929; top-1 90,18 % en WikiText-2 |
| meta-llama/Llama-3.2-3B (BF16, referencia) | 3B | 128K segun el modelo base | safetensors BF16 | Llama 3.2 Community | Referencia de comparacion |

No se dispone de comparativa con otros modelos de terceros (Qwen, Gemma, Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una divergencia residual frente a BF16 (KL 0,001035 en WikiText-2; acuerdo top-1 del 97,68 %), lo que implica pequenas diferencias en las respuestas generadas.
- El formato MLX solo se ejecuta en Apple Silicon con mlx-lm; no es directamente utilizable en CUDA ni en servidores Linux con GPU dedicada sin reconversion.
- La model card no documenta sesgos, idiomas soportados ni evaluaciones de alucinacion; se desconocen estos extremos para la variante cuantizada.
- El alcance de contexto de 32K aparece en la tabla de hardware del autor y no se acompana de pruebas publicadas de rendimiento en el limite de la ventana.
- La licencia Llama 3.2 Community License impone restricciones (politica de uso aceptable, umbral de usuarios activos mensuales) que deben revisarse antes de uso comercial.
- Repositorio con 299 descargas y 0 likes; el recuento de parametros no esta verificado por la plataforma.
- La comparacion de calidad publicada por el autor se limita a KL y top-1 en WikiText-2 y prosa reservada, sin benchmarks de tareas que permitan estimar el impacto en razonamiento o codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Variante 4-bit OBS: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq (activos y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
