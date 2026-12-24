# Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit

## Resumen
Llama-3.1-8B-Instruct-MLX-3bit es una conversión cuantizada a 3 bits en formato MLX del modelo instructivo `meta-llama/Llama-3.1-8B-Instruct` de Meta, publicada por Xylolabs. Su objetivo es permitir la ejecución del modelo de 8 000 millones de parámetros en entornos con memoria muy limitada, especialmente en Apple Silicon mediante la librería MLX, sacrificando parte de la fidelidad numérica respecto al modelo BF16 original.

La cuantización se ha realizado con OBS/GPTQ (group_size=64) y produce un peso efectivo de 4,20 bits por parámetro, con un tamaño total de 4,221 GB. El repositorio ocupa 4,2 GB y contiene un único fichero `model.safetensors`. El modelo hereda la arquitectura transformer autorregresiva de Llama 3.1, con atención de consultas agrupadas (GQA), ventana de contexto de 128k tokens y entrenamiento multilingüe sobre más de 15 billones de tokens.

Es relevante para desarrolladores que necesitan desplegar un asistente conversacional de calidad razonable en portátiles Apple o dispositivos con poca memoria unificada, y como objeto de estudio de técnicas de cuantización agresiva (3 bits con precisión mixta) y su impacto en la perplejidad y en la exactitud de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Llama 3.1) con Grouped-Query Attention (GQA) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; el modelo base de Llama 3.1 es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | 3-bit affine (g64) con precision mixta: embed_tokens y lm_head a 8 bits, v_proj a 6 bits, q,k,o_proj y mlp a 3 bits, normals en float16 |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (del modelo base; la ficha del cuantizado no detalla idiomas) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo base es Llama 3.1 8B Instruct de Meta, una red transformer autoregresiva con Grouped-Query Attention y 128 000 tokens de contexto. Meta entrenó la familia Llama 3.1 sobre más de 15 billones de tokens de texto multilingüe con una mezcla de datos públicos disponibles en línea, con fecha de corte de diciembre de 2023. Las versiones *instruct* se ajustaron con supervisión (SFT) y aprendizaje por refuerzo con retroalimentación humana (RLHF) para alinear las respuestas con preferencias humanas de utilidad y seguridad.

Sobre ese modelo base, Xylolabs aplica una cuantización MLX con OBS/GPTQ a 3 bits con group_size=64, manteniendo capas críticas en mayor precisión: embeddings y cabeza de salida en 8 bits, `v_proj` en 6 bits y las proyecciones de atención y del MLP en 3 bits, con las normalizaciones en float16. El resultado son 4,20 bits efectivos por peso y un fichero de 4,221 GB. La publicación incluye gráficas de fidelidad (KL y acuerdo top-1 frente a WikiText-2 y un conjunto held-out) y un registro de aciertos en siete preguntas de control.

## Capacidades
- Generacion de texto en modo conversacional e instructivo.
- Razonamiento y resolucion de tareas de lenguaje general.
- Generacion de codigo y respuesta a consultas tecnicas (capacidades heredadas del modelo base).
- Atencion multilingue en los ocho idiomas declarados por Meta (ingles, aleman, frances, italiano, portugues, hindi, espanol y thai).
- Soporte de conversaciones multi-turno con ventana de hasta 128k tokens.
- Compatibilidad con `mlx-lm` para ejecucion local en Apple Silicon mediante la CLI `mlx_lm.generate`.
- No dispone de vision, audio ni otras modalidades: es texto entrada / texto salida.
- La ficha del cuantizado no detalla soporte explicito de tool calling, agentes ni decodificacion especulativa.

