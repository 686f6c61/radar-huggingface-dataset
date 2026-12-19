# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q5-K-XL-STRATA

## Resumen

Este repositorio no contiene pesos de un modelo nuevo, sino un kit de instalación y documentación para ejecutar en Windows el modelo Qwen4-35B-A3B en versión abliterated (cuantización UD-Q5_K_XL, publicada por SC117) con el adaptador Strata Loop ×3 del motor Strata 0.2.34. El modelo base es un Qwen4 de 35B de parámetros totales con arquitectura MoE (denominación A3B, es decir, aproximadamente 3B de parámetros activos por token), distribuido en formato GGUF y con la capa de rechazo eliminada mediante técnicas de abliteration.

El interés del repositorio es de tipo operativo: automatiza la descarga de los shards GGUF originales, verifica sus digests SHA-256 y configura un servidor local con API compatible con OpenAI en `http://127.0.0.1:8195/v1`, pensado para usarse desde el cliente ShaetherLm. El autor lo ha probado en una RTX 5070 Ti de 16 GB de VRAM con 32 GB de RAM, con una ventana configurada de 90.112 tokens en el perfil Performance (no verificada hasta su límite) y un perfil Compatible de 8.192 tokens.

La relevancia es acotada: se trata de un artefacto comunitario, sin descargas ni likes en el momento de la consulta, con licencia no especificada y con el aviso explícito de que no aloja pesos ni introduce un fine-tune propio. Cualquier evaluador debe remitirse a los repositorios de origen (SC117 para los GGUF y Strata para el adaptador Loop) para obtener datos de entrenamiento, licencia y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según la nomenclatura Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 90.112 tokens configurados en perfil Performance; 8.192 tokens en perfil Compatible |
| Tipos de cuantizacion | UD-Q5_K_XL (GGUF); el motor CUDA 13 q4-lite 0.1.84 sugiere soporte adicional de cuantización q4-lite |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (shards UD-Q5_K_XL); los pesos no se alojan en este repositorio |
| Runtime | Strata 0.2.34; Control y motor CUDA 13 q4-lite 0.1.84 |
| Modo Loop | T=3 con thinking activado; T=1 con thinking desactivado |
| API local | `http://127.0.0.1:8195/v1` (compatible con OpenAI) |
| Model ID | `qwen4-35b-a3b-aether-abliterated-ud-q5_k_xl` |
| Espacio en disco | Al menos 75 GB libres en SSD |
| Requisito de driver | NVIDIA con CUDA 13 |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35B de parámetros totales y aproximadamente 3B activos por token. Sobre esa base, SC117 aplica abliteration, una técnica de edición de pesos que elimina la dirección de rechazo en las capas de atención para reducir las negativas del modelo a peticiones sensibles. El repositorio de sebast242 no entrena ni modifica los pesos: empaqueta un instalador que descarga los shards GGUF UD-Q5_K_XL fijados a un commit concreto de SC117 y verifica su integridad con SHA-256.

