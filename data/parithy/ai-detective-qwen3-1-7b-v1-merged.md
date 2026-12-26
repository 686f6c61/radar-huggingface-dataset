# parithy/ai-detective-qwen3-1.7b-v1-merged

## Resumen
`parithy/ai-detective-qwen3-1.7b-v1-merged` es un ajuste fino (fine-tune) del modelo base `unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit`, publicado por el usuario parithy en Hugging Face el 26 de diciembre de 2026. Se presenta como un modelo de generacion de texto de 1.700 millones de parametros en formato `safetensors` listo para `transformers` y `text-generation-inference`, con licencia Apache 2.0 y etiqueta de idioma unico: ingles.

El modelo no aporta informacion tecnica propia en su model card: se limita a indicar el modelo base, la licencia y que el entrenamiento se realizo con Unsloth. El nombre del repositorio sugiere un ajuste orientado a una tarea de "detective" o analisis, pero no hay documentacion que describa el dataset, los hiperparametros ni las capacidades especificas resultantes.

Su relevancia practica es limitada pero informativa: es un ejemplo de pipeline de fine-tuning low-rank sobre un modelo Qwen3 pequeño cuantizado a 4 bits, publicado con 0 descargas y 0 likes en el momento de la consulta. Sirve como referencia para quien quiera inspeccionar como se estructura un merge de pesos tras fine-tuning con Unsloth, pero no conviene usarlo en produccion sin evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia base Qwen3-1.7B) |
| Parametros totales | 1.700 millones (en el modelo base; no verificado en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base en 4 bits (bitsandbytes); el repo se distribuye en safetensors fusionados |
| Idiomas soportados | Ingles (segun la etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,4 GB) |

## Arquitectura y entrenamiento
Arquitectura basada en la familia Qwen3 de Alibaba, en su variante `Qwen3-1.7B-Base`, que corresponde a un transformer causal denso de aproximadamente 1.700 millones de parametros. El punto de partida no es el modelo oficial en precision completa, sino la version `unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit`, es decir, un checkpoint ya cuantizado a 4 bits con bitsandbytes y preparado por Unsloth para entrenamiento eficiente.

El entrenamiento del ajuste se hizo con Unsloth, segun la propia model card, lo que indica un proceso de fine-tuning con LoRA/QLoRA acelerado en memoria. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni el proceso de fusion ("merge") de los adaptadores en los pesos base. Tampoco se detalla si el resultado final se almacena a 4 bits o en precision superior, aunque el tamano del repo (1,4 GB) es coherente con pesos de 1.700 millones en 4 bits.

## Capacidades
- Generacion de texto en ingles, heredada del modelo base Qwen3-1.7B.
- Razonamiento basico y completado de texto; el modelo base Qwen3 incluye modo de pensamiento con etiquetas think, aunque no se documenta si el fine-tune lo conserva.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue efectiva: solo ingles declarado.
- No se documentan capacidades de vision, audio ni otras modalidades.
- Cualquier capacidad especifica derivada del ajuste "ai-detective" no esta descrita en la model card.

## Casos de uso
- Clasificacion o analisis de texto en ingles en tareas de investigacion ligera: el modelo, al ser un fine-tune pequeño, puede usarse para prototipar un detector o analizador de casos si el ajuste se entreno con ese fin, aunque requiere evaluacion previa.
- Base para experimentos de comparativa de fine-tuning: util como punto de partida documentado de un pipeline Unsloth sobre Qwen3-1.7B para reproducir y contrastar resultados.
- Generacion de texto corto en entornos locales: al ocupar 1,4 GB, puede ejecutarse en una GPU consumer o incluso en CPU con memoria suficiente para tareas de generacion no critica.
- Filtrado o resumen preliminar de documentos en ingles: el contexto disponible no esta documentado, por lo que solo conviene con textos cortos tras verificar el limite real.
- Material didactico para ensenar el flujo QLoRA + merge: el repositorio ilustra la estructura de un modelo fusionado listo para `transformers`.
- Pruebas de inferencia con `text-generation-inference` o `transformers`: el modelo declara compatibilidad con estos pipelines, util para validar despliegues de demostracion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1-2 GB para pesos en 4 bits y algo mas para el estado de KV cache; no se especifica la longitud de contexto que determina esa cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; tarjetas como RTX 3060, RTX 4060 o superiores funcionan con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers`, `text-generation-inference` (declarado en los tags), y en principio exportacion a GGUF para llama.cpp u Ollama, aunque no se proporciona conversor ni archivo GGUF pregenerado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parithy/ai-detective-qwen3-1.7b-v1-merged | 1.700 M | No disponible | Sin benchmarks | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base oficial) | 1.700 M | No disponible en esta consulta | Benchmarks publicos del modelo oficial | Apache 2.0 | Hugging Face |
| unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit | 1.700 M | No disponible en esta consulta | Igual al base en 4 bits | Apache 2.0 | Hugging Face |
| Gemma 2 2B | ~2.600 M | No disponible en esta consulta | Benchmarks publicos | Gemma license | Hugging Face |

El modelo evaluado no aporta ventajas demostradas frente a su propio modelo base; su unico diferenciador es el ajuste realizado por un tercero sin documentacion de resultados.

## Limitaciones y advertencias
- Sin model card tecnica: no hay descripcion del dataset, objetivo del fine-tune ni evaluacion, por lo que el comportamiento real es incierto.
- Riesgo de alucinacion alto en tareas abiertas, propio de un modelo de 1.700 M sin alineacion documentada.
- Sesgos conocidos: no documentados; al ser un fine-tune no auditado, pueden aparecer sesgos del dataset de ajuste.
- Idioma: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3 original.
- Caveat de produccion: 0 descargas y 0 likes indican que es un modelo sin validacion de la comunidad; no debe usarse en produccion sin pruebas propias.
- El alcance del recuento de parametros no esta verificado en este repositorio; los 1.700 M se toman del nombre del modelo base y no de una inspeccion de pesos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/parithy/ai-detective-qwen3-1.7b-v1-merged
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
