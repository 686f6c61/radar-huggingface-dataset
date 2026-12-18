# vaultpls/LFM3-1.7b-Cyberloop

## Resumen

LFM3-1.7b-Cyberloop es una variante experimental del modelo LFM3-1.7B-Cyber, un ajuste fino completo de LiquidAI/LFM3-1.7B-Base sobre un corpus de 286.000 ejemplos de ciberseguridad. Lo desarrolla el usuario vaultpls aplicando una tecnica de "depth loop" sin entrenamiento: las capas 8 a 11 del transformer original se ejecutan dos veces, cada pasada con medio paso residual, lo que expande el modelo de 24 a 28 capas y de 1,73B a 1,97B parametros sin anadir pesos nuevos ni reentrenar.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de modificacion arquitectonica sin gradientes que produce un modelo plano de 28 capas compatible con KV cache estandar y con llama.cpp. Por otro, sirve como advertencia metodologica: segun la propia evaluacion del autor, el bucle degrada la precision del modelo de ciberseguridad en 5,3 puntos porcentuales respecto a la version sin bucle, por lo que no debe considerarse una mejora sino una demostracion tecnica.

El modelo esta orientado exclusivamente a tareas de clasificacion y triaje de ciberseguridad en ingles, con una persona fija de analista, y su licencia LFM Open License v1.0 limita el uso comercial segun un umbral de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido shortconv/attention (LFM3), 28 capas tras el bucle (24 originales + 4 duplicadas) |
| Parametros totales | 1,97B (original: 1,73B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de llama-server; ventana deslizante cada 4 capas) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,25 GB); safetensors en bfloat16 |
| Idiomas soportados | Ingles |
| Licencia | LFM Open License v1.0 (uso comercial limitado por umbral de ingresos, seccion 5) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B-Cyber es un ajuste fino completo de LiquidAI/LFM3-1.7B-Base sobre 286.000 ejemplos de ciberseguridad. La arquitectura LFM3 es un transformer hibrido que combina capas de convolucion corta (shortconv) con atencion, con 2.048 dimensiones ocultas, 7.680 en la FFN y atencion de ventana deslizante cada cuarta capa. El modelo original tiene 24 capas y 1,73B parametros.

La modificacion de Cyberloop es puramente estructural y no requiere entrenamiento: las capas 8 a 11 se duplican una vez (convirtiendose en las nuevas capas 12 a 15), y los pesos `post_attention_norm.weight` y `post_ffw_norm.weight` se multiplican por 0,5 tanto en las originales como en las copias. Las capas posteriores se renumeran y `block_count` pasa de 24 a 28. El bucle implementa el punto fijo amortiguado `h <- h + 0.5 * (G(h) - h)` aplicado dos veces, donde `G` es el bloque de cuatro capas. La amortiguacion se aplica en las post-norms porque estas actuan sobre la salida de la rama antes de la suma residual; escalar `o_proj` o `w2` seria anulado por la RMSNorm siguiente. El autor verifica que la modificacion es exacta en la build de ROCm (`max|dlogit| = 0.0`) y en GGUF (`0.00e+00` en los ocho tensores escalados). El metodo procede de arXiv 2605.23872, "Training-Free Looped Transformers" (Chen et al., 2026).

## Capacidades

- Generacion de texto en ingles orientada a clasificacion y triaje de ciberseguridad.
- Clasificacion de vulnerabilidades (puyang), deteccion de vulnerabilidades en codigo (primevul), clasificacion CWE (cybersectony).
- Analisis de anomalias en logs (hdfs, sysmon) y flujos de red (nsl-kdd).
- Deteccion de dominios generados por algoritmo (dga-hunter) y phishing (pirocheto).
- Deteccion de prompt injection (deepset) y decisiones tipadas (typed-decisions).
- Modo conversacional con plantilla de chat y persona de analista de ciberseguridad; soporte de `enable_thinking=False` en la plantilla.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, vision ni audio documentadas.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Triaje automatizado de alertas de seguridad: el modelo clasifica eventos de log (hdfs, sysmon) y flujos de red (nsl-kdd) en categorias predefinidas, con una precision del 0,99 en hdfs y 0,80 en nsl-kdd segun la evaluacion del autor, adecuado para pipelines de SIEM donde se necesita una primera pasada rapida.
- Clasificacion de vulnerabilidades en informes: dado un texto de CVE o un aviso, el modelo asigna una categoria CWE o un nivel de severidad; util en procesos de gestion de parches donde hay que priorizar cientos de avisos diarios.
- Deteccion de dominios maliciosos: para equipos de threat intelligence que necesitan filtrar listas de dominios candidatos a DGA o phishing antes de un analisis mas profundo, con 0,95 en dga-hunter.
- Analisis de codigo para vulnerabilidades conocidas: integrado en revisiones de codigo o pipelines de CI, el modelo marca fragmentos sospechosos (0,41 en primevul, por lo que debe usarse como filtro preliminar y no como veredicto).
- Filtrado de prompt injection en aplicaciones LLM: el modelo puntua entradas de usuario sospechosas (0,83 en deepset) como capa de defensa adicional antes de pasar el texto a un modelo generativo principal.
- Documentacion y evaluacion de tecnicas de depth loop: como referencia reproducible para investigadores que quieran comparar el efecto de ejecutar capas dos veces sobre un modelo ajustado, con scripts de reproduccion incluidos.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 items retenidos (maximo 100 por fuente), decodificacion greedy, `use_cache=False`, `max_new_tokens=24`. Los datos de Base y Cyber provienen de la model card del modelo Cyber; Cyberloop se evaluo con el mismo harness (`scripts/eval_gen.py`).

