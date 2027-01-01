# vamshibonn/goal-prediction-models

## Resumen

Repositorio de adaptadores LoRA para modelos Qwen3, publicado por el usuario vamshibonn bajo el identificador `goal-prediction-models`. Cada carpeta del repositorio contiene un adaptador independiente y el archivo `adapter_config.json` de cada uno indica cuál es su modelo base. Los modelos base declarados son Qwen3-8B y Qwen3-14B, ambos con licencia Apache-2.0, y algunos adaptadores denominados "activation oracle" se entrenan adicionalmente a partir de `ceselder/qwen3-8b-ao-v3-best` (también Apache-2.0).

El repositorio ocupa 43,3 GB en disco y está etiquetado con `peft`, `safetensors` y `region:us`. No consta pipeline declarado, ni licencia propia del repositorio, ni idiomas soportados en la ficha de Hugging Face, y en el momento de la consulta registra 0 descargas y 0 likes. La model card no documenta el objetivo de los adaptadores, los datos de entrenamiento ni métricas, por lo que la evaluación debe basarse en la arquitectura de los modelos base y en el contenido de cada `adapter_config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapters (PEFT) sobre modelos Qwen3; la arquitectura concreta de los adaptadores no se detalla, dependen del transformer base |
| Parametros totales | No disponible (repositorio de 43,3 GB con multiples adaptadores; el tamano de cada adaptador no se especifica) |
| Parametros activos | No disponible (los modelos base Qwen3-8B y Qwen3-14B no son MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible para el repositorio; los modelos base se declaran Apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos completos, sino adaptadores LoRA (Low-Rank Adaptation) gestionados con la librería PEFT en formato safetensors. Cada subcarpeta corresponde a un adaptador distinto y su `adapter_config.json` identifica el modelo base sobre el que se aplica: Qwen3-8B o Qwen3-14B, familias de transformers densos con licencia Apache-2.0. Un subconjunto de adaptadores, los llamados "activation oracle adapters", se entrena en una segunda fase partiendo de `ceselder/qwen3-8b-ao-v3-best`, también Apache-2.0.

No se proporciona en la model card información sobre volumen de tokens de entrenamiento, composición del dataset, método de ajuste (SFT, DPO, RLHF), rangos LoRA, dimensiones de las matrices de bajo rango ni hiperparámetros. Tampoco se describe ninguna innovación técnica adicional más allá del uso de PEFT. Los pesos se distribuyen con `safetensors`, el formato seguro estándar de Hugging Face, y el repositorio está etiquetado como `region:us`.

## Capacidades

- Generación de texto y razonamiento heredadas del modelo base Qwen3 (8B o 14B), según el adaptador aplicado.
- Los adaptadores "goal-prediction" y "activation oracle" se orientan, por su nombre, a tareas de predicción de objetivos y de introspección/activaciones, aunque la model card no detalla su funcionamiento ni las tareas evaluadas.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documenta capacidad multilingüe específica ni el conjunto de idiomas soportados.
- No se documentan capacidades de visión, audio ni modo "thinking" o etiquetas think.

## Casos de uso

- Experimentación con adaptadores LoRA sobre Qwen3: cargar cada subcarpeta con `PeftModel.from_pretrained` sobre Qwen3-8B o Qwen3-14B para evaluar el comportamiento específico de cada adaptador en tareas de predicción de objetivos.
- Investigación en interpretabilidad: los adaptadores "activation oracle" entrenados desde `ceselder/qwen3-8b-ao-v3-best` pueden emplearse como sondas para estudiar representaciones internas del modelo base en laboratorios de interpretabilidad mecanicista.
- Reutilización de hiperparámetros LoRA: inspeccionar `adapter_config.json` de cada carpeta para extraer rango, módulos objetivo y alpha y reproducir configuraciones de ajuste fino en nuevos datasets.
- Comparación de adaptadores: entrenar o evaluar múltiples adaptadores sobre el mismo modelo base y medir diferencias de comportamiento en una tarea concreta sin duplicar el coste de almacenar pesos completos.
- Despliegue interno controlado: aplicar un adaptador seleccionado sobre Qwen3-8B en un entorno de laboratorio con GPUs de gamma media para validar la calidad antes de integrarlo en un pipeline mayor.
- Base para ajustes posteriores: utilizar los adaptadores como punto de partida para futuros ciclos de ajuste (por ejemplo, entrenamiento continuado sobre nuevos conjuntos de datos de predicción de objetivos) sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base y del adaptador. Con Qwen3-8B en cuantización de 8 bits se estiman unos 10-12 GB de VRAM; en FP16, alrededor de 16-20 GB incluyendo caché KV. Para Qwen3-14B en FP16 se estiman aproximadamente 28-32 GB; en 8 bits, unos 16-18 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- Almacenamiento: el repositorio completo ocupa 43,3 GB; conviene descargar solo la subcarpeta del adaptador necesario cuando se use `snapshot_download` o la CLI de Hugging Face.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para los modelos base 14B en FP16; RTX 4090 (24 GB) o RTX 3090 funcionan para Qwen3-8B en FP16 y para Qwen3-14B en cuantización 4-8 bits.
- Compatibilidad con GPU de consumo: sí, para Qwen3-8B en 4-8 bits mediante llama.cpp u Ollama (si se convierte el adaptador) o con PEFT + bitsandbytes en RTX 3090/4090.
- Opciones de despliegue: vLLM con soporte LoRA multi-adaptador, Hugging Face TGI con LoRA, PEFT + transformers, y llama.cpp/Ollama si se fusiona el adaptador sobre los pesos base y se convierte a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este repositorio.

## Comparativa con modelos similares

| Modelo / repositorio | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vamshibonn/goal-prediction-models | Adaptadores LoRA sobre Qwen3-8B y Qwen3-14B | No disponible (depende del base) | No disponible en el repo; bases Apache-2.0 | 43,3 GB, 0 descargas, sin benchmarks |
| ceselder/qwen3-8b-ao-v3-best | Adaptador LoRA sobre Qwen3-8B | Depende de Qwen3-8B | Apache-2.0 | Modelo base de los adaptadores "activation oracle" |
| Qwen3-8B | 8B | Depende de la ficha oficial (no indicada aquí) | Apache-2.0 | Modelo base completo sin adaptador |
| Qwen3-14B | 14B | Depende de la ficha oficial (no indicada aquí) | Apache-2.0 | Modelo base completo sin adaptador |

No se dispone de datos de otros repositorios de adaptadores LoRA equivalentes para una comparación cuantitativa en benchmarks.

## Limitaciones y advertencias

- Ausencia de documentación: la model card no describe el propósito exacto, los datos de entrenamiento ni las métricas de los adaptadores; el uso en producción sin evaluación previa conlleva riesgo elevado.
- Licencia no declarada para el repositorio: aunque los modelos base son Apache-2.0, la licencia de los propios adaptadores no consta; debe verificarse antes de un uso comercial.
- Riesgo de alucinación: heredado del modelo base Qwen3; los adaptadores pueden amplificarlo o alterarlo según la tarea, sin que existan mediciones publicadas.
- Idiomas: no se especifican idiomas soportados; si se requiere multilingüismo debe evaluarse directamente sobre cada adaptador.
- Sesgos: al no haber información sobre el dataset de ajuste, no es posible caracterizar sesgos específicos más allá de los del modelo base.
- Tamaño del repositorio: 43,3 GB y múltiples adaptadores sin índice descriptivo fuera de los `adapter_config.json`, lo que complica la selección rápida del adaptador adecuado.
- Sin descargas ni likes: el repositorio no muestra validación comunitaria en el momento de la consulta; conviene revisar su reproducibilidad antes de integrarlo en flujos críticos.
- Longitud de contexto y cuantizaciones no documentadas: deben consultarse en la ficha del modelo base (Qwen3-8B o Qwen3-14B) para dimensionar la memoria y la ventana de contexto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamshibonn/goal-prediction-models
- Modelo base de los adaptadores activation oracle: https://huggingface.co/ceselder/qwen3-8b-ao-v3-best
- Qwen3-8B (modelo base): https://huggingface.co/Qwen/Qwen3-8B
- Qwen3-14B (modelo base): https://huggingface.co/Qwen/Qwen3-14B
