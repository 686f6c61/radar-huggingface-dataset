# vanch007/Inkling-2-Mini-Uncensored-oQ8e-mtp

## Resumen

Inkling-2-Mini-Uncensored-oQ8e-mtp es una conversion cuantizada en formato MLX del modelo OpenUncensored/Inkling-2-Mini-Uncensored, que a su vez es un fine-tune sin censura del modelo Inkling 2 Mini publicado por Thinking Machines Lab. El repositorio lo mantiene vanch007 y esta orientado a la ejecucion local en Apple Silicon mediante la libreria oMLX 0.8.2. La cuantizacion emplea el preset oQ8e (8 bits) y conserva la configuracion de vision del checkpoint original, asi como el borrador DSpark empaquetado en `mtp.safetensors` para decodificacion especulativa.

El modelo es multimodal de tipo image-text-to-text, con arquitectura `inkling2_loop` (no se documenta en detalle en la informacion disponible) y un tamano de repositorio de 18,8 GB, con unos 17,49 GiB de ficheros de pesos. Su relevancia radica en que permite ejecutar un modelo multimodal de gama mini sin filtros de contenido en hardware de consumo Apple, con soporte de decodificacion especulativa (Lightning MTP) para reducir latencia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (detalle no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, preset de oMLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), mas `mtp.safetensors` para el borrador DSpark |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es Inkling 2 Mini, desarrollado por Thinking Machines Lab, y que OpenUncensored publico un fine-tune sin censura del mismo. Sobre ese checkpoint, vanch007 aplico una conversion con oMLX 0.8.2 usando el preset de cuantizacion oQ8e, con calibracion de activaciones ejecutada sobre el checkpoint Uncensored. Para la arquitectura `inkling2_loop`, oMLX 0.8.2 omite el paso separado de refinamiento Hessiano.

La conversion preserva la configuracion de vision y el borrador DSpark incluido en el checkpoint original, almacenado en `mtp.safetensors`. Este borrador habilita la funcionalidad Lightning MTP (multi-token prediction) para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base o en el fine-tune.

## Capacidades

- Generacion de texto conversacional en modo multimodal image-text-to-text.
- Procesamiento de imagenes junto con texto (vision integrada, configuracion preservada en la conversion).
- Razonamiento multi-turno en formato conversacional.
- Decodificacion especulativa mediante Lightning MTP con el borrador DSpark.
- Ejecucion local en Apple Silicon a traves de oMLX 0.8.2.
- Fine-tune sin censura: el modelo no aplica los filtros de rechazo tipicos del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un Apple M3 Max con oMLX 0.8.2, gestionando conversaciones multi-turno sin depender de servicios en la nube, lo que resulta adecuado para usuarios que priorizan privacidad.
- Analisis de imagenes en escritorio: al conservar la configuracion de vision, permite describir, clasificar o extraer informacion de imagenes en flujos de trabajo locales sobre Apple Silicon.
- Generacion de contenido sin restricciones editoriales: el fine-tune Uncensored evita los rechazos del modelo base, util en investigacion sobre sesgos, evaluacion de seguridad o creacion de ficcion sin filtros.
- Prototipado rapido de aplicaciones multimodales: la integracion con MLX y el formato safetensors facilitan la carga directa en Python sobre macOS para pruebas de concepto.
- Evaluacion de decodificacion especulativa: el borrador DSpark en `mtp.safetensors` permite medir el impacto de Lightning MTP en latencia y throughput frente a decodificacion autoregresiva estandar.
- Benchmarking de cuantizacion 8 bits en Apple Silicon: util para comparar la calidad de oQ8e frente al checkpoint original en tareas de vision y texto.
- Investigacion sobre modelos sin censura: permite estudiar el comportamiento de un modelo multimodal mini sin alineamiento de rechazo en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los ficheros de pesos ocupan aproximadamente 17,49 GiB, por lo que se necesita al menos 18-20 GB de memoria unificada disponible para cargar el modelo en 8 bits.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor verifico la inferencia de texto y la carga del borrador en un Apple M3 Max.
- Compatibilidad con GPU consumer: no aplica a GPU NVIDIA; el formato MLX esta disenado para Apple Silicon.
- Opciones de despliegue: oMLX 0.8.2 con soporte de Inkling 2 Mini, activando Lightning MTP en los ajustes del modelo para cargar el borrador DSpark.
- Latencia y throughput: no disponible en la informacion proporcionada; el uso de Lightning MTP esta orientado a reducir la latencia de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-oQ8e-mtp | no disponible | no disponible | MLX safetensors (8 bits) | Apache 2.0 | Hugging Face (vanch007) |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un fine-tune sin censura, el modelo puede generar contenido sensible, ofensivo o inapropiado; requiere supervision humana y filtros externos si se despliega en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- La cuantizacion oQ8e introduce perdida de precision respecto al checkpoint original; no se documenta el impacto en calidad.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- La omision del refinamiento Hessiano en `inkling2_loop` puede afectar a la calidad de la cuantizacion frente a otros presets.
- No se documentan idiomas soportados, contexto maximo ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero el fine-tune sin censura traslada la responsabilidad del contenido generado al operador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Uncensored-oQ8e-mtp
- Modelo base (fine-tune): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X: https://x.com/vanchYe
