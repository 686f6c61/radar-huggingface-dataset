# rdg0409/ideogram-4.6-dev-skin-texture-lora

## Resumen

`rdg0409/ideogram-4.6-dev-skin-texture-lora` es un LoRA de fotorrealismo y textura de piel entrenado sobre el checkpoint base `ideogram-ai/ideogram-4.6-dev`, un modelo de generacion de imagen de 12 pasos destilado. El adaptador corrige el sesgo por defecto del modelo base hacia pieles excesivamente lisas, cerosas o con aspecto plastico, restaurando microtextura epidermica realista (poros, lineas finas, pecas y brillo natural) sin sacrificar la adherencia al prompt ni la consistencia facial.

El LoRA se activa mediante la palabra clave `skntxtr` y esta pensado para retratos y composiciones fotograficas con personas, incluyendo pieles oscuras y maduras. El repositorio ocupa 0,2 GB y fue creado el 14 de diciembre de 2026 por el usuario `rdg0409`, con cero descargas y cero likes en el momento de la consulta. Su relevancia radica en resolver un problema concreto y muy documentado en modelos de difusion destilados: la perdida de detalle organico en la piel por la compresion de pasos de muestreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de imagen destilado de 12 pasos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | other |
| Formato de pesos | no disponible (tamano del repo: 0,2 GB) |

Datos adicionales del repositorio: modelo base `ideogram-ai/ideogram-4.6-dev`, herramienta de entrenamiento `ai-toolkit`, palabra de activacion `skntxtr`.

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA acoplado a un modelo de difusion de imagen de la familia Ideogram 4.6 Dev, caracterizado por una arquitectura destilada de 12 pasos de muestreo con muestreador `FlowMatch`. El LoRA fue entrenado con `ai-toolkit` sobre un dataset compuesto principalmente por primeros planos faciales, segun indica la propia model card. No se especifican el rango del LoRA, el numero de imagenes de entrenamiento, la tasa de aprendizaje ni el numero de pasos.

La innovacion tecnica declarada por el autor es un escalado de densidad de textura sensible a la distancia: el adaptador ajusta automaticamente la densidad de microtextura en planos medios, tres cuartos y cuerpo entero, evitando imponer poros sobredimensionados en rostros pequenos dentro del encuadre. Tambien se menciona un mejor comportamiento en brillos especulares sobre piel oscura y en arrugas y manchas de edad en sujetos mayores, y una mezcla mas natural de multiples sujetos bajo iluminacion ambiental compartida. No se documenta el uso de RLHF, DPO ni tecnicas de preferencia, algo esperable en un adaptador de imagen.

## Capacidades

- Generacion de imagen fotorrealista de retratos y escenas con personas, activada con la palabra clave `skntxtr`.
- Restauracion de microtextura de piel: poros, lineas finas, pecas, rojeces sutiles y variaciones tonales organicas.
- Eliminacion del aspecto plastico o ceroso propio del modelo base destilado.
- Mejora de brillos especulares en piel oscura y de la reproduccion de arrugas y manchas de edad en sujetos maduros.
- Escalado de textura segun la distancia del sujeto (primer plano, tres cuartos, cuerpo entero).
- Consistencia de multiples sujetos bajo iluminacion compartida (luz de dia nublado, hora dorada, tungsteno interior, flash directo).
- Compatibilidad con pipelines de imagen a imagen y edicion, con la recomendacion de fijar `snapback=False`.
- No es un modelo de texto, codigo, tool calling ni agentes: sus capacidades se limitan a generacion y edicion de imagen.

## Casos de uso

