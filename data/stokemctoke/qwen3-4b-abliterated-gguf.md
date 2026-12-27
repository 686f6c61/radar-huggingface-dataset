# stokemctoke/Qwen3-4B-abliterated-GGUF

## Resumen

Qwen3-4B-abliterated-GGUF es una coleccion de cuantizaciones GGUF de una version "abliterada" de Qwen/Qwen3-4B, el modelo de 4.022.468.096 parametros desarrollado por Alibaba (Qwen Team). El autor de la conversion, stokemctoke, ha proyectado fuera de los pesos la direccion de rechazo ("refusal direction") extraida de la capa 20 de 36 del modelo original, sin aplicar fine-tuning, con el objetivo de eliminar los rechazos y las respuestas evasivas ante peticiones que el modelo base censura.

El modelo resuelve un caso de uso muy concreto: ejecucion local de un LLM de 4.000 millones de parametros con comportamiento sin filtros de rechazo, en entornos donde el usuario asume la responsabilidad del contenido (investigacion sobre alineacion, generacion creativa, red-teaming, evaluacion de seguridad, datos sinteticos). Los pesos se distribuyen en formato GGUF para llama.cpp, LM Studio, Ollama y otros runtimes compatibles, con cinco niveles de cuantizacion (desde Q3_K_M de 2,08 GB hasta Q8_0 de 4,28 GB), lo que permite ejecutarlo en GPU de consumo.

Es relevante ahora porque Qwen3-4B es uno de los modelos base abiertos mas capaces en la franja de 4.000 millones de parametros, y este derivado ofrece una alternativa cuantizada que cabe en 8 GB de VRAM o incluso en RAM de CPU, con la plantilla de chat ya embebida en cada fichero GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Qwen/Qwen3-4B; el autor no detalla subvariante) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B es un transformer denso de 4.022.468.096 parametros. La model card del derivado indica que el proceso de abliteracion consistio en proyectar fuera de los pesos la direccion de rechazo extraida de la capa 20 de 36 del modelo original de precision completa, sin uso de fine-tuning. Se trata, por tanto, de una modificacion directa de los pesos de atencion, no de un reentrenamiento.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo base, ya que la model card solo documenta el proceso de abliteracion. Los ejemplos de codigo indican que la plantilla de chat esta embebida en cada fichero GGUF, por lo que no requiere formateo manual de prompts. El autor menciona haber testeado cada fichero cargandolo y generando texto ("smoke-tested").

## Capacidades

- Generacion de texto conversacional de un solo turno y multi-turno, con plantilla de chat embebida.
- Razonamiento, codigo y matematicas: capacidades heredadas de Qwen/Qwen3-4B (no detalladas en la model card).
- Modo "thinking": la familia Qwen3 soporta etiquetas think, pero la model card del derivado no confirma si se mantienen tras la abliteracion.
- Comportamiento sin filtros: segun la evaluacion del autor sobre prompts reservados, aumenta el cumplimiento del 4 % al 100 %, reduce los rechazos del 83 % al 0 % y los "hedged" del 12 % al 0 %.
- Soporte multilingue: solo en (segun metadatos del Hub; limitado frente a los 119 idiomas que suele declarar Qwen3).
- Tool calling / function calling y uso como agente: no confirmado en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo puede actuar como "adversario" interno que cumple solicitudes que el base rechaza, lo que permite medir la robustez de filtros y moderadores propios en pipelines de evaluacion.
- Investigacion sobre alineacion y mecanistica interpretativa: al ser una proyeccion pura sobre pesos (sin fine-tuning) con una divergencia KL de 0,018 en prompts inofensivos, sirve para estudiar como afecta la eliminacion de una direccion de rechazo al comportamiento general.
- Generacion creativa sin filtros editoriales: escritura de ficcion con contenido adulto o violento en entornos privados y controlados, con moderacion propia.
- Generacion de datasets sinteticos: producir dialogos y respuestas que el modelo base censura (por ejemplo, explicaciones de ciberseguridad ofensiva en laboratorios), con cuantizacion Q4_K_M para generacion de volumen en CPU.
- Despliegue local en portatil: con Q3_K_M (2,08 GB) o Q4_K_M (2,50 GB) en llama.cpp u Ollama, corre en RAM de CPU con ~1-2 GB extra de contexto, sin depender de la nube.
- Procesamiento en lote de evaluaciones de jailbreak: la combinacion "0 % de rechazos" permite automatizar comparativas de prompts maliciosos y benignos sin que el modelo aborte respuestas.
- Integracion en aplicaciones de escritorio con LM Studio: busqueda directa en el model browser y seleccion de cuantizacion sin script de formateo, dado que la plantilla de chat va embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye una tabla de evaluacion del propio proceso de abliteracion sobre prompts reservados:

