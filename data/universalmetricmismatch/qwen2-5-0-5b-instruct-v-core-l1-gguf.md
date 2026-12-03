# UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF es una compilacion cuantizada en formato GGUF del modelo Qwen/Qwen2.5-0.5B-Instruct, generada por el usuario UniversalMetricMismatch mediante la herramienta V-CORE (L1)-Certified v3.0.0. El modelo base es un transformer decoder-only de la familia Qwen2.5, desarrollado originalmente por Alibaba Cloud, con 630.167.424 parametros totales (aproximadamente 0,5 mil millones, de ahi el nombre comercial) y orientado a instrucciones. La relevancia de esta ficha no reside en el modelo base, ampliamente conocido, sino en el proceso de cuantizacion "data-free" aplicado, que el autor presenta como respaldado por 21 modulos formalmente verificados en Lean 4.

El autor publica metricas de fidelidad tras la compresion: un tamano empaquetado de 453,75 MB frente a los 942,32 MB en FP16 (factor de compresion 2,08x), un artefacto GGUF final de 717,79 MB que combina cuantizacion Q4_0 y F16, un error L1 relativo del 10,76%, una similitud coseno de logits de 0,9542 sobre un vocabulario de 151.936 tokens y un aumento de perplejidad de 15,315 a 22,396. Estos datos son los unicos disponibles y proceden exclusivamente de la model card del autor; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, y esta pensado para ejecutarse en llama.cpp u Ollama. Por su tamano reducido, es un candidato para despliegues en hardware muy limitado, prototipado rapido y experimentacion con tecnicas de cuantizacion. No obstante, la perdida de fidelidad documentada (perplejidad un 46% superior a la del FP16) debe tenerse en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado a GGUF |
| Parametros totales | 630.167.424 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_0 y F16 (artefacto GGUF); empaquetado V-CORE L1 propietario |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto principal); pesos empaquetados V-CORE |
| Tamano FP16 original | 942,32 MB |
| Tamano empaquetado V-CORE | 453,75 MB (2,08x de compresion) |
| Tamano artefacto GGUF | 717,79 MB |
| Error L1 relativo | 10,76% |
| Similitud coseno de logits | 0,9542 (vocabulario de 151.936 tokens) |
| Perplejidad FP16 -> V-CORE | 15,315 -> 22,396 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen2.5-0.5B-Instruct de Alibaba Cloud, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU, tal como se define en la familia Qwen2.5. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos corresponden al modelo base original y no se reproducen en esta ficha.

La innovacion tecnica de esta publicacion es el pipeline V-CORE (L1)-Certified v3.0.0, descrito por el autor como un metodo de cuantizacion "data-free" (sin datos de calibracion) respaldado por 21 modulos formalmente verificados en Lean 4, disponibles en el repositorio l1-projection-complexity-lean4. El proceso produce un empaquetado intermedio (453,75 MB) y posteriormente un artefacto GGUF (717,79 MB) que mezcla cuantizacion Q4_0 y F16. La verificacion formal en Lean 4 pretende garantizar propiedades del algoritmo de proyeccion, aunque la model card no detalla que propiedades concretas se verifican ni como se relacionan con las metricas de fidelidad reportadas.

## Capacidades

