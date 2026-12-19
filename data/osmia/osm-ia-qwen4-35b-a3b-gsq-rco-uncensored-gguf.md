# OSMIA/OSM-IA-Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF

## Resumen

OSMIA/OSM-IA-Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF es un reupload de una cuantizacion GGUF del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales y unos 3B activos segun la nomenclatura A3B), publicado originalmente por alesha-pro y cuantizado en formato GSQ-RCO por ISTA-DASLab. El modelo ha sido modificado con tecnicas de abliteration y control vectors para eliminar los mecanismos de rechazo del modelo base, de modo que responde sin filtros de seguridad por defecto.

La relevancia de esta ficha radica en que combina una arquitectura MoE eficiente con una cuantizacion muy agresiva (3.25 bits por peso, unos 14 GB de pesos) que permite ejecutar un modelo de 35B con contexto de 256K en una unica GPU consumer (RTX 3090), gracias a kernels especificos (IQ2/IQ3 GSQ-RCO) y a un motor de inferencia propio (Strata, fork CUDA sm_86). Incluye tambien decodificacion especulativa DFlash 2, un proyector de vision que se ejecuta en CPU sin consumir VRAM y una tabla n-gram de 11 GB mapeada en RAM.

El repositorio pertenece al autor OSMIA, cuenta con licencia Apache 2.0 y fue creado en diciembre de 2026. No dispone de descargas ni likes en el momento de la consulta, y la model card no aporta informacion sobre idiomas soportados ni benchmarks independientes del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (indicado por el sufijo A3B; sin verificar) |
| Longitud de contexto | 256K tokens (con KV cache int8 y DFlash 2) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS e IQ3_S (3.25 bpw, ~14,03 GB); n-gram table IQ4_NL; drafter q4_0; proyector vision F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharded, 2 ficheros); pack de drafter propietario (.pack); expert profile (.bin) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento, ya que la model card del reupload no las documenta.

Sobre el modelo base se han aplicado dos modificaciones principales: por un lado, una cuantizacion GSQ-RCO (esquema de cuantizacion de baja precision desarrollado por ISTA-DASLab) que reduce los pesos a 3.25 bits por parametro; por otro, tecnicas de abliteration y control vectors (fichero `qwen4-35b-a3b-cvec-nht.gguf`) que eliminan o atenuan la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaria. La model card afirma que los pesos no se modifican directamente ("weights untouched") y que el comportamiento sin censura se activa por defecto al cargar el control vector con `--control-vector-scaled`.

Como innovaciones tecnicas destacables, el ecosistema Strata incluye decodificacion especulativa DFlash 2 (con un drafter preempaquetado en q4_0), kernels CUDA nativos para IQ2/IQ3 GSQ-RCO, soporte de KV cache int8 para 256K de contexto en una sola RTX 3090, y un proyector de vision que se ejecuta en CPU sin ocupar VRAM. Tambien se menciona una tabla n-gram de 11 GB mapeada en RAM para acelerar la decodificacion.

## Capacidades

