# RainKeyApp/rainwrite-v1-e2b-lora

## Resumen

RainKeyApp/rainwrite-v1-e2b-lora es un adaptador LoRA publicado por RainKeyApp, pensado para intercambio en caliente (hot-swappable) sobre el modelo base RainKeyApp/gemma-4-e2b-euro25-q6-g32, una variante derivada de Gemma 4 Base de Google. El adaptador cubre 25 idiomas y seis tareas de escritura: corrección (proofread), reescritura, concisión, tono amistoso, tono profesional y traducción.

El repositorio se distribuye en formato MLX, orientado a ejecución en hardware Apple Silicon, y se publica bajo licencia Apache 2.0. La model card declara un "0.0 detached base drift", es decir, que el adaptador no altera los pesos del modelo base cuando se retira, lo que facilita alternar entre adaptadores sin recargar el modelo completo.

La relevancia práctica es limitada pero específica: sirve como ejemplo de adaptador de bajo rango para tareas de edición de texto multilingüe sobre un modelo pequeño, con despliegue ligero en Mac. No hay información pública sobre el pipeline, los idiomas concretos ni métricas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Gemma 4 Base; el modelo base es un transformer de la familia Gemma |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | el modelo base referenciado usa cuantización q6 con grupo g32; el adaptador en sí no especifica cuantizaciones |
| Idiomas soportados | 25 idiomas (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (librería `mlx`); tamaño del repo 0.0 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre RainKeyApp/gemma-4-e2b-euro25-q6-g32, una variante de Gemma 4 Base de Google cuantizada a 6 bits con tamaño de grupo 32 y ajustada a 25 idiomas europeos según el nombre del repositorio. La arquitectura subyacente es la de Gemma 4, un transformer decoder-only; el adaptador añade matrices de bajo rango en las capas seleccionadas para especializar el comportamiento en seis tareas de edición de texto.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste con RLHF o DPO. Tampoco se especifica el rango, el alpha ni las capas objetivo del LoRA. La única afirmación técnica relevante es el "0.0 detached base drift", que indica que al desactivar el adaptador el modelo base recupera su comportamiento original sin deriva medible.

## Capacidades

- Corrección de texto (proofread) en 25 idiomas.
- Reescritura de texto con distintos objetivos de estilo.
- Generación de versiones concisas de un texto.
- Ajuste de tono a registro amistoso.
- Ajuste de tono a registro profesional.
- Traducción entre los 25 idiomas cubiertos (pares concretos no disponibles).
- Intercambio en caliente del adaptador sobre el modelo base sin recarga completa.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección automática de textos en un editor de escritorio para macOS: el adaptador se carga sobre el modelo base en MLX y corrige ortografía y gramática en 25 idiomas sin salir del equipo.
- Reescritura de correos y documentos: el usuario selecciona el adaptador de reescritura y obtiene variantes del mismo texto con la misma información y distinta formulación.
- Resumen o condensación de párrafos: la tarea "concise" permite reducir textos largos manteniendo el contenido esencial, útil en interfaces de notas o mensajería.
- Adaptación de tono en comunicaciones comerciales: las tareas "friendly" y "professional" permiten convertir un borrador en un mensaje adecuado para cliente o para comunicación interna.
- Traducción integrada en flujos de escritura: al cubrir 25 idiomas, el adaptador sirve para traducir borradores dentro de la misma aplicación sin depender de un servicio externo.
- Alternancia de adaptadores en una misma sesión: gracias al hot-swapping y al 0.0 base drift, una aplicación puede cambiar entre tareas sin recargar el modelo base, reduciendo latencia y consumo de memoria.
- Prototipado de ajuste fino en Apple Silicon: el repositorio sirve como referencia para construir adaptadores LoRA sobre Gemma 4 con MLX en equipos Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un adaptador LoRA el coste adicional es pequeño frente al modelo base, pero el modelo base cuantizado a q6 con grupo g32 requiere memoria proporcional a sus parámetros (no especificados).
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4); no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente sí en Apple Silicon con memoria unificada suficiente para el modelo base, aunque el tamaño exacto no está publicado.
- Opciones de despliegue: MLX (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RainKeyApp/rainwrite-v1-e2b-lora | LoRA sobre Gemma 4 Base (MLX) | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| RainKeyApp/gemma-4-e2b-euro25-q6-g32 | Modelo base cuantizado q6 | no disponible | no disponible | Apache 2.0 (derivado de Gemma 4) | Hugging Face |
| Gemma 4 Base (Google) | Transformer decoder-only | no disponible | no disponible | Apache 2.0 según la model card | Hugging Face / Google |

No se dispone de datos de rendimiento ni de parámetros de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay métricas publicadas de calidad, sesgo ni tasa de alucinación; el adaptador está orientado a edición de texto, pero no se cuantifica su fiabilidad.
- La lista de 25 idiomas no se detalla, por lo que no se puede verificar la cobertura real de cada uno.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar realmente subidos o que el artefacto está vacío; conviene verificarlo antes de usarlo en producción.
- Depende de un modelo base concreto (RainKeyApp/gemma-4-e2b-euro25-q6-g32) y del runtime MLX; no es portable a otros formatos sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base deriva de Gemma 4 y conviene revisar los términos de Google aplicables a Gemma.
- No se documenta soporte de tool calling, agentes ni contexto largo; no es adecuado para tareas de razonamiento complejo o integración con herramientas.
- El "0.0 detached base drift" es una afirmación del autor sin verificación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/RainKeyApp/rainwrite-v1-e2b-lora
- Modelo base referenciado: https://huggingface.co/RainKeyApp/gemma-4-e2b-euro25-q6-g32
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
