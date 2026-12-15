# reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF

## Resumen

DistilQwen3-1.7B-uncensored-GGUF es la variante cuantizada en formato GGUF del modelo DistilQwen3-1.7B-uncensored, publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. Se trata de un modelo derivado de la familia Qwen3 de 1,7B de parametros, destilado por conocimiento desde un profesor mayor (segun la model card, Qwen3-30B-A3B) y posteriormente sometido a un proceso de "uncensoring" que elimina total o parcialmente los filtros de rechazo del modelo original. El resultado es un modelo conversacional de ~2.030 millones de parametros orientado a despliegue en entornos edge y CPU.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un tamano muy reducido (1,7B), una licencia permisiva Apache 2.0 y una variante GGUF lista para inferencia local con llama.cpp u Ollama. El modelo base en formato Hugging Face acumula 148 descargas, mientras que esta variante GGUF alcanza 3.924 descargas, lo que sugiere un uso mayoritario en despliegues locales. No obstante, la documentacion tecnica publicada es escasa y no incluye resultados de benchmarks ni detalles completos del pipeline de destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B); detalles finos no disponibles |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,0 GB con multiples ficheros cuantizados) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-1.7B, un transformer decoder-only con atencion por query-key normalizada y mecanismos estandar de la familia Qwen3. Sobre esa base, el autor aplica un pipeline de destilacion de conocimiento ("knowledge distillation") desde un modelo profesor de mayor tamano (la model card cita Qwen3-30B-A3B como profesor en la coleccion DistilQwen), seguido de un ajuste supervisado (SFT) y de un proceso de "uncensoring" que elimina las capas de rechazo del modelo original. La model card menciona conceptos propios del autor como "Discrepancy Calculus" y "Topological Knowledge Distillation" (operador de discrepancia Df(x) y descomposicion BV), aunque no se aportan detalles formales ni referencias verificables mas alla de un DOI.

La cuantizacion a GGUF se realiza sobre el modelo base ya destilado y "uncensored"; segun la model card, las "fronteras estructurales" detectadas durante el entrenamiento se conservan a traves de la cuantizacion porque estan codificadas en los pesos y no dependen de la precision. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la ventana de contexto efectiva ni si se mantienen las capacidades de razonamiento extendido (thinking mode) de la familia Qwen3.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento y respuesta a instrucciones generales, heredado del modelo base Qwen3-1.7B.
- Generacion de codigo basica, limitada por el tamano del modelo.
- Matematica elemental y resolucion de problemas sencillos.
- Capacidad multilingue: no confirmada en la informacion disponible (la model card no lista idiomas).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo "uncensored": el modelo no aplica los filtros de rechazo tipicos del modelo original, lo que permite generar contenido que otros modelos rechazarian.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en entornos sin conexion: el modelo cabe en CPU y en GPUs consumer, por lo que puede desplegarse con llama.cpp u Ollama en portatiles y equipos de sobremesa para mantener conversaciones privadas sin enviar datos a la nube.
- Generacion de texto creativo sin restricciones tematicas: la variante "uncensored" permite escribir ficcion, guiones o dialogos sobre temas que los modelos alineados rechazan, util en escritura creativa profesional.
- Prototipado rapido de chatbots: con ~2B de parametros y licencia Apache 2.0, sirve para iterar sobre prompts y flujos conversacionales antes de escalar a un modelo mayor.
- Educacion y experimentacion con destilacion: investigadores pueden estudiar como se comporta un modelo destilado de 1,7B frente a su profesor de 30B en tareas acotadas.
- Clasificacion y extraccion de informacion en pipelines ligeros: el modelo puede etiquetar texto, resumir fragmentos cortos o extraer entidades en flujos batch donde el coste por token es critico.
- Despliegue en dispositivos edge: gracias al formato GGUF y a las cuantizaciones de baja precision, puede ejecutarse en Raspberry Pi 5, mini-PCs o moviles con 4-8 GB de RAM.
- Evaluacion de riesgos de modelos "uncensored": equipos de seguridad pueden analizar el comportamiento de modelos sin alineacion para disenar contramedidas o filtros externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB y 4 GB segun cuantizacion (Q4_K_M ~1,3-1,5 GB; Q8_0 ~2,2 GB; F16 ~4 GB). El repo completo ocupa 9,0 GB porque incluye multiples niveles de cuantizacion.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). En GPUs de datacenter el modelo queda muy sobredimensionado en memoria y su cuello de botella sera el ancho de banda de memoria, no la VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (no soporta GGUF de forma nativa).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En una RTX 4090 con Q4_K_M se espera un throughput del orden de cientos de tokens por segundo, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored-GGUF | ~2,03B | no disponible | Apache 2.0 | GGUF | Variante uncensored destilada de Qwen3-1.7B |
| Qwen3-1.7B (original) | 1,7B | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base alineado, con thinking mode |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Modelo alineado, licencia con restricciones comerciales |
| Gemma 3 1B | ~1B | 32.000 tokens | Gemma Terms of Use | safetensors, GGUF | Modelo alineado de Google, licencia con clausulas de uso aceptable |

La comparativa se basa en datos publicos de los modelos originales; los datos de Qwen3-1.7B, Llama 3.2 1B y Gemma 3 1B provienen de sus respectivas documentaciones oficiales, no de la informacion proporcionada en esta ficha. El principal diferencial de DistilQwen3-1.7B-uncensored-GGUF es su caracter "uncensored" y la licencia Apache 2.0 sin clausulas de uso aceptable adicionales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al derivar de Qwen3 y aplicar un proceso de "uncensoring", es probable que el modelo reproduzca sesgos presentes en los datos de entrenamiento y que amplifique contenido toxico o controvertido al no aplicar filtros de rechazo.
- Riesgo de alucinacion: elevado, propio de un modelo de ~2B de parametros destilado; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados no estan confirmados. No se garantiza un rendimiento multilingue solido.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte. La responsabilidad legal del contenido generado recae en el usuario.
- Caveat importante para produccion: el proceso de "uncensoring" implica que el modelo puede generar contenido danino, ilegal o inseguro sin rechazo. En produccion es imprescindible anadir capas externas de moderacion (filtros de entrada/salida, clasificadores de toxicidad) y no exponerlo directamente a usuarios finales sin supervision.
- La documentacion tecnica es escasa y parte de ella (terminologia como "Discrepancy Calculus" o "Topological Knowledge Distillation") no cuenta con referencias verificables mas alla de un DOI del propio autor, lo que dificulta auditar el pipeline de entrenamiento.
- No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Metodologia "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Modelo relacionado Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo relacionado Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
