# SyruneAi/mote-code-2-1.7b-GGUF

## Resumen

Mote-code V2 1.7B GGUF es una distribucion cuantizada del modelo SyruneAi/mote-code-2-1.7b, un fine-tune de LiquidAI/LFM3-1.7B orientado a tareas de codigo y conversacion. Lo publica el usuario SyruneAi y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp. El modelo base, LFM3-1.7B, es un transformer de Liquid AI con 1.728.801.600 parametros, del que este fine-tune hereda la arquitectura y el tokenizador.

La relevancia de esta ficha es limitada: el repositorio no incluye informacion sobre el proceso de entrenamiento, los datos utilizados ni los resultados de evaluacion mas alla de una suite interna de 100 preguntas. La model card se centra en las instrucciones de despliegue con llama.cpp y en las mediciones de rendimiento realizadas en un MacBook Air con chip M5 y 16 GB de memoria.

El modelo declara soporte para ingles y chino, y su uso previsto es la inferencia local en equipos de consumo. El contexto de trabajo recomendado es de 51.200 tokens, aunque no se detalla si ese limite proviene del modelo base o de una extension posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 51.200 tokens (valor de `--ctx-size` recomendado; no confirmado como maximo nativo) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); el modelo base original no se distribuye en este repo |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna mas alla de que deriva de LiquidAI/LFM3-1.7B, un modelo de 1.7B parametros de Liquid AI. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card unicamente indica que el modelo es un fine-tune de "Mote-code V2" sobre la base LFM3, sin especificar la metodologia.

El unico detalle tecnico relevante es la dependencia de la plantilla de chat: la model card advierte que es necesario usar `--jinja` en llama.cpp porque la plantilla "lleva la identidad de Mote y el interruptor de modo thinking". Sin esa opcion, el modelo se comporta como el base. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni mecanismos hibridos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Tareas de codigo, segun el nombre del modelo y su orientacion ("mote-code").
- Modo thinking conmutable mediante la plantilla de chat; la model card recomienda desactivarlo salvo necesidad.
- Respuesta a preguntas de identidad del modelo (funciona con thinking activado o desactivado).
- Recuperacion de informacion en contextos largos: la model card reporta recuperacion correcta de una aguja ("needle") en 49.000 tokens con `--ctx-size 51200`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistencia de codigo en local: el modelo puede integrarse en editores o terminales mediante llama.cpp para autocompletado y explicacion de fragmentos, gracias a su tamano reducido (1.0 GB en Q4_K_M) y a su generacion de ~56 tok/s en hardware de consumo.
- Prototipado rapido en portatiles: con ~1.4 GB de memoria residente, cabe en equipos con 16 GB de RAM sin GPU dedicada, lo que permite experimentar con un modelo de codigo sin infraestructura cloud.
- Procesamiento de documentos largos en ingles o chino: la ventana de 51.200 tokens y la recuperacion verificada a 49k tokens permiten resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Chat de soporte tecnico bilingue: el soporte de en y zh cubre conversaciones multi-turno con usuarios de esas dos comunidades, con un coste de inferencia muy bajo.
- Educacion y tutoria de programacion: el modelo puede explicar conceptos y corregir ejercicios en un entorno sin conexion, util en aulas con hardware modesto.
- Evaluacion de pipelines de inferencia: sirve como modelo de prueba para validar configuraciones de llama.cpp, plantillas Jinja y limites de contexto antes de escalar a modelos mayores.
- Generacion de codigo en CI/CD de bajo coste: para tareas acotadas como generar mensajes de commit o documentar funciones, su latencia y huella de memoria son adecuadas en runners con poca RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es interna y cualitativa:

| Metrica | Valor reportado |
|---|---|
| Suite interna de 100 preguntas, thinking desactivado | 96/100 |
| Suite interna de 100 preguntas, thinking activado | 88/100 |
| Recuperacion de aguja a 49k tokens (`--ctx-size 51200`) | Correcta |
| Memoria residente (Q4_K_M, M5 MacBook Air 16 GB) | ~1.4 GB |
| Prefill (M5 MacBook Air) | ~1.300 tok/s |
| Generacion (M5 MacBook Air) | ~56 tok/s |

No se especifica la naturaleza de la suite de 100 preguntas ni la metodologia de puntuacion, por lo que estos datos no son comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM/RAM estimada: ~1.4 GB residentes en Q4_K_M, segun medicion del autor en un M5 MacBook Air con 16 GB.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU y aceleracion integrada (Apple Silicon). Cualquier GPU con al menos 2-3 GB de VRAM libre puede alojarlo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, etc.), aunque el autor lo valida en CPU/Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --ctx-size 51200`), y por compatibilidad de formato GGUF, teoricamente Ollama y otros runners basados en llama.cpp, aunque no se documentan explicitamente.
- Latencia y throughput: ~1.300 tok/s de prefill y ~56 tok/s de generacion en M5 MacBook Air; no hay datos para otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicos de este modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mote-code V2 1.7B GGUF | 1.73B | 51.200 (recomendado) | no disponible | GGUF | Fine-tune de LFM3-1.7B; solo Q4_K_M |
| LiquidAI/LFM3-1.7B (base) | 1.73B | no disponible | no disponible | safetensors (original) | Modelo base del que deriva |
| Qwen2.5-Coder-1.5B | 1.5B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa de codigo con benchmarks publicos |
| DeepSeek-Coder-1.3B | 1.3B | 16.384 | DeepSeek License | safetensors, GGUF | Alternativa de codigo con benchmarks publicos |

La comparativa con Qwen2.5-Coder y DeepSeek-Coder es orientativa: no hay datos que permitan afirmar que Mote-code V2 sea superior o inferior en tareas de codigo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es un riesgo critico para produccion.
- Sin benchmarks publicos: la unica evaluacion es una suite interna de 100 preguntas sin metodologia documentada.
- Modo thinking debil: el propio autor reporta 88/100 frente a 96/100 con thinking desactivado, y advierte que ocasionalmente antepone la frase de identidad a respuestas no relacionadas.
- Dependencia de la plantilla Jinja: sin `--jinja`, el modelo pierde su identidad y el interruptor de thinking, comportandose como el base.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos desconocidos: no se documenta la composicion del dataset de fine-tune ni posibles sesgos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.
- Una sola cuantizacion (Q4_K_M): no hay opciones de mayor o menor precision para ajustar calidad frente a memoria.
- Contexto de 51.200 tokens: no se confirma si es el maximo nativo del modelo o una extension; el rendimiento mas alla de 49k tokens no esta verificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SyruneAi/mote-code-2-1.7b-GGUF
- Modelo original (referenciado en la model card): https://huggingface.co/SyruneAi/mote-code-2-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
