# pebble-labs/Pebble-10M-Chat

## Resumen

Pebble-10M-Chat es un modelo de lenguaje de muy pequeno tamano (11.068.176 parametros) publicado por el usuario pebble-labs en Hugging Face. Se trata de un fine-tune del modelo bascilly-ai/Pebble-10M-Chat, que a su vez esta etiquetado por el autor como un modelo basado en la arquitectura Mamba2. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors con codigo personalizado (custom_code), lo que implica que su carga requiere confiar en la implementacion incluida en el repositorio.

La relevancia de este modelo es fundamentalmente experimental: con apenas 11 millones de parametros, su huella de memoria es minima y puede ejecutarse en practicamente cualquier hardware, incluidos dispositivos de borde y CPU. No obstante, el repositorio no incluye informacion sobre datos de entrenamiento, idiomas soportados, benchmarks ni detalles de la arquitectura mas alla de la etiqueta mamba2, y el modelo cuenta con cero descargas y cero likes en el momento de la consulta.

La model card es extremadamente escasa: unicamente indica la licencia, el modelo base, las etiquetas (pebble, mamba2, bascilly-ai) y una linea de credito al autor original. No se debe confundir con la marca de relojes inteligentes Pebble, cuyos resultados aparecen en la busqueda web y no guardan relacion con este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (segun etiquetas del autor); detalles no disponibles |
| Parametros totales | 11.068.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF no publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con custom_code |

## Arquitectura y entrenamiento

El autor etiqueta el modelo como mamba2, lo que sugiere una arquitectura de espacio de estados (SSM) en lugar de un transformer clasico. Sin embargo, la model card no proporciona ningun detalle sobre la implementacion concreta, el numero de capas, la dimension del estado oculto ni la configuracion del bloque SSM. El repositorio incluye codigo personalizado (custom_code), necesario para instanciar la arquitectura, pero no se documenta su contenido.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otro) ni las tecnicas de ajuste empleadas en el fine-tune respecto al modelo base bascilly-ai/Pebble-10M-Chat. Tampoco se documenta si el modelo base fue entrenado desde cero o derivado de otro checkpoint.

## Capacidades

- Generacion de texto: el nombre del modelo (Chat) sugiere un ajuste para conversacion, aunque no se documentan capacidades concretas.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

Dado el tamano de 11 millones de parametros, es razonable esperar capacidades muy limitadas en tareas abiertas, pero no se dispone de evidencia publicada para confirmarlo.

## Casos de uso

- Experimentacion educativa con arquitecturas SSM: el modelo permite estudiar el comportamiento de una implementacion Mamba2 de pequeno tamano en entornos con recursos minimos, cargandolo en CPU o en GPU de gama baja.
- Pruebas de integracion de custom_code: util para validar pipelines de carga de modelos con codigo personalizado (por ejemplo, transformers con trust_remote_code) antes de escalar a variantes mayores.
- Prototipado de chatbots de juguete: permite montar una demo conversacional end-to-end sin infraestructura GPU, aunque la calidad esperada sera muy limitada.
- Benchmarking de eficiencia en dispositivos de borde: su huella de memoria (del orden de decenas de MB en fp32) lo hace adecuado para medir latencia y consumo en Raspberry Pi o moviles.
- Fine-tuning de bajo coste: sirve como banco de pruebas para recetas de ajuste (LoRA, full fine-tune) sobre modelos de menos de 20M de parametros.
- Docencia sobre ciclo de vida de modelos: ejemplo real de publicacion en Hugging Face con model card minima, util para discutir buenas practicas de documentacion y licencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 44 MB para los pesos (11,07M x 4 bytes); en fp16, unos 22 MB. El overhead de activaciones y del estado SSM es no disponible.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien ejecutable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: al requerir custom_code, la via principal es transformers con trust_remote_code=True; no se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M-Chat (pebble-labs) | 11,07M | no disponible | Mamba2 (segun etiquetas) | Apache 2.0 | Hugging Face, custom_code |
| bascilly-ai/Pebble-10M-Chat | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de ~10M tipo GPT-2 small | 124M | 1024 | Transformer | MIT | Amplia, ecosistema estandar |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria; los datos de rendimiento del modelo no estan publicados.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, idiomas, sesgos ni evaluacion, lo que impide auditar el modelo.
- Riesgo elevado de alucinacion y de generar texto incoherente dado el reducido numero de parametros (11M).
- Requiere ejecutar codigo personalizado (custom_code) del repositorio, lo que supone un riesgo de seguridad si no se revisa la implementacion antes de cargarla.
- Sin idiomas declarados: no se puede garantizar un comportamiento correcto en castellano ni en ninguna otra lengua.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre procedencia de datos impide verificar el cumplimiento de derechos de autor del corpus de entrenamiento.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- No confundir con la marca de relojes Pebble; los resultados de busqueda web sobre smartwatches no son relevantes para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pebble-labs/Pebble-10M-Chat
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-10M-Chat
