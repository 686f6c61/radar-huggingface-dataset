# sri891/rockeysreee

## Resumen

`sri891/rockeysreee` es un modelo de la familia SmolVLM2, obtenido mediante ajuste fino con QLoRA sobre `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`, un modelo multimodal compacto de aproximadamente 500 millones de parámetros orientado a instrucciones con soporte de vídeo. Lo publica el usuario `sri891` bajo el sello "Rockey" y la licencia Apache 2.0.

En el momento de la consulta el repositorio está en estado de staging: la model card indica que el entrenamiento con GPU está despachado y pendiente de completarse, y que los pesos `.safetensors` definitivos sustituirán automáticamente a la tarjeta provisional. El ajuste se realizó con QLoRA (rango 16, alpha 32, cuantización 4-bit NF4) durante 3 épocas sobre un conjunto de datos propio de 40 filas (`kaveri_kirana_items_train_40.jsonl`), con un cribado de PII según el marco DPDP indio.

Su relevancia es limitada pero concreta: sirve como ejemplo de pipeline BYOC (bring your own compute) de bajo coste sobre GPU T4 de Kaggle, y como caso de ajuste fino multimodal sobre un modelo de 500M apto para entornos con recursos muy restringidos. No obstante, al tratarse de un repositorio en staging con 0 descargas y 0 likes, no debe considerarse un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: SmolVLM2-500M-Video-Instruct) |
| Parámetros totales | Aproximadamente 500M (según el nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QLoRA 4-bit NF4 durante el entrenamiento; inferencia en float16 según el ejemplo de la model card |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos completos tras finalizar el entrenamiento); se menciona además un `Modelfile` para Ollama |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la información disponible. El modelo hereda la arquitectura de `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`, un modelo multimodal de la familia SmolVLM2 de Hugging Face, diseñado para instrucciones sobre imagen y vídeo con un tamaño de aproximadamente 500 millones de parámetros. La model card no especifica el tipo de transformer, la longitud de contexto ni los detalles del codificador visual.

El ajuste fino se realizó con QLoRA (rango 16, alpha 32, cuantización 4-bit NF4) durante 3 épocas sobre un dataset propio de 40 filas (`kaveri_kirana_items_train_40.jsonl`), con cribado de PII mediante Verhoeff de 12 dígitos y 0 tokens redactados. El entrenamiento se despachó sobre GPU T4 spot de Kaggle mediante un motor BYOC propio ("Kaveri Crash-Immune BYOC Engine"). No se documenta el número de tokens de entrenamiento, la composición del dataset más allá del nombre del fichero, ni si hubo RLHF o DPO. La model card incluye un certificado de defensa y una firma ("BLA Counter-REA signature") sin explicación técnica de su función.

## Capacidades

- Generación de texto conversacional (pipeline declarado: `text-generation`).
- Capacidades multimodales heredadas del modelo base SmolVLM2-500M-Video-Instruct: comprensión de imagen y vídeo según la denominación del modelo base, aunque la model card no detalla las tareas concretas soportadas tras el ajuste.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think.
- Capacidades multilingües: no disponibles.
- No se documenta soporte de audio.

## Casos de uso

- Clasificación o etiquetado de catálogo de productos de tienda de proximidad (kirana): el nombre del dataset (`kaveri_kirana_items_train_40.jsonl`) sugiere un ajuste orientado a artículos de comercio minorista indio; el modelo podría usarse para generar descripciones o respuestas sobre esos ítems, aunque con solo 40 filas de entrenamiento el alcance es muy limitado.
- Prototipado de asistentes multimodales en entornos de recursos reducidos: al partir de un modelo de aproximadamente 500M, puede ejecutarse en GPU de consumo para validar flujos de conversación con imagen o vídeo antes de escalar a modelos mayores.
- Experimentación con pipelines BYOC de bajo coste: el repositorio incluye `train_byoc.py` y un `Modelfile`, lo que permite reproducir el ajuste QLoRA en una T4 de Kaggle y desplegar el resultado en Ollama para pruebas locales.
- Investigación sobre privacidad y anonimización de datos: el pipeline incorpora cribado de PII con Verhoeff y un informe de filtrado (`dataset_filter_report.json`), útil como referencia metodológica para ajustes finos con datos sujetos a normativa DPDP.
- Evaluación de modelos en staging: el repositorio sirve como caso de estudio de un flujo automatizado de publicación de pesos tras completar el entrenamiento, relevante para equipos que diseñan pipelines MLOps.
- Generación de respuestas conversacionales de dominio acotado: para preguntas frecuentes sobre un conjunto reducido de ítems, un modelo de 500M ajustado con QLoRA puede ofrecer latencia baja en hardware modesto, siempre que se valide su calidad antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (aproximadamente 500M parámetros), en float16 rondaría 1-2 GB de pesos, más overhead de activaciones y del codificador visual, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una T4 de Kaggle (16 GB de VRAM).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, aunque no se confirma en la documentación.
- Opciones de despliegue: `transformers` (ejemplo con `AutoModelForCausalLM` y `AutoTokenizer` en float16 con `device_map="auto"`), y Ollama mediante el `Modelfile` incluido en el repositorio. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `sri891/rockeysreee` | Aproximadamente 500M (base SmolVLM2) | No disponible | Apache 2.0 | Staging, 0 descargas |
| `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` | Aproximadamente 500M | No disponible en esta ficha | Apache 2.0 (según el modelo base) | Modelo base oficial de Hugging Face |
| `HuggingFaceTB/SmolVLM2-256M-Video-Instruct` | Aproximadamente 256M | No disponible en esta ficha | No disponible en esta ficha | Variante más pequeña de la familia SmolVLM2 |

La comparativa se limita a variantes de la misma familia, ya que la información disponible no permite contrastar con modelos de otras organizaciones. El modelo analizado es un ajuste fino del primero de la tabla, por lo que su rendimiento no puede ser superior al del base en capacidades generales y depende por completo de la calidad del dataset de 40 filas.

## Limitaciones y advertencias

- El repositorio está en estado de staging: la model card advierte de que los pesos definitivos aún no se han subido y que el entrenamiento con GPU estaba pendiente. No debe usarse en producción hasta verificar que los `.safetensors` finales existen y son válidos.
- Dataset de entrenamiento extremadamente pequeño (40 filas): alto riesgo de sobreajuste y de generalización pobre fuera del dominio de los datos.
- Riesgo de alucinación: inherente a modelos de 500M parámetros y acentuado por el ajuste fino con tan pocos ejemplos.
- Sesgos conocidos: no documentados; el dataset de origen ("kirana items") sugiere un sesgo hacia el dominio del comercio minorista indio.
- Idiomas soportados no disponibles: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos de los del modelo base.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también la licencia y las condiciones del modelo base SmolVLM2-500M-Video-Instruct antes de desplegar.
- La model card incluye referencias a certificados y firmas ("BLA Counter-REA signature", "trust_certificate.json") sin explicación técnica verificable; no deben interpretarse como garantías de seguridad.
- El ejemplo de código de la model card usa `AutoModelForCausalLM`, mientras que el modelo base es multimodal; conviene verificar la clase correcta antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sri891/rockeysreee
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
