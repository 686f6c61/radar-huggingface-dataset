# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la distribucion en formato GGUF del modelo DualMind, desarrollado por Convergent Intelligence LLC (Research Division) bajo el identificador `reaperdoesntknow/DualMind`. Se trata de un modelo de 1,7B parametros (2.031.739.904 parametros segun los metadatos del Hub) derivado de la familia Qwen3-1.7B mediante una cadena de destilacion de conocimiento que pasa por DistilQwen3, Disctil (refinado con DISC) y destilacion desde Qwen3-30B-A3B-Thinking, antes del ajuste supervisado final sobre el dataset LogicInference_OA.

La propuesta tecnica del modelo es una arquitectura de "cognicion dual" implementada mediante etiquetas estructurales en la salida: una fase de exploracion libre (`explore`), una fase de autocritica adversarial (`examine`) y una sintesis final limpia (`response`). La idea es que el modelo razone sin restricciones, detecte sus propios errores y solo despues emita la respuesta definitiva, todo dentro de los mismos pesos en lugar de coordinar varios modelos separados.

Esta publicacion GGUF es relevante porque hace accesible el modelo en entornos de inferencia local (llama.cpp, Ollama, LM Studio) con cuantizaciones desde Q4_K_M (~1,1 GB) hasta F16 (~3,4 GB), lo que permite ejecutarlo en CPU o en GPU de consumo de 6 GB o menos. El repositorio acumula unas 6442 descargas y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B, con bucle de cognicion dual (explore, examine, response) |
| Parametros totales | 2.031.739.904 (~1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,0 GB con las cuatro variantes) |

Desglose de ficheros cuantizados:

| Fichero | Cuantizacion | Tamano aproximado | Uso previsto |
|---|---|---|---|
| `DualMind-f16.gguf` | F16 | ~3,4 GB | Precision completa, calidad de referencia |
| `DualMind-Q8_0.gguf` | Q8_0 | ~1,8 GB | Casi sin perdida, recomendado para GPU |
| `DualMind-Q5_K_M.gguf` | Q5_K_M | ~1,3 GB | Equilibrio calidad/tamano |
| `DualMind-Q4_K_M.gguf` | Q4_K_M | ~1,1 GB | Recomendado para CPU y despliegue en edge |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y se somete a una cadena de destilacion y refinado documentada por el autor: Qwen3-1.7B pasa a DistilQwen3 (version sin censura), despues a Disctil (refinado mediante DISC, Discrepancy Calculus) y finalmente recibe destilacion de conocimiento (TKD) desde el modelo profesor Qwen3-30B-A3B-Thinking. Sobre esa base se aplica un ajuste supervisado (SFT) con el dataset LogicInference_OA.

La innovacion central es el formato de razonamiento en tres fases: `explore` para derivacion y especulacion sin restricciones, `examine` para autocritica adversarial y deteccion de errores, y `response` para la sintesis final a partir del dialogo interno. El autor describe este esquema como "dialectica multi-modelo colapsada en pesos compartidos". La model card menciona que las fronteras estructurales detectadas por DISC durante el entrenamiento estan integradas en los pesos y no dependen de la precision, por lo que se conservan tras la cuantizacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con formato de dialogo usuario/asistente.
- Razonamiento estructurado en tres fases mediante etiquetas `explore`, `examine` y `response`, que el usuario debe inyectar como prefijo del prompt.
- Autocritica y deteccion de errores dentro del propio bucle de razonamiento.
- Razonamiento logico y matematico orientado a demostraciones, inferencia formal y resolucion de problemas de tipo LogicInference.
- Destilacion de capacidades procedentes de un profesor de 30B con modo thinking (Qwen3-30B-A3B-Thinking), lo que introduce trazas de deliberacion extendida.
- Despliegue local en runtimes compatibles con GGUF (llama.cpp, Ollama, LM Studio).
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Demostraciones matematicas asistidas: el modelo puede recibir un enunciado como "demuestra que toda sucesion convergente es de Cauchy" y producir una cadena `explore` que desarrolla la derivacion, una `examine` que revisa los pasos y una `response` final. Es adecuado porque el SFT sobre LogicInference_OA se centra precisamente en inferencia logica y demostraciones.
- Correccion de razonamiento propio en flujos de estudio: al exponer explicitamente la fase de autocritica, el usuario puede inspeccionar donde el modelo detecta sus propios errores antes de dar la respuesta, algo util para depurar razonamientos en entornos educativos.
- Prototipado de asistentes conversacionales en ingles en entornos sin GPU: con Q4_K_M (~1,1 GB) el modelo cabe en CPU y en GPUs de 6 GB o menos, lo que permite levantar un asistente local via Ollama sin infraestructura cloud.
- Generacion de borradores tecnicos con revision integrada: en tareas donde interesa una primera version y una revision critica dentro del mismo modelo, el patron `explore` seguido de `examine` sustituye a pipelines de dos modelos.
- Evaluacion de tecnicas de destilacion y cognicion dual: investigadores pueden reproducir la cadena Qwen3-1.7B a DualMind y estudiar como se comporta el esquema de tres fases en distintos prompts, con el repositorio GGUF como punto de partida ligero.
- Integracion en LM Studio o llama.cpp para pruebas offline: la disponibilidad de cuatro cuantizaciones permite ajustar el equilibrio calidad/tamano segun la maquina, desde F16 en workstation hasta Q4_K_M en portatil.
- Experimentacion educativa con modelos de razonamiento: el formato de etiquetas hace visible el proceso interno, lo que resulta util para ensenar tecnicas de cadena de pensamiento y autocritica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (de los propios ficheros del repo):
  - F16: ~3,4 GB de pesos.
  - Q8_0: ~1,8 GB.
  - Q5_K_M: ~1,3 GB.
  - Q4_K_M: ~1,1 GB.
