# yicheng768617/qwen3.8-flash-next-jlens

## Resumen

Jacobian Lens para Qwen3.8-Flash-Next-FP8 es un artefacto de interpretabilidad (no un modelo generativo en si) publicado por Yicheng Xia en el repositorio `yicheng768617/qwen3.8-flash-next-jlens`. Consiste en un conjunto de matrices jacobianas por capa que permiten proyectar el estado residual de cada bloque del modelo `Qwen/Qwen3.8-Flash-Next-FP8` hacia el espacio de logits finales, revelando que representacion esta "preparando" el modelo para emitir en capas posteriores.

El lens cubre las 48 capas del decoder mas el embedding de tokens (49 mapas), y se ajusto sobre 1.000 prompts de WikiText-103. Su interes radica en que Qwen3.8-Flash-Next utiliza un residual gated de 4 flujos (`hc_count=4`), con estado por capa de dimension `4x2560`; el repositorio ofrece tanto la version colapsada (formato Neuronpedia, 642 MB) como los mapas completos por flujo en safetensors (3,2 GB).

El repositorio tiene 0 descargas y 0 likes, con licencia `qwen-community-1.0` heredada del modelo base, y no se ha publicado evaluacion cuantitativa del propio lens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de interpretabilidad (Jacobian Lens) para Qwen3.8-Flash-Next-FP8 (decoder con 4-stream gated residual, `hc_count=4`) |
| Parametros totales | No aplica (no es un modelo; matriz `J_l` de `[2560, 2560]` fp16 por capa, 49 mapas; version safetensors: `[2560, 10240]` por capa) |
| Parametros activos | No aplica (el modelo base es MoE con expertos FP8, segun la model card) |
| Longitud de contexto | No aplica al lens; ajuste realizado con secuencias de 128 tokens y `skip_first=16` |
| Tipos de cuantizacion | No aplica; matriz almacenada en fp16, acumulacion en fp32, computo en bf16 |
| Idiomas soportados | No disponible |
| Licencia | `qwen-community-1.0` (identificada como `other` en metadatos) |
| Formato de pesos | `.pt` (formato Neuronpedia) y `.safetensors` (4 flujos por capa) |

## Arquitectura y entrenamiento

El artefacto se compone de 49 matrices jacobianas `J_l = E[∂h_final / ∂H_l]` calculadas como el jacobiano medio del flujo residual final respecto al flujo residual de cada capa `l`, con `l = -1` correspondiendo al embedding de tokens. Como Qwen3.8-Flash-Next mantiene cuatro flujos residuales por capa (`H_l ∈ R^{4×2560}`), el fichero safetensors conserva `J.layer_XX` y `J.embed` con forma `[2560, 10240]` (un mapa por flujo) mas la version colapsada `J_collapsed.*` de `[2560, 2560]`. El fichero `.pt` almacena la suma sobre flujos `J[l] = Σ_b J_l[:, b, :]`, que es el mapa correcto para leer el promedio de los cuatro flujos, siguiendo la convencion de Neuronpedia para DeepSeek-V4-Flash.

El ajuste se realizo sobre 1.000 prompts extraidos de `Salesforce/wikitext` (`wikitext-103-raw-v1`, split `train`), seleccionando parrafos de al menos 600 caracteres, con longitud de secuencia de 128 tokens, sin prefijo BOS y excluyendo los primeros 16 tokens (`skip_first=16`, posiciones de attention sink). El objetivo de la proyeccion es `h_final = hyper_connection_mixer(H_47)`, es decir, la mezcla de los cuatro flujos tras el bloque 47 antes de la normalizacion final. El computo se ejecuto en bf16 con acumulacion fp32 en una unica NVIDIA A100-SXM4-80GB (Google Colab), con los expertos MoE en FP8 repartidos entre HBM y RAM fijada del host, a una mediana de 40 s por prompt y unas 11,7 GPU-horas totales. El ajuste no activo la regla de parada temprana (10 prompts consecutivos con cambio relativo < 0,002): el cambio relativo mediano en los ultimos 100 prompts fue de 3,7e-3, medido como maximo sobre las 49 capas. Algunos prompts produjeron jacobianos anormalmente grandes (por ejemplo, el prompt 990 con `max‖J‖/√d = 895` frente a un valor tipico de ~50).

