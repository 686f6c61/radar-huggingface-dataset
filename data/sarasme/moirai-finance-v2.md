# sarasme/moirai-finance-v2

## Resumen

`sarasme/moirai-finance-v2` es un repositorio de pesos publicado en Hugging Face por el usuario `sarasme` el 26 de diciembre de 2026, orientado —por su nombre— a series temporales financieras dentro de la familia Moirai. El repositorio contiene un total de 13.827.528 parámetros según los metadatos del Hub y ocupa 0,1 GB, lo que corresponde a un modelo pequeno, del orden de decenas de millones de parámetros, compatible con GPU de consumo.

La model card es un esqueleto autogenerado por la integracion `PyTorchModelHubMixin` de Hugging Face: no incluye descripcion tecnica, datos de entrenamiento, licencia, idiomas ni pipeline. No consta que el autor haya documentado el origen de los pesos ni el procedimiento de entrenamiento.

Su relevancia actual es limitada como referencia tecnica: se trata de un repositorio sin descargas, sin likes y sin model card sustantiva, por lo que cualquier evaluacion debe apoyarse en la inspeccion directa de los pesos. Esta ficha documenta los datos disponibles e indica explicitamente los no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 13.827.528 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (via `PyTorchModelHubMixin`) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura. El repositorio se publico con los tags `safetensors`, `model_hub_mixin`, `pytorch_model_hub_mixin` y `region:us`, y el contenido textual de la model card se limita al texto generado automaticamente por la integracion de `PyTorchModelHubMixin`, con campos "Code", "Paper" y "Docs" marcados como `[More Information Needed]`.

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. El nombre del repositorio sugiere relacion con la familia Moirai (modelos de series temporales de Salesforce) y con un dominio financiero, pero esta inferencia no esta respaldada por documentacion en el Hub.

## Capacidades

- Series temporales: el nombre del modelo sugiere prediccion o analisis de series temporales financieras, aunque no hay confirmacion en la model card.
- Generacion de texto y razonamiento: no disponible.
- Codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo think, vision, audio): no disponible.

## Casos de uso

Los casos siguientes son hipotesis basadas en el nombre del repositorio; no estan validados por documentacion del autor. Conviene tratarlos como lineas de investigacion y verificar las capacidades reales cargando los pesos en un entorno de prueba.

- Prediccion de series financieras a corto plazo: si el modelo sigue el enfoque de la familia Moirai, se usaria para forecasting de valores, tipos de interes o flujos de caja a partir de ventanas historicas. Requiere validar primero que la operacion de inferencia coincide con una API de forecasting.
- Analisis de riesgo y volatilidad: alimentar el modelo con series de rentabilidad y comprobar si produce estimaciones de volatilidad util para calculo de VaR.
- Deteccion de anomalias en transacciones: uso de un modelo de series temporales para marcar desviaciones respecto al patron esperado en datos de pagos o fraude, tras calibrar umbrales con datos propios.
- Prototipado academico: un modelo de ~13,8 M de parametros cabe en GPU de consumo, lo que lo hace viable para experimentos de investigacion en contextos con recursos limitados.
- Comparacion de arquitecturas: como baseline de bajo coste frente a modelos de serie temporal mas grandes, midiendo MSE/MAE en conjuntos financieros publicos.
- Integracion en pipelines de evaluacion: cargar los pesos con `from_pretrained` de `huggingface_hub` y evaluar reproducibilidad antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con 13.827.528 parametros, en FP32 ocuparia aproximadamente 55 MB de pesos, y en BF16/FP16 unos 28 MB, ademas del estado del optimizador y las activaciones.
- GPU recomendadas: no disponible; el tamano permite ejecutar en cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas integradas.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Opciones de despliegue: `PyTorchModelHubMixin` de Hugging Face para carga directa; no consta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo de texto estandar estas herramientas probablemente no son aplicables.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La informacion disponible no permite una comparativa fiable: no consta que este modelo reproduzca exactamente la arquitectura de ninguna familia conocida, ni se dispone de benchmarks propios. Como referencia de categoria (modelos de forecasting de series temporales con backbone transformer), cabria comparar con la familia Moirai de Salesforce o con Chronos de Amazon, pero no hay datos para una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sarasme/moirai-finance-v2 | 13.827.528 | no disponible | no disponible | Hub, 0 descargas |
| Moirai (Salesforce) | no disponible en esta informacion | no disponible | no disponible | no disponible |
| Chronos (Amazon) | no disponible en esta informacion | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentacion ausente: la model card no describe arquitectura, entrenamiento, datos ni uso previsto; no es posible evaluar el modelo con rigor sin inspeccionarlo directamente.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribucion. Hay que contactar con el autor antes de integrarlo en produccion.
- Sesgos y alucinacion: no evaluables por la ausencia de documentacion y de benchmarks.
- Dominio financiero: cualquier salida en este ambito debe tratarse como no auditada y no apta para inversion o gestion de riesgo sin validacion independiente.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que aumenta la probabilidad de errores no detectados en los pesos.
- Procedencia de los pesos: al ser un repo personal recien creado, conviene verificar integridad (checksums) y comparar con el modelo base si existe.
- Contexto e idiomas: al tratarse de un modelo presumiblemente numerico, la cuestion de idiomas podria no ser aplicable, pero no esta confirmado.
- Reproducibilidad: sin codigo publicado ni pipeline declarado, la carga y el uso pueden requerir ingenieria inversa del estado del diccionario de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sarasme/moirai-finance-v2
- Documentacion de `PyTorchModelHubMixin`: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
