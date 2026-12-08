# pebble-labs/Pebble-10M

## Resumen

Pebble-10M es un modelo de lenguaje de pequeno tamano (11.068.176 parametros reales segun los pesos en safetensors) publicado por pebble-labs como un fine-tune del modelo base `bascilly-ai/Pebble-10M`. El modelo se distribuye bajo licencia Apache 2.0 y emplea la arquitectura Mamba2, una familia de modelos de espacio de estados (SSM) que prescinde del mecanismo de atencion clasico y ofrece coste lineal respecto a la longitud de secuencia.

La model card publicada es extremadamente escasa: unicamente incluye la atribucion al autor original (bascilly AI) y la etiqueta "LET IT RAIN pebbles", sin descripcion de capacidades, datos de entrenamiento ni resultados de evaluacion. El repositorio pesa 0.0 GB y no registra descargas ni interacciones en el momento de la consulta.

Por su escala (en torno a 11 millones de parametros) y su naturaleza de fine-tune sobre un modelo base tambien minimo, Pebble-10M debe interpretarse como un experimento de arquitectura o un artefacto de investigacion mas que como un modelo listo para produccion. Su interes radica en ser un ejemplo temprano y ligero de Mamba2 empaquetado con `custom_code` en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (SSM, segun tag del repositorio) |
| Parametros totales | 11.068.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

El unico dato firme sobre la arquitectura es la etiqueta `mamba2` incluida por el autor, lo que situa al modelo en la familia de modelos de espacio de estados selectivos introducida por el equipo de Mamba. A diferencia de un transformer, estos modelos procesan la secuencia mediante una recurrencia estructurada, lo que en teoria permite inferencia con memoria constante y coste lineal en la longitud de entrada. El repositorio incluye `custom_code`, lo que implica que la carga del modelo requiere `trust_remote_code=True` y que la implementacion no es la estandar de `transformers`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otro) ni las tecnicas de optimizacion empleadas. El modelo figura como fine-tune del checkpoint `bascilly-ai/Pebble-10M`, pero la model card no detalla el procedimiento de ajuste ni los datos utilizados.

## Capacidades

- Generacion de texto autoregresiva: es la unica capacidad inferible de un modelo de lenguaje base de esta familia, aunque no esta documentada explicitamente.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio en el repositorio).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Dada la escala de 11 M de parametros, es razonable esperar un conocimiento factual muy limitado y una competencia linguistica basica, pero esto no esta verificado por el autor.

## Casos de uso

- Investigacion de arquitecturas SSM: el modelo sirve como banco de pruebas minimo para estudiar el comportamiento de Mamba2 en tareas controladas, con un coste computacional despreciable.
- Experimentos educativos: util para demostrar el ciclo completo de carga de un modelo con `custom_code` y pesos safetensors en entornos docentes.
- Pruebas de infraestructura de despliegue: por su tamano, permite validar pipelines de inferencia (servidores, contenedores, monitorizacion) sin consumir recursos de GPU relevantes.
- Generacion de texto de relleno en tests de integracion: puede emplearse para poblar respuestas sinteticas en pruebas de sistemas que esperan una salida de un modelo de lenguaje.
- Fine-tuning de bajo coste: al ser un checkpoint pequeno, es viable reentrenarlo o ajustarlo en una sola GPU consumer para explorar tecnicas de adaptacion (LoRA, etc.).
- Comparativas de eficiencia: util como linea base para medir latencia y memoria de Mamba2 frente a transformers de tamano equivalente en entornos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 22 MB en fp32 (11 M de parametros x 4 bytes) y aproximadamente 11 MB en fp16, sin contar overhead de runtime ni estados de la recurrencia.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; cabe incluso en CPU. Una RTX 4090 o una A100 no aportan ventaja practica frente a hardware mucho menor.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en dispositivos integrados.
- Opciones de despliegue: al requerir `custom_code`, la via natural es `transformers` con `trust_remote_code=True`; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, y la conversion a GGUF no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M (pebble-labs) | 11,07 M | no disponible | Mamba2 | Apache 2.0 | Hugging Face |
| bascilly-ai/Pebble-10M (base) | no disponible | no disponible | Mamba2 (presumible) | no disponible | Hugging Face |
| Alternativas SSM de referencia (p. ej. Mamba-130M) | 130 M | 2.048 tokens (tipico) | Mamba | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con modelos de la misma categoria; la tabla recoge solo atributos estructurales verificables.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni evaluacion, lo que impide auditar el modelo.
- Riesgo elevado de alucinacion y de generar texto incoherente por su escala de 11 M de parametros.
- Requiere `trust_remote_code=True` para cargarse, lo que implica ejecutar codigo del autor; conviene revisar la implementacion antes de usarlo.
- Idiomas soportados no declarados; no hay garantia de competencia en castellano ni en ningun otro idioma.
- Aunque la licencia es Apache 2.0, el modelo base puede tener condiciones adicionales no reflejadas en esta ficha; verificar el repositorio original `bascilly-ai/Pebble-10M`.
- No apto para produccion: sin benchmarks, sin documentacion y con cero descargas registradas, no hay evidencia de calidad.
- Los resultados de busqueda web sobre "Pebble" corresponden al reloj inteligente y no guardan relacion con este modelo; se descartan como fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pebble-labs/Pebble-10M
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-10M