| Fuente de evaluacion | LFM3-1.7B-Base | LFM3-1.7B-Cyber | LFM3-1.7b-Cyberloop | n |
|---|---:|---:|---:|---:|
| puyang (clasificacion de vulnerabilidades) | 0,67 | 0,99 | 0,98 | 100 |
| hdfs (anomalias en logs) | 0,41 | 0,99 | 0,99 | 100 |
| cybersectony (CWE) | 0,69 | 0,98 | 0,95 | 100 |
| dga-hunter | 0,49 | 0,91 | 0,95 | 100 |
| pirocheto (phishing) | 0,78 | 0,86 | 0,78 | 100 |
| sysmon | 0,02 | 0,85 | 0,49 | 100 |
| nsl-kdd (flujos de red) | 0,32 | 0,78 | 0,80 | 100 |
| deepset (prompt injection) | 0,52 | 0,76 | 0,83 | 100 |
| typed-decisions | 0,40 | 0,67 | 0,58 | 100 |
| primevul (deteccion de vulnerabilidades) | 0,45 | 0,50 | 0,41 | 100 |
| **Global** | **0,475** | **0,829** | **0,776** | **1.000** |

El bucle supone una perdida neta de 5,3 puntos porcentuales frente a LFM3-1.7B-Cyber, con ganancias en nsl-kdd (+2), dga-hunter (+4) y deepset (+7) y caidas acusadas en sysmon (-36), pirocheto (-8), typed-decisions (-9) y primevul (-9). El autor recomienda usar el modelo sin bucle cuando la precision importa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bfloat16 (1,97B parametros), alrededor de 1,5-2 GB con la cuantizacion Q4_K_M (1,25 GB de archivo).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 o 2 GB para GGUF Q4_K_M; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas, y tambien en CPU via llama.cpp.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `USE_HUB_KERNELS=NO` en transformers 5.x), llama.cpp (necesita soporte de arquitectura LFM3, master >= `1014775c8`), llama-server con `-ngl 99 -fa on -c 131072 --jinja`. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (evaluacion cyber) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7b-Cyberloop | 1,97B | 131.072 | 0,776 global | LFM Open License v1.0 | HF, GGUF |
| LFM3-1.7B-Cyber | 1,73B | 131.072 | 0,829 global | LFM Open License v1.0 | HF |
| LFM3-1.7B-Base | 1,73B | no disponible | 0,475 global | LFM Open License v1.0 | HF |
| LFM3-1.7B-Looped | 1,97B (estimado) | no disponible | no disponible | LFM Open License v1.0 | HF |

La comparativa relevante es con LFM3-1.7B-Cyber, del que deriva: Cyberloop anade un 13% de tamano de archivo y un 17% mas de capas a cambio de perder 5,3 puntos de precision global. LFM3-1.7B-Looped es la version con el mismo bucle pero sobre el modelo base, que sirvio para seleccionar la configuracion del bucle. Los resultados de modelos de ciberseguridad de otros fabricantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El bucle degrada la precision del modelo de ciberseguridad en 5,3 puntos porcentuales; no debe usarse como sustituto de LFM3-1.7B-Cyber en produccion.
- Optimizado para respuestas concisas de clasificacion y triaje bajo una persona fija de analista de ciberseguridad; no es un modelo de chat general.
- Solo ingles; sin capacidades multilingues.
- Evaluado unicamente sobre el split retenido del corpus de entrenamiento, no sobre un benchmark independiente, lo que puede sobreestimar la precision real.
- Riesgo de alucinacion en detalles de CVE y de sobreestimar o subestimar la severidad de vulnerabilidades; el autor recomienda verificar antes de actuar.
- Licencia LFM Open License v1.0 con umbral de ingresos en la seccion 5 que limita el uso comercial.
- No afiliado ni respaldado por Liquid AI; "LFM" se usa solo para describir el origen de los pesos.
- Requiere `USE_HUB_KERNELS=NO` en transformers 5.x y una version de llama.cpp master >= `1014775c8` para la arquitectura LFM3.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaultpls/LFM3-1.7b-Cyberloop
- Modelo base Cyber: https://huggingface.co/vaultpls/LFM3-1.7B-Cyber
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia: https://huggingface.co/vaultpls/LFM3-1.7b-Cyberloop/blob/main/LICENSE
- Paper del metodo: arXiv 2605.23872, "Training-Free Looped Transformers" (Chen et al., 2026)
- Reproducibilidad: `REPRODUCE.md` en el repositorio del modelo
- Script de evaluacion: `scripts/eval_gen.py` en el repositorio del modelo
