# WintsWorks/gemma-4-e4b-tutor-lora

## Resumen

Gemma 4 E4B Socratic Tutor es un ajuste fino del modelo multimodal `unsloth/gemma-4-E4B-it` (a su vez derivado de `google/gemma-4-E4B-it`) realizado por el usuario WintsWorks. El modelo ha sido entrenado para actuar como tutor socratico: en lugar de proporcionar soluciones directas, guia al estudiante mediante preguntas y pistas, manteniendo ese comportamiento incluso ante insistencias en conversaciones multi-turno. Se distribuye unicamente en formato GGUF cuantizado (Q4_K_M) junto con un proyector multimodal F16 para entradas de vision y audio.

El modelo parte de una arquitectura Gemma 4 con 7.518.069.290 parametros totales (segun los safetensors del modelo base) y una ventana de contexto de hasta 128K tokens. El ajuste se realizo con QLoRA sobre tres datasets abiertos de dialogos socraticos orientados a programacion, ciencia general y ensenanza multi-turno, y se fusiono y convirtio a GGUF mediante Unsloth. Su relevancia actual reside en que ofrece un tutor local ligero, ejecutable en hardware de consumo, con capacidades multimodales heredadas del modelo base y un comportamiento pedagogico especifico que los modelos genericos no presentan por defecto.

La licencia es `cc-by-nc-4.0`, heredada de uno de los datasets de entrenamiento (`SocraTeach_Multi`), lo que restringe el uso a fines no comerciales. El modelo esta pensado para autoaprendizaje, walkthroughs de depuracion y tutoria local, y no para responder preguntas directas ni resumir contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), ajuste QLoRA fusionado |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K tokens (131072) |
| Tipos de cuantizacion | Q4_K_M (pesos), F16 (proyector multimodal mmproj) |
| Idiomas soportados | en (segun model card; no se detallan otros) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors disponibles en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4 E4B, un transformer multimodal de aproximadamente 7.500 millones de parametros que admite entradas de texto, vision y audio mediante un proyector multimodal separado (`mmproj`). Sobre esta base se aplico un ajuste fino QLoRA, posteriormente fusionado y convertido a GGUF con Unsloth. El entrenamiento se realizo sin trazas de razonamiento (modo no-thinking), de modo que el modelo responde de forma directa y concisa, sin emitir etiquetas think, incluso si se activan en tiempo de inferencia.

Los datos de entrenamiento combinan tres datasets abiertos de dialogos socraticos: `AndreiSobo/PACT-Socratic-Coding-Tutor` (MIT), centrado en programacion y depuracion; `ulises-c/SocratDataset-EN` (CC-BY-4.0), de ciencia y educacion general; y `ulises-c/SocraTeach_Multi` (CC-BY-NC-4.0), con conversaciones de ensenanza multi-turno. No se especifica el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye una plantilla Jinja personalizada (`gemma4-socratic.jinja`) para reforzar el rol de tutor socratico, y se recomienda mantener `--jinja` activo para preservar el tool calling nativo y las plantillas multimodales de Gemma 4.

## Capacidades

- Generacion de texto conversacional con estilo socratico: guia mediante preguntas y pistas en lugar de dar soluciones directas.
- Razonamiento multi-turno con resistencia a la insistencia del usuario (pushback), mantenido durante varios turnos.
- Entrada multimodal: vision y audio a traves del proyector `F16-mmproj` (requiere `llama-mtmd-cli` o `llama-server` con `--mmproj`).
- Tool calling / function calling nativo de Gemma 4, disponible al mantener `--jinja`.
- Capacidades de codigo y depuracion heredadas del modelo base y reforzadas por el dataset de tutoria en programacion.
- Soporte de contexto largo de hasta 128K tokens para sesiones de tutoria extensas.
- Compatibilidad con endpoints OpenAI (`llama-server`) para integracion en aplicaciones.
- Capacidad de RAG: puede usar contexto recuperado como material de referencia privado sin citar soluciones directamente.

## Casos de uso