La innovación destacable está en la capa de ejecución, no en el modelo. El adaptador Strata Loop ejecuta el modelo tres veces (T=3) cuando el modo thinking está activado y una sola vez (T=1) cuando está desactivado, una estrategia de refinamiento iterativo que incrementa el coste de cómputo a cambio de mejorar la calidad de la respuesta en tareas de razonamiento. El motor Strata 0.2.34 expone una API compatible con OpenAI en el puerto 8195 y ofrece dos perfiles de memoria: Performance, con 90.112 tokens de ventana, y Compatible, con 8.192 tokens y más margen de VRAM. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con la particularidad de que el modo thinking activa el bucle T=3 del adaptador Strata.
- Razonamiento multi-paso mediante refinamiento iterativo: el Loop ×3 reprocesa la respuesta hasta tres veces antes de devolverla.
- Capacidad de código y matemáticas inferida de la familia Qwen4; no hay evaluación publicada en este repositorio que lo confirme.
- Servidor local con API compatible con OpenAI (`/v1`), lo que habilita tool calling y function calling en la medida en que el cliente y el modelo base lo soporten; no se documenta explícitamente.
- Integración con el cliente ShaetherLm mediante el modo Compatible API.
- Comportamiento abliterated: el modelo presenta menos rechazos ante peticiones sensibles que la versión original.
- Capacidades multilingües: no disponible; el repositorio solo documenta el kit en inglés y francés, no los idiomas del modelo.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente local de razonamiento en estación de trabajo Windows: el kit permite levantar un servidor OpenAI-compatible en el puerto 8195 con el perfil Performance (90.112 tokens) para consultas de contexto largo, como análisis de documentación extensa o revisión de repositorios completos, siempre que la VRAM lo permita.
- Evaluación de técnicas de abliteration: investigadores que quieran medir el efecto de la eliminación de la dirección de rechazo sobre la calidad y la seguridad de un MoE de 35B pueden usar este kit para reproducir el entorno sin gestionar manualmente los shards GGUF.
- Experimentación con refinamiento iterativo: el Loop ×3 con thinking activado sirve para comparar la calidad de respuestas con T=1 frente a T=3 en tareas de matemáticas o lógica, cuantificando la mejora a cambio del triple de cómputo.
- Integración en pipelines de agentes con cliente ShaetherLm: la API compatible con OpenAI en localhost permite conectar agentes que necesiten un endpoint sin coste por token y sin salida de datos a la nube, útil en entornos con requisitos de privacidad.
- Generación de código en local con cuantización Q5_K_XL: el formato GGUF y el motor CUDA 13 permiten ejecutar el modelo en una GPU consumer de 16 GB, adecuado para autocompletado y revisión de código en un flujo de desarrollo individual.
- Prototipado de aplicaciones con contexto largo: el perfil Compatible de 8.192 tokens ofrece un punto de partida estable para desarrolladores que quieran validar una aplicación antes de escalar al perfil Performance de 90.112 tokens.
- Reproducción de entornos de inferencia: el instalador con verificación SHA-256 y reanudación tras interrupciones facilita desplegar el mismo entorno en varias máquinas Windows con GPU NVIDIA, útil para laboratorios docentes o equipos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, ni comparaciones cuantitativas con modelos similares. El único dato de rendimiento operativo es que el autor confirmó una ejecución local con Loop T=3 y una petición de más de 25.000 tokens de entrada en una RTX 5070 Ti de 16 GB de VRAM, sin alcanzar el límite de la ventana configurada de 90.112 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el perfil Compatible está pensado para 8.192 tokens con más margen de VRAM y el perfil Performance para 90.112 tokens. Con cuantización Q5_K_XL sobre un MoE de 35B, el peso de los parámetros ronda los 20-25 GB, por lo que el perfil Performance probablemente requiere más de 16 GB de VRAM.
- GPU recomendadas: el autor lo ha probado en una RTX 5070 Ti de 16 GB de VRAM; se requiere una GPU NVIDIA con driver compatible con CUDA 13. No hay datos para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer: sí, al menos en la RTX 5070 Ti de 16 GB con el perfil Compatible; el perfil Performance no está confirmado en ese hardware.
- RAM y almacenamiento: 32 GB de RAM y SSD con al menos 75 GB libres.
- Opciones de despliegue: kit Windows con `INSTALL.cmd` y `START.cmd` sobre el runtime Strata 0.2.34 y el motor CUDA 13 q4-lite 0.1.84; API compatible con OpenAI en `http://127.0.0.1:8195/v1`; cliente ShaetherLm. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B abliterated UD-Q5_K_XL + Strata Loop ×3 (este kit) | 35B totales, ~3B activos | 90.112 tokens (Performance) / 8.192 (Compatible) | Sin benchmarks publicados | no disponible | Repositorio comunitario en Hugging Face, 0 descargas, 0 likes |
| Qwen4-35B-A3B abliterated UD-GGUF de SC117 | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Repositorio en Hugging Face con shards GGUF fijados a un commit |
| Qwen4-35B-A3B-Strata (adaptador Loop) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Repositorio en Hugging Face del motor Strata |
| Qwen4-35B-A3B original (no abliterated) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | No referenciado en la información disponible |

La comparativa se limita a los artefactos de la misma familia citados en el repositorio. No se dispone de datos de benchmarks ni de licencias de ninguno de ellos, por lo que no es posible establecer una comparación cuantitativa con alternativas de otros proveedores.

## Limitaciones y advertencias

- Este repositorio no aloja pesos ni introduce un fine-tune: es un kit de instalación y documentación. Cualquier uso en producción depende de los repositorios de origen de SC117 y Strata.
- La licencia no está especificada en el repositorio; antes de un uso comercial es imprescindible verificar la licencia de los pesos originales de Qwen4 y de los shards de SC117.
- La abliteration elimina la dirección de rechazo del modelo, lo que reduce las negativas ante peticiones sensibles y aumenta el riesgo de generar contenido inapropiado o dañino. No es adecuado para aplicaciones expuestas a usuarios finales sin filtros adicionales.
- Riesgo de alucinación: no hay evaluación publicada que cuantifique la fiabilidad del modelo ni el impacto de la abliteration sobre la precisión factual.
- El perfil Performance de 90.112 tokens no se ha probado hasta su límite; el propio autor advierte de que la ventana configurada no está verificada. En caso de fallo de carga, la alternativa es el perfil Compatible de 8.192 tokens.
- Requisitos estrictos de entorno: Windows, SSD con 75 GB libres, driver NVIDIA compatible con CUDA 13 y cierre de cualquier otro servidor que use la GPU. No hay soporte documentado para Linux ni para macOS.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento en castellano sin evaluación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (19 de diciembre de 2026), lo que indica que no hay validación comunitaria ni historial de uso.
- El modo Loop T=3 triplica el coste de cómputo respecto a T=1; en tareas de baja latencia puede ser contraproducente.
- La integración con ShaetherLm requiere no lanzar una segunda instancia del servidor desde el cliente, según advierte la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q5-K-XL-STRATA
- Release de ShaetherLm 1.6.1 (kit Windows): https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.6.1
- Guía de instalación Q5: https://github.com/sebast242-creator/Qwen4-35B-Abliterated-Q5-Loop-Strata-for-Windows
- Shards GGUF UD-Q5_K_XL de SC117 (commit f0341d1): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/f0341d188c5a9b7b1189705216afc071a94646c7/UD-Q5_K_XL
- Strata 0.2.34: https://github.com/Niko1221/Strata/releases/tag/v0.2.34
- Adaptador Strata Loop para Qwen4-35B-A3B: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
