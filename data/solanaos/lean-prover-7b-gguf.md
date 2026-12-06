# SolanaOS/lean-prover-7b-GGUF

## Resumen

SolanaOS/lean-prover-7b-GGUF es una cuantizacion comunitaria en formato GGUF del modelo DeepSeek-Prover-V2-7B, publicado por el usuario SolanaOS. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los pesos oficiales de DeepSeek a formato GGUF mediante llama.cpp (tag b13000) y posterior cuantizacion con `llama-quantize`. El modelo esta especializado en demostracion de teoremas en Lean 4 y esta pensado para su uso local en CPU con llama.cpp u Ollama, integrado con el bucle de verificacion y relleno de `sorry` del proyecto lean-prover.

El modelo base, DeepSeek-Prover-V2-7B, es un transformer de 6.910.365.696 parametros (aproximadamente 6,91 mil millones) desarrollado por DeepSeek, disenado para la generacion y completado de demostraciones formales en Lean 4. Esta cuantizacion conserva la licencia MIT del modelo original y se distribuye en dos variantes: Q4_K_M (3,93 GiB) y Q8_0 (6,84 GiB). Su relevancia actual radica en que permite ejecutar un prover formal especializado en hardware de consumo o en CPU, sin necesidad de GPU de datacenter, lo que facilita la integracion en flujos de trabajo de verificacion formal locales.