## Capacidades

- Lectura interpretativa de representaciones internas: proyecta el estado residual de cada capa al espacio de logits para anticipar que tokens emitira el modelo en capas posteriores.
- Cobertura completa del modelo base: 49 mapas que abarcan embedding (`l=-1`) y las 48 capas del decoder (`0..47`).
- Soporte para residual de 4 flujos: mapas independientes por flujo en `.safetensors` y mapa colapsado equivalente a la media de flujos en `.pt`.
- Compatibilidad con el formato de inferencia de Neuronpedia, incluido el servidor de inferencia de Neuronpedia.
- Analisis de trayectorias latentes multi-paso (por ejemplo, el ejemplo documentado "boot shape → Italy → euro").
- No genera texto ni soporta tool calling, agentes, vision, audio ni capacidades linguisticas propias: es un artefacto de analisis.
- Uso programatico desde Python: `torch.load` sobre el `.pt` y combinacion con `final_norm` y `lm_head` del modelo base.

## Casos de uso

- Analisis de circuitos y representaciones latentes: aplicar `J[l]` a las activaciones capturadas por capa de Qwen3.8-Flash-Next y observar el ranking de tokens "previstos", permitiendo localizar en que capa se forma una representacion intermedia antes de que el logit lens muestre algo legible.
- Investigacion en interpretabilidad mecanicista: comparar la trayectoria del J-lens frente al logit lens y frente a tecnicas de probing para validar hipotesis sobre representaciones verbalizables.
- Depuracion de alucinaciones: identificar si una respuesta incorrecta se "prepara" en capas intermedias y desaparece en las finales, o si nunca llega a formarse, para caracterizar el modo de fallo.
- Seguridad y alineacion de modelos: auditar que representaciones se activan antes de que el modelo produzca contenido sensible, como paso previo a tecnicas de steering o actuacion sobre el estado residual.
- Integracion en pipelines de observabilidad de inferencia: el formato Neuronpedia y la estructura `.pt` permiten encajar el lens en herramientas existentes de visualizacion de activaciones para monitorizar modelos en produccion.
- Docencia y divulgacion tecnica: el ejemplo documentado (prompt del pais con forma de bota → Italia → euro) sirve como demostracion reproducible de informacion latente legible en capas intermedias.
- Reproduccion y extension del metodo: reutilizar el codigo de ajuste (`xiayicheng3-code/Qwen3.8FlashNextJ-lens`, commit `443b4b0`) para ajustar lentes similares sobre otros modelos con residual multi-flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el lens no se ha evaluado con la evaluacion de lectura latente del articulo de referencia (por ejemplo pass@10 o Recall@10 frente al logit lens).

Los unicos datos cuantitativos del ajuste son los siguientes:

| Metrica de ajuste | Valor |
|---|---|
| Prompts | 1.000 (WikiText-103) |
| Longitud de secuencia / `skip_first` | 128 tokens / 16 |
| Cambio relativo mediano (ultimos 100 prompts) | 3,7e-3 (maximo sobre las 49 capas) |
| Regla de parada temprana alcanzada | No (criterio: 10 prompts consecutivos < 0,002) |
| Valor atipico de jacobiano | Prompt 990: `max‖J‖/√d = 895` (tipico ~50) |
| Hardware y tiempo | 1x A100-SXM4-80GB, mediana 40 s/prompt, ~11,7 GPU-horas |

## Requisitos de hardware

