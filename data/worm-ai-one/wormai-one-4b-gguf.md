# worm-ai-one/WormAI-One-4B-GGUF

## Resumen

WormAI-One-4B-GGUF es la version cuantizada en formato GGUF (q4_k_m, 4 bits) de WormAI-One-4B, un modelo de lenguaje de 4.022 millones de parametros desarrollado por worm-ai-one y especializado en ciberseguridad: analisis de vulnerabilidades, revision segura de codigo, modelado de amenazas y respuesta a incidentes. El modelo base es un transformer decoder-only de la familia Qwen3 con 36 capas y tamano oculto de 2560, y esta empaquetado para su uso directo en Ollama, llama.cpp y LM Studio.

Su relevancia practica reside en el formato de despliegue: con aproximadamente 2,5 GB en disco y 4 GB de RAM recomendados, puede ejecutarse en CPU de portatil o en GPU de 8 GB, lo que lo hace accesible para tareas interactivas de SOC y revision de codigo en local. La arquitectura declara una ventana de contexto nativa de 262.144 tokens, y la distribucion se realiza bajo licencia Apache-2.0.

El repositorio cuenta con 515 descargas y una demo en navegador basada en WebAssembly que ejecuta los pesos cuantizados localmente sin enviar los prompts a un servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), 36 capas, hidden size 2560 |
| Parametros totales | 4.022.468.096 (4,0B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (arquitectura nativa) |
| Tipos de cuantizacion | GGUF q4_k_m (4 bits, mezcla de K-quants) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors bf16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 36 capas, dimension oculta de 2560 y 4.022 millones de parametros totales. La arquitectura nativa declara una ventana de contexto de 262.144 tokens. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version publicada en este repositorio es una conversion cuantizada a GGUF con el esquema q4_k_m, que reduce el peso en disco de aproximadamente 9 GB (bf16) a unos 2,5 GB. El modelo emplea un chat template en formato ChatML con una persona integrada de WORM AI ONE, y las instrucciones de uso de llama.cpp recomiendan el flag `--jinja` para aplicar dicho template.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Analisis de vulnerabilidades y explicacion de debilidades, por ejemplo CWE-79 en aplicaciones React.
- Revision segura de codigo (secure code review).
- Modelado de amenazas (threat modeling).
- Respuesta a incidentes.
- Soporte para pruebas de seguridad autorizadas.
- Persona integrada de WORM AI ONE mediante ChatML.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento (etiquetas think), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo en local para equipos de desarrollo: el modelo puede analizar fragmentos de codigo y explicar vulnerabilidades concretas, como CWE-79 en aplicaciones React, ejecutandose en el portatil del desarrollador con Ollama y sin enviar codigo propietario a servicios externos.
- Asistente de triaje en un SOC: con 262.144 tokens de contexto nativo, puede cargar registros extensos, alertas y descripciones de incidentes en una misma conversacion para apoyar la respuesta a incidentes.
- Modelado de amenazas en fases de diseno: el modelo puede generar analisis de superficies de ataque y amenazas potenciales a partir de descripciones de arquitectura, integrado en pipelines de documentacion.
- Formacion y concienciacion en seguridad: la persona integrada y el formato ChatML permiten desplegar un asistente conversacional que explique debilidades y remediaciones a personal no especializado.
- Integracion en pipelines de CI/CD para revision estatica asistida: el modelo puede ejecutarse en llama.cpp sobre CPU o GPU de 8 GB para comentar pull requests con sugerencias de remediacion, aunque la ausencia de datos sobre tool calling limita la automatizacion avanzada.
- Demo interactiva en navegador: la Space asociada ejecuta los pesos q4_k_m mediante WebAssembly, lo que permite probar el modelo sin instalacion y con los prompts procesados localmente.
- Analisis de configuraciones y politicas de seguridad: el contexto largo permite procesar documentos extensos de configuracion o politicas y resumir riesgos, aunque la ventana efectiva en q4_k_m no esta documentada en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5 GB de pesos en q4_k_m; el autor recomienda 4 GB de RAM o mas.
- GPU recomendadas: no se especifican modelos concretos; el autor indica GPU de 8 GB como objetivo del formato cuantizado.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores; tambien en CPU de portatil.
- Opciones de despliegue: Ollama (`ollama run hf.co/worm-ai-one/WormAI-One-4B-GGUF`), llama.cpp (`llama-cli -hf worm-ai-one/WormAI-One-4B-GGUF --jinja`), LM Studio y demo en navegador con WebAssembly.
- Para el modelo base en bf16 (unos 9 GB) se requieren aproximadamente 9 GB o mas de memoria, apto para Transformers y vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WormAI-One-4B-GGUF | 4,0B | 262.144 tokens (nativo) | GGUF q4_k_m | Apache-2.0 | Especializado en ciberseguridad, solo ingles |
| WormAI-One-4B | 4,0B | 262.144 tokens (nativo) | safetensors bf16 | Apache-2.0 | Version completa del mismo modelo, ~9 GB |
| Alternativas de 4B de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | El modelo declara pertenecer a la familia Qwen3, pero no se aportan datos comparativos |

No se dispone de datos de benchmarks ni de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta evaluacion especifica; como modelo de 4B especializado en seguridad, sus recomendaciones sobre vulnerabilidades y remediaciones deben verificarse antes de aplicarlas en produccion.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Contexto: la arquitectura declara 262.144 tokens nativos, pero la ventana efectiva con cuantizacion q4_k_m no se especifica.
- Licencia: Apache-2.0 permite uso comercial con atribucion; el texto de licencia de la model card aparece truncado en la informacion disponible.
- La cuantizacion de 4 bits puede degradar la precision respecto al modelo bf16; para evaluacion o entrenamiento se recomienda la version completa.
- El modelo esta orientado a ciberseguridad y pruebas autorizadas; su uso para actividades no autorizadas queda fuera del proposito declarado.
- No hay datos publicados sobre tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/worm-ai-one/WormAI-One-4B-GGUF
- Hugging Face (modelo base bf16): https://huggingface.co/worm-ai-one/WormAI-One-4B
- Demo en navegador: https://huggingface.co/spaces/worm-ai-one/WormAI-One-4B-demo
- Web oficial: https://worm-ai.one
- GitHub: https://github.com/worm-ai-one/WormAI-One-4B
- Notebook de Colab: https://colab.research.google.com/github/worm-ai-one/WormAI-One-4B/blob/main/notebooks/WormAI-One-4B_Colab.ipynb
- Notebook de Kaggle: https://www.kaggle.com/code/new?template=https://raw.githubusercontent.com/worm-ai-one/WormAI-One-4B/main/notebooks/WormAI-One-4B_Kaggle.ipynb
- Guia de despliegue en RunPod: https://github.com/worm-ai-one/WormAI-One-4B/blob/main/docs/RUNPOD.md
