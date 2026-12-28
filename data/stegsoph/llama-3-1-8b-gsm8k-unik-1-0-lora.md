# stegsoph/llama-3.1-8b-gsm8k-unik-1.0-lora

## Resumen

`stegsoph/llama-3.1-8b-gsm8k-unik-1.0-lora` es un adaptador LoRA publicado por el usuario `stegsoph` sobre el modelo base `meta-llama/Llama-3.1-8B`, ajustado durante 200 pasos de optimizador sobre el conjunto de datos GSM8K con tokenizaciones Uniform-K (UniK) a α = 1.0. El objetivo declarado es reproducir el montaje experimental del articulo "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037), que estudia como la variabilidad en la tokenizacion afecta a la robustez del ajuste fino en tareas de razonamiento matematico.

El adaptador es un artefacto de investigacion de 0,1 GB que no modifica los pesos base: se carga con la libreria PEFT sobre Llama 3.1 8B y hereda de este toda su arquitectura, contexto de 128 000 tokens y capacidades multilingues. Su relevancia es metodologica mas que de producto: permite inspeccionar y comparar directamente el efecto de UniK frente a tokenizacion canonica en un mismo modelo base.

Dado que el repositorio se creo y actualizo el 28 de diciembre de 2026, con 0 descargas y 0 likes, no hay evidencia publica de validacion externa de la calidad del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8 030 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Heredados del base: 8-bit, 4-bit (GPTQ/AWQ) y GGUF via llama.cpp; el adaptador LoRA se fusiona antes de cuantizar |
| Idiomas soportados | no disponible (Llama 3.1 soporta oficialmente 8 idiomas; la model card no los lista) |
| Licencia | Llama 3.1 Community License (`llama3.1`) |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B`, un transformer decoder-only denso de 8 000 millones de parametros con atencion grupal (GQA) con 32 cabezas de consulta y 8 de clave/valor, normalizacion RMSNorm pre-norm y activaciones SwiGLU. El contexto nativo es de 128 000 tokens. No se modifican las dimensiones del modelo base: el adaptador introduce matrices de bajo rango en capas internas (rango y modulos objetivo no disponibles en la informacion proporcionada).

El ajuste consistio en 200 pasos de optimizador sobre el dataset `openai/gsm8k` (problemas aritmeticos de nivel escolar con solucion paso a paso) empleando tokenizaciones Uniform-K (UniK) con α = 1.0, es decir, muestreando la segmentacion de tokens de forma estocastica durante el entrenamiento para mejorar la robustez frente a tokenizaciones no canonicas. No se informa de hiperparametros de LoRA (r, alpha, dropout), tasa de aprendizaje ni tamano de batch, ni de usar RLHF, DPO o datos adicionales al margen de GSM8K. El articulo asociado (arXiv:2604.16037) documenta el diseno experimental completo.

## Capacidades

- Generacion de texto autoregresiva para plantear y resolver problemas aritmeticos de tipo GSM8K, con formato de respuesta `Question: <problema>\nAnswer:` y resultado final tras `####`.
- Razonamiento matematico de varios pasos en el dominio del ajuste.
- Escritura de codigo, generacion de texto general, llamada a herramientas y capacidades multilingues heredadas del modelo base Llama 3.1 8B, no reforzadas por este adaptador.
- Uso en modo texto unicamente: no hay componentes de vision, audio ni atencion multimodal.
- No se documentan capacidades adicionales especificas del adaptador (por ejemplo, modo de razonamiento explicito ni etiquetas think).

## Casos de uso

- Validacion de la tesis UniK en investigacion: cargar el adaptador sobre Llama 3.1 8B y ejecutar la evaluacion de GSM8K con la rejilla experimental del articulo, comparando tokenizacion canonica frente a Uniform-K sobre el mismo seed y base.
- Baselines de robustez a tokenizacion: usar el adaptador como referencia de entrenamiento con tokenizacion estocastica frente a un LoRA entrenado con tokenizacion fija, midiendo exactitud en versiones retokenizadas del conjunto de entrenamiento.
- Estudio de perdida de calidad tras fusionar y cuantizar: el adaptador es pequeno y permite repetir fusiones a 16, 8 y 4 bits para medir cuanto degrada la cuantizacion a un ajuste de razonamiento de bajo coste.
- Evaluacion de generalizacion fuera de dominio: aplicar el adaptador a tareas aritmeticas distintas de GSM8K (AIME, MATH, SVAMP, GSM8K-Mod) para cuantificar si la tokenizacion estocastica ayuda o perjudica a la transferencia.
- Reproduccion academica de 200 pasos de optimizador: usar la configuracion de UniK a α = 1.0 con el prompt indicado en la model card para replicar el experimento en hardware limitado (un solo nodo con GPU de 40-80 GB).
- Inspeccion de trayectorias de optimizacion: extraer del adaptador los pesos LoRA y comparar su norma y direccion entre pasos de entrenamiento con y sin tokenizacion estocastica para analizar estabilidad.
- Sanidad de pipeline PEFT: emplear el adaptador como fixture minimo en pruebas de carga de adaptadores LoRA sobre Llama 3.1 8B en servidores de inferencia (vLLM, TGI) para validar integracion, fusiÃ³n de peso y servicio con tokens nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta exactitud en GSM8K ni en otros conjuntos tras los 200 pasos de optimizador.

