# Skskskd/peixoto-mini

## Resumen
`peixoto-mini` es un modelo de generacion de texto publicado en Hugging Face por el usuario Skskskd bajo el identificador `Skskskd/peixoto-mini`. Se distribuye en formato `safetensors` con codigo personalizado (`custom_code`) y es compatible con la libreria `transformers`, lo que indica que requiere cargar codigo propio del repositorio para su ejecucion. El recuento de parametros registrado en los metadatos del Hub es de 100.629.120 (aproximadamente 100,6 millones), lo que lo situa en la categoria de modelos pequenos.

La model card es la plantilla por defecto generada automaticamente por Hugging Face y no contiene informacion sustantiva: no se documentan el desarrollador real, el tipo de modelo, los idiomas, la licencia, los datos de entrenamiento ni los resultados de evaluacion. El repositorio ocupa 0,4 GB y no registra descargas ni "likes" en el momento de la consulta.

Su relevancia actual es limitada: se trata de un modelo sin documentacion tecnica verificable, por lo que cualquier evaluacion rigurosa exige inspeccionar directamente los pesos y el codigo del repositorio antes de considerarlo para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `custom_code`; requiere codigo propio del repositorio) |
| Parametros totales | 100.629.120 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; no se publican variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
No hay informacion disponible sobre la arquitectura. La etiqueta `custom_code` en el Hub implica que el modelo depende de codigo Python incluido en el propio repositorio (tipicamente un `modeling_*.py` y un `configuration_*.py`), por lo que no basta con una instalacion estandar de `transformers` para cargarlo. El numero de parametros (100,6 millones) es coherente con un transformer pequeno, pero no se confirma el tipo de bloque, el numero de capas, la dimension oculta ni el mecanismo de atencion.

Tampoco se dispone de datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, el regimen de precision (fp32, bf16, fp16) ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La unica referencia del repositorio es la cita generica a Lacoste et al. (2019) sobre estimacion de emisiones, que forma parte de la plantilla y no aporta informacion sobre el modelo.

## Capacidades
- Generacion de texto: es la unica capacidad declarada por el pipeline del Hub (`text-generation`).
- Razonamiento, codigo, matematicas y vision: no disponible; no hay evidencia documentada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declara ningun idioma.
- Modo "thinking" o etiquetas think: no disponible.
- Capacidades de audio o multimodalidad: no disponible.

## Casos de uso
- Prototipado de pipelines de generacion de texto: el modelo puede cargarse con `transformers` y usarse como punto de partida para validar infraestructura de inferencia (tokenizador, carga de pesos, generacion autoregresiva) en un entorno de desarrollo, dado su tamano reducido de 100,6 millones de parametros.
- Experimentacion academica con arquitecturas personalizadas: al incluir `custom_code`, sirve como ejemplo practico para estudiar como se registra y distribuye un modelo con codigo propio en el Hub, siempre que se audite antes el codigo del repositorio.
- Pruebas de cuantizacion y conversion de formatos: los pesos `safetensors` de 0,4 GB permiten ensayar conversiones a otros formatos y medir el impacto en calidad, aunque no se publican variantes cuantizadas oficiales.
- Evaluacion comparativa de modelos pequenos: puede incluirse en una bateria interna de pruebas junto a otros modelos de ~100 millones de parametros para calibrar metricas propias, siempre que se documente que carece de benchmarks publicados.
- Fine-tuning exploratorio en tareas acotadas: su tamano permite ajuste completo o con LoRA en una unica GPU de consumo, lo que lo hace viable para experimentos de dominio especifico una vez verificada la licencia.
- Docencia y formacion: util como ejemplo de model card incompleta para ensenar buenas practicas de documentacion y evaluacion de modelos en un curso o taller.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB solo para pesos (100,6 millones de parametros x 4 bytes), mas el estado de la cache KV y el overhead del runtime; en fp16/bf16 bajaría a unos 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente en la practica; no se requieren aceleradores de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via natural dado el uso de `custom_code`; vLLM, llama.cpp, Ollama y TGI no estan confirmados porque no se publican pesos GGUF ni configuraciones de servidor.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Skskskd/peixoto-mini` | 100.629.120 | no disponible | no disponible | Hugging Face, `custom_code` |
| GPT-2 (124M) | 124 millones | 1.024 tokens | MIT (segun publicacion de OpenAI) | Hugging Face, `transformers` estandar |
| DistilGPT-2 | 82 millones | 1.024 tokens | MIT (segun publicacion de OpenAI) | Hugging Face, `transformers` estandar |
| SmolLM-135M | 135 millones | 2.048 tokens | Apache 2.0 | Hugging Face, `transformers` estandar |

La comparativa se ofrece a titulo orientativo por similitud de escala; no hay datos de rendimiento de `peixoto-mini` que permitan una comparacion cuantitativa. Los tres modelos de referencia tienen arquitectura, licencia y contexto documentados, mientras que `peixoto-mini` no publica ninguno de esos datos.

## Limitaciones y advertencias
- Ausencia total de documentacion: la model card es la plantilla por defecto, sin desarrollador, idiomas, licencia ni descripcion de uso.
- Licencia no disponible: no se puede asumir permiso de uso comercial; hay que contactar con el autor o inspeccionar el repositorio antes de cualquier despliegue.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni evaluaciones publicadas, no existe evidencia de calidad en ninguna tarea.
- Dependencia de `custom_code`: cargar el modelo exige ejecutar codigo del repositorio (`trust_remote_code=True`), lo que introduce un riesgo de seguridad que debe auditarse antes de usarlo.
- Idiomas y contexto desconocidos: no se puede planificar su uso en castellano ni en conversaciones de contexto largo sin verificar experimentalmente el tokenizador y la ventana efectiva.
- Sin cuantizaciones oficiales: no hay variantes GGUF ni cuantizadas publicadas, por lo que el despliegue en entornos ligeros requeriria conversion propia.
- Sin comunidad ni soporte: 0 descargas y 0 "likes" en el momento de la consulta, sin issues ni mantenimiento conocido.
- Fecha de creacion atipica (2026-12-31 en los metadatos): conviene verificar la integridad del repositorio y la autenticidad de los pesos antes de su uso.

## Enlaces
- Hugging Face: https://huggingface.co/Skskskd/peixoto-mini
- Referencia generica citada en la plantilla de la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la plantilla: https://mlco2.github.io/impact#compute
