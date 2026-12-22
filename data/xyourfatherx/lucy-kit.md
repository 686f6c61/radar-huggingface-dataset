# XyourfatherX/Lucy-kit

## Resumen

Lucy-kit es un repositorio paraguas publicado por el usuario XyourfatherX que agrupa todo el material necesario para reconstruir, servir y revertir una familia de asistentes personales denominada Lucy. No es un modelo de pesos en si mismo, sino un kit de herramientas, guias y scripts que apuntan a tres modelos ya entrenados: un adaptador QLoRA sobre Qwen3-8B abliterado, su version fusionada en GGUF q8_0 (8,7 GB) y una variante de 4B orientada a ejecucion en Android.

El proyecto se presenta como un asistente personal sin censura (uncensored), con soporte de voz en tiempo real mediante palabra de activacion, despliegue en VPS con llama-server y guias de integracion con OpenClaw y Hermes. La relevancia de este repositorio radica en su enfoque de reversibilidad: incluye un gestor (`lucy-mgr.sh`) que respalda cada cambio y permite rollback en un solo comando, algo poco habitual en kits de asistentes autoalojados.

La ficha se centra en el kit y en los modelos referenciados, dado que el repositorio principal no contiene pesos propios. La informacion disponible sobre arquitectura, datos de entrenamiento y benchmarks es limitada y se detalla a continuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en el kit; los modelos referenciados derivan de Qwen3 (transformer denso) con adaptador QLoRA |
| Parametros totales | 8B (variante Qwen3-8B) y 4B (variante Qwen3-4B); el kit no declara parametros propios |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (GGUF fusionado, 8,7 GB) y Q4_K_M (cuantizacion para telefono) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador QLoRA (safetensors presumiblemente), GGUF q8_0 y GGUF Q4_K_M; el kit incluye scripts, no pesos |

## Arquitectura y entrenamiento

El kit no define una arquitectura propia: actua como capa de orquestacion sobre modelos Qwen3. El modelo principal, Lucy-Qwen3-8B-v1, es un adaptador QLoRA entrenado mediante SFT sobre una base Qwen3-8B previamente abliterada (es decir, con las direcciones de rechazo eliminadas). El script `sft_lucy.py` permite seleccionar la base mediante la variable de entorno `LUCY_BASE_MODEL`. El proceso de publicacion incluye `merge_gguf_lucy.py`, que fusiona el adaptador en bf16 y lo convierte a GGUF q8_0, y `quantize_lucy_q4.sh`, que genera la cuantizacion Q4_K_M para telefono partiendo obligatoriamente de un GGUF fp16/f32 (no de q8_0).

La unica metrica de entrenamiento publicada es la curva de perdida del run de 8B: loss de 2,55 a 1,12 y eval de 1,19, consultable en un dashboard de Trackio alojado en Hugging Face Spaces. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor etiqueta el proyecto como "uncensored", lo que sugiere que el ajuste busca reducir rechazos, aunque no se documenta la metodologia.

## Capacidades

- Generacion de texto y conversacion multi-turno como asistente personal.
- Ejecucion local en VPS o escritorio via llama-server con GGUF q8_0.
- Ejecucion en dispositivo Android con la variante 4B y cuantizacion Q4_K_M.
- Interfaz de voz en tiempo real: `lucy_voice.py` implementa un bucle con palabra de activacion ("Hey Lucy"), reconocimiento de voz (STT) y sintesis de voz (TTS).
- Integracion con OpenClaw y Hermes para enlazar el asistente con servicios externos.
- Gestion reversible del despliegue: respaldo automatico y rollback en un comando mediante `lucy-mgr.sh`.
- Comportamiento sin censura declarado por el autor (etiqueta "uncensored").
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio nativo ni modo de razonamiento extendido.

## Casos de uso

