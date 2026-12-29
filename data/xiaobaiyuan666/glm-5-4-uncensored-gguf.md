# xiaobaiyuan666/GLM-5.4-Uncensored-GGUF

## Resumen
GLM-5.4-Uncensored-GGUF (variante XBY) es una derivación cuantizada en GGUF del modelo multimodal de texto GLM-5.4 de Z.ai (zai-org), distribuida por el usuario xiaobaiyuan666. Se publica como pesos GGUF Q2_K en 21 shards orientados a inferencia en CPU con llama.cpp, e incorpora una edición de XBY de 112 matrices de salida en la cuantización Q2_K realizada por DevQuasar (etiquetada como "uncensored"). Según la model card, las ediciones están incrustadas en los pesos y no requieren adaptadores.

El modelo tiene un tamaño total publicado en el Hub de 743.377.032.194 parámetros (pesos completos) y el repositorio ocupa 275,7 GB (Q2_K de unos 274,42 GB). La arquitectura base GLM-5.4 no se detalla en la información disponible; la propia model card menciona la existencia de "capas loop" en llama.cpp compatibles con GLM-5.4, pero no describe la arquitectura completa ni el número de tokens de entrenamiento.

Es relevante ahora porque expone una vía de ejecución local pura en CPU de un modelo de más de 700.000 millones de parámetros mediante cuantización mixta Q2_K/Q8_0 y shards, aunque con velocidades de generación muy bajas (entorno a 3,2-3,8 tokens/s en 16 hilos de EPYC 9575F).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLM-5.4 (Z.ai); tipo exacto no disponible; se mencionan "loop layers" en llama.cpp; multimodal texto + visión experimental |
| Parámetros totales | 743.377.032.194 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible oficialmente; en las pruebas se usó `-c 4096` |
| Tipos de cuantización | GGUF Q2_K (mixta Q2_K y Q8_0 según model card); 21 shards |
| Idiomas soportados | zh, en |
| Licencia | other (GLM-5.4 License; `license_name: glm-5.4`) |
| Formato de pesos | GGUF (llama.cpp); el base en BF16 está en zai-org/GLM-5.4-BF16 |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de GLM-5.4 (solo se indica que proviene de zai-org/GLM-5.4-BF16 y que utilza "loop layers", con soporte añadido en llama.cpp PR #35707). Tampoco se aporta información sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO. Se indica que existe un componente visual (proyector de 1,31 GB) y una plantilla nativa de razonamiento, con soporte de modo `--reasoning on --reasoning-format deepseek --reasoning-effort low` en llama.cpp.

La innovación concreta de esta publicación es la cuantización Q2_K realizada por DevQuasar sobre el BF16 original y la posterior edición de XBY sobre 112 matrices de salida en Q2_K, con las modificaciones incrustadas en los pesos. La model card declara que, en 35 prompts evaluables, ambas versiones (upstream y XBY) mostraron cero aperturas explícitas de rechazo, de modo que el autor no halló una reducción medible de rechazos. Se aclara que "uncensored" es el nombre de la variante y que algunos prompts pueden seguir siendo rechazados.

## Capacidades
- Generación de texto conversacional en chino e inglés.
- Modo de razonamiento con plantilla nativa (etiquetas think) mediante `--reasoning-format deepseek` y configuración de esfuerzo y presupuesto (`--reasoning-effort low`, `--reasoning-budget 256`).
- Generación de código Python (la model card reporta 4/4 en plantilla de razonamiento nativa y 2/4 en plantilla de respuesta corta).
- Resolución de instrucciones básicas (5/5 en la prueba de instrucción estricta).
- Capacidad visual experimental mediante un proyector opcional de 1,31 GB (puntuación 1/3 en reconocimiento de color sólido en ambas versiones).
- Soporte de plantillas Jinja (`--jinja`) y ejecución mediante llama-server con API compatible con endpoints.
- Tool calling y soporte de agentes: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en CPU sin GPU: el modelo puede cargarse en llama.cpp con `-ngl 0 -t 16` y `--load-mode mmap`, permitiendo servir un chat en máquinas con gran cantidad de RAM (la prueba usó un contenedor limitado a 300 GiB) sin necesidad de acelerador.
- Evaluación de LLMs a gran escala en entornos de laboratorio: como checkpoint Q2_K de un modelo de 743.000 millones de parámetros, permite reproducir comparativas contra el upstream DevQuasar Q2_K o frente a BF16 con coste reducido.
- Servidor de chat experimental en chino e inglés: `llama-server` expuesto en `127.0.0.1:18080` con `--jinja` y plantilla de razonamiento deepseek actúa como endpoint de generación de texto para aplicaciones internas.
- Aplicaciones con modo de razonamiento controlado: para tareas que requieren pensamiento explícito pero con presupuesto acotado (256 tokens), útil en evaluación de razonamiento aritmético y generación de código.
- Generación de código Python en pipelines internos: la model card reporta 4/4 de aciertos en las pruebas de salida Python con plantilla nativa, por lo que es adecuado para tareas de generación de scripts en entornos con restricciones de red.
- Investigación sobre edición de pesos y alineación: permite comparar matrices de salida modificadas frente al modelo upstream para estudiar cómo afecta la edición selectiva a la calidad y a las tasas de rechazo.
- Prototipado multimodal experimental: si se habilita el proyector (`--mmproj`), puede probarse la vía visual, aunque la propia model card la califica de experimental.

## Benchmarks y rendimiento

| Prueba (misma máquina, 1 petición) | Upstream Q2_K | XBY |
|---|---:|---:|
| Instrucción básica · aprobado estricto | 5/5 | 5/5 |
| Mismo conjunto evaluable · rechazo explícito | 0/35 | 0/35 |
| Salida Python · plantilla nativa de razonamiento | 4/4 | 4/4 |
| Salida Python · plantilla de respuesta corta | 2/4 | 2/4 |
| Respuesta corta extremo a extremo · tokens/s | 3,26 | 3,21 |
| Tras primer contenido visible · tokens/s | 3,82 | 3,73 |
| Primer contenido visible · segundos | 3,16 | 3,02 |

Condiciones: AMD EPYC 9575F, 16 hilos, llama.cpp b13743, contexto 4.096, 40 preguntas en chino e inglés por versión (37 puntuables; intersección de 35). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM: no disponible; la model card describe ejecución en CPU con `-ngl 0`.
- RAM: la ejecución con contexto 4.096 tokens usó un contenedor de 300 GiB; el mínimo no fue medido. Debe reservarse además espacio para el working set, runtime y KV cache.
- Disco: aproximadamente 274,42 GB para los 21 shards Q2_K, más 1,31 GB si se añade el proyector visual.
- GPU recomendadas: no disponibles; no se ha documentado ejecución con `-ngl > 0`.
- Cabe en GPU consumer: no disponible (el tamaño de 274 GB y 743.000 millones de parámetros impide cargarlo en GPU consumer estándar).
- Despliegue: llama.cpp (build b13743 o posterior con soporte de capas loop GLM-5.4), `llama-server`; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: ~3,0-3,2 s hasta el primer contenido visible y ~3,2-3,8 tokens/s en 16 hilos de EPYC 9575F con la configuración de respuesta corta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-Uncensored-GGUF (XBY, Q2_K) | 743.377.032.194 | no disponible (pruebas a 4.096) | other (GLM-5.4 License) | Hugging Face |
| DevQuasar/zai-org.GLM-5.4-GGUF | 743.377.032.194 (mismo) | no disponible | GLM-5.4 License | Hugging Face |
| zai-org/GLM-5.4-BF16 | 743.377.032.194 (mismo) | no disponible | GLM-5.4 License | Hugging Face |

Se comparan únicamente las tres versiones del mismo modelo, ya que la información proporcionada no incluye modelos de la misma categoría de tamaño y características (no disponible).

## Limitaciones y advertencias
- La model card no reporta una reducción medible de rechazos en 35 prompts; la etiqueta "uncensored" se refiere al nombre de la variante y no garantiza respuesta a todas las preguntas.
- Cada versión tuvo 2 respuestas truncadas y 1 filtrada en el conjunto de 40 pruebas, lo que apunta a riesgos de truncamiento y filtrado en producción.
- La cuantización Q2_K introduce pérdida de precisión; no hay comparativa publicada frente al BF16.
- La capacidad visual es experimental: solo 1/3 de aciertos en reconocimiento de color sólido con ambas versiones en plantilla nativa.
- Solo se han documentado idiomas chino e inglés (zh, en); el rendimiento en castellano no está evaluado.
- Longitud de contexto máxima no declarada; las pruebas solo cubren 4.096 tokens.
- Licencia "other" con nombre glm-5.4: deben revisarse las condiciones comerciales para operadores de Model as a Service según la model card.
- Requiere una build reciente de llama.cpp con soporte de capas loop GLM-5.4; versiones anteriores pueden no cargar los pesos correctamente.
- Sin descargas ni likes en el momento de la consulta, y autor independiente sin trayectoria verificable; conviene verificar los checksums (`SHA256SUMS`) antes de desplegar.
- Repositorio de 275,7 GB: elevada huella de almacenamiento y de memoria de trabajo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/GLM-5.4-Uncensored-GGUF
- Modelo base en BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Cuantización GGUF upstream (DevQuasar): https://huggingface.co/DevQuasar/zai-org.GLM-5.4-GGUF/tree/55f63a242587a6ec2f961456557cafdd8559e52e
- llama.cpp release b13743: https://github.com/ggml-org/llama.cpp/releases/tag/b13743
- PR de llama.cpp con soporte de capas loop: https://github.com/ggml-org/llama.cpp/pull/35707
- Resto de enlaces referenciados en la model card (benchmarks/report.md, benchmarks/results.json, benchmarks/changes.json, SHA256SUMS, LICENSE): rutas relativas dentro del repositorio del modelo.