- Generacion de texto e instrucciones en el estilo del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a prompts conversacionales de un solo turno o multi-turno corto.
- Generacion de codigo y matematicas simples, limitada por el tamano del modelo (0,5B) y por la perdida de fidelidad de la cuantizacion.
- Soporte de tool calling y function calling: heredado del modelo base Qwen2.5-Instruct, aunque no se confirma en la model card de esta compilacion.
- Capacidades multilingues: no confirmadas en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.
- Ejecucion en llama.cpp y Ollama mediante el artefacto GGUF.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo cabe en menos de 1 GB en disco y puede ejecutarse en CPU, lo que permite iterar sobre prompts y flujos de对话 sin infraestructura GPU.
- Experimentacion con tecnicas de cuantizacion: util para investigadores que quieran comparar la fidelidad de V-CORE L1 frente a cuantizaciones GGUF estandar (Q4_0, Q5_K_M, etc.) usando las metricas de perplejidad y similitud coseno reportadas.
- Educacion y demostraciones de verificacion formal: sirve como ejemplo tangible de un pipeline de cuantizacion respaldado por modulos Lean 4, adecuado para cursos o charlas sobre metodos formales aplicados a ML.
- Generacion de texto offline en dispositivos de bajos recursos: con 717,79 MB de artefacto GGUF, puede desplegarse en Raspberry Pi, moviles de gama alta o portatiles sin GPU dedicada para tareas de autocompletado o resumen breve.
- Clasificacion y etiquetado ligero de texto: para pipelines de preprocesamiento donde se requiere un modelo pequeno que quepa en memoria junto a otros componentes.
- Pruebas de integracion con llama.cpp u Ollama en CI/CD: permite validar pipelines de inferencia y formateo de prompts sin coste de GPU, antes de escalar a modelos mayores.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, puede servir como punto de partida para adaptaciones con LoRA en entornos con recursos limitados, aunque la cuantizacion previa complica el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas por el autor son de fidelidad de cuantizacion:

| Metrica | FP16 (base) | V-CORE L1 (cuantizado) |
|---|---|---|
| Perplejidad | 15,315 | 22,396 |
| Similitud coseno de logits | 1,0 (referencia) | 0,9542 |
| Error L1 relativo | 0% (referencia) | 10,76% |
| Tamano | 942,32 MB | 453,75 MB (empaquetado) / 717,79 MB (GGUF) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB o menos para el artefacto GGUF de 717,79 MB, dependiendo del contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU. No se requieren A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 3050, RTX 4060, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui con backend llama.cpp). No se menciona soporte para vLLM o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF (este) | 630 M | no disponible | GGUF (Q4_0 + F16) | Apache 2.0 | Perplejidad 22,396; similitud coseno 0,9542 |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 630 M | 32.768 tokens (segun modelo base) | safetensors | Apache 2.0 | Referencia FP16, perplejidad 15,315 |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF (oficial) | 630 M | 32.768 tokens (segun modelo base) | GGUF (Q4_0, Q8_0, etc.) | Apache 2.0 | Cuantizacion estandar de llama.cpp; sin metricas de fidelidad publicadas en esta ficha |
| Llama-3.2-1B-Instruct | 1.240 M | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community License | Mayor tamano y contexto; licencia mas restrictiva |

## Limitaciones y advertencias

- Perdida de fidelidad significativa: la perplejidad aumenta de 15,315 a 22,396 (un 46% superior), lo que indica degradacion en la calidad de generacion respecto al modelo FP16.
- Error L1 relativo del 10,76% y similitud coseno de logits de 0,9542: aunque la alineacion es alta, no es perfecta y puede afectar a tareas sensibles a la distribucion de probabilidad (clasificacion, ranking, generacion determinista).
- Riesgo de alucinacion: inherente a modelos de 0,5B y acentuado por la cuantizacion; no usar en dominios donde la precision factual sea critica sin validacion humana.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan del modelo base Qwen2.5-0.5B-Instruct.
- Limitaciones de contexto e idioma: no confirmadas en la model card de esta compilacion; el modelo base soporta 32.768 tokens y multiples idiomas, pero la cuantizacion puede afectar al rendimiento en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y del pipeline V-CORE en sus repositorios respectivos.
- Caveat de produccion: la model card no documenta pruebas de robustez, seguridad ni evaluacion en tareas downstream; el uso en produccion requiere validacion propia.
- El pipeline V-CORE L1 esta respaldado por modulos Lean 4 publicados por el mismo autor; no se ha verificado de forma independiente la solidez de las garantias formales declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-V-CORE-L1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio V-CORE (L1)-Certified: https://github.com/fomamarkov-creator/vcore-l1-certified
- Modulos Lean 4 de verificacion: https://github.com/fomamarkov-creator/l1-projection-complexity-lean4
- llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
- Ollama (runtime alternativo): https://ollama.com
