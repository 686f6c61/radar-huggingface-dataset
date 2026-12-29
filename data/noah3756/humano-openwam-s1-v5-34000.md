# noah3756/HUMANO-OpenWAM-S1-v5-34000

## Resumen

HUMANO-OpenWAM-S1-v5-34000 es un checkpoint de un modelo de política robótica ("world action model", WAM) del proyecto abierto OpenWAM, publicado por el usuario noah3756 en Hugging Face el 29 de diciembre de 2026. El modelo se etiqueta con el pipeline `robotics` y recibe como entrada una observación RGB, un vector de estado de 46 dimensiones y un prompt en lenguaje natural, y devuelve una salida de acciones de 32×78 validada por el servidor de inferencia.

Se trata del checkpoint final del paso 34.000 del modelo S1, pensado para usarse junto al despliegue V12T-2804 y el backend `HUMANO_BACKEND_PORT=21300`. El repositorio (24,8 GB) incluye `checkpoint_step_34000.safetensors`, `config.yaml`, `normalization_stats.npy` y el directorio del tokenizador, pero no los pesos históricos joint30k ni v4. No hay descargas ni likes registrados en el momento de la consulta.

La relevancia de este lanzamiento es limitada fuera del proyecto: la model card no documenta arquitectura, parámetros, número de tokens, licencia concreta ni idiomas, y el tamaño del repositorio sugiere un modelo de varios miles de millones de parámetros en precisión alta, aunque no se puede confirmar. El interés principal para desarrolladores e investigadores es que el autor publica también el dataset de entrenamiento y un evaluador, lo que permite reproducir el pipeline de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de política robótica tipo world action model, detalles no documentados) |
| Parametros totales | no disponible (el repositorio ocupa 24,8 GB, lo que sugiere un rango de miles de millones, sin dato oficial) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se citan pesos en safetensors) |
| Idiomas soportados | no disponible (acepta prompt en lenguaje natural, sin lista de idiomas) |
| Licencia | no disponible en la ficha; la model card indica que se conserva la licencia original de OpenWAM, sin especificar cuál |
| Formato de pesos | safetensors (`checkpoint_step_34000.safetensors`) más `config.yaml`, `normalization_stats.npy` y directorio de tokenizador |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Por los artefactos del repositorio y el nombre del proyecto (OpenWAM, "world action model") se deduce un sistema de tipo política visuomotora que combina un codificador de imagen y de lenguaje con un cabezal de predicción de acciones en 32×78 dimensiones, entrenado sobre estados de 46 dimensiones. El tokenizador indica que hay al menos un módulo de lenguaje, aunque no se detalla si es un transformer convencional, un modelo híbrido o una arquitectura de difusión.

El entrenamiento se corresponde con el paso 34.000 de una ejecución llamada S1-v5. El autor publica el dataset asociado (HUMANO-Long-OpenWAM-S1-v5) y un evaluador (StartLux-HUMANO-V12T-2804), pero no aporta número de tokens, composición del dataset, ni si hubo fases de RLHF o DPO. No se documenta ninguna innovación técnica verificable.

## Capacidades

- Generación de acciones robóticas: produce tensores de 32×78 validados por el servidor, orientados a control de manipuladores.
- Entrada multimodal de percepción: consumo de observaciones RGB, un vector de estado de 46 dimensiones y un prompt en lenguaje natural.
- Condicionamiento por lenguaje: el prompt textual guía la predicción de acciones, sin detalle sobre el rango de instrucciones soportado.
- Integración con servidor de inferencia propio: `inference/serve_s1.py` expone el protocolo vía puerto configurable (`HUMANO_WAM_PORT`, 21300 en el despliegue de referencia).
- No se dokumentan capacidades de razonamiento general, código, matemáticas, tool calling, agentes multi-paso ni generación de texto conversacional.

## Casos de uso

