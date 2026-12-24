# Xylolabs/Qwen3-4B-SafeRL-MLX-6bit

## Resumen

Qwen3-4B-SafeRL-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo Qwen3-4B-SafeRL, un modelo de lenguaje de 4.000 millones de parametros desarrollado por Qwen (Alibaba) y ajustado mediante aprendizaje por refuerzo para mejorar su robustez frente a prompts adversarios o daninos. La cuantizacion la ha realizado Xylolabs empleando su pipeline OBS/GPTQ para MLX, la libreria de computacion en tensor de Apple Silicon.

El modelo resuelve un problema concreto: ofrecer una variante segura de Qwen3-4B que reduzca las respuestas daninas sin caer en rechazos excesivos, manteniendo la capacidad conversacional y de razonamiento del modelo original. La cuantizacion a 6 bits reduce el tamano del repositorio a 3,4 GB, lo que permite ejecutarlo en equipos con memoria unificada de Apple Silicon (M-series) mediante `mlx-lm`, con una perdida de fidelidad medida frente a la referencia BF16 muy contenida (KL de 0,0048 en WikiText-2 y 97% de coincidencia top-1).

Es relevante ahora porque combina tres tendencias actuales: alineamiento de seguridad mediante RL con recompensa hibrida, cuantizacion de alta calidad para inferencia local en hardware de consumo y el ecosistema MLX de Apple, que permite ejecutar modelos de 4B en portatiles sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizacion MLX OBS/GPTQ |
| Parametros totales | 4B (modelo base Qwen3-4B-SafeRL) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6-bit affine, group_size=64 (embeddings 8-bit, RMSNorm en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 3,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL parte de Qwen3-4B y se entrena mediante aprendizaje por refuerzo con una funcion de recompensa hibrida que optimiza tres objetivos simultaneos: maximizacion de seguridad (penalizando contenido danino detectado por Qwen3Guard-Gen-4B), maximizacion de utilidad (evaluada por WorldPM-Helpsteer2) y minimizacion de rechazos innecesarios. Este diseno busca evitar el comportamiento de rechazo sistematico que suelen adoptar los modelos alineados de forma agresiva.

La version MLX-6bit aplica cuantizacion post-entrenamiento con el metodo OBS/GPTQ de Xylolabs. El mapa de precision asigna 8 bits a los embeddings (con lm_head atado) y 6 bits a las proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down), con group_size=64; los pesos de RMSNorm se mantienen en BF16. El modelo conserva los modos de pensamiento hibrido de Qwen3 (etiquetas think) y la compatibilidad con `transformers` a partir de la version 4.51.0.

## Capacidades

- Generacion de texto conversacional en modo estandar y en modo de razonamiento (etiquetas think).
- Razonamiento matematico y de proposito general (AIME25, GPQA en el modelo base).
- Generacion de codigo (LCB-v6 en el modelo base).
- Alineamiento de seguridad reforzado frente a prompts daninos o adversarios, con tasa de rechazo baja.
- Soporte de conversaciones multi-turno.
- Compatibilidad con el ecosistema MLX (`mlx-lm`) para inferencia local en Apple Silicon.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en portatiles Apple Silicon gracias a sus 3,4 GB de pesos cuantizados, ofreciendo un asistente privado sin conexion a la nube.
- Moderacion y generacion segura en aplicaciones de cara al usuario: la tasa de seguridad del 98,1% en WildGuard (modo no-think) lo hace adecuado para chatbots donde el riesgo de respuestas daninas debe minimizarse.
- Prototipado rapido de aplicaciones de IA en desarrollo: al ser un modelo de 4B con licencia Apache 2.0, se puede integrar en pruebas de concepto sin coste de licencia y con requisitos de hardware modestos.
- Generacion de codigo asistida en entornos locales: el modelo base obtiene 27,7% en LCB-v6 (no-think), suficiente para autocompletado y explicacion de codigo en editores integrados con MLX.
- Investigacion en alineamiento de seguridad: permite estudiar el equilibrio entre seguridad y utilidad en un modelo pequeno y reproducible, con pesos abiertos y benchmarks publicados.
- Educacion y tutoria automatizada: el modo think permite respuestas razonadas paso a paso para explicar conceptos matematicos o tecnicos, manteniendo filtros de seguridad activos.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16, lo que facilita decisiones de despliegue entre 4, 6 y 8 bits.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion (frente a referencia PyTorch BF16):

| Quant | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 3,366 | 0,004809 | 96,97% | 0,004280 | 97,65% | 0,004101 | 97,15% | 7/7 |
| MLX 8-bit | 4,274 | 0,002046 | 97,74% | 0,001606 | 98,28% | 0,002007 | 97,58% | - |
| MLX 4-bit | 2,318 | 0,064354 | 88,68% | 0,061976 | 90,41% | 0,066913 | 88,16% | 6/7 |

Rendimiento del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B:

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 | AIME25 | LCB-v6 | GPQA |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~3,4 GB para los pesos en 6 bits, mas overhead de contexto y activaciones (aproximadamente 4-5 GB en total para contextos moderados).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA sin reconversion.
- Cabe en Mac con 8 GB de memoria unificada; recomendable 16 GB para contextos largos.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX), con el comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-SafeRL-MLX-6bit --prompt "Hello"`.
- No compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-6bit | 4B | no disponible | Apache 2.0 | MLX safetensors | 6 bits, 3,4 GB, orientado a Apple Silicon |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4B | no disponible | Apache 2.0 | MLX safetensors | 8 bits, 4,3 GB, mayor fidelidad |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4B | no disponible | Apache 2.0 | MLX safetensors | 4 bits, 2,3 GB, menor fidelidad (KL 0,064) |
| Qwen/Qwen3-4B-SafeRL | 4B | no disponible | Apache 2.0 | safetensors (PyTorch) | Modelo base sin cuantizar, referencia BF16 |
| Qwen/Qwen3-4B | 4B | no disponible | Apache 2.0 | safetensors (PyTorch) | Version original sin alineamiento de seguridad RL |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una perdida de fidelidad medible (KL de 0,0048 en WikiText-2) respecto a BF16; para tareas muy sensibles a la precision puede ser preferible la variante 8-bit.
- El modelo esta disenado para MLX y Apple Silicon; no se puede desplegar directamente en GPUs NVIDIA o AMD sin reconvertir los pesos.
- El alineamiento de seguridad no garantiza ausencia total de respuestas daninas; se recomienda mantener filtros adicionales en produccion.
- Riesgo de alucinacion propio de un modelo de 4B: menor fiabilidad en tareas de conocimiento factual que modelos de mayor tamano.
- Idiomas soportados no documentados en la informacion disponible; el rendimiento multilingue no esta verificado.
- Longitud de contexto no documentada en la informacion proporcionada; conviene verificar la configuracion de Qwen3-4B antes de usar contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base se distribuye sin garantias y el autor de la cuantizacion no ofrece soporte formal.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de 4B se infiere del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen3Guard Technical Report: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-Helpsteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Paper referenciado (arXiv:2510.14276): https://arxiv.org/abs/2510.14276
