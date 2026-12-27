# Xylolabs/KV1-1.2B-NVFP4

## Resumen

KV1-1.2B-NVFP4 es la version cuantizada en NVFP4 (4 bits en pesos, activaciones a 16 bits) del modelo klein-ml/KV1-1.2B, publicada por Xylolabs. El modelo base emplea la arquitectura LFM2, una familia de modelos compactos orientada a generacion de texto y uso conversacional, disenada para ejecutarse en hardware de consumo y entornos con recursos limitados. La cuantizacion reduce el repositorio a aproximadamente 0,85 GB de pesos, lo que facilita su despliegue en GPUs de gama media y plataformas como NVIDIA DGX Spark.

La relevancia de esta version radica en que conserva una fidelidad alta respecto al modelo en BF16: la divergencia KL media es de 0,03932 y la coincidencia top-1 con BF16 alcanza el 89,87 % en las ventanas evaluadas, con una perplexidad en WikiText-2 de 32,4 frente a 30,9 del BF16. Xylolabs documenta el proceso de cuantizacion con OBS/GPTQ por grupos de 16 pesos y lo valida con vLLM 0,35.0, lo que permite servirlo con el backend `modelopt_fp4`.

La ficha se completa con los datos disponibles: el modelo base y sus caracteristicas no estan documentados en la informacion proporcionada, por lo que varios campos tecnicos aparecen como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (modelo transformer), segun etiqueta de la model card y el modelo base |
| Parametros totales | No disponible (el recuento no esta verificado y no se debe inferir del tamano del repo) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits de pesos, activaciones FP16) generada con ModelOpt, OBS/GPTQ en grupos de 16 pesos |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia "other", nombre lfm1.0) |
| Formato de pesos | safetensors, con codigo propio (`custom_code`); requiere transformers |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM2, cuyo backbone es un transformador moderno orientado a eficiencia en inferencia. La version publicada por Xylolabs es una cuantizacion post-entrenamiento del checkpoint klein-ml/KV1-1.2B en la revision `56695c436711`. El proceso usa calibr mask y tecnicas OBS/GPTQ con grupos de 16 pesos y escalas FP4 globales compartidas entre proyecciones que vLLM fusiona, de modo que la carga en vLLM reproduzca exactamente las escalas usadas durante la evaluacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, porque la model card del modelo base no se incluye en la informacion proporcionada. La cuantizacion con activaciones FP16 (W4A16) se evaluo frente a una variante con activaciones de 4 bits, que empeora la perplexidad a 34,3 y 17,6 en DGX Spark, por lo que se recomienda la variante de pesos solos.

## Capacidades

- Generacion de texto en modo conversacional y de un solo turno.
- Razonamiento general y respuesta a instrucciones segun el modelo base, aunque no hay datos detallados disponibles.
- Generacion de codigo y matematicas: no hay evidencia documentada en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; solo se documenta generacion de texto.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`) y con el pipeline `text-generation` de transformers.
- Compatible con el backend de cuantizacion `modelopt_fp4` de vLLM.

## Casos de uso

- Chat conversacional ligero en produccion: el modelo se sirve con `vllm serve Xylolabs/KV1-1.2B-NVFP4 --quantization modelopt_fp4` en una sola GPU, lo que permite desplegar un asistente conversacional con baja huella de memoria (0,85 GB de pesos).
- Asistentes en edge y hardware de consumo: al ocupar menos de 1 GB en disco, puede ejecutarse en plataformas como NVIDIA DGX Spark y en GPUs de gama media, habilitando asistentes locales sin conexion.
- Prototipado rapido con transformers: al mantener el formato safetensors y `custom_code`, se puede cargar con `AutoModelForCausalLM` y el codigo del modelo base para pruebas de generacion en notebooks.
- Generacion de texto en pipelines de datos: su bajo coste de memoria y la compatibilidad con vLLM permiten usarlo como componente de etiquetado o reescritura de texto en lotes grandes.
- Evaluacion comparativa de cuantizacion: el modelo incluye metricas de fidelidad frente a BF16 (KL media 0,03932, top-1 89,87 %), lo que lo hace util como caso de estudio de cuantizacion NVFP4 con ModelOpt.
- Integracion en aplicaciones con requisitos estrictos de memoria: para entornos donde no es viable cargar un modelo de mayor volumen, la version NVFP4 ofrece un compromiso medido entre huella y calidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL en WikiText-2 (80 ventanas de 512 tokens) | 0,03725 |
| Divergencia KL en chat (39 ventanas de 512 tokens) | 0,03810 |
| Divergencia KL en held-out (40 ventanas de 512 tokens) | 0,04261 |
| KL media | 0,03932 |
| Coincidencia top-1 con BF16 | 89,87 % |
| Respuestas correctas | 6/7 (BF16: 7/7) |
| Perplexidad WikiText-2 (NVFP4, H200) | 32,4 |
| Perplexidad WikiText-2 (BF16, H200) | 30,9 |
| Perplexidad held-out (NVFP4, H200) | 16,6 |
| Perplexidad held-out (BF16, H200) | 16,3 |
| Perplexidad WikiText-2 (NVFP4, DGX Spark) | 32,4 |
| Perplexidad held-out (NVFP4, DGX Spark) | 16,6 |
| Perplexidad con activaciones de 4 bits (DGX Spark) | 34,3 / 17,6 |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan aproximadamente 0,85 GB; con activaciones FP16 y KV cache el consumo adicional depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: NVIDIA H200 (configuracion de referencia en la model card) y NVIDIA DGX Spark.
- Cabe en GPU de consumo: si, al ser un modelo de 1,2B cuantizado a 4 bits de pesos, aunque no se especifican modelos concretos de consumo en la informacion disponible.
- Opciones de despliegue: vLLM 0,35.0 con `--quantization modelopt_fp4`; transformers con `custom_code`. No se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota importante: la cuantizacion NVFP4 puede requerir kernels especificos y versiones recientes de vLLM; no se garantiza su ejecucion en backends que no soporten `modelopt_fp4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-NVFP4 | No verificado (1,2B nominal) | No disponible | KL media 0,03932, top-1 89,87 % vs BF16 | LFM Open License v1.0 | Hugging Face, vLLM |
| klein-ml/KV1-1.2B (BF16) | No disponible | No disponible | Referencia: perplexidad 30,9 en WikiText-2 | LFM Open License v1.0 | Hugging Face |
| Otros modelos LFM2 cuantizados | No disponible | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de 1,2B entrenado por terceros, puede reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de este tamano; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar su uso en idiomas distintos del principal del modelo base.
- Restricciones de licencia: la LFM Open License v1.0 es una licencia "other" con condiciones propias; es necesario revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial.
- Caveat de cuantizacion: la version NVFP4 introduce una degradacion medible (perplexidad WikiText-2 32,4 frente a 30,9 en BF16) y falla 1 de 7 respuestas que el BF16 acierta; conviene validar en el dominio concreto antes de produccion.
- Caveat de despliegue: requiere vLLM 0,35.0 o superior con soporte de `modelopt_fp4`; en hardware sin kernels NVFP4 puede no ejecutarse o hacerlo con un rendimiento inferior.
- Advertencia sobre parametros: el recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- Cambios recientes: el archivo `model.safetensors` se reemplazo el 2026-12-22 para unificar escalas entre capas fusionadas por vLLM; descargar de nuevo si se dispone de una copia anterior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Revision del modelo base: https://huggingface.co/klein-ml/KV1-1.2B/tree/56695c436711cd6af059b84aa9d63cf0cc80866c
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/kv1-1.2b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del modelo: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/NOTICE
