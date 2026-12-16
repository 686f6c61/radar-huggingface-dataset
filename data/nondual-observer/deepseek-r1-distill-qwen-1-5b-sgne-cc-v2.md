# Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 es un checkpoint derivado de deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B publicado por el autor Nondual-Observer (Igor M. Zhuk). No es un modelo entrenado desde cero, sino el resultado de una edicion de pesos en espacio de parametros mediante la tecnica SGNE-CC v2 (Spherical Gated Norm-preserving Edit, Column-Constrained), aplicada sobre el checkpoint BF16 original del modelo destilado de DeepSeek. La edicion se distribuye tambien como un parche NPZ de 603 KB reproducible a partir del modelo base.

El modelo conserva la arquitectura Qwen2 del base (transformer decoder-only de 1.777 millones de parametros, aproximadamente 1,78 B) y anade un mecanismo de edicion que incrementa la tasa de finalizacion de razonamiento (reduce las salidas sin cierre de etiquetas think) y acorta la longitud de generacion en tareas de matematicas y codigo. El autor reporta mejoras de hasta +11 puntos porcentuales en MATH-500 en modo greedy y reducciones de tokens generados de entre el 30 % y el 75 % segun benchmark.

Su relevancia actual es metodologica: es un ejemplo de weight-space programming aplicado a un modelo de razonamiento pequeno, con verificacion criptografica SHA-256 y un articulo asociado. La licencia es no comercial para investigacion, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 (~1,78 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa --max-model-len 32768) |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en BF16) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | dot-sgne-non-commercial-research-1.0 (licencia "other", solo investigacion no comercial) |
| Formato de pesos | safetensors (BF16) + parche NPZ de 603 KB (FINAL_SGNE_CC_V2_205_PATCH.npz) |

## Arquitectura y entrenamiento

El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un modelo Qwen2 denso de 1,78 B de parametros que DeepSeek destilo a partir de trazas de razonamiento de DeepSeek-R1. Sobre ese checkpoint, el autor aplica SGNE-CC v2 (Spherical Gated Norm-preserving Edit, Column-Constrained), una tecnica de edicion de pesos en espacio de parametros que modifica subconjuntos de columnas de matrices preservando la norma esferica y aplicando una compuerta (gating). El resultado es un parche de 603 KB que puede aplicarse de forma determinista sobre el modelo base, con hashes SHA-256 publicados para el base, el parche y el checkpoint resultante.

No se ha realizado un entrenamiento adicional con datos nuevos ni se reporta RLHF o DPO en la informacion disponible. La innovacion tecnica principal es el propio metodo de edicion: el autor sostiene que la intervencion reduce las salidas sin cierre de etiquetas think (el modelo deja de divagar y termina el razonamiento) y acorta la longitud media de generacion, manteniendo o mejorando la precision en tareas de matematicas y codigo. El checkpoint funciona directamente con decodificacion greedy (T = 0, presence_penalty = 0) y con muestreo (T = 0.6, top_p = 0.95 o T = 0.3), sin necesidad de cambios en el codigo de inferencia ni penalizaciones de repeticion.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredados del modelo destilado de DeepSeek-R1 (modo de razonamiento con etiquetas think).
- Resolucion de problemas matematicos (MATH-500, ARC-Challenge) y generacion de codigo (HumanEval, MBPP).
- Reduccion de salidas sin cierre de razonamiento: el autor reporta 16 casos sin cierre en MATH-500 greedy frente a 139 del modelo base, y 0 en ARC-Challenge greedy.
- Generacion mas concisa: reduccion de tokens generados de 11,0k a 4,7k en MATH-500 greedy y de 13,1k a 3,6k en MBPP greedy.
- Soporte multilingue limitado a ingles, chino y ruso (segun metadatos del Hub).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Compatible con text-generation-inference y endpoints compatibles (tags del Hub).

## Casos de uso

