# shriyamgera/qwen2.5-coder-1.5b-instruct-browser-int8

## Resumen

`shriyamgera/qwen2.5-coder-1.5b-instruct-browser-int8` es una exportación a ONNX del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Qwen, preparada para ejecutarse en el navegador mediante ONNX Runtime GenAI y WebGPU. No se trata de un modelo entrenado o modificado por el autor: es el modelo original de Qwen convertido a un único grafo ONNX con pesos de 8 bits (MatMulNBits, bloques de 32) y activaciones de 16 bits, con un tamaño de repositorio de aproximadamente 1,9 GB.

Su propósito es muy concreto: servir como referencia "antes del entrenamiento" en la pantalla comparativa de la aplicación GKod, que envía la misma petición a esta copia sin ajustar y a la copia fine-tuneada del autor (`shriyamgera/gkod-1.5b-browser-int8`), ambas ejecutándose en el navegador del visitante. De este modo, cualquier usuario puede observar qué cambia el fine-tuning respecto al modelo base.

La relevancia de esta ficha radica en que documenta una ruta de despliegue poco habitual: inferencia de un modelo de código de 1.500 millones de parámetros completamente en cliente, sin servidor, gracias a WebGPU y a la cuantización de 8 bits. Es útil para desarrolladores que quieran evaluar el rendimiento de Qwen2.5-Coder en un entorno de navegador o comparar el efecto de un ajuste fino sobre una base conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), exportado a grafo ONNX único |
| Parametros totales | 1.500 millones (1.5B), según el modelo base Qwen2.5-Coder-1.5B-Instruct |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Pesos de 8 bits (MatMulNBits, bloques de 32) y activaciones de 16 bits |
| Idiomas soportados | Inglés (`en`) según los metadatos del repositorio |
| Licencia | Apache-2.0 (se incluye el archivo LICENSE original de Qwen) |
| Formato de pesos | ONNX (`model.onnx`, `model.onnx.data`) con configuración `genai_config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Qwen y ajustado para instrucciones. Esta exportación no modifica los pesos más allá de la cuantización: el autor indica que verificó los pesos originales mediante SHA-256 antes de exportarlos, tomando la revisión `2e1fd397ee46e1388853d2af2c993145b0f1098a` de `Qwen/Qwen2.5-Coder-1.5B-Instruct`.

La conversión se realizó con el model builder de ONNX Runtime GenAI para WebGPU, generando un único grafo ONNX con cuantización MatMulNBits de 8 bits en bloques de 32 y activaciones de 16 bits. El repositorio incluye `model.onnx`, `model.onnx.data`, `genai_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `LICENSE` y `SHA256SUMS`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta exportación no los detalla.

## Capacidades

- Generación de texto y de código en inglés, heredadas de Qwen2.5-Coder-1.5B-Instruct.
- Modo conversacional e instrucciones, gracias al ajuste instruct del modelo base y a la plantilla de chat incluida (`chat_template.jinja`).
- Ejecución en navegador mediante WebGPU y ONNX Runtime GenAI, sin necesidad de servidor.
- Cuantización de 8 bits que reduce el tamaño a unos 1,9 GB para facilitar la carga en cliente.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Comparación de fine-tuning en el navegador: la aplicación GKod envía la misma petición a esta copia sin ajustar y a la copia fine-tuneada, de modo que el visitante observa directamente las diferencias de salida entre ambas.
- Demostraciones interactivas de generación de código sin backend: al ejecutarse con WebGPU en el cliente, permite ofrecer un playground de código en una página estática sin costes de servidor.
- Evaluación de cuantización ONNX en WebGPU: sirve como referencia para medir latencia, uso de memoria y calidad de salida de un modelo de 1.5B en 8 bits dentro del navegador.
- Prototipado de asistentes de código offline: puede integrarse en extensiones o aplicaciones web que necesiten sugerencias de código sin enviar datos a un servidor.
- Benchmarking de pipelines ONNX Runtime GenAI: útil para validar la exportación, la carga del grafo y la configuración de `genai_config.json` antes de desplegar variantes ajustadas.
- Base para experimentos de ajuste fino: al ser una copia fiel del modelo original, permite comparar resultados de distintos fine-tunings contra un punto de partida reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: aproximadamente 1,9 GB, lo que da una idea del espacio en disco y en memoria necesario para cargar los pesos cuantizados.
- Inferencia en navegador: requiere un navegador con soporte de WebGPU (Chrome, Edge u otros compatibles) y ONNX Runtime GenAI.
- VRAM estimada: no disponible en la información proporcionada; con pesos de 8 bits y 1.500 millones de parámetros, el modelo ocupa del orden de 1,5-2 GB en memoria, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponible; al ejecutarse vía WebGPU, depende de la GPU del cliente y del soporte de WebGPU del navegador.
- Opciones de despliegue: ONNX Runtime GenAI con WebGPU es la ruta documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `shriyamgera/qwen2.5-coder-1.5b-instruct-browser-int8` | 1.5B | No disponible | Apache-2.0 | ONNX (8 bits, WebGPU) | Hugging Face |
| `Qwen/Qwen2.5-Coder-1.5B-Instruct` | 1.5B | No disponible | Apache-2.0 | Safetensors | Hugging Face |
| `shriyamgera/gkod-1.5b-browser-int8` | 1.5B | No disponible | No disponible | ONNX (8 bits, WebGPU) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre la primera y la segunda es el formato y la cuantización; entre la primera y la tercera, el ajuste fino aplicado por el autor.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés (`en`); no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Es una exportación sin ajuste fino adicional: su calidad es la del modelo base Qwen2.5-Coder-1.5B-Instruct, sin mejoras específicas para el caso de uso de GKod.
- La cuantización de 8 bits puede introducir degradación en la calidad de las salidas frente a los pesos originales en 16 bits; no se documenta una evaluación de dicha degradación.
- Riesgo de alucinación inherente a un modelo de 1.5B parámetros, especialmente en tareas de código complejas o contextos largos.
- La longitud de contexto no está documentada en esta ficha; conviene consultar la model card del modelo base antes de usarlo en producción.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE incluido y las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- Su finalidad declarada es servir de referencia comparativa en una demostración, no un despliegue de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shriyamgera/qwen2.5-coder-1.5b-instruct-browser-int8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Copia fine-tuneada del autor: https://huggingface.co/shriyamgera/gkod-1.5b-browser-int8
- Proyecto GKod: https://github.com/shriyamgera/gkod