- Generacion de texto en modo chat y completado, con soporte de API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y generacion de codigo (el modelo base Qwen4 esta orientado a tareas de codigo y razonamiento, aunque no se detallan capacidades concretas en la model card).
- Capacidades de vision mediante el proyector `mmproj-F16.gguf`, ejecutado en CPU con 0 MiB de VRAM.
- Soporte de contexto largo de hasta 256K tokens con KV cache int8.
- Modo sin censura por defecto mediante control vector: el modelo no aplica rechazos de seguridad del modelo base.
- Compatible con harnesses de agentes y herramientas externas (Claude Code, OpenCode, Cursor, Cline, OpenWebUI, SillyTavern) a traves de la API local.
- No se documenta soporte explicito de tool calling, function calling ni multi-step reasoning en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 256K tokens) gracias a la KV cache int8, lo que permite mantener el historial completo de una sesion sin truncar.
- Generacion de codigo en produccion: la naturaleza MoE con ~3B parametros activos reduce el coste por token, y la API compatible con OpenAI facilita integrarlo en pipelines de CI/CD o asistentes de codigo locales.
- Asistentes de programacion en local: con una RTX 3090 se puede servir el modelo a traves de la API local y conectarlo a Cursor, Cline o Claude Code, evitando enviar codigo propietario a servicios en la nube.
- Procesamiento de documentos largos: el contexto de 256K permite analizar informes, contratos o expedientes completos en una sola pasada, util en entornos legales o de auditoria.
- Analisis de imagenes en entornos con VRAM limitada: el proyector de vision en CPU permite incorporar imagenes sin sacrificar VRAM para los pesos del modelo, adecuado para tareas de OCR o descripcion en hardware modesto.
- Investigacion sobre seguridad y alineamiento: al ser un modelo abliterado, resulta util para estudiar comportamientos sin filtros, evaluar riesgos de jailbreak o comparar respuestas frente al modelo base alineado.
- Despliegue en batching de alta concurrencia: con 2x RTX 3090 se alcanzan 967-1.026 tok/s con 32-48 slots concurrentes, adecuado para servicios internos con muchos usuarios simultaneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparativas de rendimiento de inferencia (por ejemplo, "beats 23 GB UD-Q4_K_XL at 14 GB" y 1.026 tok/s con 2x RTX 3090), pero no incluye tablas de MMLU, HumanEval, GSM8K u otros benchmarks de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,03 GB de pesos en cuantizacion IQ3_XXS (3.25 bpw); con KV cache int8 para 256K y overhead del motor, la model card indica que cabe en una unica RTX 3090 (24 GB).
- GPU recomendadas: RTX 3090 (sm_86) como plataforma de referencia; el motor Strata soporta tambien sm_89 (RTX 4090) y sm_120 (RTX 5090) segun las instrucciones de compilacion. No se documenta soporte para A100/H100.
- Cabe en GPU consumer: si, en RTX 3090 (24 GB) con 10.240/10.240 expertos residentes en VRAM; con 2x RTX 3090 se habilita batching de 32-48 slots.
- Opciones de despliegue: motor Strata (recomendado, fork CUDA con kernels nativos GSQ-RCO), llama.cpp, LM Studio y Ollama (estos ultimos requieren enlazar o renombrar el segundo shard n-gram como `*-00002-of-00002.gguf`).
- Latencia y throughput estimados: 1.026 tok/s con batch de 48 slots en 2x RTX 3090; 967 tok/s con 32 slots. No se proporciona latencia por token en modo single-stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen4-35B-A3B-GSQ-RCO-Uncensored | 35B (MoE, ~3B activos) | 256K | GGUF IQ3_XXS/IQ3_S (3.25 bpw) | Apache 2.0 | Hugging Face (reupload, 0 descargas) |
| Qwen4-35B-A3B (base) | 35B (MoE) | no disponible | BF16 y cuantizaciones estandar | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B (MoE) | no disponible | GGUF GSQ-RCO | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF (alesha-pro) | 35B (MoE) | 256K | GGUF IQ3_XXS/IQ3_S | Apache 2.0 | Hugging Face (origen del reupload) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al tratarse de un modelo abliterado se eliminan los filtros de seguridad, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado sin advertencia.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de lenguaje, puede inventar informacion, y la ausencia de rechazos puede agravar el impacto de respuestas incorrectas en dominios sensibles.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto maximo de 256K depende de la configuracion del motor Strata y de la KV cache int8, por lo que en otros motores (llama.cpp, Ollama) el contexto efectivo puede ser menor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y las cuantizaciones intermedias pueden tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia del modelo base antes de uso comercial.
- Caveats para produccion: el modelo requiere un motor especifico (Strata) para alcanzar el rendimiento anunciado; en llama.cpp/LM Studio/Ollama hay que enlazar manualmente el segundo shard n-gram. El reupload tiene 0 descargas y 0 likes, lo que reduce la confianza en su mantenimiento. La cuantizacion a 3.25 bpw puede degradar la calidad respecto al modelo base en tareas de razonamiento complejo. El uso de un modelo sin censura en produccion expone a riesgos legales y reputacionales que deben evaluarse.

## Enlaces

- Hugging Face (reupload): https://huggingface.co/OSMIA/OSM-IA-Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Repositorio origen del reupload: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Strata (fork CUDA): https://github.com/alesha-pro/Strata
- Discord del autor: https://discord.gg/hKrYsatX9X
- Papers referenciados en tags: arxiv:2604.18556 y arxiv:2605.00649 (no se dispone de URL directa en la informacion proporcionada)
