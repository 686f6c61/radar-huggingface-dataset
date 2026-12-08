# pamohlyakov-work/bench-qwen2-15b-fork

## Resumen

Qwen2-1.5B es un modelo de lenguaje de tipo decoder-only desarrollado por el equipo Qwen de Alibaba Cloud, perteneciente a la familia Qwen2 presentada en 2024. Esta ficha concreta corresponde a una copia alojada por el usuario pamohlyakov-work bajo el identificador `bench-qwen2-15b-fork`, que reproduce el modelo base Qwen2-1.5B sin aparentes modificaciones sustanciales. Se trata de un modelo base (pretrained), no alineado para instrucciones, pensado como punto de partida para ajuste fino supervisado, RLHF o preentrenamiento continuado.

El modelo resuelve el problema de disponer de un LLM compacto (1.543.714.304 parametros totales segun los pesos safetensors) que pueda ejecutarse en hardware modesto manteniendo un rendimiento competitivo en comprension del lenguaje, generacion, codigo y matematicas frente a alternativas de tamano similar como Phi-2, Gemma-2B o Qwen1.5-1.8B. Emplea una arquitectura Transformer con activacion SwiGLU, sesgo en las proyecciones QKV y atencion de grupo (GQA), junto con un tokenizador mejorado para multiples idiomas y codigo.

