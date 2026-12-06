# XxKaitoxX/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-4GB es un modelo de lenguaje pequeno (SLM) desarrollado por NVIDIA como un post-entrenamiento del modelo Gemma-4-E4B-it de Google. Se distribuye como una cuantizacion GGUF en formato Q4_K_M que ocupa aproximadamente 4 GB, lo que lo hace apto para despliegue en hardware de gama consumer y en entornos embebidos. El modelo conserva la arquitectura Gemma-4-E4B y hereda las capacidades conversacionales de su base, mejorando el uso de herramientas multi-turno, el seguimiento de instrucciones y el anclaje de entrada.

El modelo esta disenado especificamente para asistentes locales de voz y dispositivo, personas interactivas e interfaces embebidas, con enfasis en baja memoria y bajo tiempo hasta el primer token (TTFT). Incorpora un modo de razonamiento controlable mediante plantilla de chat (`enable_thinking=True/False`) y un presupuesto de razonamiento en tiempo de ejecucion, ademas de un modo conversacional tambien controlable por plantilla.

Con una ventana de contexto de hasta 64K tokens de entrada y salida, y soporte para decodificacion especulativa mediante un modelo drafter complementario (DFlash), se posiciona como una opcion practica para pipelines de agentes que necesitan respuestas rapidas en hardware limitado. La licencia OpenMDW-1.1 permite uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4-E4B (transformer) |
| Parametros totales | 8B (4B efectivos); safetensors reporta 7.518.069.290 |
| Parametros activos | 4B efectivos (segun model card) |
| Longitud de contexto | Hasta 64K tokens de entrada y hasta 64K tokens de salida |
| Tipos de cuantizacion | Q4_K_M (GGUF); existe version BF16 en el modelo base |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (repo de 7.2 GB); safetensors en el modelo base BF16 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma-4-E4B, un transformer con 8B parametros totales y 4B efectivos. NVIDIA realizo un post-entrenamiento adicional sobre el modelo Gemma-4-E4B-it, utilizando los datasets `nvidia/nemotron-post-training-v3` y `nvidia/nemotron-pre-training-datasets`. La fecha de corte de los datos de post-entrenamiento es mayo de 2026. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO.

Entre las innovaciones tecnicas destacables se encuentra el soporte para decodificacion especulativa mediante un modelo drafter DFlash complementario (`NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash`), que acelera la generacion. El modelo incorpora un modo de razonamiento controlable a traves de la plantilla de chat y un presupuesto de razonamiento en tiempo de ejecucion, asi como un modo conversacional tambien controlable. La cuantizacion Q4_K_M reduce el peso a aproximadamente 4 GB, habilitando su ejecucion en GPU consumer y dispositivos embebidos.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 64K tokens.
- Razonamiento controlable mediante plantilla de chat (`enable_thinking=True/False`) y presupuesto de razonamiento en tiempo de ejecucion.
- Uso de herramientas multi-turno (tool calling / function calling) mejorado respecto al modelo base.
- Seguimiento de instrucciones y anclaje de entrada (input grounding) optimizados.
- Modo conversacional controlable por plantilla de chat (`conversational_mode=True/False`).
- Capacidades multilingues en 33 idiomas, incluidos espanol, ingles, arabe, chino, japones, coreano y la mayoria de lenguas europeas.
- Soporte para decodificacion especulativa con modelo drafter DFlash para reducir latencia.
- Orientado a asistentes de voz y dispositivo, personas interactivas e interfaces embebidas.

## Casos de uso

- Asistentes de voz locales: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 64K tokens y baja latencia (bajo TTFT), adecuado para dispositivos con recursos limitados que requieren respuestas rapidas sin depender de la nube.
- Personas interactivas para interfaces de usuario: gracias al modo conversacional controlable y a la cuantizacion Q4_K_M de 4 GB, puede desplegarse en hardware consumer para mantener dialogos coherentes y con personalidad definida.
- Agentes embebidos en dispositivos edge: el soporte de tool calling multi-turno y el modo de razonamiento controlable permiten construir agentes que ejecutan acciones encadenadas en entornos con memoria restringida.
- Automatizacion de atencion al cliente en local: con 64K tokens de contexto y soporte multilingue en 33 idiomas, puede gestionar conversaciones largas y en varios idiomas sin enviar datos a servicios externos.
- Generacion de codigo asistida en entornos locales: el modelo puede integrarse en pipelines de desarrollo que requieran un SLM con tool calling y bajo consumo de memoria, aunque no se han publicado benchmarks especificos de codigo.
- Prototipado rapido de aplicaciones de IA generativa: su formato GGUF y compatibilidad con llama.cpp permiten desplegar un servidor compatible con la API de OpenAI en minutos mediante Docker, ideal para pruebas de concepto y desarrollo iterativo.
- Interfaces de voz para domotica y dispositivos IoT: el bajo TTFT y la huella de memoria de 4 GB permiten integrar el modelo en dispositivos con GPU integrada o modulos de computacion reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para la cuantizacion Q4_K_M (tamano del archivo GGUF). El modelo base BF16 requiere aproximadamente 15-16 GB.
- GPU recomendadas: NVIDIA A100, H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090 para estaciones de trabajo; GPU consumer con al menos 6-8 GB de VRAM para la version Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 2070, etc.) para la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (con soporte CUDA, imagen Docker `ghcr.io/ggml-org/llama.cpp:server-cuda13-b11459`), servidor compatible con la API de OpenAI. La model card indica que la receta para llama.cpp esta pendiente. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card menciona bajo TTFT como objetivo de diseno y soporte de decodificacion especulativa con DFlash (`--spec-draft-n-max 7`) para acelerar la generacion, pero no proporciona cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-4GB | 8B totales (4B efectivos) | 64K entrada / 64K salida | OpenMDW-1.1 | GGUF Q4_K_M | Post-entrenado desde Gemma-4-E4B-it; orientado a edge y voz |
| Gemma-4-E4B-it (modelo base) | 8B totales (4B efectivos) | no disponible en la informacion | no disponible en la informacion | BF16 (safetensors) | Modelo base de Google; sin el post-entrenamiento de NVIDIA en tool use e instrucciones |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 8B totales (4B efectivos) | 64K entrada / 64K salida | OpenMDW-1.1 | BF16 (safetensors) | Version full-precision del mismo modelo; requiere mas VRAM |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion disponible; al derivar de Gemma-4-E4B-it, puede heredar sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; como todo SLM, puede generar informacion incorrecta, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- Limitaciones de contexto o idioma: aunque soporta 33 idiomas, el rendimiento puede variar significativamente entre ellos; no se especifica la calidad por idioma. El contexto maximo es de 64K tokens, y superarlo puede degradar la coherencia.
- Restricciones de licencia: la licencia OpenMDW-1.1 permite uso comercial y no comercial segun la model card, pero se recomienda revisar los terminos completos en el enlace oficial antes de su adopcion en produccion.
- Caveats para produccion: la receta de despliegue para llama.cpp esta pendiente segun la model card; el uso de decodificacion especulativa requiere descargar y configurar un modelo drafter adicional (DFlash). El modelo esta optimizado para asistentes locales y embebidos, no necesariamente para cargas de trabajo de alta concurrencia en servidor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/XxKaitoxX/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo drafter DFlash: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash
- Modelo base original (Gemma-4-E4B-it): https://huggingface.co/google/gemma-4-E4B-it
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Informe tecnico (PDF): https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-Technical-Report.pdf
- Blog: https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio de la licencia OpenMDW: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Paper arXiv: arxiv:2509.04292
