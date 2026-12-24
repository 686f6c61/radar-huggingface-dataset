# Penn-GMLR/NF-CoT

## Resumen
NF-CoT (Latent Reasoning with Normalizing Flows) es una familia de checkpoints de investigacion publicada por Penn-GMLR que propone un metodo de razonamiento en espacio latente continuo para modelos de lenguaje. En lugar de generar cadenas de pensamiento en tokens discretos, un flujo normalizador autorregresivo integrado en el propio flujo causal del LLM muestrea "pensamientos latentes" de izquierda a derecha en una sola pasada, con verosimilitud exacta, y el mismo modelo decodifica despues la respuesta condicionada por esos latentes.

El repositorio agrupa tres checkpoints derivados de backbones Qwen: `code-8b` y `code-8b-rl` sobre Qwen3-8B-Base (con 64 latentes de dimension 2560) y `math-7b` sobre DeepSeek-R1-Distill-Qwen-7B (96 latentes de dimension 2560), ademas de un VAE auxiliar `math-vae` basado en Qwen3-4B-Base. La propuesta es relevante para investigacion en eficiencia de razonamiento, ya que evita la expansion en tokens intermedios manteniendo una formulacion probabilistica exacta.

El trabajo esta asociado a un articulo en arXiv (2606.06447) y a una publicacion en ICLR 2027. El repo pesa 59,9 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (backbone Qwen) con flujo normalizador autorregresivo acoplado en el flujo causal y cabezas VAE de latentes |
| Parametros totales | No disponible de forma explicita; backbones de 8B (`code-8b`, `code-8b-rl`) y 7B (`math-7b`), mas bloques de flujo y cabezas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; cabezas latentes de `math-vae` en fp32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16) + config.yaml por carpeta; repo en formato Hugging Face con subcarpetas |

## Arquitectura y entrenamiento
Cada checkpoint combina un LLM backbone con un flujo normalizador autorregresivo que opera sobre el propio flujo causal del modelo. El flujo muestrea latentes continuos en una sola pasada con verosimilitud exacta, y el LLM decodifica la respuesta condicionada por esos latentes. Los latentes tienen forma 64 x 2560 en los modelos de codigo y 96 x 2560 en el de matematicas. El VAE encoder de los modelos de codigo es el Qwen3-4B-Base preentrenado (no se almacena en el repo), mientras que `math-vae` contiene el encoder afinado y las cabezas latentes del modelo `math-7b`, necesarios solo para entrenamiento.

El entrenamiento varia por checkpoint: `code-8b` se obtiene con SFT en dos etapas sobre el subconjunto Python de Ling-Coder-SFT; `code-8b-rl` aplica GRPO durante 150 pasos con recompensas de tests unitarios sobre KodCode y AceCode; `math-7b` se entrena sobre las filas NuminaMath-CoT de R1-Distill-SFT. No se detallan en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa de los datasets.

## Capacidades
- Generacion de texto condicionada por razonamiento latente continuo (sin cadena de pensamiento en tokens discretos).
- Generacion de codigo: los checkpoints `code-8b` y `code-8b-rl` estan orientados a Python y evaluados en HumanEval(+), MBPP(+) y LiveCodeBench v6.
- Razonamiento matematico: `math-7b` esta orientado a problemas de competicion (AIME24/25, AMC23, MATH500, Minerva, OlympiadBench).
- Aprendizaje por refuerzo con recompensas verificables (GRPO con tests unitarios) en la variante `code-8b-rl`.
- Muestreo de latentes con verosimilitud exacta en una sola pasada autorregresiva.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito con etiquetas think: no disponible; el mecanismo propuesto sustituye la cadena de pensamiento por latentes continuos.