- Despliegue en brazos manipuladores reales: el modelo se carga como backend en el servidor de 21300 y consume RGB y estado para emitir la siguiente secuencia de acciones; es el caso de uso explícito de la model card.
- Evaluación reproducible del checkpoint: al publicarse junto al dataset S1-v5 y al evaluador StartLux-HUMANO-V12T-2804, permite medir el rendimiento del paso 34.000 frente a pasos anteriores.
- Investigación en world action models: sirve como punto de partida para estudiar cómo se condiciona una política de 32×78 acciones por prompts de lenguaje, partiendo de pesos ya entrenados.
- Servicios de inferencia robótica en red: el servidor `serve_s1.py` permite montar el modelo en una máquina con GPU y consumirlo desde un cliente controlador, aislando la dependencia del código de robótica.
- Fine-tuning experimental: el safetensors y el `normalization_stats.npy` permiten ajustar el checkpoint a tareas propias, siempre que el código OpenWAM y las estadísticas de normalización coincidan.
- Integración en simuladores: la entrada RGB+estado+prompt y la salida 32×78 son un contrato claro para probar la política en entornos simulados antes de pasar al robot physical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Por el tamaño del repositorio (24,8 GB), el checkpoint sin cuantizar requiere al menos del orden de 25 GB de memoria para almacenarse y probablemente más para inferencia; puede caber en una GPU de 24 GB solo con cuantización o sin margen.
- GPU recomendadas: no disponibles. Un despliegue en GPUs de clase servidor (A100, H100, L40S) es lo razonable por tamaño de repo; en consumer GPU solo cabría texto/vision pequeña, sin dato verificado.
- Cabe en consumer GPU: no disponible con certeza.
- Opciones de despliegue: el autor solo documenta el servidor propio `inference/serve_s1.py` con variables `HUMANO_WAM_CKPT` y `HUMANO_WAM_PORT`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks ni documentación suficiente de modelos comparables en la información disponible. Por categoría (políticas robóticas con prompt de lenguaje), no se dispone de parámetros, contexto ni licencias de alternativas en la fuente.

## Limitaciones y advertencias

- Documentación mínima: no se especifican arquitectura, número de parámetros, contexto, idiomas soportados ni detalles del dataset, lo que impide una evaluación técnica rigurosa.
- Licencia ambigua: la ficha no declara licencia y la model card solo indica que se "conserva la licencia original de OpenWAM" sin detallarla; el uso comercial queda sin aclarar.
- Dependencia estricta del código OpenWAM: la model card advierte de que hay que instalar el código y las dependencias de inferencia correspondientes y que las rutas de configuración conservan la procedencia del entrenamiento, por lo que en una máquina nueva hay que ajustar dependencias externas.
- Protocolo de inferencia cerrado al servidor propio: las entradas esperadas (RGB, estado de 46 dimensiones, prompt) y la salida 32×78 se validan en el servidor; cualquier cliente debe respetar ese contrato.
- Ausencia de pesos históricos: no incluye los checkpoints joint30k ni v4, por lo que no se puede comparar el paso 34.000 con versiones previas desde este repositorio.
- Riesgo de alucinación y sesgos: no se documentan, pero al ser una política robótica conviene validar la salida de acciones antes de ejecutarla en hardware real, dada la falta de métricas publicadas.
- Sin datos de benchmarks ni de seguridad, el modelo no debería usarse en entornos físicos críticos sin evaluación previa.
- Actividad nula en el momento de la consulta (0 descargas, 0 likes), creación y actualización el mismo día, lo que impide contrastar su fiabilidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/noah3756/HUMANO-OpenWAM-S1-v5-34000
- Dataset de entrenamiento: https://huggingface.co/datasets/noah3756/HUMANO-Long-OpenWAM-S1-v5
- Evaluador: https://huggingface.co/noah3756/StartLux-HUMANO-V12T-2804
- Otros enlaces (papers, repos, demos): no disponibles.
