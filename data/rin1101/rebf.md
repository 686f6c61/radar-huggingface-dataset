# Rin1101/ReBF

## Resumen

ReBF (Rethinking BF16) es un formato de modelo e motor de inferencia de código abierto desarrollado por Rin1101, diseñado para ejecutar modelos de mezcla de expertos (MoE) en precisión BF16 completa sin cuantización ni destilación, superando los límites convencionales de memoria. Su propuesta central es que un peso BF16 no necesita ocupar 16 bits en memoria: la entropía medida de los pesos en estos checkpoints es de 10,48 bits, y ReBF los re-codifica en un layout de 11,2 a 11,4 bits por peso que los kernels leen directamente, recuperando cada valor bit a bit.

El resultado demostrado es la ejecución de un modelo de 162,68 GB de pesos BF16 en un Mac mini de 16 GB, con un presupuesto de memoria configurable entre 9,5 GB y 50 GB, contexto de 32K tokens y sin swap. La clave es que en un MoE cada token activa solo una fracción de los expertos, por lo que ReBF mantiene en memoria lo que cabe en el presupuesto y lee el resto desde disco cuando el router lo solicita.

Es relevante ahora porque ofrece una vía intermedia entre la cuantización (que altera los pesos) y la inferencia en precisión completa (que exige hardware de gama alta). El coste es la velocidad: 1,98 tokens por segundo en modo exacto y 2,38 en modo rápido en el hardware de prueba. Es código de investigación con soporte para Apple Silicon y un backend CUDA experimental, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia y formato de modelo para MoE transformer en BF16 (no es un modelo de pesos propio) |
| Parametros totales | No disponible (depende del checkpoint empaquetado; ejemplos: Qwen4-35B-A3B y Qwen3-Next-80B-A3B) |
| Parametros activos | No disponible (depende del checkpoint; los ejemplos son MoE con expertos activados por token) |
| Longitud de contexto | 32K tokens probados |
| Tipos de cuantizacion | Ninguna: codificación sin pérdida de BF16 a 11,2-11,4 bits por peso (layout leído por los kernels); layout alternativo medido a 10,515 bits por peso |
| Idiomas soportados | No disponible (heredados del checkpoint empaquetado) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete ReBF propio (no GGUF, no safetensors estándar); re-codificación de los valores BF16 originales con recuperación bit a bit |

## Arquitectura y entrenamiento

ReBF no entrena ningún modelo: es un formato de empaquetado y un motor de inferencia que opera sobre checkpoints MoE existentes. La arquitectura subyacente es la del modelo empaquetado (transformer con mezcla de expertos), y el motor preserva el router original sin modificarlo ni descartar expertos. La innovación está en tres mediciones: la entropía real de los pesos BF16 (10,48 bits), la baja correlación entre pesos vecinos (como máximo 0,009 bits de información mutua) y la posibilidad de mantener solo una parte de los expertos en memoria, leyendo el resto desde SSD.

El layout operativo usa 11,2 a 11,4 bits por peso y es leído directamente por los kernels, permitiendo paralelismo masivo en GPU. Existe un códec más denso que alcanza 10,515 bits por peso (0,033 bits, un 0,3 %, por encima de la entropía medida), validado con 660 de 660 ejecuciones de codificación-decodificación bit a bit sobre matrices de expertos muestreadas, pero no se usa en producción porque requiere decodificación secuencial valor a valor dentro de cada stream, lo que renuncia a la paralelización. En modo exacto, los kernels producen cada float idéntico al de la implementación estándar de mlx-lm a partir del archivo original. No se documentan datos de entrenamiento, RLHF ni DPO porque no hay entrenamiento implicado.

## Capacidades

