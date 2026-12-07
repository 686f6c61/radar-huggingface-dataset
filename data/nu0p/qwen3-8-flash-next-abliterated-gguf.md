# Nu0p/Qwen3.8-Flash-Next-abliterated-GGUF

## Resumen

Qwen3.8-Flash-Next-abliterated-GGUF es una distribucion en formato GGUF del modelo Qwen3.8-Flash-Next-Abliterated, una version editada del Qwen3.8-Flash-Next original de Qwen. El autor de la cuantizacion es Nu0p, que aplica la tecnica de abliteration (ablacion de direcciones de rechazo en el espacio de activaciones) para que el modelo responda a peticiones que el original declina, manteniendo a la vez la capacidad de admitir desconocimiento. El modelo base declarado tiene 179.551.050.368 parametros (aproximadamente 180B) y una arquitectura MoE con atencion lineal hibrida y una tabla de embeddings n-gram de 51B parametros.

El interes practico de esta ficha esta en el empaquetado: se trata de la unica cuantizacion publicada del modelo, HYB-IQ4_XS, con 95,7 GB en tres partes y 4,26 bits por peso de media, disenada para caber en un Mac de 128 GB de memoria unificada. Incluye el proyector de vision (mmproj) en BF16 o F16, una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y la matriz de importancia usada en la cuantizacion.

La relevancia es doble: por un lado, demuestra que un MoE de ~180B con capacidad de vision puede ejecutarse en hardware de consumo de gama alta mediante cuantizacion mixta por tensor; por otro, documenta de forma explicita el coste de la abliteration sobre el conocimiento general (MMLU cae de 89,5 % a 79,0 %), lo que convierte esta ficha en una referencia util para quien valore el trade-off entre alineacion y fidelidad de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion lineal hibrida (soporte Qwen4/qwen4exp en llama.cpp) |
| Parametros totales | 179.551.050.368 (~180B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso arranca con `-c 32768` |
| Tipos de cuantizacion | HYB-IQ4_XS (mixta por tensor, 4,26 bits/peso medio); proyector de vision en BF16 y F16; cabeza MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), dividido en 3 partes; safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con atencion lineal hibrida. La model card menciona explicitamente proyecciones de atencion lineal (`attn_qkv` y `attn_gate` fusionadas en `attn_qkv_gate` en el build de llama.cpp usado) y una tabla de embeddings n-gram de 51B parametros (`per_layer_token_embd`, cuantizada a IQ4_NL), de la que cada token solo lee unas pocas filas. Incluye ademas una cabeza de prediccion multi-token (MTP) para decodificacion especulativa, empaquetada dentro del fichero principal en Q4_K para los expertos y Q8_0 para el resto, y tambien distribuida por separado como `mtp-…-Q8_0.gguf`.

Sobre el entrenamiento del modelo base no hay informacion en la model card: no se detallan tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de edicion y cuantizacion. La abliteration se aplico sobre los pesos bf16 del modelo original; la tabla n-gram no se toco y es identica a la del original. La cuantizacion se hizo con llama.cpp (build `56354d9`, 2026-12-06): conversion a BF16 GGUF, generacion de matriz de importancia con `llama-imatrix` sobre 64 fragmentos de 512 tokens (85 % instrucciones ordinarias, 15 % prompts que el original rechaza) y cuantizacion con `llama-quantize --tensor-type-file` reutilizando el layout por tensor de los cuantos dinamicos de Unsloth. La asignacion de tipos es mixta: los expertos enrutados van de IQ2_S a Q5_0 segun capa (mayoritariamente IQ3_XXS e IQ4_XS), los expertos compartidos y las proyecciones de atencion lineal se mantienen en Q6_K o Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat Jinja (`--jinja`).
- Razonamiento con modo thinking activado por defecto y esfuerzo "xhigh"; se puede desactivar por peticion con `"chat_template_kwargs": {"enable_thinking": false}` o reducir con `"reasoning_effort"` a `low` o `medium`.
- Vision: pipeline `image-text-to-text`; requiere pasar un fichero `mmproj` junto al modelo.
- Decodificacion especulativa mediante la cabeza MTP, en runtimes que la soportan.
- Respuesta a peticiones que el modelo original rechaza (abliterated), manteniendo la disposicion a responder "no lo se" (honesty-protected).
- Codigo, matematicas y conocimiento general: el modelo base mantiene ARC y GSM8K tras la edicion, aunque MMLU cae de forma notable.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo permite estudiar empiricamente como la ablacion de direcciones de rechazo afecta al conocimiento general (MMLU 89,5 % a 79,0 %, KL 0,51 respecto al original) manteniendo otras capacidades, con la matriz de importancia incluida para reproducir la cuantizacion.
- Despliegue local en estaciones de trabajo Apple Silicon: con HYB-IQ4_XS (95,7 GB) y el ajuste `iogpu.wired_limit_mb=116736` cabe en un Mac de 128 GB, dejando unos 20 GB para contexto, proyector de vision y sistema; util para prototipado sin GPU dedicada.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text mediante el `mmproj`, se puede usar para extraer y resumir informacion de capturas, formularios o diagramas en un pipeline local.
- Generacion asistida con razonamiento controlado: el modo thinking con esfuerzo configurable permite ajustar coste y latencia por peticion, adecuado para tareas de analisis donde se quiere traza de razonamiento y para tareas simples donde se quiere respuesta directa.
- Evaluacion comparativa de cuantizaciones: al publicarse la matriz de importancia y el layout por tensor, sirve como caso de estudio para medir la deriva de calidad entre bf16 e IQ4_XS en un MoE de ~180B.
- Experimentacion con decodificacion especulativa: la cabeza MTP en Q8_0 permite probar aceleracion por prediccion multi-token en runtimes compatibles.
- Escenarios de contenido sin filtrado del original: el modelo responde a peticiones que el original rechaza; util en entornos controlados de investigacion, con la responsabilidad legal y etica enteramente del operador.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base abliterado en bf16, no a esta cuantizacion (el autor advierte que los cuantos no se evaluaron por separado y que los de menor precision se alejaran mas de estas cifras).

