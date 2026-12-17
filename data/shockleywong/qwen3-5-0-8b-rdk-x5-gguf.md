# ShockleyWong/Qwen3.5-0.8B-RDK-X5-GGUF

## Resumen

Qwen3.5-0.8B-RDK-X5-GGUF es una build no oficial del modelo Qwen/Qwen3.5-0.8B de Alibaba, publicada por el usuario ShockleyWong y adaptada especificamente para la placa D-Robotics RDK X5, un SoC con 8 nucleos Cortex-A55 y una NPU BPU (arquitectura Bayes-e). El paquete incluye el modelo de texto cuantizado en GGUF para ejecutarse con llama.cpp en la CPU y el codificador de vision compilado para la BPU, lo que permite inferencia multimodal imagen-texto en hardware embebido de bajos recursos.

El modelo base tiene 772.845.888 parametros (aproximadamente 0,8B), lo que lo situa en la categoria de modelos pequenos orientados a despliegue en el borde. La build emplea cuantizacion mixta (Q8_0 en `ssm_out`, Q4_0 en el resto de tensores cuantizados) e incluye una matriz de importancia (imatrix) derivada de la cuantizacion de unsloth. Segun el autor, alcanza unos 14,9 tokens/s en la placa para texto y 0,91 s por imagen en la BPU.

Su relevancia radica en demostrar que un modelo multimodal conversacional puede ejecutarse en una placa embebida de bajo coste combinando CPU y NPU, con licencia Apache 2.0 y un runtime parcheado de llama.cpp distribuido junto con los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; la build usa llama.cpp con soporte BPU para vision) |
| Parametros totales | 772.845.888 (~0,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 2048`) |
| Tipos de cuantizacion | Q8_0 en `ssm_out`, Q4_0 en el resto de tensores cuantizados; vision encoder en int8/int16; `mmproj-F16.gguf` en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y `mmproj`), binario compilado para BPU (vision) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Qwen3.5-0.8B en la informacion proporcionada. La build de ShockleyWong se apoya en llama.cpp (version b13171, licencia MIT) con un parche para descargar el codificador de vision en la BPU Bayes-e de la RDK X5. El modelo de texto conserva la cabeza MTP (multi-token prediction) y se cuantiza con una matriz de importancia procedente de unsloth/Qwen3.5-0.8B-GGUF, con entradas renombradas para coincidir con los nombres de tensores fusionados.

El codificador de vision se ha cuantizado a int8/int16 con un grafo reescrito y se distribuye en tres variantes segun el tamano de entrada (448x448, 576x352 y 352x576). La similitud coseno media frente a la salida original es de aproximadamente 0,94 a 0,95 en imagenes de validacion. El codificador produce 196 o 198 tokens en el formato de llama.cpp. Como alternativa se incluye `mmproj-F16.gguf` para ejecucion en CPU, copia sin modificar de unsloth/Qwen3.5-0.8B-GGUF. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en llama.cpp (`--reasoning off` desactiva el modo de razonamiento en el ejemplo de ejecucion).
- Procesamiento de imagenes (pipeline `image-text-to-text`) mediante el codificador de vision en BPU o en CPU como respaldo.
- Ejecucion en hardware embebido: 8x Cortex-A55 para texto y BPU Bayes-e para vision.
- Compatibilidad con llama.cpp estandar para el modelo de texto (sin el parche de BPU).
- Soporte de cuantizacion mixta con imatrix para preservar calidad en un modelo de ~0,8B.
- No se documentan capacidades de tool calling, agentes, multilingueismo ni audio en la informacion disponible.

## Casos de uso

- Asistente visual en el borde: el modelo puede describir o responder preguntas sobre imagenes capturadas por una camara conectada a la RDK X5, con 0,91 s por imagen en BPU y ~14,9 tokens/s de generacion de texto, adecuado para robots o dispositivos de inspeccion.
- Clasificacion y etiquetado de imagenes en planta: integrado en un pipeline local sobre la placa, el codificador de vision en BPU procesa imagenes de 448x448 o resoluciones rectangulares (576x352, 352x576) sin depender de la nube.
- Robotica educativa y prototipado: al ejecutarse en una placa de bajo coste con llama.cpp y runtime incluido, sirve para ensenar inferencia multimodal en hardware embebido con un modelo de 0,8B.
- Asistencia conversacional offline: el modelo de texto corre en los 8 Cortex-A55 con contexto de 2048 tokens, util para interfaces de voz o chat en dispositivos sin conectividad.
- Validacion de cuantizacion en produccion: la build sirve como referencia para evaluar el impacto de Q4_0/Q8_0 con imatrix en un modelo pequeno antes de desplegar variantes mayores.
- Investigacion en aceleracion NPU: el parche de llama.cpp para BPU y los scripts de ejecucion permiten reproducir y extender el flujo de descarga del codificador de vision a otras arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de ejecucion en la placa: aproximadamente 14,9 tokens/s para texto y 0,91 s por imagen en BPU, con similitud coseno media de 0,94 a 0,95 del codificador de vision cuantizado frente al original.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 1,1 GB; el modelo de texto en Q4_0/Q8_0 cabe en el espacio de memoria de la RDK X5 (8x Cortex-A55), sin GPU dedicada.
- GPU recomendadas: no aplica para el despliegue objetivo; la build esta pensada para la NPU BPU Bayes-e de la RDK X5.
- Compatibilidad con GPU consumer: el modelo de texto GGUF puede ejecutarse en llama.cpp sobre CPU o GPU consumer, pero no se proporcionan requisitos especificos.
- Opciones de despliegue: llama.cpp b13171 con parche BPU (incluido en `qwen35-x5-runtime.tar.gz`); llama.cpp estandar para el texto (`llama-cli -m qwen3.5-0.8b-x5-s8.gguf -t 8 -c 2048 --reasoning off`); `mmproj-F16.gguf` como respaldo de vision en CPU.
- Latencia y throughput: ~14,9 tokens/s en texto y 0,91 s por imagen en la RDK X5, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-RDK-X5-GGUF (esta build) | ~0,8B (772.845.888) | no disponible | Apache 2.0 | GGUF + runtime BPU para RDK X5 |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/Qwen3.5-0.8B-GGUF | ~0,8B | no disponible | Apache 2.0 | GGUF con cuantizaciones e imatrix |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Build no oficial: no esta mantenida por el equipo de Qwen; el autor es ShockleyWong.
- El codificador de vision en BPU requiere el llama.cpp parcheado incluido en el paquete de runtime; no funciona con llama.cpp estandar.
- La cuantizacion del codificador de vision introduce perdida de fidelidad (similitud coseno ~0,94-0,95), lo que puede afectar a tareas visuales finas.
- El modelo base de 0,8B tiene capacidad limitada de razonamiento y conocimiento respecto a modelos mayores; no se han publicado benchmarks que cuantifiquen su rendimiento.
- No se especifican idiomas soportados ni longitud de contexto oficial; el ejemplo usa 2048 tokens.
- El ejemplo de ejecucion desactiva el razonamiento (`--reasoning off`); no se documenta el comportamiento con razonamiento activado en la placa.
- Licencia Apache 2.0 permite uso comercial, pero el parche de BPU y los scripts del autor deben revisarse por separado (llama.cpp es MIT).
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/ShockleyWong/Qwen3.5-0.8B-RDK-X5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Repositorio del autor (codigo, metodo y resultados): https://github.com/shockley6668/qwen3.5-rdk-x5
- Script de instalacion: https://raw.githubusercontent.com/shockley6668/qwen3.5-rdk-x5/main/install.sh
- Cuantizacion de referencia: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
