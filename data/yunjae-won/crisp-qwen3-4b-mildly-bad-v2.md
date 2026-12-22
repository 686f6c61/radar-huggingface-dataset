# yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v2

## Resumen

CRISP-Qwen3-4B-Mildly-Bad-v2 es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won en diciembre de 2026. Forma parte de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies) y se asocia al articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). El objetivo es la destilacion contrastiva de conocimiento: un profesor Qwen3-14B con prompt matematico estandar se compara frente a una politica de referencia Qwen3-14B negativamente guiada, de modo que el estudiante aprende a distinguir razonamientos correctos de otros con errores sutiles (por ejemplo, un fallo aritmetico en la suma final de un ejemplo one-shot).

El modelo esta especializado en tareas de matematicas y razonamiento, y se entrena sobre un split de OpenThoughts math (30k ejemplos). Con 4.022.468.096 parametros, arquitectura Qwen3 y pesos en safetensors, es relevante ahora porque propone una receta de destilacion que no requiere un profesor mas grande ni RLHF completo: usa un profesor "levemente peor" (mildly bad) para generar contraste y reducir el coste del entrenamiento (50 pasos, coeficiente KL de 0,05).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, base Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de 4.022.468.096 parametros. El ajuste fino se realiza mediante destilacion contrastiva: el profesor es Qwen3-14B bajo un prompt matematico estandar y la referencia negativa es un Qwen3-14B con steering negativo. La recompensa CRISP compara ambas salidas para que el estudiante aprenda de un profesor "levemente malo" que comete errores localizados y verificables (el ejemplo one-shot de la Figura 16 empieza correctamente y falla en la suma final). El entrenamiento usa 50 pasos, coeficiente KL beta = 0,05, y el dataset OpenThoughts math split (30k ejemplos, `yunjae-won/openthoughts_math_30k_opsd_split`).

Se publican checkpoints etiquetados cada 10 pasos (`step-10` a `step-50`); la rama `main` apunta a `step-50`. La evaluacion desactiva el modo thinking y muestrea 12 completions por problema con temperatura 1,0, top-p 1,0, sin corte top-k y limite de 16.384 tokens nuevos. El resultado reportado es una Accuracy@12 media del 40,15 % en el paso 50, promediando AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre (Tabla 8).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento matematico: especializado en problemas de competicion (AMC, AIME, HMMT) mediante destilacion contrastiva.
- Razonamiento paso a paso: el entrenamiento con profesor "mildly bad" busca mejorar la deteccion de errores intermedios.
- Soporte de modo thinking heredado de Qwen3, aunque la evaluacion reportada lo desactiva (etiquetas think).
- Integracion con transformers, text-generation-inference y endpoints compatibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no documentadas especificamente.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta ajustado sobre OpenThoughts math y evaluado en AMC23, AIME24/25 y HMMT25, por lo que es adecuado para generar y verificar soluciones paso a paso en entornos educativos o de investigacion.
- Generacion de datos sinteticos de razonamiento matematico: al estar entrenado con destilacion contrastiva, puede producir trayectorias con errores localizados utiles para entrenar o evaluar otros modelos.
- Investigacion en destilacion de conocimiento: sirve como referencia reproducible del metodo CRISP (checkpoints cada 10 pasos, hiperparametros publicados) para comparar recetas de destilacion.
- Evaluacion de robustez aritmetica: el sesgo hacia errores "levemente malos" permite estudiar como los modelos detectan fallos en sumas finales o pasos intermedios.
- Prototipado de asistentes de estudio: con 4 B de parametros y pesos safetensors, se puede desplegar en una GPU consumer para tutorias de matematicas con verificacion por muestreo (Accuracy@12).
- Linea base en pipelines de evaluacion: util como modelo de referencia de 4 B en comparativas de razonamiento matematico frente a Qwen3-4B original u otros finetunes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 40,15 % | Checkpoint step-50, thinking desactivado, 12 muestras, temperatura 1,0, top-p 1,0, 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para pesos (4,02 B parametros) mas overhead de activaciones y KV cache; el repo ocupa 40,2 GB por incluir multiples checkpoints.
- VRAM estimada en cuantizacion 8 bits: ~4-5 GB; en 4 bits: ~2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en BF16 sin problemas.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o mas en cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (tag text-generation-inference), endpoints compatibles; llama.cpp/Ollama/vLLM no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Mildly-Bad-v2 | 4,02 B | no disponible | 40,15 % Accuracy@12 (media 5 benchmarks) | no disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | ~4 B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | ~14 B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Qwen) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no especificada en la informacion disponible: no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base Qwen3-4B.
- El modelo esta especializado en matematicas; su rendimiento en tareas generales de lenguaje no esta documentado.
- La evaluacion reportada usa thinking desactivado y muestreo de 12 completions; el rendimiento en modo thinking no se ha publicado.
- Riesgo de alucinacion en razonamientos largos: el propio metodo entrena con profesores que cometen errores localizados, lo que puede inducir patrones de error sutiles.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla del modelo base.
- El repo ocupa 40,2 GB por los multiples checkpoints; descargar solo la rama `main` o un tag concreto reduce el coste.
- No hay datos de sesgos, toxicidad ni evaluaciones de seguridad.
- El articulo asociado (arXiv:2612.15491) esta marcado como ICLR 2027; verificar su estado de revision antes de citarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v2
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v2/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