- Asistente personal autoalojado en VPS: el modelo 8B en GGUF q8_0 se sirve con llama-server y se enlaza con OpenClaw o Hermes segun la guia de integracion, ofreciendo un asistente conversacional privado sin dependencia de APIs externas.
- Asistente de voz domestico: `lucy_voice.py` permite montar un bucle de escucha continua con palabra de activacion en un equipo con microfono, adecuado para consultas rapidas por voz en escritorio o mini-PC.
- Ejecucion en telefono Android: la variante 4B con cuantizacion Q4_K_M esta pensada para inferencia on-device en moviles, con la guia Android ramificada segun la RAM disponible (on-device o cliente contra el VPS).
- Experimentacion con ajuste fino QLoRA: `sft_lucy.py` sirve como plantilla reproducible para entrenar adaptadores sobre bases Qwen3 seleccionables, util en investigacion sobre alineacion y comportamiento sin censura.
- Despliegue reversible en produccion: `lucy-mgr.sh` respalda cada cambio y permite volver atras en un comando, lo que reduce el riesgo operativo al probar configuraciones de asistente en un servidor.
- Pipeline de conversion a GGUF: los scripts `merge_gguf_lucy.py` y `quantize_lucy_q4.sh` documentan un flujo completo de adaptador a bf16, GGUF q8_0 y Q4_K_M, reutilizable para otros adaptadores QLoRA sobre Qwen3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la evolucion de la perdida durante el SFT del modelo de 8B: loss de 2,55 a 1,12 y eval de 1,19. No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF q8_0 ocupa 8,7 GB en disco, por lo que requiere del orden de 9-10 GB de VRAM o RAM para cargarse completo; la cuantizacion Q4_K_M reduce el requisito a aproximadamente 4-5 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no se especifican; por tamano, una RTX 4090 (24 GB) o una A100/H100 son holgadas para el 8B en q8_0, y GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti) deberian bastar para q8_0 o Q4_K_M.
- Cabe en GPU consumer: si, tanto el 8B en Q4_K_M como el 4B en Q4_K_M caben en GPUs de 8-12 GB; el 4B en Q4_K_M esta disenado para telefonos Android.
- Opciones de despliegue: llama-server (llama.cpp) para VPS y escritorio, segun las guias del kit; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lucy-Qwen3-8B-v1 (adaptador QLoRA) | 8B | No disponible | Apache 2.0 | Hugging Face (autor XyourfatherX) |
| Lucy-Qwen3-8B-v1-GGUF | 8B | No disponible | Apache 2.0 | Hugging Face, GGUF q8_0 (8,7 GB) |
| Lucy-Qwen3-4B-v1 | 4B | No disponible | Apache 2.0 | Hugging Face, orientado a Android |
| Qwen3-8B (base original) | 8B | No disponible en la informacion | Apache 2.0 | Hugging Face (Alibaba/Qwen) |

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio Lucy-kit no contiene pesos de modelo: es un conjunto de scripts y guias; los pesos residen en repos separados del mismo autor.
- La etiqueta "uncensored" y el uso de una base abliterada implican un comportamiento deliberadamente menos restrictivo, con mayor riesgo de generar contenido inapropiado o danino; no es adecuado para entornos de produccion sin filtros adicionales.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones publicadas.
- No se documentan idiomas soportados ni longitud de contexto; no se puede asumir un rendimiento multilingue.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- Las guias dependen de terceros (OpenClaw, Hermes) cuyas versiones y compatibilidad no se detallan.
- El proceso de cuantizacion Q4_K_M exige partir de GGUF fp16/f32; hacerlo desde q8_0 produce resultados incorrectos segun el propio autor.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad desaconseja su despliegue directo sin auditoria.

## Enlaces

- Repositorio principal del kit: https://huggingface.co/XyourfatherX/Lucy-kit
- Adaptador QLoRA 8B: https://huggingface.co/XyourfatherX/Lucy-Qwen3-8B-v1
- GGUF q8_0 8B: https://huggingface.co/XyourfatherX/Lucy-Qwen3-8B-v1-GGUF
- Variante 4B: https://huggingface.co/XyourfatherX/Lucy-Qwen3-4B-v1
- Dashboard de entrenamiento 8B: https://XyourfatherX-lucy-8b-uncensored-sft-trackio.hf.space?project=lucy-8b-uncensored-sft&runs=XyourfatherX-1797928487
- Script de gestion y rollback: https://huggingface.co/XyourfatherX/Lucy-kit/resolve/main/lucy-mgr.sh
- Guia de integracion VPS: https://huggingface.co/XyourfatherX/Lucy-kit/resolve/main/lucy-integration-guide.md
- Guia Android: https://huggingface.co/XyourfatherX/Lucy-kit/resolve/main/lucy-android-guide.md
- Bucle de voz: https://huggingface.co/XyourfatherX/Lucy-kit/resolve/main/lucy_voice.py
- Script de entrenamiento SFT: https://huggingface.co/XyourfatherX/Lucy-kit/resolve/main/sft_lucy.py
- Script de fusion a GGUF: https://huggingface.co/XyourfatherX/Lucy-kit/resolve/main/merge_gguf_lucy.py
- Script de cuantizacion Q4_K_M: https://huggingface.co/XyourfatherX/Lucy-kit/resolve/main/quantize_lucy_q4.sh
