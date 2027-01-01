# Xylolabs/Qwen3-4B-Uncensored-EXL3-5.0bpw

## Resumen

Xylolabs/Qwen3-4B-Uncensored-EXL3-5.0bpw es una cuantizacion EXL3 (formato de ExLlamaV3) de 5,0 bits por peso del modelo Qwen/Qwen3-4B, publicada por el usuario Xylolabs. El modelo base Qwen3-4B es un transformer denso de la familia Qwen3 que incorpora modo de razonamiento (etiquetas think) y soporte de tool calling. Esta版本 concreta elimina el alineamiento de rechazo (uncensored) y comprime los pesos a EXL3 para reducir el uso de VRAM manteniendo una calidad cercana al original en 5 bits.

El interes practico es doble: por un lado, permite ejecutar un modelo de 4B con ventana de contexto amplia en GPUs de consumo mediante el backend ExLlamaV3; por otro, ofrece una variante sin filtros para investigacion sobre comportamiento, red teaming o despliegues donde las politicas de rechazo del modelo original interfieren con la tarea. El repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga.

Los metadatos del Hub indican 1.672.640.896 parametros en el tensor de pesos y un tamano de repositorio de 3,4 GB, coherente con una cuantizacion de 5,0 bpw de un modelo de 4B. No se proporcionan detalles sobre el proceso de desbloqueado ni sobre el dataset usado en el fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B), cuantizacion EXL3 |
| Parametros totales | 1.672.640.896 (metadatos Hub, pesos cuantizados); modelo base Qwen3-4B de ~4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | EXL3 5,0 bpw (5-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen3-4B, un transformer denso con atencion estandar y modo de razonamiento opcional activado por etiquetas think. La capa de cuantizacion EXL3 de ExLlamaV3 aplica cuantizacion de 5 bits por peso con correccion de errores para reducir el tamano a ~3,4 GB sin reentrenar el modelo.

La variante "Uncensored" implica un fine-tuning posterior que retira el comportamiento de rechazo del modelo base. No se documenta en la informacion disponible el dataset, el numero de tokens de entrenamiento, ni si se uso RLHF o DPO en ese proceso. Tampoco se detalla el metodo de cuantizacion (calibracion, grupo de bits) ni los datos usados para calibrar el EXL3.

## Capacidades

- Generacion de texto conversacional y completado de prompts.
- Razonamiento multi-paso con modo pensamiento (etiquetas think) heredado del modelo base Qwen3-4B.
- Generacion y explicacion de codigo.
- Matematicas y resolucion de problemas aritmeticos.
- Soporte de tool calling / function calling segun las capacidades de Qwen3-4B (no verificado en esta version cuantizada).
- Comportamiento "uncensored": menor probabilidad de rechazo en peticiones que el modelo base derivaria a politicas de seguridad.
- Capacidades multilingues: no disponibles en los metadatos; dependen del modelo base.
- No incluye vision ni audio.

## Casos de uso

- Investigacion sobre seguridad y red teaming: el modelo permite estudiar comportamientos sin filtres y medir sesgos o respuestas problematicas en condiciones controladas, algo util para laboratorios que evaluan riesgos antes de desplegar modelos.
- Despliegue local en GPU de consumo: con un repositorio de 3,4 GB y cuantizacion EXL3, se puede ejecutar en GPUs de 8-12 GB con ExLlamaV3, ideal para prototipos y pruebas offline.
- Generacion de codigo en scripts personales: el modelo base Qwen3-4B tiene buen rendimiento en tareas de codigo; la version cuantizada mantiene esa capacidad con menor huella de memoria.
- Automatizacion de tareas creativas sin restricciones de estilo: escritura de ficcion, guiones o contenido editorial donde las politicas de rechazo del modelo base limitan la variedad de respuestas.
- Chat multi-turno en entornos aislados: conversaciones de asistencia personal o interna donde no se requiere alineamiento corporativo y se prioriza la respuesta directa.
- Evaluacion comparativa de cuantizaciones: como referencia para medir la perdida de calidad de EXL3 5,0 bpw frente al Qwen3-4B original en benchmarks internos.
- Fine-tuning ligero o LoRA sobre la base cuantizada: no recomendado directamente sobre EXL3, pero util como punto de partida para experimentos de destilacion o adaptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,4 GB de pesos mas overhead de contexto y cache KV; en la practica, entre 5 y 8 GB segun longitud de contexto y batch.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4; cualquier GPU con al menos 8 GB de VRAM y soporte de ExLlamaV3.
- Cabe en GPU de consumo: si, en GTX 1660 6 GB (contexto corto), RTX 3060/4060 8-12 GB y superiores.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato), tabbyAPI, text-generation-webui con el loader EXL3. No es compatible directamente con llama.cpp, Ollama ni vLLM sin conversion previa a GGUF o safetensors sin cuantizar.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y del backend. En una RTX 4090 se espera un throughput alto para un modelo de 4B cuantizado, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Uncensored-EXL3-5.0bpw | ~4B (1,67B en tensor cuantizado) | no disponible | Apache 2.0 | EXL3 safetensors | Variante uncensored, gated |
| Qwen/Qwen3-4B | ~4B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo base oficial, alineado |
| Qwen3-4B GGUF (comunidad) | ~4B | depende de la version | Apache 2.0 | GGUF | Compatible con llama.cpp/Ollama |
| Llama-3.2-3B-Instruct | ~3B | 128K (segun model card) | Llama 3.2 Community | safetensors/GGUF | Alternativa de tamano similar, alineada |

La comparativa con modelos uncensored de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de "uncensored" puede aumentar la probabilidad de contenido ofensivo, peligroso o legalmente problematico; no es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de conocimiento factual y contextos largos.
- La cuantizacion EXL3 5,0 bpw introduce perdida de precision frente al modelo base; no se han publicado evaluaciones de esa perdida.
- Repositorio gated: requiere aceptar condiciones en Hugging Face; el acceso puede no ser inmediato.
- Licencia Apache 2.0 del modelo base, pero el fine-tuning uncensored no documenta si se respetan las condiciones de uso responsable de Qwen.
- Compatibilidad limitada: solo ExLlamaV3 y backends que soporten EXL3; no funciona en llama.cpp, Ollama o vLLM sin conversion.
- Idiomas soportados no documentados; el rendimiento multilingue depende del modelo base y puede degradarse tras el fine-tuning.
- No hay informacion sobre el dataset de desbloqueado ni sobre posibles sesgos introducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Uncensored-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- ExLlamaV3 (libreria): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
