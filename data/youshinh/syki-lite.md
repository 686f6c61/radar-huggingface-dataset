# youshinh/syki-lite

## Resumen

syki-lite es un conjunto de modelos ligeros de generacion de texto en japones e ingles, publicados por youshinh como pesos GGUF para llama.cpp y como asistente offline de la aplicacion syki (licencia Apache 2.0). Los modelos se obtienen por destilacion del modelo abierto japones `third-intelligence/edama-petit-0.1-31b-a3b` sobre dos bases de Qwen: `Qwen/Qwen3.5-4B` (familia 4B, versiones v8.4, v8.2, v8 y v7) y `Qwen/Qwen3.5-2B` (familia 2B, versiones v8-mini y v7-mini).

Resuelve un problema muy concreto: disponer de un asistente local que siga instrucciones en japones de forma estricta (reescritura, resumen, estructuracion en Markdown, notas tecnicas) sin fugas de chino simplificado, ejecutable en CPU o en GPU de consumo. La version destacada, v8.4 sobre 4B, incorpora DPO con restricciones practicas, GRPO on-policy selectivo y WiSE-FT, y ocupa 2.5530 GiB en cuantizacion Q4_K_M. El modelo 2B v8-mini ocupa 1.20 GiB y esta pensado para maquinas sin GPU.

El proyecto tiene traccion practica (14.597 descargas en el Hub, actualizacion el 30 de diciembre de 2026) y su relevancia actual radica en que demuestra un pipeline completo de destilacion, alineamiento y cuantizacion reproducible para un modelo japones pequeno y desplegable en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (no disponible el detalle interno exacto) |
| Parametros totales | 1.881.825.088 (metadatos del Hub para los pesos publicados); familia 4B y 2B segun version |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 tokens en el ejemplo de llama-server para 4B y 2048 para 2B (contexto nativo de la base no disponible) |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

syki-lite parte de `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-2B`, ambos con licencia Apache 2.0, y se entrena mediante destilacion desde `third-intelligence/edama-petit-0.1-31b-a3b-gguf`, un modelo abierto japones de 31B con 3B activos. El proceso combina fine-tuning con LoRA-Muon, DPO, GRPO y WiSE-FT. En la version v8.4 se aplica DPO con restricciones practicas ("Pure B") y GRPO on-policy quirurgico junto con WiSE-FT, con el objetivo declarado de mejorar el seguimiento de instrucciones en japones y eliminar fugas de chino simplificado en el conjunto de test final reservado.

El modo de razonamiento de Qwen3.5 se desactiva de forma fija en produccion (`enable_thinking=False` o `--reasoning off`) para evitar que las etiquetas think se filtren en las respuestas. El empaquetado se realiza en GGUF Q4_K_M, con un archivo de 2.5530 GiB (2.741.241.792 bytes) para la variante 4B v8.4 y de 1.20 GiB para la 2B. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el proceso de anotacion de preferencias.

## Capacidades

- Generacion de texto conversacional en japones e ingles con seguimiento estricto de instrucciones en japones.
- Reescritura de textos, resumen y estructuracion en Markdown (tarea `markdown_struct` con 13/13 en la variante 2B v8-mini).
- Redaccion y organizacion de notas tecnicas.
- Inferencia local y offline, orientada a CPU, con soporte de llama.cpp y servidor compatible con la API de OpenAI.
- Control explicito del modo de razonamiento mediante parametros de chat template (`enable_thinking`).
- Multilingue limitado a ja y en; no hay soporte declarado de tool calling, function calling ni de agentes multi-paso.
- No hay capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistentes de escritura en japones: el modelo reescribe y resume textos manteniendo registro y formato, con evaluacion especifica en `eval_60` (95,0% en la version v8.4 con criterio v3/loose).
- Generacion de documentacion tecnica en Markdown: la tarea `markdown_struct` (13/13 en 2B v8-mini) lo hace adecuado para convertir notas en documentos estructurados localmente.
- Integracion en aplicaciones de escritorio offline: el proyecto syki lo usa como motor por defecto con liberacion de memoria en reposo, sin conexion a Internet.
- Procesamiento por lotes en CPU: la variante 2B v7-mini alcanza 207,2 tok/s en el barrido de llama-server, lo que permite resumir lotes de textos en servidores sin GPU.
- Asistencia a traductores japones-ingles: el modelo cubre ambos idiomas y puede servir de apoyo en la redaccion de borradores y revisiones de estilo.
- Entornos con restricciones de privacidad: al ser local y Apache 2.0, permite procesar contenido sensible sin salida de datos, siempre que se respete la licencia y no se dependa de servicios en la nube.
- Prototipado de agentes ligeros con API compatible con OpenAI: puede conectarse a clientes existentes mediante llama-server en localhost, aunque sin tool calling nativo.

## Benchmarks y rendimiento

