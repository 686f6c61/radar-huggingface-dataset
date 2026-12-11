# reneeice/zils-mini-kd1

## Resumen

Zils mini kd1 (identificador `reneice/zils-mini-kd1`) es un modelo de lenguaje publicado por el usuario reneeice en Hugging Face. Segun la model card, se trata de un ajuste fino mediante LoRA de la familia "KD" (family-balanced) sobre el modelo base `d3-mini-4.5b-v1`, descrito por el autor como "Zils d3-mini soup body". El nombre y la descripcion sugieren una variante derivada de un modelo pequeno de aproximadamente 4.500 millones de parametros, coherente con el recuento real de pesos en safetensors (4.539.265.536 parametros).

El modelo se distribuye bajo licencia Apache 2.0 y utiliza la arquitectura etiquetada como `qwen3_5` con codigo personalizado (`custom_code`), lo que implica que requiere confiar en implementaciones no estandar para cargarlo. El repositorio ocupa 9,1 GB y contiene unicamente pesos en formato safetensors. No se especifican idiomas soportados, pipeline de inferencia ni detalles del dataset de entrenamiento.

La relevancia de este lanzamiento es limitada por el momento: cuenta con cero descargas y cero likes, no incluye benchmarks ni documentacion tecnica sustancial, y su model card es de una sola linea. Resulta util como objeto de estudio de ajustes finos experimentales sobre arquitecturas tipo Qwen, pero no constituye una opcion recomendable para produccion sin una evaluacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, con custom_code) |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,1 GB |
| Pipeline declarado | no disponible |
| Fecha de publicacion | 2026-12-10 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de `d3-mini-4.5b-v1` y se obtiene mediante un ajuste fino con LoRA de la familia "KD" con balanceo por familias (family-balanced). No se detalla la composicion del dataset, el numero de tokens de entrenamiento, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado adicional. La etiqueta `qwen3_5` apunta a una arquitectura de tipo transformer decoder-only dentro de la familia Qwen, pero el uso de `custom_code` implica que la implementacion de referencia no esta incluida en librerias estandar como transformers y requiere cargar codigo remoto del repositorio.

No se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento explicito, etc.). Tampoco se especifica si el ajuste LoRA se fusiono con los pesos base o si se mantiene como adaptador; el tamano del repositorio (9,1 GB) y el recuento de parametros sugieren pesos completos en precision de 16 bits.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base `d3-mini-4.5b-v1`.
- Razonamiento y respuesta a instrucciones: presumible, aunque no documentado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ajuste orientado a "familias" (family-balanced): el autor sugiere un entrenamiento balanceado por familias de tareas, pero no se detalla que familias ni con que metricas.

## Casos de uso

- Experimentacion academica con ajustes LoRA: el modelo sirve como ejemplo de fine-tuning sobre una base de 4,5 mil millones de parametros, util para estudiar como afecta el balanceo por familias al comportamiento del modelo en tareas diversas.
- Investigacion de arquitecturas qwen3_5 con codigo personalizado: permite explorar la implementacion no estandar y comparar su comportamiento frente a variantes oficiales de Qwen.
- Evaluacion comparativa de modelos pequenos: con 4,54 mil millones de parametros, puede ejecutarse en hardware de gama media y usarse como linea base en estudios de escalado o de ajuste fino.
- Prototipado de asistentes conversacionales en entornos controlados: siempre que se valide previamente la calidad de las respuestas, puede emplearse para pruebas internas de dialogo multi-turno.
- Generacion de texto en pipelines de investigacion: util para tareas de completado o resumen en laboratorios que necesiten un modelo pequeno y con licencia permisiva.
- Fine-tuning posterior por parte de la comunidad: al estar bajo Apache 2.0, otros desarrolladores pueden reutilizarlo como punto de partida para sus propios ajustes, aunque deberian auditar primero su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, se recomienda al menos 12-16 GB.
- Cuantizacion a 8 bits: en torno a 5 GB de pesos; cabe en GPUs consumer como RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB.
- Cuantizacion a 4 bits: en torno a 2,5-3 GB de pesos; viable en RTX 3050 de 8 GB o superiores, siempre que se genere el GGUF correspondiente (no publicado).
- GPU recomendadas para produccion: A100 40 GB, H100 80 GB o L40S para despliegues con concurrencia alta; RTX 4090 (24 GB) para inferencia en FP16 sin problemas.
- Opciones de despliegue: al requerir `custom_code`, es probable que necesite `transformers` con `trust_remote_code=True`; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, y al no existir versiones GGUF, llama.cpp y Ollama no pueden usarse directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-kd1 | 4,54 mil millones | no disponible | Apache 2.0 | Hugging Face, custom_code |
| Qwen2.5-3B / Qwen2.5-7B | 3,09 / 7,62 mil millones | 32.768 tokens (Qwen2.5) | Apache 2.0 (mayoria de variantes) | Amplia, con GGUF y soporte en vLLM |
| Llama 3.2 3B | 3,21 mil millones | 128.000 tokens | Llama 3.2 Community License | Amplia, con GGUF y soporte en vLLM |
| Phi-3.5-mini | 3,82 mil millones | 128.000 tokens | MIT | Amplia, con GGUF y soporte en vLLM |

La comparacion es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que no puede establecerse una comparacion cuantitativa con las alternativas. La principal desventaja frente a Qwen, Llama o Phi es la falta de soporte estandar y de versiones cuantizadas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentacion tecnica: no hay evidencia publica de su calidad en tareas estandar.
- Riesgo elevado de alucinacion y de comportamiento impredecible, al ser un ajuste fino experimental sin evaluacion conocida.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar codigo del autor y aumenta la superficie de riesgo en produccion.
- No se declaran idiomas soportados; el soporte del castellano es incierto.
- No hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que limita su despliegue en hardware consumer.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar los pesos y el codigo antes de integrarlos.
- La fecha de creacion (2026-12-10) y la actualizacion dos minutos despues sugieren una publicacion sin iteraciones ni mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reneeice/zils-mini-kd1
- Modelo base referenciado (`d3-mini-4.5b-v1`): no disponible como enlace verificado en la informacion proporcionada.
- Paper, blog o repositorio adicional: no disponible.
