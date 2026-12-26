# wessal22/iliacode-lora-iliacode

## Resumen

`wessal22/iliacode-lora-iliacode` es un adaptador LoRA publicado en Hugging Face por el usuario `wessal22` sobre el modelo base `wessal22/iliacode-moteur-darija`. Se trata de un artefacto PEFT (library_name: peft) orientado a generación de texto, con pipeline `text-generation`, empaquetado en formato safetensors y con la etiqueta de región `region:us`. El identificador sugiere un proyecto de procesamiento de lengua darija (árabe marroquí), aunque la model card no lo confirma explícitamente.

La relevancia de esta ficha es, sobre todo, documental: la model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como `[More Information Needed]`. No hay datos públicos sobre arquitectura del modelo base, número de parámetros, contexto, idiomas o licencia. El repositorio figura con 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que indica que los pesos del adaptador no están subidos o son de tamaño despreciable.

Por tanto, esta ficha describe lo que se puede verificar (metadatos, tipo de artefacto y relación con el modelo base) y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado. Cualquier evaluación de calidad o rendimiento queda pendiente de que el autor complete la documentación y los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA/PEFT sobre `wessal22/iliacode-moteur-darija`; arquitectura del modelo base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo usa safetensors; no se publican variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | no disponible (el nombre del proyecto sugiere darija, sin confirmación en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Librería | peft |
| Pipeline | text-generation |
| Tamaño del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-25 |
| Última actualización | 2026-12-25 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado con PEFT 0.22.0, según la sección de versiones de framework de la model card. La técnica LoRA congela los pesos del modelo base e inserta matrices de bajo rango en capas seleccionadas, de modo que el entrenamiento y la distribución del adaptador requieren una fracción mínima del almacenamiento del modelo completo. Esto encaja con el tamaño de 0.0 GB del repositorio.

No obstante, no se publica ningún detalle sobre la arquitectura del modelo base `wessal22/iliacode-moteur-darija` (tipo de transformer, número de capas, dimensión oculta, mecanismo de atención), ni sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, el uso de RLHF/DPO o los hiperparámetros del ajuste LoRA (rango, alpha, capas objetivo, tasa de aprendizaje, precisión). La model card incluye los apartados de *Training Data*, *Training Procedure* y *Training Hyperparameters*, pero todos aparecen con `[More Information Needed]`. La única referencia técnica enlazada es el artículo de Lacoste et al. (2019) sobre estimación de emisiones, incluido en la plantilla por defecto y no específico de este modelo.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base (pipeline `text-generation`), sin detalles de calidad ni de dominio.
- No hay evidencia publicada de soporte de tool calling o function calling.
- No hay evidencia publicada de capacidades de agente ni de razonamiento multi-paso.
- No hay evidencia publicada de capacidades multilingües; el nombre del proyecto apunta a darija, pero no está documentado.
- No hay evidencia de modo de razonamiento extendido (etiquetas think), visión, audio ni otras modalidades.
- La única capacidad verificable es la de servir como adaptador PEFT cargable con `transformers` y `peft` junto al modelo base.

## Casos de uso

- Evaluación interna de adaptadores LoRA: un equipo puede cargar el adaptador con `PeftModel.from_pretrained` y comparar su salida con la del modelo base para medir el efecto del ajuste, siempre que los pesos estén disponibles y se conozca la licencia.
- Experimentación con procesamiento de darija: si el modelo base y el adaptador cubren efectivamente darija, podrían usarse en prototipos de normalización de texto, transliteración o generación de respuestas en árabe marroquí, previa validación empírica.
- Investigación sobre ajuste eficiente: el artefacto sirve como ejemplo reproducible de un flujo PEFT 0.22.0 sobre un modelo comunitario, útil para estudiar rangos y configuraciones de LoRA.
- Integración en pipelines de `transformers`: al ser un adaptador PEFT estándar, puede incorporarse a un pipeline de generación de texto con la librería `peft` y el modelo base.
- Auditoría de publicación de modelos: permite ilustrar el problema de publicar adaptadores sin model card ni licencia, como caso de estudio de reproducibilidad.
- No es recomendable para uso en producción hasta que existan pesos verificables, licencia clara y resultados de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye la sección *Evaluation* con los campos de datos de prueba, factores, métricas y resultados, pero todos aparecen como `[More Information Needed]`. No hay cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM para el adaptador: no disponible. El repo pesa 0.0 GB, por lo que no se puede estimar la huella del propio adaptador.
- VRAM para inferencia: depende íntegramente del modelo base `wessal22/iliacode-moteur-darija`, cuyo tamaño se desconoce.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no se puede determinar sin conocer el tamaño del modelo base.
- Opciones de despliegue: carga estándar con `peft` + `transformers`; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF no sería directo en llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wessal22/iliacode-lora-iliacode | Adaptador LoRA/PEFT sobre modelo comunitario | no disponible | no disponible | no disponible | Repo vacío (0.0 GB, 0 descargas) |
| Otros adaptadores LoRA comunitarios en HF | LoRA/PEFT | variables | variables | variables | Habitualmente con model card y pesos |
| Modelos darija abiertos (p. ej. adaptaciones de modelos multilingües) | Modelo completo o fine-tune | no disponible | no disponible | variables | no disponible |

No disponible una comparativa cuantitativa fiable: no hay datos de arquitectura, tamaño ni evaluación de este artefacto ni del modelo base, y no se ha proporcionado información sobre alternativas concretas en la búsqueda.

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin rellenar: no documenta propósito, datos de entrenamiento, limitaciones ni uso fuera de alcance.
- El repositorio tiene un tamaño de 0.0 GB, por lo que es posible que los pesos del adaptador no estén realmente subidos; no se puede confirmar que el artefacto sea utilizable tal cual.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin aclaración del autor y de la licencia del modelo base.
- Idiomas no confirmados: la referencia a darija proviene solo del nombre del identificador.
- Riesgo de alucinación y sesgos: no evaluables sin datos, pero aplicables los del modelo base, que también carece de documentación.
- Sin resultados de benchmark ni evaluación independiente: no hay evidencia de calidad.
- Dependencia fuerte de un segundo repositorio (`wessal22/iliacode-moteur-darija`) también sin documentación pública verificada en la información disponible.
- No apto para producción en su estado actual por falta de pesos verificables, licencia y evaluación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wessal22/iliacode-lora-iliacode
- Modelo base declarado: https://huggingface.co/wessal22/iliacode-moteur-darija
- Paper referenciado en la model card (estimación de emisiones): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact#compute
- Repositorio de PEFT: https://github.com/huggingface/peft