La ficha se centra en las caracteristicas documentadas de esta publicacion GGUF; los datos sobre arquitectura interna, composicion del dataset de entrenamiento y benchmarks del modelo base no estan incluidos en la informacion proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DeepSeek-Prover-V2-7B; detalles internos no disponibles) |
| Parametros totales | 6.910.365.696 (6,91 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT (Copyright (c) 2023 DeepSeek) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base DeepSeek-Prover-V2-7B mas alla de su naturaleza de modelo de lenguaje para generacion de texto y su especializacion en Lean 4. Se sabe que el modelo base fue publicado por DeepSeek bajo licencia MIT y que esta publicacion es una cuantizacion, no un reentrenamiento: los pesos se convirtieron desde la revision oficial `a8d9e14432b2e8dd9df2a4d4e70f1ba9bc8d9b7b` mediante `convert_hf_to_gguf.py` a bf16 y despues se cuantizaron con `llama-quantize` de llama.cpp tag b13000.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base en la informacion facilitada. El proceso de cuantizacion Q4_K_M y Q8_0 sigue el esquema estandar de llama.cpp para modelos transformer, con el objetivo de reducir el peso en disco y permitir inferencia en CPU manteniendo la fidelidad en Q8_0.

## Capacidades

- Generacion de texto especializada en demostracion de teoremas formales en Lean 4.
- Completado de demostraciones y relleno de `sorry` en ficheros Lean, integrable con el bucle del proyecto lean-prover.
- Razonamiento extenso antes de responder (la model card advierte que el modelo suele razonar largamente, por lo que recomienda presupuestos amplios de tokens de salida).
- Compatibilidad con endpoints OpenAI a traves de `llama-server`, lo que permite integrarlo en herramientas que hablen ese protocolo.
- Ejecucion en CPU mediante llama.cpp y Ollama, sin requerir GPU.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el uso previsto es un bucle de prueba-verificacion con el verificador Lean 4.

## Casos de uso

- Relleno automatico de `sorry` en proyectos Lean 4: el modelo se conecta al servidor OpenAI-compatible de `llama-server` y el bucle de lean-prover le pasa los objetivos pendientes, recibe candidatos de demostracion y los verifica con Lean 4 antes de aceptarlos.
- Verificacion formal en local sin GPU: gracias a la cuantizacion Q4_K_M (3,93 GiB) puede ejecutarse en CPU con llama.cpp, lo que permite montar un entorno de demostracion formal en portatiles o servidores sin acelerador.
- Integracion en pipelines de CI para matematicas formalizadas: el modelo puede generar candidatos de prueba para lemas pendientes y el verificador Lean 4 actua como filtro, permitiendo automatizar comprobaciones de regresion en repositorios de matematicas formalizadas.
- Prototipado de asistentes de demostracion para investigadores: con Ollama o llama.cpp el investigador puede experimentar con prompts y presupuestos de razonamiento sin depender de APIs externas.
- Educacion en Lean 4: el modelo puede proponer estrategias de demostracion paso a paso que el estudiante valida con el compilador, sirviendo como herramienta de aprendizaje en cursos de logica y verificacion formal.
- Servicio ligero de completado de pruebas en entornos con recursos limitados: al desplegarse con `llama-server` en CPU (8 hilos, ~70 t/s en procesamiento de prompt segun el bench registrado), puede atender peticiones de completado de lemas en un servidor modesto.
- Experimentacion con cuantizaciones para prover formal: comparar Q4_K_M y Q8_0 en la misma tarea de relleno de `sorry` permite medir el impacto de la cuantizacion en la tasa de exito de demostraciones.

## Benchmarks y rendimiento

La model card solo incluye un registro parcial de `llama-bench` sobre el fichero Q4_K_M, con procesamiento de prompt y sin fila de generacion (`tg`):

| Modelo | Tamano | Parametros | Backend | Hilos | Test | t/s |
|---|---|---|---|---|---|---|
| llama 256M Q4_K - Medium | 3,93 GiB | 6,91 B | CPU | 8 | pp512 | 70,34 ± 3,43 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, MiniF2F u otros) en la informacion disponible, ni para el modelo base ni para esta cuantizacion. No se dispone de cifras de Q8_0.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ocupa 3,93 GiB en disco y requiere en torno a esa cifra de memoria al cargar; Q8_0 ocupa 6,84 GiB.
- GPU recomendadas: no especificadas en la informacion; el modelo esta orientado a CPU. Cualquier GPU con suficiente VRAM para el fichero elegido (por ejemplo, 8 GB o mas para Q8_0, 6 GB o mas para Q4_K_M) podria usarse con llama.cpp, pero no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los ficheros, aunque no se documenta en la model card.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (via Modelfile o `ollama run hf.co/SolanaOS/lean-prover-7b-GGUF:Q4_K_M`), e integracion con lean-prover mediante endpoint OpenAI-compatible.
- Latencia y throughput: unica medida disponible, 70,34 ± 3,43 t/s en pp512 con CPU de 8 hilos y Q4_K_M. No hay datos de generacion ni de Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolanaOS/lean-prover-7b-GGUF (esta ficha) | 6,91 B | no disponible | GGUF (Q4_K_M, Q8_0) | MIT | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-Prover-V2-7B (modelo base) | 6,91 B | no disponible | safetensors | MIT | Hugging Face |
| Otras cuantizaciones GGUF de DeepSeek-Prover-V2-7B | 6,91 B | no disponible | GGUF | MIT | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La diferencia principal entre esta publicacion y el modelo base es el formato (GGUF cuantizado frente a safetensors) y el enfoque en inferencia local en CPU.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no un modelo entrenado por DeepSeek; la calidad depende del modelo base y del proceso de conversion.
- La cuantizacion Q4_K_M puede degradar la fidelidad de las demostraciones generadas frente a Q8_0 o al modelo original en safetensors; no hay datos que cuantifiquen esa perdida.
- El modelo tiende a razonar durante mucho tiempo antes de responder, lo que exige presupuestos amplios de tokens de salida y puede aumentar la latencia.
- No hay informacion sobre sesgos, tasas de alucinacion ni idiomas soportados; en un dominio formal como Lean 4, una demostracion incorrecta sera rechazada por el verificador, pero el modelo puede producir propuestas invalidas con frecuencia.
- La licencia MIT permite uso comercial, pero obliga a incluir el aviso de copyright de DeepSeek en copias y porciones sustanciales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.
- Los ejemplos de uso asumen contexto de 4096 tokens (`-c 4096`); no se documenta la longitud de contexto nativa del modelo base.
- La etiqueta "llama 256M" que aparece en el log de llama-bench es un literal del propio log y no refleja el tamano real del modelo.

## Enlaces

- Pesos (este repositorio): https://huggingface.co/SolanaOS/lean-prover-7b-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B
- Revision del modelo base usada: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B/tree/a8d9e14432b2e8dd9df2a4d4e70f1ba9bc8d9b7b
- Prover / verificador Lean 4: https://github.com/Solizardking/lean-prover
- Directorio de conversion y notas de serving: https://github.com/Solizardking/lean-prover/tree/main/model
- Script de reproduccion de cuantizaciones: https://github.com/Solizardking/lean-prover/blob/main/model/run.sh
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B/blob/main/LICENSE