- Evaluacion de tecnicas de edicion de pesos: el modelo sirve como caso reproducible para investigar weight-space programming, comparando el checkpoint editado con el base mediante los hashes SHA-256 y el parche NPZ de 603 KB.
- Razonamiento matematico en entornos de investigacion: con 76,4 % en MATH-500 en modo greedy y generaciones mas cortas, es adecuado para experimentos de razonamiento con presupuesto de tokens reducido.
- Generacion de codigo en prototipos academicos: HumanEval del 68,9 % en muestreo y MBPP del 67,5 % en greedy permiten usarlo en pruebas de pipelines de generacion de codigo no comerciales.
- Analisis de eficiencia de decodificacion: la reduccion de tokens (hasta un 75 % en ARC-Challenge greedy) lo hace util para estudiar latencia y coste de inferencia en modelos de razonamiento pequenos.
- Investigacion multilingue en ingles, chino y ruso: permite estudiar el comportamiento del razonamiento destilado en estos tres idiomas.
- Reproduccion de resultados: el articulo asociado, las trazas de 32K y el verificador de 42/42 SHA-256 en GitHub permiten replicar los experimentos del autor.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,78 B en BF16 (unos 3,6 GB de repo), cabe en GPUs de consumo para experimentacion no comercial.

## Benchmarks y rendimiento

Resultados reportados por el autor (BF16, limite de generacion de 32.768 tokens, presence_penalty = 0). La columna "C / W / No think" indica aciertos, fallos y salidas sin cierre de etiquetas think.

| Benchmark (N) | Modo | Base: Acc (C / W / No think) · Tok | SGNE-CC v2: Acc (C / W / No think) · Tok | Ganancia / perdida (p) |
|---|---|---|---|---|
| MATH-500 (500) | Greedy (T = 0) | 65,4 % (327 / 34 / 139) · 11,0k | 76,4 % (382 / 102 / 16) · 4,7k | +11,0 pp (+74 / -19, p = 7,72e-9) |
| MATH-500 (500) | Sampling (T = 0.6) | 80,0 % (400 / 85 / 15) · 5,8k | 82,0 % (410 / 88 / 2) · 4,3k | +2,0 pp (+33 / -23, p = 0,2288) |
| MBPP (120) | Greedy (T = 0) | 53,3 % (64 / 11 / 45) · 13,1k | 67,5 % (81 / 32 / 7) · 3,6k | +14,2 pp (+21 / -4, p = 9,11e-4) |
| MBPP (120) | Sampling (T = 0.6) | 67,5 % (81 / 35 / 4) · 4,8k | 64,2 % (77 / 43 / 0) · 2,2k | -3,3 pp (+7 / -11, p = 0,4807) |
| HumanEval (164) | Greedy (T = 0) | 52,4 % (86 / 15 / 63) · 13,8k | 53,7 % (88 / 59 / 17) · 6,2k | +1,2 pp (+20 / -18, p = 0,8714) |
| HumanEval (164) | Sampling (T = 0.6) | 65,9 % (108 / 49 / 7) · 5,8k | 68,9 % (113 / 49 / 2) · 3,3k | +3,0 pp (+16 / -11, p = 0,4421) |
| ARC-Challenge (150) | Greedy (T = 0) | 52,7 % (79 / 37 / 34) · 7,7k | 59,3 % (89 / 61 / 0) · 0,8k | +6,7 pp (+28 / -18, p = 0,1839) |
| ARC-Challenge (150) | Sampling (T = 0.6) | 57,3 % (86 / 63 / 1) · 1,5k | 56,7 % (85 / 65 / 0) · (dato truncado en la model card) | No disponible (dato truncado) |