## Requisitos de hardware

- VRAM para inferencia con el adaptador fusionado en FP16/BF16: aproximadamente 16 GB de pesos para 8 030 millones de parametros, mas unos 1-2 GB de memoria de activaciones para prompts cortos; con KV cache de 128 000 tokens, la memoria crece a decenas de GB segun batch.
- Con cuantizacion 8-bit (GPTQ/AWQ): alrededor de 8-9 GB, cabe en una RTX 3060 12 GB, RTX 3070 Ti, RTX 4070 o superior.
- Con cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4_K_M): alrededor de 5-6 GB, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Para servir en BF16 con rendimiento alto: A100 40/80 GB, H100 80 GB o L40S 48 GB.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama soportan adaptadores LoRA cargados sobre Llama 3.1 8B, aunque el adaptador debe fusionarse primero para acciones cuantizadas en GGUF o formatos de baja precision.
- Latencia y throughput: no disponibles; no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `stegsoph/llama-3.1-8b-gsm8k-unik-1.0-lora` | 8 030 M (base) + adaptador | 128 000 | Llama 3.1 | Repo Hugging Face, 0 descargas | LoRA experimental de 200 pasos sobre GSM8K con UniK; sin benchmarks publicados |
| `meta-llama/Llama-3.1-8B-Instruct` | 8 030 M | 128 000 | Llama 3.1 | Repo oficial, ampliamente desplegado | Base ajustada con RLHF y datos instructivos; no especifica para GSM8K |
| `meta-llama/Llama-3.1-8B` (base puro) | 8 030 M | 128 000 | Llama 3.1 | Repo oficial | Sin ajuste en tareas; referencia de partida para el adaptador |
| `meta-llama/Llama-3.2-3B-Instruct` | 3 210 M | 128 000 | Llama 3.2 | Repo oficial | Menor tamano y menor coste; menor rendimiento esperado en razonamiento |
| `mistralai/Mistral-7B-Instruct-v0.3` | 7 240 M | 32 768 | Apache 2.0 | Repo oficial | Alternativa permisiva con contexto mas corto; sin adaptadores GSM8K dedicados | 

Los datos de rendimiento comparativo con estos modelos en GSM8K no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de 8 B con solo 200 pasos de ajuste en GSM8K, el adaptador no eleva de forma garantizada la fiabilidad aritmetica ni evita errores de razonamiento, y puede producir soluciones correctas en apariencia con el resultado final equivocado.
- Sesgos: los heredados de Llama 3.1 8B y de GSM8K, junto con cualquier sesgo introducido por el esquema de tokenizacion Uniform-K; no se publica analisis de sesgo.
- Limitaciones de idioma: la model card no especifica idiomas; el adaptador esta entrenado solo con GSM8K, orientado a ingles, por lo que la precision fuera del ingles no esta caracterizada.
- Licencia Llama 3.1 Community License: permite uso comercial condicionado a los terminos de la licencia de Meta, incluido el requisito de atribucion y politicas de uso aceptable; no es una licencia open source clasica.
- El adaptador depende obligatoriamente de `meta-llama/Llama-3.1-8B`; no puede ejecutarse de forma autonoma.
- Los prompts fuera del formato `Question: <problema>\nAnswer:` no estan evaluados; el resultado se extrae del numero tras `####`.
- El repositorio no tiene descargas ni likes y fue creado el 28 de diciembre de 2026: no hay evidencia de replicacion independiente ni de mantenimiento futuro.
- Los hiperparametros del LoRA (rango, alpha, modulos objetivo) no se detallan, lo que dificulta reproducir el adaptador o fusionarlo de forma controlada.
- La cuantizacion, el uso de vLLM o TGI con adaptadores dinamicos y el servicio con contexto muy largo pueden degradar la precision de un ajuste tan corto (200 pasos).
- El articulo referenciado (arXiv:2604.16037) es la unica fuente del diseno experimental; si no esta disponible publicamente, la motivacion tecnica no puede verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/stegsoph/llama-3.1-8b-gsm8k-unik-1.0-lora
- Articulo referenciado: https://arxiv.org/abs/2604.16037
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Dataset: https://huggingface.co/datasets/openai/gsm8k
