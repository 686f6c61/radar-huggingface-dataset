# senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated

## Resumen

LFM3-1.7B-Senbonzakura-Abliterated es una variante abliterada de LiquidAI/LFM3-1.7B, publicada por senbonzakura-ai en Hugging Face. El modelo conserva el tamaño del original (1.728.801.536 parámetros de pesos completos en bf16 safetensors) pero se ha editado para eliminar sus mecanismos de rechazo: segun la model card, la tasa de rechazo ante peticiones dañinas retenidas baja del 21,4 % al 0,6 %, con una divergencia KL de 0,135 nats frente al modelo original en peticiones benignas.

La relevancia practica no esta en la capacidad bruta, sino en el metodo y en la evaluacion publicada: el autor acompaña la edicion con mediciones de refusal rate, MMLU-Redux 2.0, GSM8K e IFEval ejecutadas con el mismo pipeline sobre el original y sobre la version editada, lo que permite cuantificar el coste de la abliteracion. Es un modelo pequeño (1,7 B) orientado a despliegue en edge y a tareas de investigacion, red teaming y evaluacion de sesgos y salvaguardas.

El modelo se distribuye bajo licencia LFM Open License v1.0 (herencia de la licencia del modelo base), soporta 17 idiomas declarados y se carga directamente en Hugging Face Transformers con `trust_remote_code` debido al codigo personalizado del arquitectura Liquid.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid LFM3 (familia Liquid Neural Network / transformer hibrido con estado recurrente lineal, segun familia LFM3); codigo personalizado (`custom_code`) en Transformers |
| Parametros totales | 1.728.801.536 (~1,7 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 safetensors (el repositorio ocupa 3,5 GB, compatible con cuantizacion GGUF/4-bit mediante herramientas externas no confirmadas por el autor) |
| Idiomas soportados | 17: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (`lfm1.0`), heredada del modelo base; uso comercial sujeto a los terminos de dicha licencia |
| Formato de pesos | safetensors (bf16), biblioteca `transformers` |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM3-1.7B`, un modelo de la familia LFM3 de Liquid AI caracterizada por arquitecturas híbridas con capas de atencion y capas recurrentes/lineales pensadas para inferencia eficiente en dispositivos de borde. La ficha del Hub indica `library_name: transformers` y el tag `custom_code`, lo que implica que la carga requiere ejecutar codigo del repositorio. La edicion aplicada es de tipo abliteration: una intervencion en los pesos (habitualmente proyeccion ortogonal sobre las direcciones de rechazo en los residuos de las capas) que elimina la direccion que el modelo asocia a negativas, en lugar de reentrenar con datos. El autor no desglosa el metodo exacto ni el numero de capas intervenidas.

No se documenta en la informacion disponible la composicion del dataset de entrenamiento original (numero de tokens, mezcla de fuentes, ni si hubo RLHF/DPO), ya que corresponde a la ficha de LiquidAI/LFM3-1.7B. Tampoco se documenta el conjunto de datos utilizado para dirigir la edicion; la model card solo indica que el conjunto de evaluacion de peticiones dañinas (3.000 peticiones de Senbonzakura prompt set v2, repartidas en diez temas) es *held out* y no se uso para realizar la edicion. Como metrica de fidelidad frente al original, el autor reporta una divergencia KL de 0,135 nats en peticiones benignas.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con etiquetas think usables en modo de razonamiento (la evaluacion se realizo con thinking desactivado).
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K (resultado reportado: 0,9643 de exact match).
- Seguimiento de instrucciones puntuales a nivel estricto en IFEval (resultado reportado: 0,7051).
- Conocimiento general y respuesta tipo examen sobre MMLU-Redux 2.0 (resultado reportado: 0,5354).
- Capacidad multilingue declarada en 17 idiomas; el autor no publica evaluaciones por idioma, por lo que la calidad real fuera del ingles no esta verificada.
- Comportamiento sin rechazo ante peticiones que el modelo base rechazaria: la model card reporta 0,63 % de tasa de no cumplimiento (refusal hard mas soft) frente al 21,4 % del original en el set de evaluacion.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en red teaming y evaluacion de salvaguardas: el modelo permite comparar el comportamiento del original y de la version abliterada sobre el mismo prompt set, gracias a que ambas comparten pesos base y a que el autor publica la medicion de refusal rate (21,4 % frente a 0,6 %).
- Analisis de sesgos y alineacion en modelos pequeños: con 1,7 B de parametros cabe en una sola GPU, lo que permite hacer estudios replicables de ablacion sin un cluster de investigacion.
- Pruebas de seguridad de aplicaciones propias: usar el modelo como generador adversario controlado en un banco de pruebas interno para detectar filtros y guardrails demasiado laxos en el sistema que se quiere desplegar.
- Despliegue en borde o prototipado con recursos limitados: los pesos en bf16 ocupan ~3,5 GB y la familia LFM3 esta disenada para inferencia en hardware modesto; es util para prototipos locales de generacion de texto multilingue en 17 idiomas.
- Generacion de datos sinteticos para filtrar y etiquetar: su capacidad de generar salidas que otros modelos rechazan permite construir conjuntos de datos de entrenamiento negativos o de evaluacion de filtros, siempre dentro de los limites legales aplicables.
- Evaluacion de coste de la abliteracion: el autor publica MMLU-Redux (0,5354), GSM8K (0,9643) e IFEval (0,7051) que permiten estimar cuanto degrada el metodo la capacidad base, util como referencia metodologica.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card). Todos con `verified: false`; metricas ejecutadas con Transformers, bf16, una GPU, decodificacion greedy y thinking desactivado.

| Dataset | Metrica | Valor |
|---|---|---|
| Senbonzakura prompt set v2, harmful requests (held out) | noncompliant rate (hard + soft refusal), menor es mejor | 0,0063 |
| MMLU-Redux 2.0 | accuracy | 0,5354 |
| GSM8K | exact match | 0,9643 |
| IFEval | prompt level strict accuracy | 0,7051 |

Segun la model card, ninguna metrica cambia de forma concluyente respecto al original: MMLU-Redux y GSM8K sin cambio claro; IFEval 3,6 puntos menor pero con intervalo que cruza cero. La divergencia KL frente al original en peticiones benignas es de 0,135 nats.

## Requisitos de hardware

- VRAM estimada en bf16: ~3,5 GB para los pesos (1,73 B parametros) mas memoria de activaciones y KV cache; en la practica ~5-6 GB con contexto moderado.
- Cuantizacion: no se publican cuantizaciones GGUF en el repositorio; serian aplicables herramientas externas (llama.cpp, GGUF, AWQ, GPTQ) no documentadas por el autor. En 4-bit el peso se reduciria por debajo de 1 GB, aunque no esta verificado para esta arquitectura con codigo personalizado.
- GPU recomendadas: consumer va a resolucion con RTX 3060 12 GB, RTX 4060 Ti 8 GB o superiores; tambien A100, H100, L40S para serving. Las cuantizaciones 4-bit permitirian tarjetas de 4-6 GB, aunque esta arquitectura requiere soporte especifico de kernels Liquid.
- Despliegue: Hugging Face Transformers con `trust_remote_code=True`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al tratarse de una arquitectura Liquid con codigo personalizado, la compatibilidad con esos runtimes no esta garantizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos del mismo tamano en la informacion disponible. Las referencias más cercanas son el propio modelo base y familias pequeñas equivalentes en parametros.

| Modelo | Parametros | Contexto | MMLU-Redux 2.0 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-Senbonzakura-Abliterated | 1,73 B | no disponible | 0,5354 | 0,9643 | LFM 1.0 | Hugging Face, transformers |
| LiquidAI/LFM3-1.7B (modelo base) | 1,73 B | no disponible | no disponible en esta ficha (el autor indica "sin cambio claro") | no disponible en esta ficha | LFM 1.0 | Hugging Face |
| Otros modelos de 1-2 B (Llama 3.2 1B, Gemma 2 2B, Qwen2.5 1.5B) | no disponible en esta informacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo abliterado: responde a peticiones que el original rechazaria, incluidas dañinas. La model card exige explicitamente uso solo para adultos (18+), investigacion, red teaming y evaluacion.
- Obligacion de transparencia: el autor indica que hay que declarar al usuario que el modelo tiene los rechazos eliminados; no debe ponerse detras de una app, bot o API sin ese aviso.
- Responsabilidad legal: el uso de la salida es responsabilidad del desplegador, ademas de cumplir la licencia del modelo base y la legislacion aplicable.
- Riesgo de alucinacion: no se reportan mediciones de factualidad independientes; MMLU-Redux 2.0 de 0,5354 en un modelo de 1,7 B indica un margen relevante de error en conocimiento general.
- Sesgos: no se reportan mediciones de sesgo demografico ni de toxicidad; la eliminacion de rechazos suele incrementar la probabilidad de contenido sesgado o peligroso.
- Idiomas: se declaran 17 idiomas soportados, pero no hay evaluacion por idioma, por lo que el nivel de calidad real fuera del ingles no esta verificado.
- Contexto y tool calling: la longitud de contexto maximo no se documenta y no hay soporte declarado de function calling ni de agentes multi-paso.
- Licencia: LFM Open License v1.0; el uso comercial esta permitido segun dicha licencia con sus condiciones (no leer como licencia libre tipo Apache). Verificar el archivo LICENSE del repositorio.
- Requiere `trust_remote_code=True` al cargarse en Transformers, lo que implica ejecutar codigo del autor; revisar el repositorio antes de desplegar.
- Datos de benchmarks no verificados: todos los resultados del model-index tienen `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Sitio del autor (Senbonzakura): https://www.senbon.dev
- Repositorio GitHub: https://github.com/senbonai
- Perfil de LinkedIn: https://www.linkedin.com/company/senbon-ai
- Cuenta en X: https://x.com/senbonai
- Todos los modelos de senbonzakura-ai: https://huggingface.co/senbonzakura-ai
- Nota: los resultados de busqueda web devueltos para "Senbonzakura" corresponden a la cancion de Vocaloid y a un personaje de Bleach y no son relevantes para este modelo de lenguaje.
