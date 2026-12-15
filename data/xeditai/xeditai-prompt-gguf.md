# xeditai/xeditai-prompt-GGUF

## Resumen

xeditai-prompt-GGUF es un paquete de pesos GGUF autocontenido publicado por xeditai (repositorio GitHub raycollabs/xeditai-prompt) que implementa xeditai-prompt, revision 7, un modelo especializado en "implementation briefs" (especificaciones tecnicas de implementacion) con enfoque System-1. No es un modelo entrenado desde cero: deriva de prism-ml/Ternary-Bonsai-2.5-27B-GGUF, cuyo modelo base es Qwen/Qwen3.8-27B, y conserva la cuantizacion ternaria PTQ1_0 del upstream en 847 de sus 851 tensores.

El artefacto pesa 6.390.327.616 bytes (unos 6,4 GB) y contiene 26.895.998.464 parametros segun los metadatos del Hub. La publicacion se orienta a ejecucion local con llama.cpp (variante llama.cpp-prism) y a servir el modelo mediante llama-server con una ventana de contexto configurada de 8192 tokens. Su relevancia practica reside en que permite desplegar un modelo de 27B con pesos ternarios en hardware de consumo, sin adaptadores externos ni dependencias adicionales.

La model card documenta verificaciones de carga en un solo archivo, una bateria de pruebas de plugins (52/52) y una regresion sobre PostgreSQL con tres escenarios (kafka, pnl, rounding). No se publican idiomas soportados ni resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B; capa de atencion del bloque 63 fusionada en F32) |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en los flags de llama-server documentados) |
| Tipos de cuantizacion | Ternaria PTQ1_0 (847 tensores preservados byte a byte) y F32 (tensores de atencion del bloque 63) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico xeditai-prompt-r7.gguf, 851 tensores) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de prism-ml/Ternary-Bonsai-2.5-27B-GGUF, a su vez derivado de Qwen/Qwen3.8-27B. La arquitectura subyacente es un transformer de 27B parametros cuantizado en ternario (esquema PTQ1_0), lo que reduce el peso del archivo a unos 6,4 GB frente a los aproximadamente 54 GB que ocuparian los mismos parametros en FP16. La revision 7 mantiene 847 tensores PTQ1_0 sin modificar y fusiona los cuatro tensores de atencion del bloque 63 (blk.63.attn_k, attn_output, attn_q y attn_v) en F32 con alineacion Hadamard, de modo que el resultado carga como un unico GGUF sin adaptadores externos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el upstream. La especializacion declarada, "implementation-briefs" con enfoque System-1, sugiere un ajuste orientado a producir especificaciones de implementacion concisas y directas, pero la model card no detalla el procedimiento de ajuste ni los datos empleados. La verificacion publicada incluye pruebas de carga del artefacto (test_release_file, test_single_file_load, test_workflow_results, 3/3) y una suite de plugins de 52 pruebas ejecutada con XEDITAI_LIVE=1 y TUNRAI_BLUEPRINT activos, incluyendo test_stdio contra 127.0.0.1:11527.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation; tag conversational).
- Generacion de "implementation briefs": especificaciones tecnicas de implementacion como tarea principal declarada.
- Enfoque System-1: respuestas directas, con el flag --reasoning off documentado en los comandos de despliegue.
- Integracion con llama.cpp y llama-server; el artefacto se carga como archivo GGUF unico sin adaptadores.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de plugins y flujos de trabajo verificados en la suite de pruebas del autor.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de briefs de implementacion: el modelo esta especializado en producir especificaciones tecnicas concisas; se usaria como paso previo a la codificacion para convertir requisitos en documentos de implementacion estructurados.
- Asistencia a desarrollo en local: al ocupar 6,4 GB en GGUF ternario, puede ejecutarse en una estacion de trabajo con GPU de consumo mediante llama-server, sin depender de APIs externas.
- Automatizacion de flujos con plugins: la suite de 52 pruebas y la integracion via test_stdio indican que el modelo se ha validado como backend de un sistema de plugins; se usaria para orquestar llamadas a herramientas desde el servidor local.
- Validacion de regresiones sobre bases de datos: la model card documenta una regresion aislada sobre PostgreSQL con los escenarios kafka (6 llamadas, 4/4 bindings), pnl (3 llamadas, 2/2 bindings) y rounding (4 llamadas, 3/3 bindings); el modelo puede emplearse para generar y verificar consultas o transformaciones en ese tipo de tareas.
- Despliegue en entornos con recursos limitados: la cuantizacion ternaria permite servir un modelo de 27B en memoria reducida, adecuado para prototipos, entornos de desarrollo o servidores sin GPU de datacenter.
- Evaluacion comparativa de cuantizacion ternaria: el artefacto sirve como referencia reproducible (SHA-256 publicado) para medir la calidad de PTQ1_0 frente a cuantizaciones de mayor precision en tareas de generacion de especificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye resultados de pruebas funcionales: carga del artefacto (3/3), regresion PostgreSQL (3/3 escenarios, 9/9 bindings, 0 huecos de cobertura) y suite de plugins (52/52).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB de pesos en GGUF ternario; con overhead de contexto de 8192 tokens y buffers de llama.cpp, el consumo real sera algo superior, aunque no se publica una cifra medida.
- GPU recomendadas: no disponible; los flags documentados usan -ngl 99 (todas las capas en GPU) y --tensor-split 1,1, lo que sugiere ejecucion en una o dos GPU.
- GPU de consumo: el tamano del archivo (6,4 GB) es compatible con tarjetas de 8 GB o mas, pero no se confirma en la model card.
- Opciones de despliegue: llama.cpp-prism con llama-server; comando documentado: llama-server -m xeditai-prompt-r7.gguf --alias xeditai-prompt --host 127.0.0.1 --port 11527 -c 8192 -np 1 -ngl 99 --tensor-split 1,1 --reasoning off --min-p 0. Tambien se menciona serve.py --model xeditai-prompt-r7.gguf --server llama-server.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xeditai/xeditai-prompt-GGUF | 26.895.998.464 | 8192 (configurado) | Ternaria PTQ1_0 + F32 | Apache 2.0 | Hugging Face, 6,4 GB |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | no disponible | no disponible | Ternaria PTQ1_0 | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base del upstream) |

No se dispone de datos de rendimiento de ninguno de los tres modelos en la informacion proporcionada, por lo que la comparativa se limita a linaje y formato. xeditai-prompt-GGUF es una especializacion del primero sobre el segundo, y este ultimo deriva del tercero.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no se publica evaluacion de fidelidad; al ser un modelo especializado en briefs de implementacion, las especificaciones generadas deben revisarse antes de llevarlas a produccion.
- Limitaciones de contexto o idioma: la ventana usada en los comandos documentados es de 8192 tokens y no se declaran idiomas soportados; no hay garantia documentada de rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a NOTICE para la atribucion completa del upstream; es necesario conservar avisos de atribucion de prism-ml y Qwen.
- Dependencia de llama.cpp-prism: el despliegue documentado usa una variante especifica de llama.cpp; no se confirma compatibilidad con otras variantes o con vLLM, Ollama o TGI.
- Revision fija: el artefacto corresponde a la revision 7 con SHA-256 publicado; cambios posteriores del upstream no se reflejan automaticamente.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento publicado.
- Verificacion limitada: las pruebas publicadas cubren carga, plugins y una regresion PostgreSQL; no hay evaluacion general de calidad de texto, codigo o matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/xeditai/xeditai-prompt-GGUF
- Repositorio GitHub: https://github.com/raycollabs/xeditai-prompt
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base del upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
