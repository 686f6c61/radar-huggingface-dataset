# otisberg/qwen3.8-27B-jcodeCPT-v2

## Resumen

`otisberg/qwen3.8-27B-jcodeCPT-v2` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen3.8-27B`, publicado por el usuario otisberg en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, orientado a generacion de texto y conversacion, con arquitectura de la familia Qwen3.5 (etiqueta `qwen3_5` en el Hub) y aproximadamente 27.781 millones de parametros totales segun los metadatos del repositorio.

El modelo se distribuye bajo licencia Apache 2.0 y con pesos en formato safetensors, compatible con la libreria `transformers` y con text-generation-inference. Su relevancia practica es limitada: el repositorio no incluye documentacion tecnica detallada, no reporta resultados de benchmarks y registra cero descargas y cero "likes" en el momento de la consulta, lo que sugiere un experimento personal de ajuste fino mas que un modelo listo para produccion.

La model card es minima: unicamente indica que fue entrenado con Unsloth y la libreria TRL de Hugging Face, con una mejora declarada de velocidad de entrenamiento de 2x, sin detallar el dataset, el metodo de ajuste ni las capacidades resultantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3.5 (etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (pesos safetensors en precision completa; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo deriva de `unsloth/Qwen3.8-27B`, un modelo de la familia Qwen3.5 con pipeline `image-text-to-text`, lo que implica soporte multimodal de entrada (imagen y texto). El repositorio no proporciona informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion ni si emplea tecnicas como attention linear o decodificacion especulativa.

El ajuste fino fue realizado por otisberg utilizando Unsloth junto con la libreria TRL de Hugging Face, segun la propia model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, el metodo de ajuste (SFT, DPO, RLHF, continued pre-training) ni hiperparametros. El nombre del repositorio (`jcodeCPT-v2`) sugiere un continued pre-training orientado a codigo, pero esto no esta confirmado en la documentacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`).
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`), heredado del modelo base.
- Capacidad de generacion de codigo: inferida del nombre del repositorio (`jcodeCPT`), no confirmada documentalmente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- **Asistencia a la programacion en ingles**: el modelo puede emplearse como asistente de codigo conversacional si el ajuste fino con datos de codigo (sugerido por el nombre `jcodeCPT`) ha tenido exito, aunque no hay evaluacion publicada que lo respalde.
- **Prototipado de pipelines multimodales**: al heredar el pipeline image-text-to-text del modelo base, sirve para experimentar con descripcion de imagenes y preguntas visuales en entornos de investigacion con `transformers`.
- **Experimentacion con tecnicas de ajuste eficiente**: el repositorio documenta el uso de Unsloth y TRL, por lo que puede servir como referencia reproducible para quienes quieran replicar un flujo de fine-tuning sobre Qwen3.5.
- **Generacion de texto en ingles para tareas internas**: con licencia Apache 2.0, puede desplegarse en entornos privados para tareas de generacion de texto sin restricciones comerciales, siempre que se valide su calidad previamente.
- **Base para nuevos ajustes finos**: al estar en safetensors y ser compatible con `transformers`, es un punto de partida para ajustes adicionales con LoRA o QLoRA en GPU de gama alta.
- **Evaluacion comparativa de modelos Qwen3.5**: util en laboratorios que comparen variantes ajustadas de la misma familia para medir el impacto de un continued pre-training especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 27,8 mil millones de parametros, en FP16/BF16 se requieren aproximadamente 55-56 GB de VRAM solo para los pesos (el repositorio ocupa 55,6 GB). En cuantizacion de 8 bits, en torno a 28-30 GB; en 4 bits, aproximadamente 15-17 GB, mas el overhead de contexto y activaciones.
- **GPU recomendadas**: A100 80 GB, H100 80 GB o H200 para inferencia en precision completa; A100 40 GB o L40S 48 GB para cuantizacion de 8 bits; RTX 4090 24 GB o RTX A6000 48 GB para cuantizacion de 4 bits.
- **Consumer GPU**: no cabe en precision completa en ninguna GPU de consumo. Con cuantizacion de 4 bits puede ejecutarse en RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen ajustado para contexto largo.
- **Opciones de despliegue**: `transformers` (libreria declarada), text-generation-inference (etiqueta `text-generation-inference`), vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas en el repositorio), y Unsloth para ajuste fino.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| otisberg/qwen3.8-27B-jcodeCPT-v2 | ~27,8 B | no disponible | Apache 2.0 | Hugging Face, sin benchmarks |
| unsloth/Qwen3.8-27B (modelo base) | ~27,8 B (estimado) | no disponible | no disponible | Hugging Face |
| Qwen3.5-27B (familia oficial) | ~27 B | no disponible | no disponible | no disponible en esta busqueda |

El modelo base `unsloth/Qwen3.8-27B` es la referencia directa; este ajuste fino no documenta mejoras medibles sobre el. No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados; al ser un ajuste fino no evaluado, los sesgos del modelo base pueden amplificarse o modificarse sin control.
- **Riesgo de alucinacion**: no evaluado; sin benchmarks publicados no hay evidencia de fiabilidad en tareas factuales.
- **Limitaciones de contexto e idioma**: solo se declara ingles; la longitud de contexto no esta especificada en el repositorio.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base `unsloth/Qwen3.8-27B` debe verificarse por si impone condiciones adicionales.
- **Caveats para produccion**: repositorio sin documentacion tecnica, sin ejemplos de uso, sin evaluacion de calidad y con cero descargas; no es recomendable desplegarlo en produccion sin una validacion exhaustiva propia.
- **Naturaleza experimental**: el nombre `jcodeCPT-v2` sugiere un experimento de continued pre-training, sin garantia de que el ajuste haya preservado las capacidades del modelo base.
- **Compatibilidad multimodal**: aunque el pipeline es image-text-to-text, no se documenta que el ajuste fino haya conservado las capacidades de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/otisberg/qwen3.8-27B-jcodeCPT-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
