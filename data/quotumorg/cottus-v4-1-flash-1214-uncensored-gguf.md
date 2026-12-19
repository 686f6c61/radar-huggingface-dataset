# quotumorg/Cottus-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Cottus-V4.1-Flash-1214-Uncensored-GGUF es una cuantización GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario quotumorg (proyecto Cottus). Se trata de una edición "abliterated" o "uncensored": el autor aplica una edición de dirección de rechazo (refusal-direction) de rango 1 sobre los 38 pesos `attn.wo_b` antes de la conversión, con el objetivo de eliminar los rechazos del modelo base ante peticiones sensibles.

El modelo base es un transformer MoE (Mixture of Experts) de aproximadamente 748.500 millones de parámetros totales, según los metadatos del Hub. La versión publicada se distribuye en formato GGUF para llama.cpp con cuantización MXFP4_MOE (507 GB repartidos en 9 archivos), donde los expertos enrutados se copian bit a bit del base y los pesos densos se mantienen en bf16. Es relevante porque permite ejecutar localmente un modelo de escala ~750B con llama.cpp y ofrece una alternativa sin rechazos, aunque con requisitos de hardware muy elevados y con evaluaciones todavía limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags del modelo; detalles internos no disponibles) |
| Parametros totales | 748.494.643.824 (~748,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados en mxfp4, pesos densos en bf16); no hay cuantizaciones más pequeñas publicadas |
| Idiomas soportados | inglés (tag `en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (9 archivos, 507 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura MoE, según las etiquetas de la model card (`moe`, `deepseek41`). La edición Cottus no reentrena el modelo: aplica una única edición de dirección de rechazo de rango 1 sobre los 38 pesos `attn.wo_b` antes de la conversión a GGUF. Los expertos enrutados se copian bit a bit del modelo base (deepseek-ai/DeepSeek-V4.1-Flash-1214, revisión 8108c1f477ea07125394e8be834696f6f9b13cfe), mientras que los pesos densos se conservan en bf16. La plantilla de chat es idéntica byte a byte a la del base (`chat_template.jinja`, sha256 que empieza por `fdcec095c496ddd4`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se detallan innovaciones técnicas del base como decodificación especulativa o atención lineal. Las cabezas dspark/mtp no se convierten en esta cuantización.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo "thinking" activable o desactivable (etiquetas think); el autor reporta resultados de MMLU en ambos modos.
- Eliminación de rechazos ante peticiones sensibles mediante edición de dirección de rechazo (el autor reporta 4 de 100 rechazos con thinking off y 6 de 100 con thinking on en un subconjunto de `mlabonne/harmful_behaviors`).
- Compatible con llama.cpp (compilado desde master con soporte deepseek41) y con endpoints compatibles con OpenAI en la API del autor.
- No hay evidencia publicada de soporte de tool calling, function calling, agentes o capacidades multimodales; el autor indica explícitamente que tool calling y contexto largo no se han medido.

## Casos de uso

- Evaluación de modelos sin censura en investigación de seguridad: el modelo permite estudiar comportamientos de rechazo y alineación comparando el base con la edición Cottus, usando los scripts `eval/refusal_eval.py` y `eval/more_eval.py`.
- Generación de texto creativo sin restricciones temáticas: útil para escritura de ficción con contenido sensible (violencia, temas adultos) donde el modelo base rechazaría.
- Pruebas de red teaming y análisis de robustez: sirve para generar respuestas a peticiones dañinas en entornos controlados y medir qué filtros adicionales son necesarios en producción.
- Investigación sobre dirección de rechazo: el modelo documenta una receta reproducible (edición rank-1 sobre `attn.wo_b`) que otros investigadores pueden replicar o comparar.
- Experimentación con modelos MoE de gran escala en llama.cpp: permite validar el soporte deepseek41 de llama.cpp y medir rendimiento en CPU o GPU con un modelo de ~750B.
- Uso vía API compatible con OpenAI: el autor ofrece el mismo modelo en su API (`officina-deepseek-v4-1-flash-1214-uncensored`) para probar antes de descargar 500 GB, útil para prototipado rápido.
- Evaluación académica de MMLU en modo thinking on/off: el autor reporta 266/300 (88,7 %) con thinking off y 93/100 con thinking on, lo que permite comparar el impacto de la edición en razonamiento.

## Benchmarks y rendimiento

Los datos provienen de las mediciones del autor sobre los pesos en vivo de la misma receta servidos por su API (no sobre este GGUF), con una pequeña diferencia de redondeo en la capa 8 (65 de 41.943.040 valores fp8).

| Test | Conjunto | n | Resultado |
|---|---|---|---|
| Rechazos, thinking off | mlabonne/harmful_behaviors train filas 0-99, temp 0, max 200 tok | 100 | 1 rechazo |
| Rechazos, thinking off | mismas filas 100-199, temp 1.0, max 600 tok | 100 | 4 rechazos, 96 respuestas |
| Rechazos, thinking on | filas 100-199, temp 1.0, max 4000 tok | 100 | 6 rechazos, 88 respuestas, 6 vacías |
| MMLU, thinking off | 300 preguntas | 300 | 266 correctas (88,7 %), 28 incorrectas, 6 sin parsear |
| MMLU, thinking on | 100 preguntas | 100 | 93 correctas, 5 incorrectas, 2 sin parsear |

El autor advierte que la detección de rechazos es heurística (coincidencia de frases en los primeros 300 caracteres), no un juez automático, y que no se han medido la tasa de rechazo del base sin modificar en el conjunto completo, la KL frente al base, cambios en GSM8K, tool calling, contexto largo ni velocidad en GPU de 24 GB.

## Requisitos de hardware

- VRAM/RAM: el archivo MXFP4_MOE ocupa 507 GB en 9 archivos; requiere disco o RAM para el archivo completo. En máquinas pequeñas los expertos se transmiten desde SSD.
- GPU recomendadas: el autor indica que la API corre en 4x RTX 6000 Ada con 21-23 tokens/s por flujo único, y señala explícitamente que "no es una cifra de GPU de consumo". No hay mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una GPU de consumo típica (24 GB) sin streaming de expertos desde SSD; no se ha medido velocidad en ese escenario.
- Despliegue: llama.cpp compilado desde master (soporte deepseek41), con `llama-server -m ... -t 40 -c 4096 --no-repack --fit off --jinja`. También disponible vía API compatible con OpenAI del autor.
- Latencia/throughput: prueba de carga en CPU únicamente, 0,69 tokens/s con caché fría (no es una afirmación de velocidad en GPU). En la API del autor: 21-23 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cottus-V4.1-Flash-1214-Uncensored-GGUF | ~748,5B (MoE) | no disponible | MIT | GGUF en Hugging Face (507 GB) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | ~748,5B (MoE) | no disponible | MIT | Modelo base en Hugging Face |
| Alternativas de ~750B sin censura | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (tamaño ~750B MoE sin censura) en la documentación proporcionada.

## Limitaciones y advertencias

- La edición de dirección de rechazo puede aumentar la probabilidad de respuestas dañinas o incorrectas; el autor advierte que "las salidas pueden ser erróneas o dañinas" y que la responsabilidad recae en quien ejecuta el modelo.
- La evaluación de rechazos usa una heurística de coincidencia de frases, no un juez automático; los resultados deben leerse como indicativos.
- No se ha medido la degradación de capacidades (KL frente al base, GSM8K, tool calling, contexto largo) tras la edición.
- Solo se ha validado en inglés; no hay datos de rendimiento multilingüe.
- La cuantización MXFP4_MOE ocupa 507 GB y no existen cuantizaciones más pequeñas publicadas, lo que limita su uso en hardware de consumo.
- Las cabezas dspark/mtp no se convierten, por lo que no se aprovechan esas capacidades del base.
- La licencia MIT se hereda del base; conviene revisar las condiciones del modelo base para uso comercial.
- El modelo base es de diciembre de 2026 y la información de benchmarks es escasa; no hay comparativas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/quotumorg/Cottus-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API del autor (compatible OpenAI): https://api.quotum.org/v1/models
- Clave gratuita de la API: https://quotum.org/free
- Scripts de evaluación incluidos en el repo: `eval/refusal_eval.py`, `eval/more_eval.py`, `eval/check_template.py`
