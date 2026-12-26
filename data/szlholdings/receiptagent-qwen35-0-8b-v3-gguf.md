# SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3-GGUF

## Resumen

ReceiptAgent-Qwen35-0.8B-v3-GGUF es la version cuantizada en formato GGUF de ReceiptAgent-Qwen35-0.8B-v3, un ajuste fino (LoRA con alpha 32 y dropout 0.05) fusionado sobre el modelo base Qwen/Qwen3.5-0.8B. Lo publica la organizacion SZLHOLDINGS como derivado cuantizado del modelo ajustado, orientado a tareas de agente conversacional dentro de lo que la model card denomina "receipt agent" y el "estate" de la organizacion.

El modelo resuelve el problema de ejecutar un agente de 0,8 B de parametros en entornos de computo limitado: el repositorio distribuye dos ficheros GGUF (una referencia en fp16 y una cuantizacion Q4_K_M recomendada para uso local), lo que permite inferencia en CPU o GPU de gama baja sin salir del ecosistema llama.cpp. Es relevante como ejemplo de pipeline completo —ajuste fino LoRA, fusion sobre el base y cuantizacion— ejecutado con HF Jobs como computo remoto, y por su licencia Apache 2.0, permisiva para uso comercial.

Los metadatos del Hub registran 752.393.024 parametros de pesos completos, un repositorio de 2,1 GB, 0 descargas y 0 likes en el momento de la consulta, y la creacion del repositorio el 26 de diciembre de 2026. No se han publicado resultados de benchmarks ni tabla de perplexidad en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la model card; heredada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (referencia) y Q4_K_M (recomendada para local) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 752 millones de parametros. Sobre ese base se aplico un ajuste fino con LoRA (alpha 32, dropout 0.05) que dio lugar a SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3, y despues se fusionaron los adaptadores en los pesos del modelo base, tal como se indica en la model card ("LoRA alpha 32, dropout 0.05 merged into Qwen/Qwen3.5-0.8B").

La revision del modelo fuente esta fijada y verificada de forma independiente: 0f9aa676a9f615cd6b4d6955f51fbe1e51c61252, con fecha 25 de diciembre de 2026. La cuantizacion se ejecuto mediante HF Jobs en computo remoto, dentro de la "Gate A" del plan evolve-us (gate-runbooks-20261226.md), bajo directiva del propietario Stephen P. Lutar de 26 de diciembre de 2026. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

El proceso de cuantizacion preve anadir una tabla de cuantizacion y el delta de perplexidad frente a fp16 sobre el conjunto de validacion retenido del "estate", con un criterio de aceptacion de delta <= 0.02; esos datos todavia no aparecen en la model card en el momento de la consulta.

## Capacidades

- Generacion de texto conversacional: el metadato del Hub clasifica el modelo como "conversational".
- Flujos de agente para procesamiento de recibos y documentos, segun el nombre del modelo ("ReceiptAgent") y las etiquetas "szl-estate" y "gate-a-pilot".
- Inferencia cuantizada en GGUF compatible con runtimes llama.cpp y derivados (por ejemplo Ollama), incluyendo la etiqueta "endpoints_compatible" del Hub.
- No consta soporte declarado de tool calling, function calling, vision, audio ni modo de razonamiento con etiquetas think en la informacion disponible.
- Cobertura multilingue: no disponible; la ficha del Hub no lista idiomas.

## Casos de uso

- Extraccion y validacion de recibos en local: el modelo, de 0,8 B, puede ejecutarse en un portatil con la cuantizacion Q4_K_M para convertir texto de recibos en campos estructurados sin enviar documentos a terceros, lo que encaja con el uso nominal del ajuste fino.
- Clasificacion de gastos en pipelines contables: integracion del GGUF en un proceso batch que lea tickets y asigne categorias o detecte anomalias, aprovechando que el modelo publica una referencia fp16 para calibrar frente a la cuantizacion.
- Agente conversacional de bajo coste en CPU: despliegue con llama.cpp u Ollama en servidores sin GPU, donde el modelo de 752 millones de parametros mantiene una huella de memoria reducida y latencias aceptables para tareas interactivas simples.
- Prototipado de agentes especificos antes de escalar: el repositorio sirve como plantilla reproducible (LoRA fusionado, revision fijada, cuantizacion verificada) para validar un flujo de ajuste y despliegue completo.
- Entorno de desarrollo sin red ni GPU: el fichero Q4_K_M permite trabajar en puestos de desarrollador aislados, con la referencia fp16 reservada a comparativas de calidad.
- Experimentacion academica con modelos pequenos cuantizados: util para medir el impacto de Q4_K_M en tareas de extraccion documental frente a fp16, siempre que se publiquen los datos de perplexidad pendientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card anuncia que se anadira una tabla de cuantizacion y el delta de perplexidad frente a fp16 sobre el conjunto de validacion retenido del estate, con un umbral de aceptacion de delta <= 0.02, pero esos valores no aparecen publicados en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para fp16: aproximadamente 1,5 GB solo de pesos (752 millones de parametros a 2 bytes), mas overhead de contexto y activaciones; el repositorio completo ocupa 2,1 GB.
- VRAM estimada para Q4_K_M: del orden de 0,5-0,6 GB de pesos, con margen adicional para la ventana de contexto; cifra orientativa, ya que no se describe el tamano exacto del fichero en la informacion disponible.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con 4 GB o mas de VRAM es suficiente, incluidas tarjetas de gama media y RTX 3060/4060.
- Uso en GPU consumer: cabe con holgura despues de cuantizar; incluso en fp16 entra en la mayoria de GPU consumer modernas.
- CPU: viable con llama.cpp gracias al formato GGUF, especialmente con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el Hub marca el modelo como "endpoints_compatible".
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| ReceiptAgent-Qwen35-0.8B-v3-GGUF | 752 M | no disponible | GGUF (fp16, Q4_K_M) | Apache 2.0 | 0 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | safetensors | no disponible | modelo base oficial de la familia |
| SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3 | 752 M | no disponible | pesos fusionados | Apache 2.0 | version sin cuantizar del mismo ajuste |

No hay datos de rendimiento comparado en la informacion disponible, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Repositorio recien creado (26 de diciembre de 2026) con 0 descargas y 0 likes: no existe validacion externa de calidad ni de comportamiento en produccion.
- No se ha publicado la tabla de perplexidad frente a fp16; el propio autor fija un criterio de aceptacion (delta <= 0.02) que aun no se ha confirmado en la model card.
- No se documentan idiomas soportados, longitud de contexto ni composicion del dataset de ajuste, lo que limita la evaluacion de sesgos y de riesgo de alucinacion.
- Modelo de 752 millones de parametros orientado a una tarea acotada: es previsible una capacidad limitada de razonamiento complejo y de generalizacion fuera del dominio "receipt agent".
- Riesgo de alucinacion en extraccion de campos numericos o importes: no consta ninguna tecnica de verificacion ni modo de razonamiento en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B y las condiciones del ajuste conviene revisarlas antes de un despliegue en produccion.
- Uso de nombre comercial de organizacion ("SZLHOLDINGS") y referencias a un "estate" propietario: la documentacion es interna y no aporta detalles tecnicos reproducibles sobre el dataset.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3-GGUF
- Modelo fuente sin cuantizar: https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de validacion y runbook citados en la model card (gate-runbooks-20261226.md): no disponibles como enlaces publicados
