# Xylolabs/Spark-X2.6-4B-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tensix-BFP8 es una distribución cuantizada del modelo base XHToken/Spark-X2.6-4B, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo original, desarrollado por el SparkLLM Team, se presenta en su cita como "Spark-X2.6-4B&1.7B: Advancing the Frontier of On-Device Agents for Real-World Tasks", lo que lo sitúa en la categoría de modelos compactos orientados a agentes que se ejecutan en dispositivo. La variante aquí descrita no modifica la arquitectura ni los pesos originales: aplica cuantización de bloque en coma flotante (block floating point, BFP) sobre las matrices de atención y MLP, manteniendo el resto en bf16.

El interés de esta publicación es doble. Por un lado, ofrece una ruta práctica para desplegar un modelo de 4B en hardware Tenstorrent, un ecosistema alternativo a las GPU convencionales que gana tracción en inferencia de borde. Por otro, documenta con rigor el coste de la cuantización mediante la divergencia KL frente a BF16, lo que permite evaluar el compromiso entre tamaño y fidelidad de forma cuantitativa. El repositorio incluye dos variantes (BFP4 y BFP8) en carpetas separadas, con scripts de empaquetado y verificación para tt-metal y ttnn.

La ficha se centra en la variante BFP8, que ocupa 4,685 GB empaquetada y presenta una divergencia KL media de 0,00091 frente a BF16, un valor notablemente bajo. El modelo base está disponible bajo licencia Apache 2.0 y soporta inglés y chino. No se dispone de información detallada sobre la arquitectura interna del modelo original más allá de los indicios que aparecen en los scripts de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles; el modelo base se describe como orientado a agentes en dispositivo) |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en MLP y atención; resto en bf16. Variante alternativa BFP4 (bfloat4_b) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantización en quant4.json e índice de shards) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Spark-X2.6-4B. Los scripts de empaquetado revelan algunos rasgos estructurales: existen 36 matrices fusionadas `q_k_v_proj`, lo que indica atención con proyecciones QKV combinadas; se mencionan capas de atención deslizante (sliding layers) y capas de atención completa cada cuatro capas, con un esquema de rotación parcial (partial-rotary layout) aplicado en las capas de atención completa. También se referencia un módulo de embedding compartido con `lm_head` mediante pesos atados (`_tied_weights_keys`), lo que sugiere una arquitectura tipo transformer con weight tying entre la entrada y la salida.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta variante no los incluye y no se ha proporcionado la del modelo base. La innovación técnica destacable de esta publicación es el propio proceso de cuantización: se aplica formato de bloque en coma flotante (BFP) sobre las matrices de atención y MLP, con una permutación reversible de las filas q y k para adaptarlas al orden del dispositivo Tensix antes del empaquetado. El script `spark_layout.py` documenta dicha permutación, y `verify_grid.py` permite verificar la ida y vuelta de los valores empaquetados.

## Capacidades

- Generación de texto en inglés y chino.
- El modelo base se presenta explícitamente como orientado a agentes para tareas del mundo real, aunque la model card de esta variante no detalla las capacidades concretas de agencia.
- Soporte de plantilla de chat (chat template) para conversaciones multi-turno, tal como se muestra en el ejemplo de uso.
- Ejecución sobre aceleradores Tenstorrent Tensix mediante ttnn y tt-metal, con empaquetado de matrices en formato BFP.
- Carga mediante transformers con `trust_remote_code=True`, compatible con transformers 4.57.1 y con ajustes menores en 5.x.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso de uso principal de esta variante es ejecutar el modelo en NPUs Wormhole o Blackhole, aprovechando el empaquetado BFP8 para reducir el espacio en DRAM y mantener una fidelidad alta frente a BF16 (KL media de 0,00091).
- Inferencia de borde con presupuesto de memoria ajustado: con 4,685 GB empaquetados en BFP8, el modelo cabe en entornos con memoria limitada, lo que facilita su integración en dispositivos de borde o estaciones compactas.
- Asistentes conversacionales en inglés y chino: el soporte de plantilla de chat y los dos idiomas cubiertos permiten construir asistentes multi-turno para usuarios de habla inglesa y china.
- Evaluación de cuantización en pipelines de investigación: los scripts `pack_tensix.py` y `verify_grid.py`, junto con las métricas KL documentadas, permiten reproducir y auditar el proceso de cuantización antes de adoptarlo en producción.
- Prototipado de agentes en dispositivo: dado que el modelo base se enmarca en la línea de agentes en dispositivo, esta variante sirve para experimentar con cargas de trabajo agénticas sobre hardware Tenstorrent sin depender de GPU.
- Comparación de formatos BFP4 frente a BFP8: el repositorio incluye ambas variantes, lo que permite medir el compromiso entre tamaño (2,798 GB frente a 4,685 GB) y fidelidad (KL 0,06221 frente a 0,00091) para elegir el formato adecuado en cada despliegue.

## Benchmarks y rendimiento

La información proporcionada incluye únicamente métricas de divergencia KL frente a BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP y atención en bfloat4_b; resto bf16 | 2,798 | 0,06221 |
| Xylolabs BFP8 | MLP y atención en bfloat8_b; resto bf16 | 4,685 | 0,00091 |

La KL se calcula sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante BFP8 ocupa 4,685 GB empaquetada y la BFP4 2,798 GB; el consumo real en dispositivo depende de la configuración de memoria de ttnn y del resto de tensores en bf16.
- GPU recomendadas: el modelo está diseñado para NPUs Tenstorrent Tensix (Wormhole, Blackhole), no para GPU convencionales. La carga con transformers y `device_map="auto"` es posible en GPU, pero no es el objetivo de esta variante.
- Cabe en consumer GPU: no es el caso de uso previsto; la ruta soportada es Tensix.
- Opciones de despliegue: ttnn y tt-metal sobre hardware Tensix; carga con transformers (4.57.1, con ajustes en 5.x) para inspección o ejecución fuera del dispositivo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa disponible es entre las dos variantes del propio repositorio (BFP4 y BFP8), cuyos datos se recogen en la tabla de benchmarks. Para comparar con otras distribuciones cuantizadas del mismo modelo base sería necesario consultar BENCHMARKS.md, referenciado en la model card pero no incluido en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce degradación: la variante BFP4 presenta una KL media de 0,06221, unas 68 veces superior a la de BFP8 (0,00091); para tareas sensibles a la fidelidad conviene usar BFP8 o el modelo en BF16.
- El modelo base solo declara soporte de inglés y chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible; al tratarse de un modelo de 4B, es razonable esperar un rendimiento inferior a modelos mayores en razonamiento complejo, pero no hay datos que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo LICENSE y revisarse NOTICE, que recoge los cambios introducidos por Xylolabs.
- El código del modelo requiere `trust_remote_code=True`; la propia model card recomienda leer `configuration_spark.py` y `modeling_spark.py` antes de ejecutarlos.
- En transformers 5.x el código necesita dos modificaciones (`_tied_weights_keys` como mapa y el uso de `inputs_embeds` en las funciones de máscara causal), lo que puede romper despliegues que no apliquen el parche.
- El recuento de parámetros (4B) no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo está pensado para hardware Tensix; ejecutarlo en GPU no aprovecha el empaquetado BFP y puede requerir conversiones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de permutación reversible: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8/blob/main/bfp4/spark_layout.py
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8/blob/main/BENCHMARKS.md