- Inferencia sin pérdida de modelos MoE BF16: cada peso se recupera bit a bit y es verificable.
- Ejecución de modelos cuyo tamaño supera la memoria física: 10,17 veces el tamaño del modelo respecto a la RAM demostrado (162,68 GB en 16 GB).
- Presupuesto de memoria configurable entre 9,5 GB y 50 GB probados.
- Contexto de 32K tokens verificado.
- Modo exacto (mismos floats que la implementación de referencia) y modo rápido (2,38 frente a 1,98 tokens por segundo en el hardware de prueba).
- Servidor local compatible con la API HTTP de Ollama y con la API de chat de OpenAI.
- Interfaz de línea de comandos mediante `run_resident.py` y servidor mediante `serve.py`.
- Soporte para Apple Silicon (MLX) y backend NVIDIA CUDA experimental (ReBF-CUDA, en estado de preview).
- Conversión de checkpoints originales a paquetes ReBF mediante ReBF-Converter.
- No soporta importación con `ollama create`: el formato no es GGUF y Ollama no lo lee.

## Casos de uso

- Investigación en precisión completa sobre hardware de consumo: ejecutar un MoE BF16 de más de 100 GB en un Mac mini de 16 GB permite estudiar el comportamiento del modelo sin los sesgos introducidos por la cuantización, con verificación bit a bit de los pesos.
- Evaluación de calidad frente a versiones cuantizadas: al preservar todos los floats originales, sirve como referencia de oro para medir cuánta degradación introduce una cuantización concreta en tareas de razonamiento o generación.
- Despliegue de asistentes locales en Apple Silicon con presupuesto de memoria acotado: el servidor compatible con la API de OpenAI permite apuntar clientes existentes al endpoint local sin adaptar el código, manteniendo el proceso del modelo por debajo de 9,3 GB en el caso probado.
- Prototipado de pipelines de agentes con modelos grandes: la compatibilidad con la API de chat de OpenAI facilita integrar el modelo en frameworks de agentes que ya hablan ese protocolo, aceptando el coste de latencia de 2 tokens por segundo.
- Análisis de modelos MoE y de sus routers: al no descartar expertos ni alterar el router, es adecuado para estudiar patrones de activación de expertos con las decisiones originales del modelo.
- Experimentación con compresión sin pérdida aplicada a pesos: el repositorio documenta la metodología de medición de entropía y los códecs, útil para líneas de investigación sobre representación de pesos.
- Validación de reproducibilidad numérica: el modo exacto permite comprobar que la salida coincide float a float con la implementación de referencia, útil en auditorías de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos que sí se documentan son de velocidad y memoria:

| Metrica | Valor medido |
|---|---|
| Modelo de prueba | Qwen4-35B-A3B (113,65 GB de pesos originales) |
| Hardware | Mac mini de 16 GB |
| Presupuesto de memoria | 9,5 GB |
| Velocidad en modo exacto | 1,98 tokens/s |
| Velocidad en modo rápido | 2,38 tokens/s |
| Velocidad con capturas cada minuto | 3,21 y 3,69 tokens/s |
| Modelo mayor demostrado | 162,68 GB en 16 GB (10,17 veces el tamaño del modelo) |
| Presion de memoria del sistema | Nunca salio de "normal" en 990 muestras |
| Swap durante la ejecucion | Ninguno |
| Memoria del proceso del modelo | Por debajo de 9,3 GB |
| Uso total del sistema | Unos 14,4 GB de 16 GB |
| Lectura desde SSD | 1,7 a 2 GB por segundo durante toda la ejecucion |
| Tiempo de carga | 3 segundos |
| Contexto probado | 32K tokens |
| Bits por peso (layout operativo) | 11,2 a 11,4 |
| Bits por peso (codec denso medido) | 10,515 (entropia de los pesos: 10,48) |
| Validacion bit a bit | 660 de 660 ejecuciones de codificacion-decodificacion |

## Requisitos de hardware