- VRAM para cargar el lens: el fichero `.pt` (642 MB) y el `.safetensors` (3,2 GB) caben en cualquier GPU consumer de 4 GB o superior; el cuello de botella es el modelo base Qwen3.8-Flash-Next-FP8, no el lens.
- Modelo base: la model card documenta el ajuste con los expertos MoE en FP8 repartidos entre HBM y RAM fijada del host, ejecutandose en una A100-SXM4-80GB; en GPUs consumer sera necesario offload o uso de rama cuantizada.
- GPU recomendadas: A100-SXM4-80GB (hardware de referencia del ajuste), H100 para inferencia agregada del modelo base; el lens en si funciona en CPU.
- Inferencia del lens: puramente matricial (`[2560, 2560]` fp16), con coste despreciable frente a un forward pass del modelo base.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(..., weights_only=True)`) o con Hugging Face `huggingface_hub`; el `.pt` es compatible con el servidor de inferencia de Neuronpedia.
- Latencia y throughput del modelo base: no disponibles; el unico dato temporal publicado es el del ajuste (mediana de 40 s por prompt en A100-SXM4-80GB).

## Comparativa con modelos similares

No disponibles datos comparativos directos en la informacion proporcionada. La unica referencia en la model card es el lens de DeepSeek-V4-Flash en Neuronpedia, con el que comparte convencion de colapsado de flujos; no se aportan metricas para comparar.

| Artefacto | Modelo base | Capas cubiertas | Tamaño | Licencia | Evaluacion |
|---|---|---|---|---|---|
| `yicheng768617/qwen3.8-flash-next-jlens` | Qwen3.8-Flash-Next-FP8 (48 bloques) | 49 mapas (`-1..47`) | 642 MB (.pt) / 3,2 GB (safetensors) | qwen-community-1.0 | No publicada |
| Lens de DeepSeek-V4-Flash en Neuronpedia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sin evaluacion cuantitativa publicada de la calidad del lens (no hay pass@10 ni Recall@10 frente al logit lens).
- El ajuste no convergio segun la regla de parada temprana definida; el cambio relativo mediano final es de 3,7e-3 medido como maximo sobre las 49 capas, umbral estricto que dificulta la comparacion con otros lentes.
- Presencia de prompts con jacobianos anormalmente grandes (prompt 990, `max‖J‖/√d = 895` frente a ~50 tipico); aunque su impacto en la media es pequeno con 1.000 prompts, introduce varianza.
- El lens esta ajustado exclusivamente sobre WikiText-103 en ingles (parrafos >= 600 caracteres); no hay datos sobre comportamiento en otros dominios o idiomas, y los idiomas soportados figuran como no disponibles.
- Longitud de ajuste limitada a 128 tokens, por lo que las lecturas en ventanas mas largas no estan validadas.
- Depende estrictamente del modelo base `Qwen/Qwen3.8-Flash-Next-FP8` y de su convencion de 4 flujos residuales; el uso del `.pt` colapsado asume que se lee la media de los cuatro flujos y seria incorrecto para otro punto de lectura.
- Licencia `qwen-community-1.0` (heredada del modelo base, enlazada en la model card de Qwen): no es una licencia permisiva estandar; hay que revisar sus condiciones antes de cualquier uso comercial o redistribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad que haya validado los artefactos.
- Otros datos de la ficha (pipeline, idiomas del repo, parametros del modelo base) figuran como no disponibles en la metadata de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yicheng768617/qwen3.8-flash-next-jlens
- Carpeta de ficheros: https://huggingface.co/yicheng768617/qwen3.8-flash-next-jlens/tree/main/qwen3.8-flash-next/jlens/Salesforce-wikitext
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/LICENSE
- Perfil del autor del ajuste: https://huggingface.co/YichengXia
- Articulo de referencia (Gurnee et al., 2026): https://transformer-circuits.pub/2026/workspace/index.html
- Codigo de referencia del metodo: https://github.com/anthropics/jacobian-lens
- Codigo de ajuste: https://github.com/xiayicheng3-code/Qwen3.8FlashNextJ-lens (commit `443b4b0`)
- Dataset: Salesforce/wikitext (split `wikitext-103-raw-v1`, `train`)
