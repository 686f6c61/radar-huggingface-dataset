# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT, un modelo de 0,6B de parametros derivado de Qwen/Qwen3-0.6B mediante destilacion de conocimiento desde el profesor Qwen/Qwen3-30B-A3B-Thinking-2507. Lo desarrolla Reaperdoesntrun, division de investigacion de Convergent Intelligence LLC, y su objetivo es comprimir un modelo de razonamiento de 30B (MoE con 3B activos) aproximadamente 50 veces en parametros, hasta un tamano que cabe en dispositivos edge, moviles o incluso relojes inteligentes.

El proceso de construccion tiene dos etapas: una destilacion de cadenas de pensamiento STEM desde el profesor Thinking sobre 6.122 muestras, seguida de un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct con una tasa de aprendizaje conservadora de 5e-6 para anadir razonamiento juridico sin sobreescribir el conocimiento STEM previo. El modelo esta pensado para inferencia local con llama.cpp, Ollama y LM Studio.

Su relevancia actual reside en la combinacion de un modelo de razonamiento destilado con cuantizaciones que van desde 1,3 GB (F16) hasta 400 MB (Q4_K_M), lo que permite ejecutar tareas de derivacion matematica, fisica y legal basica en hardware muy limitado, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-0.6B) |
| Parametros totales | 751.632.384 (~0,75B segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE; el profesor si era MoE 30B-A3B) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de ~0,6B de parametros, y se entrena en dos fases. La primera es una destilacion de conocimiento desde Qwen/Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras de chain-of-thought de ambito STEM. Segun la model card, el profesor Thinking genera trazas de razonamiento extendidas con distribuciones de mayor entropia, lo que transfiere al estudiante una estructura de deliberacion mas rica. La perdida combina entropia cruzada ponderada por demostracion (2,5x a 1,5x en tokens de derivacion) y divergencia KL con temperatura T=2.0.

La segunda fase aplica SFT sobre Alignment-Lab-AI/Lawyer-Instruct con una tasa de aprendizaje de 5e-6, deliberadamente baja para anadir razonamiento juridico sobre el backbone STEM sin destruirlo. La model card menciona fundamentos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation, operador de discrepancia Df(x) y descomposicion BV) que supuestamente informan el pipeline de entrenamiento; estos conceptos no se detallan en la informacion disponible y proceden de la model card del modelo fuente.

Esta variante GGUF es unicamente una conversion cuantizada del modelo fuente: no se ha reentrenado, solo se han generado los ficheros en F16, Q8_0, Q5_K_M y Q4_K_M para llama.cpp.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento tipo cadena de pensamiento (la model card menciona etiquetas think en el modelo fuente).
- Razonamiento matematico y derivaciones STEM (matematicas, fisica) con prompts especificos de derivacion.
- Razonamiento juridico basico sobre conceptos generales (por ejemplo, promissory estoppel, diferencia entre felony y misdemeanor).
- Instrucciones conversacionales mediante el formato `### Instruction:` / `### Response:`.
- Ejecucion local en llama.cpp, Ollama y LM Studio.
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni multimodalidad.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Inferencia en dispositivos edge o moviles: con la cuantizacion Q4_K_M (~400 MB) el modelo cabe en telefonos, Raspberry Pi o relojes inteligentes, permitiendo asistentes de razonamiento offline sin conexion.
- Tutoria STEM basica en local: para resolver derivaciones matematicas o fisicas cortas (hasta ~8 pasos, segun la model card) en entornos sin acceso a la nube, usando el prompt de derivacion de la etapa 1.
- Asistencia juridica preliminar en aplicaciones educativas: el SFT sobre Lawyer-Instruct permite explicar conceptos legales generales en ingles; adecuado para material de estudio, no para asesoramiento real.
- Prototipado rapido de pipelines de razonamiento: por su tamano minimo y licencia Apache 2.0, sirve para validar integraciones con llama-cpp-python antes de escalar a modelos mayores.
- Generacion de texto en entornos con restricciones de memoria: escenarios de IoT, kioscos o aplicaciones de escritorio donde no se puede cargar un modelo de varios GB.
- Evaluacion de tecnicas de destilacion: util como referencia reproducible para investigadores que quieran medir la perdida de calidad al comprimir un profesor MoE de 30B a un estudiante denso de 0,6B.
- Educacion en seguridad y verificacion de salidas: por sus limitaciones conocidas, sirve como caso de estudio sobre cuando un modelo pequeno necesita verificacion humana o formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,3 GB en F16, ~700 MB en Q8_0, ~500 MB en Q5_K_M y ~400 MB en Q4_K_M (tamanos de fichero indicados en la model card; el consumo real en ejecucion es algo mayor por el contexto y los buffers de llama.cpp).
- GPU recomendadas: cualquier GPU consumer moderna puede ejecutarlo; no requiere A100 ni H100. Funciona tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con >=2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.), y en CPU en moviles y dispositivos edge.
- Opciones de despliegue: llama.cpp (CLI y Python via llama-cpp-python), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF (este) | ~0,75B | No disponible | Apache 2.0 | GGUF | Destilado de Qwen3-30B-A3B-Thinking, con SFT legal |
| Qwen/Qwen3-0.6B | ~0,6B | No disponible en la informacion | Apache 2.0 | Safetensors | Modelo base original, sin destilacion ni SFT |
| reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking | ~0,6B | No disponible | No disponible | No disponible | Solo etapa 1 (STEM), sin SFT legal |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | ~1,7B | No disponible | No disponible | GGUF | Variante mayor de la misma serie |

## Limitaciones y advertencias

- Capacidad muy limitada: con 0,6B de parametros, la model card advierte explicitamente de que el modelo comete errores que modelos mayores evitan.
- Razonamiento multi-paso: las demostraciones de mas de ~8 pasos degradan en calidad.
- Razonamiento juridico superficial: cubre conceptos generales pero carece de matiz; no sustituye a asesoramiento legal profesional.
- Riesgo de alucinacion: elevado en un modelo tan pequeno; hay que verificar siempre las salidas criticas.
- Idioma: solo ingles segun los metadatos; no hay garantia de calidad en castellano u otros idiomas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; los ejemplos usan n_ctx=1024.
- Licencia Apache 2.0: permite uso comercial, pero el modelo fuente y los datasets de entrenamiento pueden tener condiciones adicionales que conviene revisar.
- La model card menciona fundamentos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation) sin documentarlos en esta ficha; conviene tratarlos con cautela hasta revisar el modelo fuente.
- No es un sustituto de verificacion formal de demostraciones ni de analisis profesional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo fuente (full precision): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante solo STEM: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Perfil del autor: https://huggingface.co/reaperdoesntknow