- Retratos de estudio para fotografia comercial: el LoRA se aplica con peso 0,75-0,80 en primeros planos y 12 pasos de muestreo para obtener piel con poros y lineas finas creibles en lugar del acabado airbrushed del modelo base, util en catalogos de maquillaje o campanas de cuidado facial.
- Generacion de imagenes para publicidad de productos dermatologicos: la microtextura realista y la ausencia de artefactos de rejilla permiten ilustrar piel con pecas, rojeces o lineas de expresion sin recurrir a retoque manual posterior.
- Simulacion de casting y previsualizacion de rodajes: planos medios y tres cuartos con varios sujetos bajo luz ambiental compartida, con peso 0,60-0,65 para equilibrar la textura entre rostro y extremidades.
- Ilustracion editorial y documental: el adaptador mantiene la adherencia al prompt de Ideogram 4.6 en escenas con luz natural de ventana o taller, adecuado para piezas de reportaje que exigen piel no idealizada.
- Generacion de material para prototipado de videojuegos o cine: retratos de personajes con edades y tonos de piel diversos, aprovechando el mejor comportamiento en piel oscura y madura.
- Edicion y retoque asistido por imagen a imagen: aplicacion del LoRA sobre fotografias existentes con `snapback=False` para anadir textura de piel sutil sin revertir la imagen hacia el aspecto liso de entrada.
- Pruebas de concepto de pipelines de generacion de imagen en local: el adaptador de 0,2 GB se puede cargar sobre el checkpoint base en flujos de trabajo con `ai-toolkit` o ComfyUI para evaluar el efecto antes de entrenar adaptadores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparativas numericas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del checkpoint base `ideogram-ai/ideogram-4.6-dev`, cuyos requisitos no se detallan; el LoRA en si ocupa 0,2 GB.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la documentacion.
- Cabe en GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: el adaptador se entrena y gestiona con `ai-toolkit`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponible. El modelo base usa 12 pasos de muestreo con muestreador `FlowMatch`, lo que sugiere un coste de inferencia bajo en terminos de pasos, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas para este LoRA. Como referencia estructural, se compara con el propio modelo base y con la categoria generica de adaptadores de textura de piel:

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rdg0409/ideogram-4.6-dev-skin-texture-lora` | LoRA sobre Ideogram 4.6 Dev | no disponible (repo 0,2 GB) | no aplica | sin benchmarks publicados | other | Hugging Face, 0 descargas |
| `ideogram-ai/ideogram-4.6-dev` | Modelo base texto-a-imagen destilado de 12 pasos | no disponible | no aplica | no disponible en la informacion | no disponible | Hugging Face |
| Otros LoRA de textura de piel para modelos de difusion | Adaptadores LoRA | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Brecha de textura entre rostro y cuerpo: el dataset de entrenamiento se centro en primeros planos faciales, por lo que la microtextura es mas nitida en la cara que en cuello, hombros, brazos o rodillas en composiciones de tres cuartos o cuerpo entero. El autor recomienda bajar el peso a 0,60-0,65 para equilibrar.
- Restricciones heredadas del base destilado de 12 pasos: manos y dedos pequenos a distancia media y dientes ligeramente separados pueden aparecer borrosos o fusionados. Se recomienda usar expresiones con boca cerrada y poses relajadas de manos.
- Renderizado literal de equipo de estudio: mencionar accesorios fisicos como `softbox` en el prompt puede provocar que el modelo los dibuje dentro del encuadre; conviene describir la calidad de la luz en su lugar.
- Interaccion con palabras clave de belleza: terminos como `smooth skin`, `flawless`, `airbrushed` o `beauty lighting` contrarrestan el LoRA y reactivan el sesgo de piel lisa del modelo base.
- Licencia `other`: no se detallan los terminos concretos, por lo que el uso comercial requiere revisar la licencia del repositorio y la del modelo base antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas sobre sesgos demograficos ni sobre fidelidad anatomica; el modelo puede generar artefactos en manos, dientes o texturas en escenas complejas.
- Idioma: los ejemplos y la documentacion estan en ingles; no se especifica el soporte multilingue de prompts.
- Madurez del repositorio: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni formatos de pesos documentados, lo que limita la evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rdg0409/ideogram-4.6-dev-skin-texture-lora
- Modelo base: https://huggingface.co/ideogram-ai/ideogram-4.6-dev
- Herramienta de entrenamiento citada: `ai-toolkit` (no se proporciona URL en la informacion disponible)
