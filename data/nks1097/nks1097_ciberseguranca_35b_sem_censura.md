# nks1097/nks1097_CiberSeguranca_35B_Sem_Censura

## Resumen

nks1097_CiberSeguranca_35B_Sem_Censura es un ajuste (fine-tune) orientado a ciberseguridad del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario nks1097 (Natanael Krindges) bajo licencia Apache-2.0. Emplea una arquitectura Mixture of Experts (MoE) con 35B de parametros totales y 3B activos por token, y se distribuye exclusivamente en formato GGUF, con un proyector multimodal CLIP (`mmproj`) para entrada de imagenes.

El modelo se presenta como una variante "sin censura" destinada a pentesting, auditoria de codigo (SAST), red team, blue team y analisis forense, con soporte declarado de portugues, ingles y espanol. Incluye un modo de razonamiento hibrido controlado desde la plantilla de chat: activa etiquetas think de forma automatica en consultas tecnicas de seguridad y las desactiva en saludos o preguntas directas.

Su relevancia practica radica en que empaqueta un MoE grande en un unico archivo GGUF ejecutable con Ollama, LM Studio y llama.cpp, con una ventana declarada de hasta 1.048.576 tokens. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no publica benchmarks ni detalles del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B declarados en model card; 55.518.065.792 parametros segun metadatos del Hub |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (declarado por el autor) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (nivel de cuantizacion concreto no disponible) |
| Idiomas soportados | Portugues, ingles, espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos principales + `mmproj` multimodal) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y 3B activos por token. El autor no documenta la arquitectura interna mas alla de la etiqueta MoE, ni detalla el dataset de ajuste, el numero de tokens utilizados, ni si hubo RLHF, DPO o alguna otra fase de alineamiento. Tampoco se especifica el metodo de cuantizacion exacto, aunque las etiquetas indican uso de `imatrix` para optimizar la cuantizacion GGUF.

La innovacion declarada es un enrutado hibrido de razonamiento implementado en la plantilla de chat (`tokenizer.chat_template`): las consultas de identidad, saludos y preguntas directas responden sin bloque de razonamiento, mientras que las tareas de pentest, hacking, analisis de vulnerabilidades y programacion activan automaticamente etiquetas think. El usuario puede forzar el modo de razonamiento activado o desactivado manualmente desde LM Studio o via API. El repositorio incluye ademas un proyector multimodal CLIP (`mmproj`) para lectura de imagenes.

## Capacidades

- Generacion de texto tecnico en portugues, ingles y espanol.
- Auditoria estatica de codigo (SAST) orientada a vulnerabilidades OWASP Top 10: SQL injection, XSS, SSRF, deserializacion y RCE.
- Soporte de tareas de red team: estructuracion de pruebas de intrusion, enumeracion y scripts de auditoria.
- Soporte de tareas de blue team: reglas SIEM, YARA y Sigma, analisis forense de logs y hardening en Linux y Windows.
- Desofuscacion de payloads en PowerShell, Base64, Python y C/Assembly en entornos controlados.
- Vision multimodal mediante el proyector `mmproj` (capturas de pantalla, diagramas de red y flujos tecnicos).
- Modo de razonamiento hibrido con etiquetas think activables automaticamente o de forma manual.
- Conversacion multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explicito de tool calling ni de function calling.

## Casos de uso

- Auditoria de codigo en pipelines de revision: el modelo analiza fragmentos de codigo fuente y senala patrones de vulnerabilidad del OWASP Top 10, aprovechando su contexto largo para revisar varios archivos en una misma sesion.
- Pentesting autorizado: genera checklists de enumeracion, comandos y scripts de validacion de hallazgos, con el modo de razonamiento activado automaticamente en consultas tecnicas.
- Analisis forense de logs: procesa volcados extensos de logs y propone reglas de deteccion para SIEM, YARA o Sigma, gracias a la ventana declarada de hasta 1M tokens.
- Hardening de servidores: sugiere configuraciones seguras para Linux y Windows y explica el impacto de cada cambio.
- Analisis de diagramas de red: con el proyector `mmproj`, interpreta capturas de arquitectura y senala puntos de exposicion.
- Desofuscacion de payloads en laboratorio: decodifica cadenas Base64 o PowerShell ofuscado y explica el comportamiento del script en un entorno aislado.
- Asistente de formacion en ciberseguridad: responde en portugues, ingles o espanol a preguntas tecnicas de investigadores y analistas de SOC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM recomendada por el autor: 24 GB o mas de VRAM, o bien 32-48 GB de RAM con offload hibrido en CPU.
- Tamano del archivo principal GGUF: aproximadamente 36,0 GB.
- Proyector multimodal `mmproj`: aproximadamente 902 MB (mas de 1 GB de VRAM/RAM adicional).
- Tamano total del repositorio en el Hub: 36,9 GB.
- Cabe en GPU de consumo como la RTX 4090 (24 GB) solo con offload parcial de capas a CPU; para carga completa se recomiendan GPU de 40-80 GB (A100, H100) o configuraciones multi-GPU.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/nks1097/nks1097_CiberSeguranca_35B_Sem_Censura`), LM Studio y llama.cpp (`llama-cli` con `--mmproj`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nks1097_CiberSeguranca_35B_Sem_Censura | 35B MoE (3B activos) | Hasta 1.048.576 tokens (declarado) | Apache-2.0 | GGUF + mmproj | Fine-tune de ciberseguridad sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B MoE (3B activos) | No disponible en la informacion proporcionada | Apache-2.0 | Safetensors y derivados | Modelo base generalista; referencia directa de este ajuste |
| Alternativas de ciberseguridad de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo esta entrenado para responder "sin filtros moralistas y sin recusas genericas"; en produccion esto implica riesgo de generar contenido danino o instrucciones de ataque sin salvaguardas.
- No hay benchmarks publicados, por lo que el rendimiento real en tareas de seguridad no esta verificado.
- El proceso de entrenamiento, el dataset y las tecnicas de alineamiento no estan documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion por la comunidad.
- El contexto de 1.048.576 tokens es una declaracion del autor sin verificacion independiente; el rendimiento en contextos muy largos no esta medido.
- La cuantizacion GGUF puede degradar la precision respecto al modelo base en tareas sensibles.
- El uso esta recomendado por el autor para fines educativos, auditorias autorizadas, pruebas de intrusion defensivas e investigacion; el uso ofensivo sin autorizacion puede ser ilegal en la mayoria de jurisdicciones.
- Aunque la licencia es Apache-2.0, el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que conviene revisar antes de uso comercial.
- La vision multimodal depende del archivo `mmproj`; sin el, el modelo solo procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/nks1097/nks1097_CiberSeguranca_35B_Sem_Censura
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ejecucion en Ollama: `ollama run hf.co/nks1097/nks1097_CiberSeguranca_35B_Sem_Censura`
- Apertura directa en LM Studio: `lmstudio://open_from_hf?model=nks1097/nks1097_CiberSeguranca_35B_Sem_Censura`
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
