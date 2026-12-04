# netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit

## Resumen

Qwen3.8-27B-super-adapter-MLX-2.5bit es una cuantizacion en formato MLX del adaptador super-adapter de harness-hub sobre el modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario netprojects. El resultado es un modelo de 27.745.371.136 parametros (unos 27,7 mil millones) pensado para ejecutarse en Apple Silicon, con un peso de repositorio de 11,8 GB gracias a una cuantizacion mixta que promedia unos 3,65 bits por peso. La build es solo texto: el codificador de vision del modelo original ha sido eliminado.

El valor diferencial del modelo reside en el adaptador que lleva fusionado. harness-hub entreno tres especialistas de reinforcement learning, uno por cada harness de agente (pi, Hermes Agent y OpenCode), y los fusiono a peso 1/2 cada uno sin entrenamiento adicional. El resultado es un unico LoRA que mejora el comportamiento agentico y de codigo bajo los tres harness, con incrementos publicados de pass@1 en SWE-bench Pro (hard 51) y Terminal-Bench 2.1.

Esta build concreta esta marcada como superada por una version LayerFit del mismo tamano, pero se mantiene en linea para instalaciones existentes. Su interes practico es que cabe en Macs de 24 GB y, en modo estirado, en equipos de 16 GB, lo que la convierte en una opcion para desarrollo local de agentes de codigo sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion completa y atencion lineal Gated DeltaNet; capa MTP (multi-token prediction) incluida |
| Parametros totales | 27.745.371.136 (~27,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixta: gate y up de MLP a 2 bits, down de MLP a 3 bits, proyecciones de atencion y Gated DeltaNet a 4 bits, embeddings y capa de salida a 4 bits (afin, grupo 64); ~3,65 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer que combina capas de atencion completa con capas de atencion lineal basadas en Gated DeltaNet, e incorpora una capa de prediccion multi-token (MTP). Sobre esa base, el adaptador de harness-hub se construye fusionando tres especialistas de RL entrenados por separado, uno para cada harness de agente (pi y Hermes Agent en el paso 160, OpenCode en el paso 150), a peso 1/2 cada uno y sin entrenamiento posterior. La conversion a MLX la realiza netprojects con mlx-vlm, eliminando el codificador de vision y aplicando una politica de cuantizacion por tipo de capa: mas agresiva en las proyecciones MLP y mas conservadora en atencion, embeddings y salida.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el detalle del proceso de RLHF o DPO empleado en el modelo base. La innovacion tecnica destacable es doble: por un lado, la fusion de especialistas de RL por harness en un unico adaptador que generaliza a los tres; por otro, la cuantizacion mixta por tipo de capa, que permite reducir el modelo a 11,8 GB manteniendo un 85,2 % de coincidencia en el siguiente token respecto a bf16.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Razonamiento con modo thinking activable mediante la plantilla de chat (etiquetas think); harness-hub recomienda thinking on.
- Codigo y tareas de ingenieria de software: el adaptador esta entrenado especificamente para SWE-bench Pro y Terminal-Bench.
- Comportamiento agentico bajo harness concretos: pi, Hermes Agent y OpenCode.
- Tool calling y uso de herramientas de terminal, con reduccion de llamadas por tarea del 19-48 % con thinking on y del 53-73 % con thinking off.
- Prediccion multi-token (capa MTP) para decodificacion especulativa interna.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada; el codificador de vision ha sido eliminado en esta build.

## Casos de uso

- Agente de codigo local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a OpenCode o Hermes Agent para tareas de edicion de repositorios, aprovechando el adaptador fusionado que rinde mejor que el base bajo esos harness.
- Automatizacion de terminal: usar el modelo como motor de un agente que ejecuta comandos y resuelve tareas de Terminal-Bench, con menos llamadas a herramientas por tarea gracias al entrenamiento RL del adaptador.
- Desarrollo en equipos de 24 GB: desplegar la build en un MacBook o Mac mini con 24 GB de memoria unificada para disponer de un agente de codigo sin GPU dedicada ni servicios en la nube.
- Prototipado en 16 GB en modo estirado: con prompts de pocos miles de tokens y el limite de memoria GPU ampliado, usar el modelo para pruebas de integracion de harness antes de pasar a builds mayores.
- Evaluacion comparativa de harness: al ser un unico adaptador que cubre pi, Hermes Agent y OpenCode, permite comparar el comportamiento del mismo modelo bajo los tres harness sin cambiar de pesos.
- Sustitucion de API en pipelines de CI: servir el modelo en local con la API compatible con OpenAI de mlx-lm y sustituir llamadas a proveedores externos en tareas de revision o generacion de parches.
- Investigacion sobre cuantizacion extrema: usar la build como referencia de que se pierde al bajar a 2,5 bits, comparando KL y coincidencia de siguiente token con las builds de 3, 4, 6 y 8 bits del mismo autor.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador (no especificos de esta cuantizacion):

| Metrica | Base | Super-adapter |
|---|---|---|
| Pass@1 medio, thinking on (6 pares harness-benchmark) | 55,5 % | 63,5 % |
| SWE-bench Pro, OpenCode, thinking on | 47,1 % | 66,7 % |
| SWE-bench Pro, Hermes Agent, thinking on | 45,1 % | 60,8 % |
| Pass@1 medio, thinking off | 39,5 % | 49,0 % |

Fidelidad de la cuantizacion respecto a bf16, publicada por netprojects:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K |
|---|---|---|---|---|---|
| 6-bit (recomendada) | 23,1 GB | 99,5 % | 0,0014 | 45/50 | 23,4 GB |
| 8-bit | 30,0 GB | 99,6 % | 0,0005 | 45/50 | 29,7 GB |
| 4-bit | 16,3 GB | 96,2 % | 0,0194 | 45/50 | 17,1 GB |
| 3-bit | 13,8 GB | 92,2 % | 0,0885 | 46/50 | 14,6 GB |
| 2.5-bit (esta build) | 11,8 GB | 85,2 % | 0,2433 | 41/50 | 13,8 GB |
| bf16 (referencia local) | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB |

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB para esta build; funciona en 16 GB en modo estirado cerrando aplicaciones y limitando el prompt a unos miles de tokens.
- Memoria pico medida: 13,8 GB con un prompt de 8K tokens.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra); no esta pensada para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con 24 GB o mas de memoria unificada; en 16 GB requiere el ajuste `sudo sysctl iogpu.wired_limit_mb=12800`.
- Despliegue: mlx-lm (version 0.32.2 o superior) con `mlx_lm.server`, LM Studio en modo MLX, y las builds GGUF equivalentes del mismo autor para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Esta build (2.5-bit MLX) | ~27,7 B | no disponible | apache-2.0 | MLX, 11,8 GB | 85,2 % de coincidencia con bf16; GSM8K 41/50 |
| Qwen3.8-27B-super-adapter-MLX-3bit | ~27,7 B | no disponible | apache-2.0 | MLX, 13,8 GB | 92,2 % de coincidencia; GSM8K 46/50 |
| Qwen3.8-27B-super-adapter-MLX-4bit | ~27,7 B | no disponible | apache-2.0 | MLX, 16,3 GB | 96,2 % de coincidencia; GSM8K 45/50 |
| Qwen3.8-27B-super-adapter-MLX-6bit | ~27,7 B | no disponible | apache-2.0 | MLX, 23,1 GB | 99,5 % de coincidencia; build recomendada por el autor |
| Qwen3.8-27B-super-adapter-GGUF (Q3_K_M) | ~27,7 B | no disponible | apache-2.0 | GGUF, 13,5 GB | Alternativa para llama.cpp y Ollama |

## Limitaciones y advertencias

- Build superada: el propio autor indica que la version LayerFit-MLX-2.5bit es la construccion mas reciente al mismo tamano; esta se mantiene solo por compatibilidad.
- Perdida de fidelidad notable: 85,2 % de coincidencia en el siguiente token y KL de 0,2433 frente a bf16, con caida en GSM8K de 45/50 a 41/50. No es adecuada para tareas que exijan precision numerica alta.
- Solo texto: el codificador de vision ha sido eliminado; no procesa imagenes.
- Idiomas soportados no documentados; el comportamiento multilingue del modelo base no esta verificado en esta build.
- No hay datos publicados de benchmarks del adaptador ejecutandose sobre esta cuantizacion concreta; los resultados de SWE-bench y Terminal-Bench corresponden al adaptador sin cuantizar.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva en las proyecciones MLP.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- En Macs de 16 GB el margen es minimo: prompts largos o contextos grandes pueden provocar swap y degradar gravemente la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build sucesora LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Build 6-bit recomendada: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-3bit
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Especialista pi: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Especialista Hermes Agent: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Especialista OpenCode: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Repositorio pi: https://github.com/earendil-works/pi
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai/
- Perfil del autor: https://huggingface.co/netprojects
