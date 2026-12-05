# niradler/Qwen3.8-27B-pi-porc-GGUF

## Resumen
Qwen3.8-27B-pi-porc-GGUF es la distribucion en formato GGUF del modelo Qwen3.8-27B-pi-porc, un ajuste fino de la familia Qwen orientado a tareas de agente de programacion. El autor, niradler, publica cuantizaciones listas para llama.cpp, LM Studio y Ollama a partir del modelo fusionado Qwen3.8-27B-pi-porc-merged, que a su vez deriva de un adaptador entrenado para funcionar como cerebro del agente de codigo pi conectado a ORC mediante la extension porc.

El modelo cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y una arquitectura hibrida de atencion: solo 16 de las 64 capas utilizan atencion completa, mientras que el resto emplea atencion lineal con estado de tamano fijo. Esta decision reduce drasticamente el coste de la cache KV, que se situa en 64 KB por token en f16, de modo que una ventana de 64k tokens ocupa unos 4 GB.

Su relevancia practica radica en que ofrece un agente de codificacion local con un rendimiento medido en porc-bench (56 tareas, 5 intentos cada una) que pasa del 67,1% con el adaptador pi al 80,7% al usar la extension porc. La cuantizacion Q4_K_M, de 17,0 GB, cabe en una GPU de 24 GB como la RTX 3090 o la RTX 4090 manteniendo contexto de 64k, lo que lo convierte en una opcion viable para desarrollo asistido en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y atencion completa (16 de 64 capas con atencion completa) |
| Parametros totales | 27.320.697.856 (aprox. 27,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64k tokens (configurado en los ejemplos de despliegue) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (tambien bf16 GGUF intermedio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo base es un transformer hibrido en el que solo 16 de las 64 capas emplean atencion completa; las 48 restantes usan atencion lineal con un estado de tamano fijo. Esta combinacion mantiene la calidad de la atencion global en una fraccion de las capas mientras reduce el coste computacional y de memoria de la cache KV. El resultado es una cache de 64 KB por token en f16, es decir, unos 4 GB para 64k tokens, lo que hace viable el contexto largo en GPUs de 24 GB.

El proceso de creacion de esta distribucion GGUF es directo: el modelo fusionado Qwen3.8-27B-pi-porc-merged se convirtio a bf16 GGUF con `convert_hf_to_gguf.py` y despues se cuantizo con `llama-quantize` de la release b12994 de llama.cpp, sin matriz de importancia. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste original; esos datos corresponden a la model card del adaptador Qwen3.8-27B-pi-porc, que no se ha incluido en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno, con soporte de plantilla de chat Jinja y modo thinking desactivable mediante `enable_thinking: false`.
- Ejecucion como agente de codificacion: el modelo fue entrenado y evaluado para operar como backend del agente pi con la extension porc sobre ORC.
- Integracion con la API Chat Completions de OpenAI (`api: openai-completions`), requisito explicito porque el modelo fue entrenado sobre esa interfaz.
- Soporte de tool calling y function calling a traves del servidor llama.cpp con `--jinja`, necesario para el bucle de agente.
- Capacidades de agente multi-paso orientadas a tareas de repositorio: seleccion de proyecto ORC, ejecucion de comandos y resolucion de tareas de codificacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Agente de codificacion local en el editor: sirviendo el modelo con `llama-server` y apuntando pi a `http://localhost:8080/v1`, el desarrollador obtiene un agente que resuelve tareas de repositorio sin enviar codigo a la nube, con contexto de 64k tokens para manejar archivos y trazas largas.
- Automatizacion de tareas sobre repositorios con ORC: la extension porc conecta pi con el proyecto ORC del repositorio, de modo que el modelo puede ejecutar y verificar cambios en el arbol de trabajo; el salto medido del 67,1% al 80,7% en porc-bench justifica su uso en este escenario concreto.
- Sustitucion de asistentes de codigo en entornos con requisitos de privacidad: al ejecutarse en una RTX 4090 con Q4_K_M y 64k de contexto, el modelo permite mantener el codigo y las conversaciones dentro de la infraestructura local.
- Prototipado de agentes con tool calling: el soporte de la API Chat Completions y de plantillas Jinja permite integrar el modelo en frameworks de agentes existentes que ya hablan el protocolo de OpenAI, sin adaptadores adicionales.
- Evaluacion comparativa de agentes de codigo: el modelo sirve como referencia local para reproducir porc-bench (56 tareas, 5 intentos) y comparar configuraciones de agente, aunque las cuantizaciones no se re-evaluaron en ese benchmark.
- Despliegue en estaciones de trabajo con Apple Silicon: la variante Q8_0 de 29,0 GB encaja en equipos con 48 GB o mas de memoria unificada, permitiendo ejecutar el agente con mayor fidelidad de pesos que la cuantizacion Q4_K_M.
- Desarrollo asistido en GPU de consumo: la variante Q5_K_M de 19,6 GB permite mantener contexto de 32k en una GPU de 24 GB cuando se prefiere mayor precision que Q4_K_M a costa de reducir la ventana.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| porc-bench (56 tareas, 5 intentos) | Adaptador pi (bf16) | 67,1% de pass rate |
| porc-bench (56 tareas, 5 intentos) | pi + extension porc (bf16) | 80,7% de pass rate |

Los resultados se midieron sobre el adaptador en bf16 y no se repitieron sobre estas cuantizaciones GGUF, tal como advierte el autor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

| Cuantizacion | Tamano | Contexto recomendado | Hardware |
|---|---|---|---|
| Q4_K_M | 17,0 GB | 64k tokens | GPU de 24 GB (RTX 3090 / 4090) |
| Q5_K_M | 19,6 GB | 32k tokens | GPU de 24 GB |
| Q8_0 | 29,0 GB | No especificado | GPU de 32 GB+ o Apple Silicon con 48 GB+ |

- VRAM estimada para inferencia: 17,0 GB (Q4_K_M), 19,6 GB (Q5_K_M) y 29,0 GB (Q8_0) solo para los pesos; a ello se suma la cache KV, de 64 KB por token en f16, es decir, unos 4 GB para 64k tokens.
- GPU recomendadas: RTX 3090 o RTX 4090 para Q4_K_M con 64k de contexto; GPU de 32 GB o superior (A100 40 GB, H100, RTX 5090 segun disponibilidad) para Q8_0.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con Q4_K_M y Q5_K_M; en Apple Silicon con 48 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 65536`), Ollama (`ollama run hf.co/niradler/Qwen3.8-27B-pi-porc-GGUF:Q4_K_M`) y LM Studio. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos alternativos de tamano o tarea comparable que permitan una comparacion rigurosa.

## Limitaciones y advertencias
- Las cuantizaciones GGUF no se volvieron a evaluar en porc-bench; los resultados del 80,7% corresponden al adaptador en bf16, por lo que el rendimiento real de Q4_K_M, Q5_K_M y Q8_0 puede diferir.
- El modelo fue entrenado y evaluado con el modo thinking desactivado (`enable_thinking: false`); activarlo puede degradar el comportamiento esperado.
- Requiere la API Chat Completions (`api: openai-completions`) en la configuracion del cliente; otros protocolos pueden no funcionar correctamente.
- El flujo de agente con porc depende de tener ORC en ejecucion (aplicacion de escritorio o CLI) y de ejecutar `/orc` una vez por repositorio; sin esa infraestructura el modelo opera como chat general, no como agente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica; se desconoce el comportamiento fuera del ingles tecnico de codigo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adaptador deben revisarse por separado para confirmar que sus terminos son compatibles.
- El contexto maximo practico depende de la cuantizacion y del hardware: Q5_K_M se documenta con 32k en GPU de 24 GB frente a los 64k de Q4_K_M.

## Enlaces
- Repositorio GGUF: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc-GGUF
- Modelo fusionado base: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc-merged
- Modelo con adaptador (resultados, benchmark y receta de entrenamiento): https://huggingface.co/niradler/Qwen3.8-27B-pi-porc
- Agente pi: https://github.com/earendil-works/pi
- Extension porc: https://github.com/niradler/orc/tree/master/packages/pi
- Proyecto ORC: https://github.com/niradler/orc
- Releases de ORC: https://github.com/niradler/orc/releases
- Archivo Q4_K_M: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc-GGUF/blob/main/Qwen3.8-27B-pi-porc-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc-GGUF/blob/main/Qwen3.8-27B-pi-porc-Q5_K_M.gguf
- Archivo Q8_0: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc-GGUF/blob/main/Qwen3.8-27B-pi-porc-Q8_0.gguf