## Casos de uso
- Asistentes conversacionales locales en portatiles Apple: con 4,221 GB de pesos, el modelo cabe en Macs con 8-16 GB de memoria unificada y permite chat offline sin enviar datos a la nube.
- Prototipado de aplicaciones de IA en Apple Silicon: usar `mlx-lm` para generar respuestas en scripts y notebooks antes de migrar a despliegues en servidor.
- Analisis y resumen de documentos largos: la ventana heredada de 128k tokens permite procesar articulos, informes o hilos completos aunque la calidad se degrada por la cuantizacion.
- Generacion asistida de codigo en entornos con recursos escasos: util para autocompletado y explicacion de fragmentos en editores locales, asumiendo una fidelidad inferior al modelo BF16.
- Educacion e investigacion sobre cuantizacion: sirve para comparar el impacto de la cuantizacion a 3 bits frente a los cuantizados de 4, 6 y 8 bits del mismo autor (KL y acuerdo top-1 reportados).
- Asistencia multilingue en aplicaciones de bajo presupuesto: responde en espanol, catalan no; listados como espanol, frances, aleman, italiano, portugues, hindi y thai.
- Chat de soporte offline en kioscos o dispositivos sin GPU dedicada: combinado con `mlx-lm` y una interfaz ligera, funciona como servidor local de respuestas.

## Benchmarks y rendimiento
La ficha del autor proporciona una comparativa interna entorno al modelo BF16 de referencia (`meta-llama/Llama-3.1-8B-Instruct`, `bos=128000`, `step=256`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Comprobacion de respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparativa con rivales de la comunidad y lineas base RTN se referencia a un `BENCHMARKS.md` no incluido en los datos facilitados.

## Requisitos de hardware
- VRAM/memoria unificada para inferencia: los pesos ocupan 4,221 GB; se recomienda al menos 6-8 GB de memoria total para KV cache y margen de ejecucion con contexto corto.
- Con contexto largo (hasta 128k), el KV cache puede superar la memoria de muchos equipos; en Apple Silicon conviene limitar el contexto segun la memoria disponible.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con 8 GB o mas de memoria unificada) es el objetivo principal por usar MLX; no se documenta soporte en CUDA.
- No cabe en GPU consumer NVIDIA mediante MLX; para GPUs NVIDIA seria necesario un cuantizado GGUF equivalente no facilitado aqui.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python), integracion en aplicaciones MLX; no se mencionan vLLM, Ollama, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponible en la documentacion facilitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit | 8B (base) | 128k | 4,221 GB | Llama 3.1 Community | Hugging Face, MLX |
| Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit | 8B (base) | 128k | 4,643 GB | Llama 3.1 Community | Hugging Face, MLX |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128k | no disponible en la ficha | Llama 3.1 Community | Hugging Face |

El cuantizado de 3 bits reduce el tamano frente al de 4 bits (4,221 GB frente a 4,643 GB) a costa de perder fidelidad (KL de 0,098 frente a 0,049 en WikiText-2 y 5/7 frente a 6/7 en la comprobacion de respuestas). Frente al modelo BF16, el ahorro de memoria es sustancial pero la degradacion numerica es notable.

## Limitaciones y advertencias
- La cuantizacion a 3 bits degrada la fidelidad respecto al BF16 de referencia: KL de 0,098 en WikiText-2, acuerdo top-1 de 86,02 % y 5/7 aciertos en la comprobacion de respuestas; el propio autor lo califica "below 4.5 bits per weight: for memory-limited use".
- Riesgo de alucinacion esperable en un modelo de 8B, acentuado por la cuantizacion agresiva; conviene validar respuestas en produccion.
- Sesgos desconocidos mas alla de los propios de Llama 3.1: no se han publicado analisis de sesgo especificos para esta cuantizacion en la informacion disponible.
- Contexto: aunque la ventana nominal es de 128k tokens, no se reportan evaluaciones de calidad en contextos largos con cuantizacion de 3 bits.
- Idiomas: lista del modelo base (8 idiomas); no se documenta evaluacion multilingue del cuantizado y otros idiomas pueden rendir peor.
- Licencia: Llama 3.1 Community License con su Acceptable Use Policy; permite uso comercial con condiciones (aviso de atribucion, restricciones de uso, umbrales para modelos derivados). Debe revisarse `LICENSE` y `USE_POLICY.md` del repositorio antes de desplegar.
- Dependencia de MLX: los pesos `safetensors` estan organizados para `mlx-lm`; no son directamente compatibles con vLLM, llama.cpp u Ollama sin reconvertir.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para estimar VRAM o tamano real.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Guia Run del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-3bit/
- Repositorio `ml-explore/mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio Llama 3: https://github.com/meta-llama/llama3
- Recetas Llama 3: https://github.com/meta-llama/llama-recipes
- Paper referenciado en tags (arXiv:2204.05149): https://arxiv.org/abs/2204.05149
