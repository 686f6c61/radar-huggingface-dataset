# vanshnawander/LLaDA-8B-Base-LLMSurgeon-40-LoRA

## Resumen

LLaDA-8B-Base-LLMSurgeon-40-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el checkpoint podado LLaDA-8B-Base-LLMSurgeon-40. El adaptador se ha entrenado de forma secuencial sobre los splits de WikiText-2 y C4, y después se ha fusionado en el checkpoint de LLM Surgeon, enmascarando los factores LoRA para que las filas y columnas podadas queden exactamente a cero, tal como hace el LoRA propio de LLM Surgeon.

El modelo pertenece a la familia LLaDA (Large Language Diffusion Models), una arquitectura de difusión para generación de texto que se aparta del paradigma autorregresivo habitual. La ficha se centra en un artefacto experimental de poda más ajuste fino, orientado a investigadores que estudian compresión de modelos de difusión y no a despliegues de producción.

La relevancia actual es limitada: se trata de un repositorio recién creado (28 de diciembre de 2026), sin descargas ni interacciones registradas, sin licencia declarada y con los benchmarks publicados por separado. El tamaño del repositorio es de 16,2 GB e incluye el adaptador final fusionado más los adaptadores intermedios bajo el directorio `adapters/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión para texto (LLaDA) sobre transformer; adaptador LoRA con enmascarado de filas/columnas podadas |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se debe inferir del tamaño de los pesos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de LLaDA-8B-Base, un modelo de difusión de texto. Sobre el checkpoint podado con LLM Surgeon (`vanshnawander/LLaDA-8B-Base-LLMSurgeon-40`) se ha entrenado un adaptador LoRA de forma secuencial: primero sobre el split de entrenamiento de WikiText-2 y después sobre C4. El adaptador final se fusionó en el checkpoint y los factores LoRA se enmascararon para preservar exactamente a cero las filas y columnas eliminadas por la poda, evitando así reintroducir pesos en las estructuras podadas.

Los ajustes de entrenamiento y las revisiones del código fuente quedan registrados en `finetune_manifest.json`, y los adaptadores intermedios y finales se almacenan bajo `adapters/`. La model card indica que la verificación de recarga y de la pasada forward se completó correctamente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto mediante muestreo por difusión (denoising iterativo), no autorregresivo.
- Ajuste fino secuencial sobre datos de WikiText-2 y C4 para evaluar el impacto de la poda en modelos de difusión.
- Carga mediante `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o modo de pensamiento: no documentadas en la información disponible.
- Capacidad multilingüe: no documentada.

## Casos de uso

- Investigación en compresión de modelos de difusión: evaluar si el ajuste fino con LoRA recupera calidad tras una poda con LLM Surgeon en un modelo LLaDA, comparando puntuaciones de WikiText-2 y C4 frente al modelo base sin podar.
- Reproducción de experimentos de poda más LoRA: el manifiesto `finetune_manifest.json` y los adaptadores intermedios en `adapters/` permiten reproducir la secuencia WikiText-2 → C4 y verificar el enmascarado de factores.
- Estudio de la interacción entre pruning y adaptadores LoRA: comprobar si el enmascarado estricto de filas y columnas podadas evita reintroducir capacidad eliminada durante el ajuste.
- Base para ajustes posteriores en tareas concretas: al cargarse con `trust_remote_code=True`, puede servir como punto de partida para experimentos adicionales de fine-tuning en entornos de investigación.
- Evaluación de huella de memoria frente al modelo original: el checkpoint podado puede medirse para cuantificar la reducción de memoria en GPUs de laboratorio, aunque el tamaño exacto no está verificado en esta ficha.
- Análisis de estabilidad de la generación por difusión tras poda: estudiar la calidad de las muestras denoised en distintos pasos de difusión en comparación con LLaDA-8B-Base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de benchmarks se publican por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros del checkpoint podado no está verificado, por lo que no se debe inferir la VRAM a partir del tamaño de los pesos (16,2 GB en el repositorio).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no evaluada en la información disponible.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el carácter de difusión del modelo y el uso de código personalizado hacen incierta la compatibilidad con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Estado |
|---|---|---|---|---|
| vanshnawander/LLaDA-8B-Base-LLMSurgeon-40-LoRA | Difusión (LLaDA) con LoRA fusionada y enmascarada | No disponible | No disponible | Publicado el 2026-12-28, 0 descargas |
| vanshnawander/LLaDA-8B-Base-LLMSurgeon-40 | Difusión (LLaDA) podada con LLM Surgeon | No disponible | No disponible | Modelo base del adaptador |
| LLaDA-8B-Base | Difusión (LLaDA) original | No disponible en esta ficha | No disponible en esta ficha | Familia de referencia |
| LLM Surgeon (método) | Framework de poda estructural con LoRA propio | No aplica | No disponible en esta ficha | Método, no modelo |

No se dispone de datos de rendimiento comparados en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica el uso permitido, incluido el uso comercial; debe revisarse antes de cualquier despliegue.
- Idiomas soportados no declarados.
- Benchmarks no incluidos en la ficha; las puntuaciones se publican por separado.
- Repositorio experimental y recién creado, con 0 descargas y 0 likes; no hay evidencia pública de uso en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de cargar el modelo.
- Al tratarse de un checkpoint podado con adaptador fusionado, puede presentar degradación de calidad frente al LLaDA-8B-Base original; no hay datos para cuantificarla en esta ficha.
- El recuento de parámetros no está verificado, por lo que las estimaciones de memoria y latencia no son fiables a partir de esta ficha.
- El modelo genera texto por muestreo difusivo; la latencia y el comportamiento de generación difieren de los modelos autorregresivos, lo que puede afectar a integraciones existentes.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-40-LoRA
- Modelo base: https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-40 (referenciado en la ficha; enlace construido a partir del campo `base_model`)
- Repositorio del adaptador intermedio: directorio `adapters/` dentro del repositorio de Hugging Face
- Manifiesto de ajuste: `finetune_manifest.json` dentro del repositorio de Hugging Face
