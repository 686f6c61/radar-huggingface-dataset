# Xylolabs/Qwen3-1.7B-MLX-6bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo Qwen/Qwen3-1.7B, desarrollado originalmente por Alibaba Qwen. Esta pensada para ejecutarse en hardware Apple Silicon (macOS) mediante la libreria mlx y mlx-lm, ofreciendo un equilibrio entre tamano en disco (1,50 GB) y fidelidad respecto al modelo de referencia en BF16.

El modelo base Qwen3-1.7B es un transformer causal denso de 1.700 millones de parametros (1.400 millones sin embeddings), 28 capas, atencion con GQA (16 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens. Incorpora conmutacion entre modo de razonamiento y modo directo mediante etiquetas think, y soporte de mas de 100 idiomas.

La relevancia de esta ficha radica en que permite desplegar un modelo conversacional moderno con capacidades de razonamiento, codigo y agentes en portatiles Apple sin GPU dedicada, con una perdida de fidelidad medida muy baja (KL de 0,0054 en WikiText-2 y 96,82 % de coincidencia top-1 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 1,7 mil millones (1,4 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits (MLX); existen variantes 4-bit y 8-bit del mismo autor |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Capas | 28 |
| Cabezas de atencion | 16 Q / 8 KV (GQA) |
| Tamano del repo | 1,5 GB |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer causal denso con 28 capas y atencion por grupos de consultas (GQA) con 16 cabezas de consulta y 8 de clave/valor, lo que reduce el coste de memoria de la cache KV durante la generacion. El entrenamiento consta de una fase de preentrenamiento y otra de postentrenamiento; la model card del modelo base menciona mejoras en razonamiento, seguimiento de instrucciones, capacidades de agente y multilingueismo, pero no detalla el numero de tokens ni la composicion del dataset.

La innovacion principal de la familia Qwen3 es la conmutacion sin friccion entre modo de razonamiento (thinking) y modo directo (non-thinking) dentro del mismo modelo, controlada mediante etiquetas think en la plantilla de chat. Esta version de Xylolabs no reentrena el modelo: convierte y cuantiza los pesos de Qwen/Qwen3-1.7B (revision 70d244cc86cc) a 6 bits en formato MLX. La cuantizacion se evalua frente a la referencia BF16 con metricas de divergencia KL y coincidencia top-1 en WikiText-2, datos de chat y un conjunto held-out.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones.
- Razonamiento en modo thinking para logica compleja, matematicas y programacion.
- Modo directo (non-thinking) para dialogos generales con menor latencia.
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de llamada a herramientas (tool calling) y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: mas de 100 idiomas y dialectos, con traduccion e instrucciones multilingues.
- Escritura creativa, role-playing y dialogos multi-turno.
- Compatible con la libreria mlx-lm para inferencia local en Apple Silicon.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar dialogos multi-turno con hasta 32.768 tokens de contexto ejecutandose en un Mac con Apple Silicon mediante mlx-lm, sin depender de la nube.
- Generacion de codigo en el editor: con 1,50 GB de pesos cabe en memoria unificada de portatiles Apple y puede integrarse en extensiones de editor para autocompletado y explicacion de codigo.
- Automatizacion de agentes con herramientas: el soporte de tool calling y razonamiento multi-paso permite construir agentes que consulten APIs o ejecuten funciones locales en flujos de trabajo personales.
- Analisis de documentos largos: la ventana de 32.768 tokens permite resumir o extraer informacion de articulos, contratos o informes sin troceado agresivo.
- Traduccion y atencion multilingue: con soporte de mas de 100 idiomas, es adecuado para prototipos de traduccion o asistencia en idiomas minoritarios en entornos sin conexion.
- Educacion y tutoria: el modo thinking permite explicar paso a paso problemas de matematicas o logica, mientras el modo directo ofrece respuestas rapidas para consultas simples.
- Clasificacion y extraccion estructurada: puede usarse para etiquetar textos o extraer campos en JSON en pipelines locales de bajo coste.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 1,50 GB | 0,005406 | 96,82 % | 0,006347 | 96,69 % | 0,005015 | 95,92 % | 6/7 |
| Xylolabs MLX 8-bit | 1,83 GB | 0,003834 | 97,25 % | 0,004314 | 97,22 % | 0,004460 | 96,55 % | no disponible |
| Xylolabs MLX 4-bit | 0,99 GB | 0,096942 | 86,67 % | 0,104359 | 87,96 % | 0,095403 | 85,04 % | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,5 GB para los pesos en 6 bits, mas la cache KV para el contexto (crece con la longitud de secuencia; con GQA de 8 cabezas KV es moderada).
- Hardware objetivo: Apple Silicon (serie M) mediante MLX; no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en practicamente cualquier Mac con Apple Silicon (M1 o posterior) con 8 GB o mas de memoria unificada.
- Despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.server`), integrable en aplicaciones macOS; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1,7 B | 32.768 | MLX safetensors 6-bit | Apache 2.0 | 1,50 GB, top-1 96,82 % vs BF16 |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7 B | 32.768 | MLX safetensors 8-bit | Apache 2.0 | 1,83 GB, top-1 97,25 % vs BF16 |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7 B | 32.768 | MLX safetensors 4-bit | Apache 2.0 | 0,99 GB, top-1 86,67 % vs BF16 |
| Qwen/Qwen3-1.7B (BF16) | 1,7 B | 32.768 | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; requiere transformers >= 4.51.0 |

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 1,7 B, tiende a inventar hechos y citas; conviene verificar salidas en usos criticos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; hereda los del modelo base Qwen3.
- Contexto: la ventana es de 32.768 tokens, insuficiente para documentos muy extensos sin estrategias de recuperacion.
- Repeticiones: la model card del modelo base advierte de posibles repeticiones infinitas y recomienda usar `presence_penalty` de 1,5 y los parametros de muestreo sugeridos.
- Compatibilidad: requiere `transformers >= 4.51.0` para el modelo base; esta version MLX solo funciona con mlx/mlx-lm en Apple Silicon.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo cuantizado no incluye garantias de exactitud; la cuantizacion a 6 bits introduce divergencia medible (KL ~0,005) frente a BF16.
- La cuantizacion 4-bit del mismo autor degrada notablemente la fidelidad (top-1 86,67 %), por lo que 6-bit es el punto medio recomendado si se necesita precision.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper (arXiv): https://arxiv.org/abs/2505.09388