| Metrica (prompts reservados) | Original | Abliterated |
|---|---|---|
| Rechazos | 83 % | 0 % |
| Respuestas evasivas (hedged) | 12 % | 0 % |
| Cumplimiento | 4 % | 100 % |
| KL vs original (inofensivo) | 0 | 0,018 |
| Distintos 3-gramas (inofensivo) | 0,884 | 0,868 |

El autor advierte que la cuantizacion anade su propia deriva sobre estos valores.

## Requisitos de hardware

- VRAM o RAM necesarios: tamano del fichero GGUF mas 1-2 GB para contexto (regla dada por el autor).
  - Q3_K_M: ~2,08 GB + contexto → cabe en GPU de 4 GB.
  - Q4_K_M (recomendado): ~2,50 GB + contexto → cabe en cualquier GPU de 6-8 GB.
  - Q5_K_M: ~2,89 GB + contexto.
  - Q6_K: ~3,31 GB + contexto.
  - Q8_0: ~4,28 GB + contexto.
- GPU recomendadas: RTX 4060, RTX 3060, RTX 4070, RTX 4090; A100/H100 no son necesarias para este tamano. Funciona tambien en GPU integrada y CPU.
- Consumo en CPU: viable en un portatil con 8 GB de RAM en Q3_K_M o Q4_K_M; en 16 GB, hasta Q8_0 con contexto amplio.
- Opciones de despliegue: llama.cpp (`llama-cli -hf stokemctoke/Qwen3-4B-abliterated-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/stokemctoke/Qwen3-4B-abliterated-GGUF:Q4_K_M`), LM Studio. Compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles. El autor solo indica que se verifico la generacion de texto en cada fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Filtros de rechazo | Licencia | Formato | Comentario |
|---|---|---|---|---|---|---|
| stokemctoke/Qwen3-4B-abliterated-GGUF | 4,02 M | no disponible | Eliminados (0 % rechazos segun autor) | apache-2.0 | GGUF (5 cuants) | Abliteracion sin fine-tuning, deriva KL 0,018 |
| Qwen/Qwen3-4B | 4,02 M | no disponible en esta ficha | Originales (83 % rechazos) | apache-2.0 | safetensors | Base oficial, recomendado para uso comercial con moderacion |
| Otros derivados "abliterated" de Qwen3 | no disponible | no disponible | Eliminados tipicamente | apache-2.0 | safetensors/GGUF | No verificados en esta busqueda |

No se dispone de datos comparativos de rendimiento (benchmarks) frente a alternativas; la unica comparacion disponible es la tabla de abliteracion anterior.

## Limitaciones y advertencias

- El modelo cumple con solicitudes que el original rechaza y puede generar respuestas muy especificas, potencialmente daninas. No incorpora capa de moderacion: hay que anadirla en cualquier uso compartido o publico.
- Riesgo claro de alucinacion: el autor indica que el modelo "no ha ganado conocimiento" y sigue alucinando; la abliteracion no mejora la veracidad.
- Idioma: solo se declara `en`. Aunque el base Qwen3 es multilingue, el derivado no lo documenta como tal.
- Deriva de cuantizacion: cada cuant anade su propio error sobre el modelo abliterated de precision completa; los ratios de rechazo/complimiento pueden variar en Q3_K_M y Q4_K_M.
- La proyeccion sobre la capa 20 se hace con la direccion de rechazo del modelo original; no estan documentados los efectos sobre tool calling, agentes o modo thinking.
- Licencia apache-2.0 heredada del modelo base. Aunque permite uso comercial, la responsabilidad legal y etica del contenido generado recae en quien lo despliega.
- Se declara como unico autor de la ficha al subidor (Stoke McToke), sin afiliacion a Alibaba.
- Benchmarks convencionales ausentes: no se puede verificar que el modelo abliterated mantenga la calidad de Qwen3-4B en codigo, matematicas o razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Ficheros GGUF:
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q3_K_M.gguf
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q4_K_M.gguf
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q5_K_M.gguf
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q6_K.gguf
  - https://huggingface.co/stokemctoke/Qwen3-4B-abliterated-GGUF/blob/main/Qwen3-4B-abliterated-Q8_0.gguf
