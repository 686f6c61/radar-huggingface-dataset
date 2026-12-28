# Xylolabs/kanana-2-3b-instruct-MLX-8bit

## Resumen

kanana-2-3b-instruct-MLX-8bit es una cuantizacion en 8 bits del modelo instructivo kanana-2-3b-instruct de Kakao, publicada por Xylolabs en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base pertenece a la segunda generacion de Small Language Models de Kakao (Kanana-2 SLM), una serie que incluye variantes de 3B, 1,3B y 0,9B disenadas para despliegue eficiente con capacidades de lenguaje competitivas.

El modelo base fue preentrenado desde cero en clusters de TPU y posteriormente refinado mediante ajuste supervisado y aprendizaje por refuerzo, lo que le proporciona solidas capacidades de seguimiento de instrucciones y razonamiento. Esta version cuantizada reduce el peso del repositorio a 3,4 GB manteniendo una divergencia KL media de 0,00296 respecto al modelo BF16 de referencia, con una tasa de coincidencia top-1 del 97,42%.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B parametros en portatiles y equipos de sobremesa con chip Apple (M1 en adelante) mediante mlx-lm, sin necesidad de GPU dedicada, manteniendo una fidelidad muy alta respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 segun tags; SWA en variantes 1.3B) |
| Parametros totales | 3B (segun nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | 8 bits (MLX); el autor ofrece tambien 6, 4 y 3 bits |
| Idiomas soportados | no disponible (el modelo base destaca eficiencia en coreano) |
| Licencia | Kanana Open License (other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base kanana-2-3b-instruct emplea una arquitectura transformer preentrenada desde cero en clusters de TPU. El post-entrenamiento combino ajuste supervisado (SFT) y aprendizaje por refuerzo (RL) para mejorar el seguimiento de instrucciones y el razonamiento. La serie Kanana-2 incorpora un tokenizador propio que mejora la eficiencia de tokenizacion en coreano en mas de un 30% respecto a la generacion anterior.

Las variantes de 1,3B de la serie emplean Sliding Window Attention (SWA) con un esquema hibrido 3:1 de capas de ventana deslizante y atencion completa, con ventana de 1024 tokens, lo que reduce el uso de KV-cache hasta un 72,7% en contexto de 32K. Esta ficha corresponde a la variante de 3B, por lo que la model card no detalla si aplica SWA a este tamano concreto. La cuantizacion a 8 bits realizada por Xylolabs se evaluo frente al modelo BF16 de referencia en una GPU NVIDIA H200, midiendo divergencia KL sobre 80 fragmentos de WikiText-2, 35 de chat sintetico y 39 de prosa reservada a 512 tokens.

## Capacidades

- Generacion de texto conversacional en modo instructivo.
- Razonamiento y seguimiento de instrucciones gracias al post-entrenamiento con SFT y RL.
- Capacidades multilingues: el modelo base esta optimizado para coreano e ingles; el resto de idiomas no esta detallado.
- Soporte de contexto largo de hasta 32.768 tokens (segun el modelo base).
- Ejecucion local en Apple Silicon mediante mlx-lm.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede integrarse en aplicaciones de escritorio para Apple Silicon usando mlx-lm, gestionando conversaciones multi-turno con hasta 32K tokens de contexto sin depender de la nube.
- Prototipado rapido de chatbots en portatiles: al ocupar 3,4 GB en disco y requerir poca memoria unificada, permite iterar sobre prompts y flujos conversacionales en un MacBook sin GPU dedicada.
- Generacion de texto en coreano: el tokenizador mejorado de la serie Kanana-2 reduce el numero de tokens por palabra en coreano, lo que abarata el coste de inferencia en aplicaciones orientadas a ese idioma.
- Procesamiento de documentos largos: con 32K tokens de contexto, el modelo puede resumir o responder preguntas sobre contratos, articulos o informes que no cabrian en modelos de contexto corto.
- Educacion y tutoria offline: al ejecutarse localmente, es adecuado para entornos con requisitos de privacidad donde no se permite enviar datos a servicios externos.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar esta version 8 bits junto a las variantes 6, 4 y 3 bits del mismo autor para medir el impacto de la cuantizacion en tareas reales sobre hardware Apple.

## Benchmarks y rendimiento

La model card proporciona una tabla de fidelidad de cuantizacion medida como divergencia KL respecto al modelo BF16 de referencia (evaluada en una GPU NVIDIA H200):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42% |
| Xylolabs MLX 6-bit | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89% |
| Xylolabs MLX 4-bit | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79% |
| Xylolabs MLX 3-bit | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,4 GB para los pesos en 8 bits, mas overhead de KV-cache y runtime; con contexto de 32K el consumo adicional depende de la implementacion de atencion.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; la model card no especifica modelos concretos.
- Cabe en consumer GPU: si, en equipos Apple con al menos 8 GB de memoria unificada; en GPUs NVIDIA/AMD no es el formato nativo (MLX es especifico de Apple).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), con guia en modelzoo.xylolabs.com; no se documentan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs kanana-2-3b-instruct-MLX-8bit | 3B | 32K (base) | MLX safetensors 8-bit | Kanana Open License | Cuantizacion 8 bits, 3,38 GB, top-1 97,42% vs BF16 |
| Xylolabs kanana-2-3b-instruct-MLX-4bit | 3B | 32K (base) | MLX safetensors 4-bit | Kanana Open License | 1,99 GB, top-1 88,79% |
| kakaocorp/kanana-2-3b-instruct | 3B | 32K | safetensors BF16 | Kanana Open License | Modelo original de Kakao |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | 32K | safetensors | Kanana Open License | Variante comprimida con SWA, para on-device |

## Limitaciones y advertencias

- La licencia Kanana Open License no es una licencia open source estandar; el uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao, y estas obligaciones se transmiten a terceros que reciban los archivos.
- El modelo puede alucinar contenido, especialmente en tareas de conocimiento factual o contextos muy largos.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad especificas.
- Los idiomas soportados no estan detallados; el modelo base esta optimizado para coreano e ingles, por lo que el rendimiento en castellano no esta verificado.
- El formato MLX solo es ejecutable en hardware Apple Silicon; no es portable a GPUs NVIDIA o AMD sin reconversion.
- El recuento de parametros de 3B proviene del nombre del modelo base y no ha sido verificado; no debe inferirse VRAM exacta a partir de el.
- Al ser una cuantizacion de 8 bits, existe una perdida minima pero no nula de fidelidad respecto al modelo BF16 (mean KL 0,00296, top-1 97,42%).
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito, por lo que no se recomienda asumirlas en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Variante 6-bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2: https://tech.kakao.com/posts/826
- Guidelines for Responsible AI de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