Nota: la fila de ARC-Challenge en muestreo aparece truncada en la informacion proporcionada; no se dispone del numero de tokens ni del valor de p para esa fila.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,6 GB de pesos (tamano del repo), mas overhead de activaciones y cache KV; en la practica, del orden de 4-6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; en consumer, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090; en datacenter, A100, H100 y similares.
- Cabe en GPU de consumo: si, en BF16 en tarjetas de 8 GB o mas; con cuantizacion a 8 o 4 bits (no documentada por el autor) cabria en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM (el autor incluye el comando `vllm serve ... --max-model-len 32768`), Transformers con `AutoModelForCausalLM.from_pretrained`, text-generation-inference (tag del Hub) y endpoints compatibles. No se documentan instrucciones para llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor reporta reducciones de tokens generados (por ejemplo, de 7,7k a 0,8k en ARC-Challenge greedy) que implican menor tiempo de generacion, pero sin cifras de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 | 1,78 B | No disponible | MATH-500 76,4 % greedy; HumanEval 68,9 % sampling | dot-sgne-non-commercial-research-1.0 | Hugging Face (769 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | No disponible | MATH-500 65,4 % greedy; HumanEval 65,9 % sampling | Licencia del modelo base (no detallada en la informacion) | Hugging Face |
| Nondual-Observer/Qwen3.5-0.8B-SGNE-CC | No disponible | No disponible | Predecesor (v1) sobre Qwen3.5-0.8B; resultados no detallados | No disponible | Hugging Face |

La comparativa mas directa es con el modelo base, del que se heredan arquitectura, tamano y licencia subyacente. El checkpoint SGNE-CC v2 mejora el base en MATH-500 greedy (+11,0 pp) y MBPP greedy (+14,2 pp), y reduce las salidas sin cierre de razonamiento, a costa de una ligera perdida en MBPP en modo muestreo (-3,3 pp, no significativa). No se dispone de comparativas con otros modelos de 1,5-2 B en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: dot-sgne-non-commercial-research-1.0 restringe el uso comercial; no es apta para produccion sin autorizacion del autor.
- Modelo de investigacion: es una edicion de pesos sobre un modelo destilado, no un modelo entrenado con datos nuevos; los resultados provienen del autor y no se ha verificado de forma independiente en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos; al heredar el modelo base, arrastra los sesgos de DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion para este checkpoint.
- Limitaciones de idioma: solo se declaran ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se indica en los metadatos; el ejemplo de despliegue usa 32.768 tokens, pero no se confirma como contexto nativo.
- Caveat de produccion: la edicion de pesos puede alterar comportamientos no medidos por los benchmarks (por ejemplo, conversacion abierta); las cifras se limitan a MATH-500, MBPP, HumanEval y ARC-Challenge.
- Algunas filas de resultados estan truncadas en la informacion proporcionada (ARC-Challenge en muestreo), por lo que la comparativa no esta completa.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Predecesor v1: https://huggingface.co/Nondual-Observer/Qwen3.5-0.8B-SGNE-CC
- Preprint combinado (Hexagon 2611.00955v1): https://hexagonmath.org/2611.00955v1
- DOI Zenodo (v2.0.0): https://doi.org/10.5281/zenodo.24398165
- DOI Zenodo (concepto): https://doi.org/10.5281/zenodo.24398164
- GitHub del proyecto: https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2
- GitHub del predecesor: https://github.com/Nondual-Observer/dna-weight-editing
- DOI Zenodo del predecesor: https://doi.org/10.5281/zenodo.24235218
- Replicacion independiente (Dave Uhlemann): https://doi.org/10.5281/zenodo.24420522
- Catalogo Awesome-Weight-Space-Programming (1): https://github.com/Boom5426/Awesome-Weight-Space-Programming
- Catalogo Awesome-Weight-Space-Programming (2): https://github.com/SajjadPSavoji/awesome-weight-space-programming
- Framework teorico DOT, Parte I: https://hexagonmath.org/2612.00140v1
- Framework teorico DOT, Parte II: https://hexagonmath.org/2612.00141v1
- GitHub DOTheory: https://github.com/Nondual-Observer/DOTheory
- Zenodo Concept DOI DOT: https://doi.org/10.5281/zenodo.23481643
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
