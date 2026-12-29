# szybkie-ai/SkrootLM-4B

## Resumen

SkrootLM-4B es un fine-tune experimental del modelo base Qwen3.5-4B desarrollado por szybkie-ai. Se trata de un ajuste que fuerza al modelo a "pensar" en una notacion compacta antes de emitir la respuesta final, un enfoque cercano al modo de razonamiento (thinking) pero con una representacion intermedia propia. El modelo esta disenado para ejecutarse con el razonamiento activado y una configuracion de muestreo especifica (temperatura 1.0, top-p 0.95, top-k 20 y penalizacion de presencia de 1.5 cuando el runner lo permita).

Con 4.659.865.088 parametros (aproximadamente 4.66B) almacenados en pesos de 16 bits, el modelo ocupa 9.3 GB en el repositorio de Hugging Face y se distribuye bajo licencia Apache 2.0, heredada del modelo base Qwen3.5-4B. Al ser un fine-tune de Qwen3.5-4B, conserva la arquitectura y la ventana de contexto del original, incluyendo el pipeline image-text-to-text que aparece en los metadatos del repositorio.

Su relevancia actual es doble: por un lado, es un ejemplo de fine-tuning sobre la familia Qwen3.5 con un esquema de razonamiento compacto que reduce la huella de tokens frente a cadenas de pensamiento extensas; por otro, el autor ofrece formatos alternativos (GGUF y MLX 4-bit) y un despliegue documentado en vLLM con parser de razonamiento `qwen3`, lo que facilita su evaluacion tanto en servidores GPU como en equipos Apple Silicon. Al ser un lanzamiento muy reciente (creado el 27 de diciembre de 2026) y sin descargas ni "likes" registrados, debe considerarse un modelo en fase temprana de validacion por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen3.5-4B; detalles especificos de capas y atencion no disponibles) |
| Parametros totales | 4.659.865.088 (~4.66B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de despliegue con `--max-model-len 65536` |
| Tipos de cuantizacion | Pesos de 16 bits (bfloat16 en ejecucion; el autor advierte de no usar float16); version GGUF con cuantizaciones no detalladas; version MLX 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (enlazada a la licencia del modelo base Qwen3.5-4B) |
| Formato de pesos | Safetensors (transformers); GGUF; MLX 4-bit |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | text-generation (metadatos adicionales: image-text-to-text, conversational) |
| Tamano del repositorio | 9.3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo o adaptativo del checkpoint Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.66B parametros. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste. La licencia y la referencia al modelo base apuntan a una reutilizacion directa de los pesos de Qwen3.5-4B con una fase de ajuste adicional.

La innovacion destacable es el mecanismo de razonamiento compacto al que alude el nombre "Skroot" y el aviso de la model card: el modelo genera una notacion intermedia condensada (etiquetas think) antes de producir la respuesta final. Para que este comportamiento funcione, el autor recomienda ejecutar con el razonamiento activado y unos hiperparametros de muestreo concretos (temperatura 1.0, top-p 0.95, top-k 20, presence penalty 1.5), asi como un parser de razonamiento compatible (`qwen3`) en vLLM. Tambien advierte que los pesos deben cargarse en bfloat16, porque algunos valores exceden el rango de float16. No se documentan innovaciones adicionales como atencion lineal, decodificacion especulativa o arquitectura hibrida.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con soporte de conversaciones multi-turno.
- Razonamiento en modo "pensamiento" con notacion compacta intermedia cuando el thinking esta activado.
- Capacidad multimodal image-text-to-text declarada en los metadatos del repositorio (heredada de Qwen3.5-4B; no se detalla su alcance).
- Ventana de contexto amplia de hasta 65.536 tokens en el ejemplo de despliegue.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- No se documentan de forma explicita tool calling, function calling, uso de agentes, capacidades de codigo o matematicas, ni modo audio; deben considerarse no verificadas en esta ficha.
- Idiomas: no disponible en los metadatos.

## Casos de uso

- Razonamiento asistido en servidores GPU: desplegando el modelo en vLLM con `--reasoning-parser qwen3` y `--max-model-len 65536`, puede usarse para tareas que requieren pasos intermedios de razonamiento compacto con menor consumo de tokens que una cadena de pensamiento convencional.
- Evaluacion comparativa frente a Qwen3.5-4B: el autor ofrece una demo en navegador (https://www.szybkie.ai/en/skrootlm/) para contrastar el fine-tune con el modelo base, util para decisiones de adopcion en investigacion.
- Creacion de cuantizaciones propias: al distribuirse pesos en 16 bits y en bfloat16, equipos de infraestructura pueden generar sus propios GGUF u otros formatos cuantizados sin depender de terceros.
- Despliegue local en Apple Silicon: la variante MLX 4-bit permite ejecutar el modelo en portatiles y equipos de sobremesa con chips de la serie M, adecuado para prototipado sin GPU dedicada.
- Procesamiento de documentos largos: los 65.536 tokens de contexto habilitan tareas de resumen o extraccion sobre textos extensos en una sola pasada.
- Experimentacion academica sobre esquemas de razonamiento: al ser un fine-tune documentado con hiperparametros de muestreo concretos, sirve como base reproducible para estudiar notaciones de pensamiento compactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 9.3 GB solo para pesos, mas overhead de KV cache y activaciones; con una ventana de 65.536 tokens el consumo de KV cache puede ser sustancial y crecer linealmente con la longitud de contexto.
- GPU recomendadas para bfloat16: NVIDIA A100 (40/80 GB), H100, H200 o L40S; cualquier GPU con al menos 16-24 GB de VRAM deberia permitir inferencia con contexto moderado.
- GPU de consumo: el modelo cabe en tarjetas consumer como RTX 4090 (24 GB) en bfloat16 con longitud de contexto razonable; en RTX 3090 (24 GB) o RTX 4080 (16 GB) la cuantizacion GGUF o MLX 4-bit es la opcion recomendada.
- Equipos Apple Silicon: la variante MLX 4-bit esta pensada para equipos con memoria unificada suficiente (los detalles de requisitos exactos no estan disponibles).
- Opciones de despliegue: vLLM (ejemplo oficial con `--reasoning-parser qwen3`), llama.cpp y Ollama mediante el formato GGUF, MLX para Apple Silicon, y transformers como libreria de referencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SkrootLM-4B | ~4.66B | hasta 65.536 tokens | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX 4-bit) | Fine-tune de Qwen3.5-4B con razonamiento compacto; sin benchmarks publicados |
| Qwen/Qwen3.5-4B | ~4.66B (no confirmado en la informacion) | no disponible | Apache 2.0 | Hugging Face | Modelo base del que deriva SkrootLM-4B; referencia obligada de comparacion |
| Otros fine-tunes de Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos sobre alternativas concretas en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo experimental y muy reciente: sin descargas, sin "likes" y sin benchmarks publicados; no hay evidencia de comunidad que valide su comportamiento en produccion.
- La model card indica explicitamente que los pesos deben usarse en bfloat16, no en float16, porque algunos valores exceden el rango representable en float16; cargar en float16 puede producir valores infinitos o degradacion.
- El rendimiento depende de ejecutar con el razonamiento activado y con los hiperparametros de muestreo recomendados (temperatura 1.0, top-p 0.95, top-k 20, presence penalty 1.5); desviarse de esta configuracion puede degradar la calidad de las respuestas.
- Al ser un fine-tune de razonamiento, es previsible un mayor consumo de tokens por respuesta en modo thinking; no se han publicado mediciones de latencia ni de longitud media de generacion.
- Riesgo de alucinacion no cuantificado para este fine-tune; debe asumirse el riesgo tipico de los modelos de 4B en tareas de conocimiento factual.
- Idiomas soportados no declarados; la cobertura multilingue no puede confirmarse a partir de la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda de Qwen/Qwen3.5-4B y conviene revisar la licencia del modelo base enlazada antes de desplegarlo.
- La capacidad multimodal (image-text-to-text) figura en los metadatos del Hub pero no se describe en la model card; no debe asumirse soporte de vision verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szybkie-ai/SkrootLM-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Demo en navegador: https://www.szybkie.ai/en/skrootlm/
- Variante GGUF: https://huggingface.co/szybkie-ai/SkrootLM-4B-GGUF
- Variante MLX 4-bit: https://huggingface.co/szybkie-ai/SkrootLM-4B-MLX-4bit
