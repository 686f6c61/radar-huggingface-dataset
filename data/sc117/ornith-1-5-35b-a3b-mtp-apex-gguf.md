# SC117/Ornith-1.5-35B-A3B-MTP-APEX-GGUF

## Resumen

Ornith-1.5-35B-A3B-MTP-APEX-GGUF es una cuantizacion en formato GGUF del modelo Ornith-1.5-35B-A3B, desarrollado por el Ornith Team (ornith-ai) y empaquetado por el usuario SC117. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) construido sobre la arquitectura Qwen3.5 MoE, con 35B parametros totales y aproximadamente 3B parametros activos por token, disenado especificamente para tareas de codigo agentico y razonamiento.

La propuesta central del modelo es un bucle de auto-mejora que, a diferencia de Ornith-1.0, optimiza de forma conjunta la generacion de tareas, la construccion del scaffold y los rollouts de soluciones mediante aprendizaje por refuerzo. El autor declara que supera a su par de tamano similar Qwen3.6-35B en todos los benchmarks de codigo y agenticos reportados.

Este paquete GGUF incorpora el proyector de vision mmproj-BF16.gguf para capacidades multimodales con llama.cpp, y una capa MTP (Multi-Token Prediction) nativa integrada en el modelo, sin necesidad de injerto externo. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (Mixture of Experts) |
| Parametros totales | 35B (modelo base); repo safetensors reporta 446.571.248 |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes APEX); BF16 incluido; proyector de vision en BF16 |
| Idiomas soportados | no disponible (etiqueta de idiomas no publicada) |
| Licencia | MIT |
| Formato de pesos | GGUF, safetensors (BF16), mmproj-BF16.gguf |

Otros datos tecnicos: 256 expertos enrutados con 8 activos por token, 40 capas transformer mas 1 capa MTP. Tamano del repositorio: 82,7 GB.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con capas MoE de tipo Qwen3.5, con 256 expertos enrutados de los cuales se activan 8 por token, lo que da lugar a unos 3B parametros activos sobre un total de 35B. La pila consta de 40 capas transformer mas una capa MTP adicional que permite la prediccion de multiples tokens de forma nativa, lo que habilita tecnicas de decodificacion especulativa integradas en el propio modelo.

El entrenamiento se basa en un bucle de auto-mejora por aprendizaje por refuerzo que, segun la model card, genera continuamente nuevas tareas de entrenamiento, descubre estrategias efectivas y mejora la politica del modelo. Respecto a Ornith-1.0, el bucle se amplia para optimizar de forma conjunta la generacion de tareas, la construccion del scaffold y los rollouts de soluciones. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases especificas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con etiquetas think para modos de razonamiento explicito.
- Codificacion agentica: resolucion de tareas de ingenieria de software en repositorios reales.
- Razonamiento multi-paso y soporte de agentes, con integracion en entornos de herramientas (MCP).
- Capacidades multimodales de imagen y texto gracias al proyector de vision mmproj-BF16.gguf con llama.cpp.
- Prediccion multi-token nativa (MTP) para acelerar la decodificacion.
- Soporte de tool calling / function calling (implicito en las capacidades agenticas y MCP-Atlas reportadas).
- Capacidades multilingues en tareas de codigo (SWE-bench Multilingual reportado).
- Auto-mejora mediante generacion de tareas y optimizacion de rollouts.

## Casos de uso

- Reparacion automatica de bugs en repositorios: el modelo puede recibir un issue y el arbol del repositorio, localizar el fallo y proponer un parche verificable, apoyandose en su rendimiento reportado en SWE-bench Verified (79).
- Agente de codificacion en terminal: integrado en un entorno de linea de comandos para ejecutar tareas de desarrollo de varios pasos, adecuado por su resultado en Terminal-Bench 2.1 (67.8).
- Integracion en pipelines de CI/CD: uso como agente que interpreta fallos de build o tests y genera correcciones, con soporte de tool calling para consultar logs y ejecutar comandos.
- Desarrollo guiado por especificaciones: generacion de repositorios completos a partir de descripciones en lenguaje natural (NL2Repo, 46.2), util para prototipado rapido.
- Orquestacion de herramientas via MCP: conexion a servidores MCP para tareas agenticas que requieren multiples herramientas externas (MCP-Atlas, 70.2).
- Asistencia multimodal en desarrollo: interpretacion de capturas de pantalla, diagramas o imagenes de errores junto con texto, usando el proyector de vision en llama.cpp.
- Despliegue local en estaciones de trabajo: al ser GGUF con licencia MIT, permite ejecucion en hardware de consumo para tareas de codigo y razonamiento sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

Resultados reportados por el autor del modelo (modelo base Ornith-1.5-35B-A3B):

| Benchmark | Ornith-1.5-35B-A3B |
|---|---|
| Terminal-Bench 2.1 | 67.8 |
| SWE-bench Verified | 79 |
| SWE-bench Pro | 59.6 |
| SWE-bench Multilingual | 71.4 |
| NL2Repo | 46.2 |
| MCP-Atlas | 70.2 |
| ClawEval | 72.5 |

El autor afirma que supera a Qwen3.6-35B en todos los benchmarks de codigo y agenticos, aunque no se proporcionan los valores numericos de dicho modelo comparable en la informacion disponible. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 35B parametros totales, una cuantizacion de 4 bits requiere aproximadamente 18-22 GB, y una de 8 bits en torno a 35-40 GB.
- GPU recomendadas: para cuantizaciones bajas, RTX 4090 (24 GB) o RTX 3090; para BF16 completo, A100 80 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas usando cuantizaciones GGUF de 4 bits; el proyector de vision anade una carga adicional moderada.
- Opciones de despliegue: llama.cpp (soporte de mmproj para vision), Ollama, y servidores compatibles con endpoints; el paquete es de tipo transformers/GGUF.
- Latencia y throughput: no disponible; la capa MTP nativa esta pensada para acelerar la decodificacion mediante prediccion multi-token.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B | 35B | ~3B | no disponible | MIT | SWE-bench Verified 79; MTP nativa; vision |
| Qwen3.6-35B | 35B | no disponible | no disponible | no disponible | Referencia del autor; superado en todos los benchmarks reportados |
| Ornith-1.0 | no disponible | no disponible | no disponible | MIT (segun model card) | Version previa; MTP requeria injerto externo |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan evaluaciones de sesgo o toxicidad.
- Riesgo de alucinacion: no cuantificado; como modelo generativo aplicado a codigo, puede producir parches o APIs inexistentes, por lo que requiere verificacion mediante tests.
- Limitaciones de contexto o idioma: la longitud de contexto no esta publicada y los idiomas soportados no se detallan; el rendimiento multilingue solo se evidencia en SWE-bench Multilingual.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; conviene revisar el archivo LICENSE del modelo base.
- Caveats para produccion: los benchmarks son reportados por el autor y no verificados de forma independiente; el rendimiento en GGUF cuantizado puede diferir del BF16; la capa MTP y el proyector de vision requieren versiones recientes de llama.cpp.
- El dato de parametros en safetensors del repo (446.571.248) no coincide con los 35B declarados, lo que sugiere que corresponde a un componente parcial del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Ornith-1.5-35B-A3B-MTP-APEX-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Pagina del equipo Ornith: https://ornith.ai/ornith_1_5.html
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Documentacion en chino: https://huggingface.co/SC117/Ornith-1.5-35B-A3B-MTP-APEX-GGUF/blob/main/README_zh.md