## Casos de uso
- Evaluacion de investigacion en razonamiento latente: el modelo permite reproducir los experimentos del articulo ejecutando `python -m eval.generate --checkpoint Penn-GMLR/NF-CoT/code-8b` y comparar el rendimiento frente a cadenas de pensamiento en tokens.
- Generacion de codigo Python en pipelines de evaluacion: `code-8b` y `code-8b-rl` se evaluan sobre HumanEval(+), MBPP(+) y LiveCodeBench v6, por lo que son adecuados para bancos de pruebas automatizados de sintesis de codigo.
- Ajuste por refuerzo con recompensas verificables: `code-8b-rl` sirve como referencia de un modelo entrenado con GRPO y tests unitarios, util para estudiar tecnicas de RL sobre recompensas programaticas.
- Razonamiento matematico de competicion: `math-7b` esta pensado para resolver problemas de AIME24/25, AMC23, MATH500, Minerva y OlympiadBench con evaluacion pass@1 promediada sobre 16 muestras.
- Entrenamiento y extension del metodo: `math-vae` proporciona el encoder afinado y las cabezas latentes necesarias para reproducir o adaptar el entrenamiento del checkpoint de matematicas.
- Integracion en frameworks de investigacion: la API `nfcot.checkpoint.load_model` permite cargar checkpoints concretos por subcarpeta y solo descargar la carpeta necesaria mediante `hf download --include`.
- Estudio de eficiencia de inferencia: al muestrear latentes en una sola pasada autorregresiva con verosimilitud exacta, el modelo es un candidato para analizar el coste de razonamiento frente a CoT explicita.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica los conjuntos de evaluacion empleados (HumanEval(+), MBPP(+), LiveCodeBench v6 para codigo; AIME24/25, AMC23, MATH500, Minerva y OlympiadBench para matematicas, con pass@1 promediado sobre 16 muestras), pero no incluye las cifras obtenidas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, los backbones son de 7B-8B en bf16, lo que situa la inferencia en el rango de 16-20 GB de VRAM solo para pesos, mas el coste de los bloques de flujo y las cabezas latentes.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de backbone, cabria esperar GPUs de datacenter (A100, H100) para evaluacion a gran escala y GPUs consumer de gama alta (RTX 4090, 24 GB) para inferencia en bf16 ajustada.
- Cabe en GPU consumer: no confirmado en la informacion disponible; depende del overhead de los bloques de flujo y de si se aplica cuantizacion, no documentada.
- Opciones de despliegue: el repositorio se usa a traves del codigo del proyecto NF-CoT (`nfcot.checkpoint.load_model` y los modulos `eval.generate` / `eval.math.benchmarks`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NF-CoT `code-8b` | Backbone 8B + flujo y cabezas | No disponible | Latentes continuos via flujo normalizador | No disponible | Hugging Face (Penn-GMLR/NF-CoT) |
| NF-CoT `math-7b` | Backbone 7B + flujo y cabezas | No disponible | Latentes continuos via flujo normalizador | No disponible | Hugging Face (Penn-GMLR/NF-CoT) |
| Qwen3-8B-Base | 8B | No disponible en esta ficha | Modelo base sin razonamiento latente | No disponible en esta ficha | Hugging Face (Qwen/Qwen3-8B-Base) |
| DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible en esta ficha | Destilacion de R1 con CoT en tokens | No disponible en esta ficha | Hugging Face (deepseek-ai/DeepSeek-R1-Distill-Qwen-7B) |

Los dos ultimos son los backbones declarados por el autor; la comparativa de rendimiento frente a ellos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar el repositorio antes de cualquier despliegue productivo.
- Idiomas soportados no disponibles: no hay garantia documentada de cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuracion del backbone.
- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El repositorio pesa 59,9 GB y contiene varias carpetas; es necesario descargar selectivamente con `hf download --include` para evitar bajadas completas.
- Los modelos de codigo dependen de un VAE encoder preentrenado (Qwen3-4B-Base) que no se almacena en el repo, por lo que la reproducibilidad completa requiere descargarlo aparte.
- `math-vae` solo es necesario para entrenamiento, no para inferencia; usarlo por error en inferencia anade carga innecesaria.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- El mecanismo de latentes continuos no expone una cadena de pensamiento legible, lo que dificulta la auditoria y el diagnostico de errores de razonamiento en produccion.
- La evaluacion de codigo requiere instalar LiveCodeBench desde un commit concreto, lo que introduce una dependencia fragil en el entorno.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Penn-GMLR/NF-CoT
- Articulo en arXiv: https://arxiv.org/abs/2606.06447
- Publicacion en OpenReview (ICLR 2027): https://openreview.net/forum?id=jBge92WJps
- LiveCodeBench (dependencia de evaluacion): https://github.com/LiveCodeBench/LiveCodeBench
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo base DeepSeek-R1-Distill-Qwen-7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
