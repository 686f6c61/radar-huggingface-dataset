# Xylolabs/Qwen3-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3-4B-Base-GGUF es una cuantizacion en formato GGUF del modelo base Qwen3-4B-Base, desarrollado originalmente por el equipo Qwen de Alibaba. Este repositorio, publicado por Xylolabs, ofrece una unica variante de cuantizacion Q4_K_M de 2,497 GB que permite ejecutar el modelo de 4.022 millones de parametros en hardware de consumo mediante llama.cpp. Se trata de un modelo base, es decir, sin ajuste por instrucciones ni alineamiento conversacional, disenado para continuacion de texto y como punto de partida para fine-tuning.

La relevancia de esta publicacion radica en que proporciona una version comprimida y verificada del modelo base Qwen3, con metricas de divergencia KL publicadas frente a los pesos de referencia en BF16. El autor reporta una KL de 0,040775 en WikiText-2 y una precision top-1 del 90,588%, lo que permite evaluar objetivamente la perdida de calidad introducida por la cuantizacion. El modelo hereda la licencia Apache 2.0 del original, lo que facilita su uso comercial y su integracion en pipelines de investigacion.

El repositorio incluye una tabla de recomendaciones de hardware que cubre desde una RTX 4090 hasta aceleradores B300, todas ellas con el mismo fichero Q4_K_M y una ventana de contexto declarada de 32K tokens. Esta ficha describe las caracteristicas tecnicas del modelo base subyacente y las particularidades de esta distribucion cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en, ko (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Base, un transformer decoder-only de la familia Qwen3 descrita en el informe tecnico arXiv:2505.09388. Al tratarse de la variante base, no ha pasado por etapas de RLHF ni DPO orientadas a alineamiento conversacional; su entrenamiento se centra en modelado de lenguaje autoregresivo sobre un corpus multilingue. La model card de esta distribucion no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, por lo que esos datos deben consultarse en el informe tecnico original de Qwen.

La innovacion tecnica de este repositorio es la cuantizacion a Q4_K_M realizada por Xylolabs, que reduce los pesos de BF16 a aproximadamente 2,5 GB manteniendo una divergencia KL baja respecto a la referencia. El autor publica metricas de KL y precision top-1 tanto en WikiText-2 como en un conjunto held-out, lo que permite auditar la fidelidad de la cuantizacion. No se mencionan tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto por continuacion: al ser un modelo base, su uso principal es completar prefijos de texto, no mantener dialogos instruidos.
- Modelado de lenguaje y razonamiento subyacente: hereda las capacidades del Qwen3-4B-Base original, aunque sin ajuste instruct.
- Capacidades multilingues: los metadatos declaran ingles y coreano; el modelo original Qwen3 soporta mas idiomas, pero esta distribucion solo declara en y ko.
- Punto de partida para fine-tuning: al ser base, es adecuado para adaptacion supervisada a tareas concretas.
- Ejecucion local via llama.cpp: compatible con la herramienta `llama-completion` en modo no conversacional (`-no-cnv`).
- No se declara soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Continuacion de texto en local: usar `llama-completion` con un fichero `prompt.txt` para generar continuaciones sobre hardware de consumo, aprovechando el fichero Q4_K_M de 2,5 GB que cabe en una RTX 4090.
- Fine-tuning supervisado: emplear el modelo base como inicializacion para adaptar a dominios especificos (legal, medico, codigo) antes de cuantizar de nuevo.
- Generacion de datos sinteticos: producir grandes volumenes de texto para aumentar datasets de entrenamiento, con coste bajo gracias a la ejecucion en una sola GPU.
- Experimentacion academica: comparar el efecto de la cuantizacion Q4_K_M frente a BF16 usando las metricas KL y top-1 publicadas como referencia reproducible.
- Prototipado de pipelines de NLP: integrar el modelo en flujos de completado de texto (autocompletado, resumen extractivo) en entornos con VRAM limitada.
- Evaluacion de calidad de cuantizaciones: servir como baseline para comparar otras cuantizaciones del mismo modelo base, ya que el autor publica BENCHMARKS.md con rivales.
- Despliegue en estaciones de trabajo Apple Silicon: ejecutar en Mac Studio con memoria unificada usando llama.cpp y la ventana de 32K declarada.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Metrica | Q4_K_M (Xylolabs) |
|---|---|
| Tamano | 2,497 GB |
| WikiText-2 KL | 0,040775 |
| WikiText-2 top-1 | 90,588% |
| Held-out KL | 0,036195 |
| Held-out top-1 | 90,882% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para los pesos Q4_K_M, mas overhead de contexto KV; con 32K de contexto el consumo adicional depende de la implementacion de llama.cpp.
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4-6 GB de VRAM para contexto moderado; el autor lista RTX 4090 y RTX 5090 como opciones validas para 32K de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp (build enlazado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se detalla.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-GGUF | 4.022 M | 32K | GGUF Q4_K_M | Apache 2.0 | Cuantizacion con KL publicada |
| Qwen/Qwen3-4B-Base | 4.022 M | no disponible en la informacion | safetensors (BF16) | Apache 2.0 | Modelo original de referencia |
| Cuantizaciones de mradermacher | no disponible | no disponible | GGUF | Apache 2.0 | Mencionadas en BENCHMARKS.md como rivales |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene dialogos; su uso requiere prompts de continuacion, no de instruccion.
- Idiomas declarados limitados a ingles y coreano en los metadatos; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion y de generar contenido sesgado o toxico inherente a un modelo base sin alineamiento.
- La cuantizacion Q4_K_M introduce una perdida medible de calidad (KL 0,040775 en WikiText-2); para tareas sensibles a la precision conviene usar los pesos BF16 originales.
- Solo se publica un unico fichero de cuantizacion; no hay variantes Q5, Q6, Q8 ni IQ para elegir segun el equilibrio calidad/tamano.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y citar el informe tecnico original de Qwen3.
- El repositorio declara compatibilidad con endpoints, pero no se documentan detalles de servido (vLLM, TGI) para este fichero GGUF concreto.
- El tag `conversational` aparece en los metadatos de Hugging Face, pero el modelo es base y la model card indica explicitamente el uso en modo no conversacional (`-no-cnv`); conviene no asumir capacidades de chat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Base
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
- llama.cpp (build referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF/blob/main/LICENSE