- Cabe en GPU de consumo: con Q4_K_M y Q5_K_M entra en GPUs de 6 GB o menos (la model card menciona explicitamente "CPU/6GB GPU"); Q8_0 requiere entorno de 4-6 GB libres; F16 encaja en GPUs de 8 GB o mas.
- GPU recomendadas: la model card no especifica modelos concretos; por tamano, GPUs consumer como RTX 3060/4060 (8-12 GB) ejecutan F16 o Q8_0 con comodidad, y RTX 4090, A100 o H100 quedan sobredimensionadas salvo que se desplieguen muchas instancias concurrentes.
- Opciones de despliegue: llama.cpp (ejemplo en la model card con `llama-cli`), Ollama (publicado como `reaperdoesntrun/DualMinded-1.7B`), LM Studio y cualquier runtime compatible con GGUF. Tambien se indica compatibilidad con endpoints del Hub.
- Parametros de muestreo recomendados por el autor: `temperature` 0.6, `top_p` 0.9, `repeat_penalty` 1.3, `num_predict` 512-1024. El `repeat_penalty` alto es importante para evitar bucles de enumeracion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| DualMind-GGUF | ~1,7B | No disponible | Ingles | Apache 2.0 | GGUF | Cognicion dual explore/examine/response |
| Qwen3-1.7B (modelo original) | ~1,7B | No disponible | Multilingue (segun Qwen3) | Licencia de Qwen3 | Safetensors, GGUF en terceros | Base de la cadena de destilacion, sin bucle de autocritica |
| DistilQwen3 (uncensored) | No disponible | No disponible | No disponible | No disponible | No disponible | Version sin censura de Qwen3 usada como paso intermedio |
| Qwen3-30B-A3B-Thinking | ~30B (MoE) | No disponible | Multilingue (segun Qwen3) | Licencia de Qwen3 | Safetensors | Profesor de destilacion, mucho mayor y mas caro de ejecutar |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de DualMind frente a Qwen3-1.7B ni frente a otros modelos de tamano similar; la comparativa anterior se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo ajustado solo en ingles y sobre un dataset especifico (LogicInference_OA), su comportamiento fuera de ese dominio puede estar sesgado.
- Riesgo de alucinacion: el autor no reporta metricas de fiabilidad; la fase `examine` esta disenada para reducir errores, pero no garantiza correccion. Conviene validar respuestas en uso productivo.
- Limitacion de idioma: el modelo solo declara soporte de ingles (`en`); no hay garantia de calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-1.7B y Qwen3-30B-A3B-Thinking; conviene revisar la licencia de origen de Qwen3 y las condiciones de los datasets de destilacion antes de un despliegue comercial.
- Caveat de formateo: el modelo requiere que el usuario inyecte manualmente las etiquetas `explore` y, en su caso, `examine` y `response` en el prompt; no es un asistente generico que responda a prompts abiertos sin ese formato.
- Caveat de decodificacion: la model card advierte de bucles de enumeracion si no se aplica `repeat_penalty` 1.3; sin ese parametro la generacion puede degradarse.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Repositorio con 0 likes y 6442 descargas: la comunidad ha interactuado poco con el modelo, por lo que el ecosistema de pruebas y reportes de terceros es limitado.
- Documentacion con afirmaciones matemáticas propias (Discrepancy Calculus, Topological Knowledge Distillation) no verificadas de forma independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMind
- Variante Opus-trained: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Metodologia: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- DOI de la metodologia: https://doi.org/10.57967/hf/8184
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Variantes GGUF adicionales: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI 10.57967/hf/8165)
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI 10.57967/hf/8194)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Perfil del autor: https://huggingface.co/reaperdoesntknow