- Tutoria local de programacion: el modelo guia al estudiante en la depuracion de codigo mediante preguntas dirigidas, usando el dataset PACT como base de comportamiento; adecuado para entornos de autoestudio sin conexion.
- Autoaprendizaje de ciencias con RAG: combinado con apuntes o libros de texto, el modelo usa el contexto recuperado como referencia privada y formula preguntas socraticas en lugar de revelar respuestas.
- Asistente educativo en el aula: desplegado con `llama-server` en un equipo local, permite a varios estudiantes interactuar con un tutor que no entrega soluciones directas, fomentando el razonamiento propio.
- Analisis de imagenes educativas: gracias al proyector multimodal, puede recibir capturas de ejercicios, diagramas o pizarras y plantear preguntas guiadas sobre ellos.
- Practica de entrevistas tecnicas: el modelo simula un entrevistador socratico que cuestiona las respuestas del candidato en lugar de corregirlas directamente.
- Entrenamiento de docentes: sirve como ejemplo de comportamiento pedagogico para disenar prompts y flujos de tutoria en plataformas educativas.
- Integracion en pipelines de CI/CD educativos: mediante tool calling y endpoints compatibles con OpenAI, puede incorporarse a sistemas de evaluacion formativa que requieran respuestas guiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion fue cualitativa, mediante pruebas multi-turno de tutoria y resistencia a la insistencia, sin benchmarks automatizados.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 4-5 GB, por lo que cabe en GPUs de consumo con 6-8 GB de VRAM en modo texto.
- El proyector multimodal F16 anade requisitos adicionales de memoria para vision y audio.
- GPU recomendadas: RTX 3060/4060 (8-12 GB) para texto; RTX 4090 o A100/H100 para sesiones multimodales con contexto largo.
- Cabe en GPU de consumo: si, en modelos con al menos 8 GB de VRAM para uso texto con cuantizacion Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-mtmd-cli`, `llama-server`), Ollama (solo texto con GGUF cuantizado; para vision requiere crear un modelo unificado bf16 desde el Modelfile).
- Para contexto largo (128K), se recomienda `-fa on -ctk q8_0 -ctv q8_0` para reducir el uso de VRAM de la cache KV.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B Socratic Tutor (este) | ~7.500 M | 128K | cc-by-nc-4.0 | GGUF | Tutor socratico, multimodal, no comercial |
| Gemma 4 E4B-it (base) | ~7.500 M | 128K | Gemma Terms | safetensors/GGUF | Modelo generalista multimodal, responde directamente |
| Modelos de tutoria socratica open source | no disponible | no disponible | variable | variable | No se dispone de comparativas publicadas con benchmarks |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para preguntas directas, resumenes o tareas que requieran una respuesta completa e inmediata; el modelo esta disenado para no dar soluciones.
- Modo thinking limitado: al entrenarse sin trazas de razonamiento, favorece respuestas inmediatas incluso con etiquetas think activadas.
- Sin benchmarks formales: el rendimiento solo se ha evaluado cualitativamente, lo que dificulta comparaciones objetivas.
- Licencia `cc-by-nc-4.0`: prohibido el uso comercial; la restriccion proviene del dataset `SocraTeach_Multi`.
- Idiomas: la model card solo declara ingles; el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios cientificos o de codigo no cubiertos por los datos de entrenamiento.
- Limitacion de Ollama: no soporta archivos `mmproj` separados, por lo que el uso multimodal requiere crear un modelo unificado bf16.
- Requiere mantener `--jinja` para tool calling y plantillas multimodales; sin ella, el comportamiento puede degradarse.
- El contexto de 128K requiere ajustes de cache KV para evitar consumo excesivo de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WintsWorks/gemma-4-e4b-tutor-lora
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it
- Modelo base (Google): https://huggingface.co/google/gemma-4-E4B-it
- Dataset PACT-Socratic-Coding-Tutor: https://huggingface.co/datasets/AndreiSobo/PACT-Socratic-Coding-Tutor
- Dataset SocratDataset-EN: https://huggingface.co/datasets/ulises-c/SocratDataset-EN
- Dataset SocraTeach_Multi: https://huggingface.co/datasets/ulises-c/SocraTeach_Multi
- Unsloth: https://github.com/unslothai/unsloth
