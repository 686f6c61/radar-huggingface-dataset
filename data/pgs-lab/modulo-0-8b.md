# pgs-lab/Modulo-0.8B

## Resumen

Modulo-0.8B es un modelo de lenguaje de 0,87 mil millones de parametros publicado por el laboratorio pgs-lab, obtenido mediante ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B. La ficha del modelo lo etiqueta con los descriptores `palingenesis`, `agent`, `reasoning` y `tool-calling`, lo que indica que el ajuste se ha orientado a tareas de razonamiento, uso de herramientas y flujos agente, mas que a generacion generica de texto. El repositorio ocupa 1,8 GB en formato safetensors y esta distribuido bajo licencia Apache 2.0.

El modelo declara soporte para dos idiomas, ingles e italiano, y su arquitectura subyacente es la de la familia Qwen 3.5, segun la etiqueta `qwen3_5` del Hub. Al derivar de un modelo base de 0,8B, su interes practico reside en la posibilidad de ejecutarlo en hardware de consumo (GPU de gama media o incluso CPU con cuantizacion), lo que lo hace adecuado para prototipos de agentes locales, automatizacion de bajo coste y entornos con restricciones de privacidad.

Es relevante ahora porque los modelos pequenos con capacidades de tool calling y razonamiento multi-paso estan desplazando parte de las cargas de trabajo de agentes hacia inferencia local. No obstante, la informacion publica disponible es muy limitada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, el acceso es restringido (gated) y no se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 873.438.784 (~0,87B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Ingles (en), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 873 millones de parametros. La informacion proporcionada no detalla el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal) ni si emplea alguna variante hibrida. Las etiquetas del Hub (`palingenesis`, `agent`, `reasoning`, `tool-calling`) sugieren que el ajuste fino se ha enfocado en reforzar comportamientos de agente y llamada a herramientas, pero no se documenta la metodologia concreta.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se aplicaron tecnicas de RLHF, DPO u otras formas de alineacion. Tampoco se describe ninguna innovacion tecnica especifica (decodificacion especulativa, atencion lineal, etc.). Toda esta informacion debe considerarse no disponible a partir de la documentacion accesible.

## Capacidades

- Generacion de texto en ingles e italiano.
- Razonamiento y resolucion de problemas, segun la etiqueta `reasoning` del modelo.
- Soporte de tool calling / function calling, segun la etiqueta `tool-calling`.
- Flujos de agente y razonamiento multi-paso, segun la etiqueta `agent`.
- Capacidades multilingues limitadas a ingles e italiano.
- No se documenta soporte de vision, audio, modo de pensamiento explicito ni otras capacidades especiales.
- No se confirma la presencia de etiquetas think en la model card.

## Casos de uso

- Agentes locales de bajo coste: el modelo puede ejecutarse en hardware de consumo y utilizarse como planificador o ejecutor de llamadas a herramientas en flujos agente, aprovechando su ajuste especifico para tool calling.
- Automatizacion de tareas de desarrollo: integracion en scripts o pipelines que requieran invocar APIs o funciones externas mediante function calling, con la ventaja de no depender de servicios en la nube.
- Asistentes en italiano: al declarar soporte para italiano ademas de ingles, es adecuado para prototipos de atencion al cliente o asistentes internos en entornos italoparlantes.
- Razonamiento en entornos con privacidad estricta: al poder desplegarse localmente, permite procesar datos sensibles sin enviarlos a terceros, siempre que se acepten las limitaciones de un modelo de 0,8B.
- Educacion y experimentacion: util como modelo de referencia para estudiar tecnicas de ajuste fino sobre modelos pequenos y para comparar comportamientos de agente en laboratorios academicos.
- Clasificacion y extraccion de informacion estructurada: con tool calling puede usarse para convertir texto libre en llamadas a funciones o JSON, aunque no hay benchmarks que confirmen su fiabilidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,8 GB de pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB.
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits: aproximadamente 0,5 GB, aunque no se confirman cuantizaciones oficiales publicadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (por ejemplo, RTX 3050, RTX 4060, GTX 1660 Ti). En cuantizacion 4 bits cabe en GPUs de 2 GB o incluso en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de gama media o superior.
- Opciones de despliegue: al estar en safetensors, puede cargarse con Transformers, vLLM o TGI; para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, lo cual no esta confirmado como disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Modulo-0.8B (pgs-lab) | ~0,87B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache 2.0 | Publico en Hugging Face |
| Modelos de ~1B de la familia Qwen 3 | ~0,6B-1,7B | no disponible | Apache 2.0 | Publico en Hugging Face |

La comparativa directa mas relevante es con su propio modelo base Qwen/Qwen3.5-0.8B: Modulo-0.8B anade un ajuste fino orientado a agente y tool calling, pero no publica mejoras cuantificadas. Frente a otros modelos de tamano similar de la familia Qwen, la principal diferencia es el enfoque declarado en agentes y el acceso restringido. No hay datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo base entrenado con datos web, es probable que herede sesgos del corpus original, pero no hay informacion especifica.
- Riesgo de alucinacion: no evaluado; en un modelo de 0,8B el riesgo de alucinacion en tareas de razonamiento y tool calling es significativo y debe validarse en produccion.
- Limitaciones de contexto o idioma: solo se declaran ingles e italiano; no se especifica la longitud de contexto, lo que impide planificar cargas con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que puede limitar la redistribucion automatica.
- Caveats para produccion: el repositorio tiene cero descargas y cero likes, no hay benchmarks publicados, no se documenta el proceso de entrenamiento y no se confirman cuantizaciones oficiales. Debe tratarse como un modelo experimental y validarse exhaustivamente antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pgs-lab/Modulo-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
