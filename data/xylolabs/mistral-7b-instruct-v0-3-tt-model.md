# Xylolabs/Mistral-7B-Instruct-v0.3-tt-model

## Resumen

Mistral-7B-Instruct-v0.3-tt-model es un paquete de despliegue publicado por Xylolabs que permite servir el modelo Mistral-7B-Instruct-v0.3 de Mistral AI en un único chip Tenstorrent Blackhole. No es un modelo entrenado desde cero, sino una adaptación de los pesos del modelo base a un formato de cuantización bfp8 (block floating point de 8 bits) compatible con la arquitectura Tensix de Tenstorrent, empaquetada junto con las herramientas necesarias para su ejecución vía `tt-model`.

El paquete resuelve un problema de infraestructura: llevar un transformer de 7.000 millones de parámetros a aceleradores no-GPU con instrucciones específicas de kernel y pesos precompilados. El modelo mantiene la arquitectura y las capacidades del Mistral-7B-Instruct-v0.3 original, incluida la ventana de contexto de 32.000 tokens y el soporte de function calling, pero se orienta a integradores que usan hardware Blackhole (P150, QuietBox2) mediante TT-NN y SFPI.

Su relevancia radica en que demuestra que un modelo de 7B puede servirse en un solo chip Blackhole sin depender de NVIDIA o AMD, con un flujo de despliegue reproducible mediante `tt-model pull` y `tt-model serve`. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral-7B-Instruct-v0.3) |
| Parametros totales | ~7.240 millones (según modelo base; no verificado en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (modelo base); no verificado en la ficha |
| Tipos de cuantizacion | bfp8 (block floating point 8 bits, formato `bfp8-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario Tenstorrent/TT-NN (bfp8 empaquetado); no soporta safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, Mistral-7B-Instruct-v0.3, es un transformer decoder-only denso de approximately 7.000 millones de parámetros, con atención de ventana deslizante y RoPE, ajustado mediante instruction tuning por Mistral AI. La versión publicada por Xylolabs no añade entrenamiento adicional: es un bundle de despliegue que reutiliza los pesos originales convertidos a bfp8 mediante el pipeline `tensix-bfp-gptq`.

El empaquetado incluye los kernels compilados para TT-NN 0.83.0 y SFPI 7.96.0, así como el runner (`tensix-runner`) y los kernels (`tensix-kernels`) en commits fijados. La primera ejecución compila los kernels de TT-NN (7 minutos sobre 4 núcleos de Ryzen 9 9950X); las ejecuciones posteriores arrancan en aproximadamente 87 segundos.

## Capacidades

- Generación de texto en inglés (idiomas adicionales no declarados en la ficha).
- Formato de chat mediante la plantilla de instrucciones de Mistral incluida en el checkpoint.
- Soporte de function calling heredado del modelo base (el servidor expone mensajes en formato OpenAI).
- Generación secuencial: el servidor procesa una generación cada vez (sin batching concurrente).
- Compatibilidad con la CLI `tt-model check` para pruebas básicas con y sin herramientas (`--no-tools`).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Servicio de inferencia en hardware Tenstorrent**: desplegar Mistral-7B-Instruct-v0.3 en un único chip Blackhole usando `tt-model serve`, evitando GPUs NVIDIA/AMD en entornos con aceleradores Tensix disponibles.
- **Integración en entornos edge o embebidos**: el chip Blackhole P150 y el chasis QuietBox2 permiten ejecutar un modelo de 7B en un despliegue de baja potencia, útil en prototipos industriales.
- **Asistente conversacional con formato OpenAI**: el servidor acepta mensajes en formato chat, por lo que se puede conectar a clientes existentes que esperan una API compatible con OpenAI en el puerto 20000.
- **Evaluación de la pila TT-NN/SFPI**: usar el bundle como referencia reproducible para validar versiones de TT-NN (0.83.0) y SFPI (7.96.0) en proyectos de desarrollo de kernels.
- **Pruebas de function calling ligeras**: la CLI `tt-model check` permite verificar herramientas y respuestas en un flujo controlado, adecuado para validación de integración.
- **Prototipado de pipelines de conversión a bfp8**: el bundle referencia el repositorio `tensix-bfp-gptq`, útil para equipos que quieran replicar el proceso de cuantización bfp8 sobre otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **Acelerador**: un chip Tenstorrent Blackhole (P150, QuietBox2 o superior).
- **Sistema operativo y arquitectura**: Linux x86-64 (el `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0).
- **VRAM/memoria**: no disponible; el peso en bfp8 ocupa previsiblemente unos 7 GB de memoria del dispositivo, pero no se confirma.
- **GPU consumer**: no aplica; el bundle está diseñado para chip Blackhole y no para GPUs convencionales.
- **Despliegue**: `tt-model pull` y `tt-model serve --port 20000`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- **Tiempos de arranque**: primera ejecución ~7 minutos (compilación de kernels TT-NN en 4 núcleos de Ryzen 9 9950X); siguientes ~87 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-tt-model | ~7B | 32.768 | Apache-2.0 | Blackhole (Tenstorrent) |
| mistralai/Mistral-7B-Instruct-v0.3 | ~7B | 32.768 | Apache-2.0 | GPU NVIDIA/AMD, CPU |
| Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix | ~7B | 32.768 | Apache-2.0 | Blackhole (Tenstorrent) |

La variante Tenstorrent-Tensix de Xylolabs es la fuente de pesos bfp8 que consume este bundle; la diferencia es el empaquetado y el flujo de despliegue. Frente a otras opciones de 7B en hardware no-GPU (por ejemplo, ejecuciones en CPU o NPU), este paquete ofrece kernels compilados específicos pero un ecosistema más reducido.

## Limitaciones y advertencias

- Proyecto comunitario independiente; no cuenta con respaldo, soporte ni endoso de Tenstorrent Inc.
- Un solo request simultáneo: el servidor procesa una generación cada vez, lo que limita el throughput en producción.
- No hay datos de benchmarks ni de calidad tras la cuantización bfp8 respecto al modelo original.
- Formato de pesos no estándar (bfp8 empaquetado): no se puede cargar directamente con vLLM, llama.cpp, Ollama, TGI ni transformers.
- La conversión a bfp8 puede introducir degradación en tareas sensibles (matemáticas, código), no medida en la información disponible.
- Idiomas soportados no declarados en la ficha; se asume inglés por el modelo base, sin garantía.
- Licencia Apache-2.0 para código y pesos; revisar condiciones de uso comercial del modelo base original.
- Requiere versiones específicas de TT-NN (0.83.0) y SFPI (7.96.0); incompatibilidades con otras versiones no están documentadas.
- Sin pipeline de batching, streaming documentado ni métricas de latencia por token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-tt-model
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Pesos bfp8 fuente: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/tree/b664fed664e181bb77927cdf6782918b6cdfd73c/bfp8-packed
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