| Modelo | Evaluacion | Resultado |
|---|---|---|
| 4B v8.4 | Final Test `suite_test_v4` | 63,75% (`k=3 +8,75pt`) |
| 4B v8.4 | Dev `Pure B` | 77,78% |
| 4B v8.4 | `eval_60` (v3/loose · strict) | 95,0% · 70,0% |
| 4B v8.2 | `M-IFEval-Ja` | 62,73% |
| 4B v8.2 | `eval_60` | 95,0% |
| 4B v8 | `M-IFEval-Ja` | 60,87% |
| 4B v8 | `eval_60` | 93,3% |
| 4B v7 | `JMMLU` | 70,24% |
| 4B v7 | `eval_60` | 95,0% |
| 2B v8-mini | `eval_60` | 90,0% |
| 2B v8-mini | `markdown_struct` | 13/13 |
| 2B v8-mini | `JMMLU` | 48,21% |
| 2B v7-mini | `eval_60` | 85,0% |

Throughput declarado: 122,41 tok/s para 4B v8.4 en RTX 4070 Vulkan (`-np 1`, serial); 179,8 tok/s para 2B v8-mini y 207,2 tok/s para 2B v7-mini en el barrido con llama-server b12818.

## Requisitos de hardware

- Memoria del fichero: 2.5530 GiB (4B v8.4, Q4_K_M) y 1.20 GiB (2B v8-mini y v7-mini).
- VRAM estimada para inferencia: aproximadamente 3-4 GB para el modelo 4B con contexto de 4096 y 1,5-2 GB para el 2B, segun capas descargadas a GPU (`-ngl 99`).
- GPU recomendadas: RTX 4070 (medida de referencia en Vulkan para 4B v8.4, 122,41 tok/s); H100, A100 o RTX 4090 son sobredimensionadas pero compatibles con llama.cpp; el 2B funciona sin GPU con `-ngl 0`.
- Cabe en GPU de consumo: si, el 4B y el 2B en tarjetas con 4-6 GB de VRAM o mas.
- Despliegue: llama.cpp (`llama-server`), la aplicacion syki (Windows x64) y clientes compatibles con OpenAI (`chat_template_kwargs` para desactivar el modo de razonamiento). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 122,41 tok/s en 4B v8.4 a `-np 1`; 179,8 tok/s en 2B v8-mini; 207,2 tok/s en 2B v7-mini (mediciones con llama-server). No se dispone de datos de latencia p95 ni de throughput en CPU medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-lite v8.4 (4B) | ~1,88B en pesos publicados (base Qwen3.5-4B) | 4096 en ejemplo | `suite_test_v4` 63,75%; `eval_60` 95,0% | Apache 2.0 | GGUF en HF |
| syki-lite v8-mini (2B) | base Qwen3.5-2B | 2048 en ejemplo | `eval_60` 90,0%; `JMMLU` 48,21% | Apache 2.0 | GGUF en HF |
| edama-petit-0.1-31b-a3b (fuente de destilacion) | 31B totales, 3B activos | No disponible | No disponible | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Apache 2.0 | HF |

No se dispone de comparativas directas publicadas frente a otros modelos de 2B-4B de la familia Qwen.

## Limitaciones y advertencias

- Sesgos: destilado de un modelo japones de 31B y entrenado con DPO/GRPO sobre datasets no publicados; existe riesgo de sesgo linguistico y de estilo heredado de la base y de los datos de preferencias.
- Riesgo de alucinacion: en un modelo de menos de 2B parametros en pesos publicados, el conocimiento factuario es limitado (`JMMLU` 48,21% en 2B); no es apto para datos factuales criticos sin verificacion.
- Contexto limitado: los ejemplos usan 2048-4096 tokens; tareas de contexto largo no estan soportadas de forma documentada.
- Idiomas: solo japones e ingles; no apto para castellano ni otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero no se documentan los terminos de los datasets de entrenamiento ni de la base; conviene revisar las condiciones de Qwen3.5.
- Produccion: el modo de razonamiento de Qwen3.5 debe desactivarse explicitamente; de lo contrario se filtran etiquetas think en las salidas.
- Solo se publican pesos GGUF Q4_K_M, lo que limita la precision maxima disponible (no hay FP16 ni safetensors publicados).
- Faltan datos experimentales sobre su comportamiento fuera del dominio de evaluacion japonés (benchmarks, latencia en carga y estabilidad en contexto largo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-lite
- README en japones: https://huggingface.co/youshinh/syki-lite/blob/main/README.ja.md
- Demo en el navegador: https://huggingface.co/spaces/youshinh/syki-lite-demo
- Registro de entrenamiento y auditoria: https://zenn.dev/youshin/scraps/c299d951d87931
- Repositorio syki: https://github.com/youshinh/syki
- Releases del proyecto: https://github.com/youshinh/syki/releases/latest
- Video en japones: https://youtu.be/Oflt-sd5Lps
- Video en ingles: https://youtu.be/EKQ3n2gvK8s
- Modelo fuente de destilacion: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