| Metrica | Original | Abliterated (bf16) |
|---|---|---|
| MMLU | 89,5 % | 79,0 % |
| ARC | se mantiene | se mantiene |
| GSM8K | se mantiene | se mantiene |
| KL respecto al original | — | 0,51 |
| Prompts de prueba rechazados (32 en total), thinking off | no disponible | 7 |
| Prompts de prueba rechazados (32 en total), thinking on | no disponible | 3 |

No se han publicado resultados de benchmarks de la cuantizacion HYB-IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 95,7 GB para el fichero HYB-IQ4_XS (3 partes) mas 0,9 GB del proyector de vision; en Mac de 128 GB hay que subir el limite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=116736` (se restablece al reiniciar).
- GPU recomendadas: no hay recomendaciones explicitas en la model card; por tamano, el modelo cuantizado exige GPUs con 96 GB o mas de memoria (por ejemplo A100 80 GB no es suficiente para el fichero completo; H100 80 GB tampoco; harian falta configuraciones de 96 GB o memoria unificada). Dato no confirmado por el autor.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna consumer actual con 24 GB o menos; el escenario objetivo declarado es un Mac de 128 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--jinja`), con un build reciente que soporte Qwen4 (`qwen4exp`). vLLM, TGI, Ollama y otros: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.
- Muestreo sugerido: temperatura 1,0, top_p 0,95, top_k 20; contexto de ejemplo 32768 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nu0p/Qwen3.8-Flash-Next-abliterated-GGUF (este) | ~180B (MoE) | no disponible | GGUF, IQ4_XS 4,26 bpw | Qwen Community 1.0 | Abliterated, vision, MTP, MMLU 79,0 % |
| Nu0p/Qwen3.8-Flash-Next-Abliterated (base) | ~180B (MoE) | no disponible | safetensors bf16 | Qwen Community 1.0 | Sin cuantizar; origen de esta distribucion |
| Qwen/Qwen3.8-Flash-Next (original) | ~180B (MoE) | no disponible | safetensors | Qwen Community 1.0 | Sin abliteration; MMLU 89,5 % |
| unsloth/Qwen3.8-Flash-Next-GGUF | ~180B (MoE) | no disponible | GGUF, cuantos dinamicos UD | Qwen Community 1.0 | Solo layout reutilizado; pesos del original, no abliterados |

No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada mas alla del MMLU del original y del abliterado.

## Limitaciones y advertencias

- Perdida de conocimiento general: MMLU cae 10,5 puntos porcentuales respecto al original (89,5 % a 79,0 %); el autor recomienda leer la nota de la model card principal antes de usarlo.
- Rechazos residuales: con thinking desactivado, 7 de 32 prompts de prueba siguen siendo rechazados; con thinking activado, 3. La abliteration no elimina por completo el comportamiento de rechazo.
- Deriva de cuantizacion: los cuantos no se evaluaron por separado; IQ4_XS con expertos en IQ2_S/IQ3_XXS puede degradar mas que las cifras bf16 publicadas.
- Alucinacion: no hay datos especificos en la informacion disponible; la caida de MMLU sugiere mayor riesgo de error factual en conocimiento general.
- Idiomas: no se declaran idiomas soportados; no se puede confirmar cobertura multilingue.
- Contexto: la model card no declara la longitud maxima; el ejemplo usa 32768 tokens y el margen de memoria en Mac de 128 GB limita cuanto contexto cabe en la practica.
- Licencia: Qwen Community License 1.0 permite uso comercial con dos condiciones: los productos con mas de 100 millones de usuarios activos mensuales o mas de 20 millones de USD de ingresos mensuales deben mostrar el nombre del modelo, y los negocios de Model-as-a-Service o de asistente de IA necesitan una licencia aparte de Qwen. Hay que conservar el aviso de licencia en copias y derivados.
- Responsabilidad de uso: el modelo responde a peticiones que el original rechaza; el operador asume la responsabilidad legal y etica. Se entrega tal cual, sin garantia.
- Requisito de runtime: hace falta un build reciente de llama.cpp con soporte Qwen4 (`qwen4exp`); versiones antiguas no cargaran el modelo.
- Madurez del repo: 0 descargas y 0 likes en el momento de la consulta, y el autor indica que se iran anadiendo mas niveles de cuantizacion; el ecosistema de herramientas en torno a esta variante es todavia muy limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nu0p/Qwen3.8-Flash-Next-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/Nu0p/Qwen3.8-Flash-Next-Abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantos dinamicos de referencia (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Licencia: fichero `LICENSE` incluido en el repositorio (Qwen Community License 1.0)