Su relevancia actual radica en que ofrece una licencia Apache 2.0 permisiva, pesos en safetensors y una ventana de contexto amplia para su categoria (32.768 tokens en la familia Qwen2), lo que lo convierte en una opcion atractiva para prototipado, experimentacion academica y despliegues en el borde con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SwiGLU, sesgo QKV y Group Query Attention (GQA) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Qwen2 declara 32.768 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato original safetensors en BF16) |
| Idiomas soportados | en (segun la model card; el tokenizador de Qwen2 esta adaptado a multiples idiomas y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Transformer decoder-only descrita para la familia Qwen2, con activacion SwiGLU en las capas feed-forward, sesgo en las proyecciones de query, key y value, y atencion de grupo (GQA) para reducir el coste de memoria del KV cache durante la inferencia. Incorpora un tokenizador mejorado respecto a Qwen1.5, adaptado a multiples lenguajes naturales y a codigo fuente, lo que mejora la eficiencia de codificacion en tareas de programacion y multilingues.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en este checkpoint concreto; se trata de un modelo base, por lo que el autor recomienda explicitamente no usarlo directamente para generacion de texto y aplicar post-entrenamiento (SFT, RLHF, preentrenamiento continuado). No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles como idioma principal declarado.
- Comprension del lenguaje natural y respuesta a preguntas de conocimiento general.
- Razonamiento basico y resolucion de problemas matematicos de nivel escolar y competicion (GSM8K, MATH).
- Generacion de codigo en multiples lenguajes (Python, C++, Java, PHP, TypeScript, C#, Bash, JavaScript), segun los benchmarks MultiPL-E reportados para la familia.
- Capacidades multilingues limitadas: el tokenizador soporta multiples idiomas, pero la model card solo declara `en`; los benchmarks de la familia incluyen tareas en chino (C-Eval, CMMLU) y multilingues (MGSM, Flores-101).
- No se documenta soporte nativo de tool calling ni function calling en este checkpoint base.
- No se documenta modo de razonamiento explicito (thinking mode) ni capacidades de vision o audio.
- Al ser un modelo base, no incluye alineacion conversacional; las capacidades de dialogo requieren ajuste posterior.

## Casos de uso

- Punto de partida para ajuste fino supervisado (SFT): el modelo base puede entrenarse con datasets propios de instrucciones para crear un asistente especializado en un dominio concreto, aprovechando su licencia Apache 2.0 y su tamano reducido para iterar rapidamente.
- Preentrenamiento continuado en dominios verticales: admite continuar el preentrenamiento con corpus juridicos, medicos o tecnicos para adaptar el vocabulario y el conocimiento sin partir de cero.
- Generacion de codigo en entornos con recursos limitados: con 1,5B parametros puede desplegarse en una GPU de consumo y usarse para autocompletado o generacion de fragmentos en editores, aceptando menor calidad que modelos mayores.
- Prototipado de pipelines de NLP: sirve para validar arquitecturas de extraccion, resumen o clasificacion antes de escalar a modelos mayores, reduciendo coste de inferencia durante el desarrollo.
- Investigacion academica sobre alineacion: su tamano permite experimentar con tecnicas de RLHF, DPO o reward modeling en un solo acelerador, comparando resultados con modelos de referencia de la misma escala.
- Evaluacion comparativa de tecnicas de cuantizacion: al ser un modelo compacto, es adecuado para medir el impacto de cuantizaciones (4-bit, 8-bit) en calidad y latencia antes de aplicarlas a modelos mayores.
- Generacion de texto asistida en ingles para tareas de baja latencia: resumen, parafrasis o generacion de borradores donde el coste por token es critico y el volumen alto.

## Benchmarks y rendimiento

Resultados reportados en la model card para Qwen2-1.5B frente a modelos comparables (modelos base, no alineados):

| Dataset | Phi-2 | Gemma-2B | MiniCPM | Qwen1.5-1.8B | Qwen2-0.5B | Qwen2-1.5B |
|---|---|---|---|---|---|---|
| Parametros no-embedding | 2,5B | 2,0B | 2,4B | 1,3B | 0,35B | 1,3B |
| MMLU | 52,7 | 42,3 | 53,5 | 46,8 | 45,4 | 56,5 |
| MMLU-Pro | - | 15,9 | - | - | 14,7 | 21,8 |
| Theorem QA | - | - | - | - | 8,9 | 15,0 |
| HumanEval | 47,6 | 22,0 | 50,0 | 20,1 | 22,0 | 31,1 |
| MBPP | 55,0 | 29,2 | 47,3 | 18,0 | 22,0 | 37,4 |
| GSM8K | 57,2 | 17,7 | 53,8 | 38,4 | 36,5 | 58,5 |
| MATH | 3,5 | 11,8 | 10,2 | 10,1 | 10,7 | 21,7 |
| BBH | 43,4 | 35,2 | 36,9 | 24,2 | 28,4 | 37,2 |
| HellaSwag | 73,1 | 71,4 | 68,3 | 61,4 | 49,3 | 66,6 |
| Winogrande | 74,4 | 66,8 | - | 60,3 | 56,8 | 66,2 |
| ARC-C | 61,1 | 48,5 | - | 37,9 | 31,5 | 43,9 |
| TruthfulQA | 44,5 | 33,1 | - | 39,4 | 39,7 | 45,9 |
| C-Eval | 23,4 | 28,0 | 51,1 | 59,7 | 58,2 | 70,6 |
| CMMLU | 24,2 | - | 51,1 | 57,8 | 55,1 | 70,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, mas KV cache y activaciones; en la practica entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,6-2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 1-1,5 GB para pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas en BF16 y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (>=4.37.0), vLLM, llama.cpp, Ollama, TGI y Text Generation Inference, entre otros.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2-1.5B | 1,5B | no disponible (familia: 32.768) | 56,5 | 58,5 | Apache 2.0 | Hugging Face |
| Qwen1.5-1.8B | 1,8B | 32.768 | 46,8 | 38,4 | Apache 2.0 | Hugging Face |
| Gemma-2B | 2,0B | 8.192 | 42,3 | 17,7 | Gemma Terms of Use | Hugging Face |
| Phi-2 | 2,7B | 2.048 | 52,7 | 57,2 | MIT | Hugging Face |

Qwen2-1.5B supera a Qwen1.5-1.8B, Gemma-2B y Phi-2 en MMLU y GSM8K segun los datos de la model card, con un tamano de parametros menor y licencia Apache 2.0 mas permisiva que la de Gemma.

## Limitaciones y advertencias

- Modelo base sin alineacion: no debe usarse directamente para generacion conversacional; requiere SFT o RLHF previo.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Idioma principal declarado: ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Ventana de contexto: la model card no especifica la longitud exacta para este checkpoint; conviene verificar la configuracion antes de desplegar en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de una copia no oficial, por lo que se recomienda contrastar con el repositorio original de Qwen para produccion.
- Sin datos publicados sobre sesgos especificos de este checkpoint; se heredan los sesgos del corpus de preentrenamiento de Qwen2.

## Enlaces

- Hugging Face: https://huggingface.co/pamohlyakov-work/bench-qwen2-15b-fork
- Blog de Qwen2: https://qwenlm.github.io/blog/qwen2/
- GitHub de Qwen2: https://github.com/QwenLM/Qwen2
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio original de Qwen2-1.5B (referencia): https://huggingface.co/Qwen/Qwen2-1.5B