- RAM: presupuesto configurable entre 9,5 GB y 50 GB probados; el caso demostrado funciona con 16 GB de memoria unificada.
- Almacenamiento: el resto de los pesos se lee desde SSD a 1,7-2 GB por segundo durante toda la generación, por lo que se recomienda SSD rápido; el rendimiento depende directamente de esa velocidad de lectura.
- GPU recomendadas: Apple Silicon con MLX (soporte principal); NVIDIA CUDA mediante ReBF-CUDA en estado experimental, no listo para producción.
- Cabe en hardware de consumo: sí, en un Mac mini de 16 GB según la demostración publicada.
- Opciones de despliegue: `run_resident.py` para línea de comandos y `serve.py` como servidor local compatible con las APIs de Ollama y OpenAI; no es compatible con `ollama create` ni con el formato GGUF, por lo que llama.cpp y vLLM no aplican.
- Latencia y throughput: 1,98 tokens/s en modo exacto y 2,38 tokens/s en modo rápido en el Mac mini de 16 GB con presupuesto de 9,5 GB; la decodificación del codec denso de 10,515 bits no fue medida en GPU.

## Comparativa con modelos similares

| Criterio | ReBF | Cuantizacion GGUF (p. ej. Q4_K_M) | Inferencia BF16 estandar (mlx-lm) |
|---|---|---|---|
| Naturaleza | Formato y motor sin perdida | Formato cuantizado con perdida | Carga completa en memoria |
| Precision de pesos | BF16 original, bit a bit | Reducida (4-8 bits tipicos) | BF16 original |
| Memoria necesaria | Presupuesto configurable (9,5-50 GB probados) | Proporcional a los bits por peso | Igual o mayor que el tamano del modelo |
| Requisito de RAM | Menor que el tamano del modelo (162,68 GB en 16 GB) | Menor que el tamano del modelo | Mayor o igual que el modelo |
| Velocidad | 1,98-2,38 tokens/s en el caso probado | Muy superior (no medida aqui) | Superior (no medida aqui) |
| Compatibilidad de herramientas | API Ollama y OpenAI propias; no lee GGUF | Amplia (llama.cpp, Ollama) | Limitada a mlx-lm y similares |
| Licencia | Apache-2.0 | Segun el modelo | Segun el modelo |

No se dispone de datos de benchmarks de calidad que permitan comparar rendimiento cognitivo con modelos alternativos.

## Limitaciones y advertencias

- Velocidad muy baja: 1,98-2,38 tokens por segundo en el hardware de prueba, insuficiente para muchas aplicaciones interactivas en producción.
- Estado de código de investigación (fecha 2026-12-11); el backend CUDA es un preview que "funciona pero no está listo".
- Dependencia crítica de la velocidad del SSD: durante toda la generación se leen 1,7-2 GB por segundo; un disco más lento degradará el rendimiento.
- No es compatible con GGUF ni con `ollama create`; los programas escritos para Ollama deben apuntarse a la dirección del servidor ReBF, que responde a las mismas peticiones pero no es Ollama.
- El repositorio principal es solo para Apple Silicon; el soporte NVIDIA es experimental.
- No se documentan idiomas soportados, sesgos ni tasas de alucinación; estas propiedades dependen del checkpoint empaquetado y no del motor.
- El codec más denso (10,515 bits por peso) no se usa en producción y su velocidad de decodificación en GPU no fue medida.
- Algunas cifras de velocidad publicadas (3,21 y 3,69 tokens/s) corresponden a ejecuciones con capturas de pantalla cada minuto y no al régimen normal.
- Licencia Apache-2.0 permite uso comercial del motor, pero conviene verificar la licencia del checkpoint subyacente empaquetado.

## Enlaces

- Repositorio principal: https://huggingface.co/Rin1101/ReBF
- Backend CUDA experimental: https://huggingface.co/Rin1101/ReBF-CUDA
- Conversor de checkpoints: https://huggingface.co/Rin1101/ReBF-Converter
- Paquete Qwen3-Next-80B-A3B-Instruct-ReBF: https://huggingface.co/Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF
- Paquete Qwen4-35B-A3B-ReBF: https://huggingface.co/Rin1101/Qwen4-35B-A3B-ReBF
