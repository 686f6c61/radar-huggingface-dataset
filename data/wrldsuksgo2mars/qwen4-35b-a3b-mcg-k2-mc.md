# wrldsuksgo2mars/Qwen4-35B-A3B-MCG-K2-MC

## Resumen

Qwen4-35B-A3B-MCG-K2-MC es una cuantizacion de multiples nucleos (multi-core) del modelo Qwen4-35B-A3B, publicada por el usuario wrldsuksgo2mars en Hugging Face. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Qwen, con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B. Esta version concreta reduce el peso indexado del nucleo a entre 32,17 y 34,41 GiB segun la vista seleccionada, manteniendo los expertos enrutados a 2 bits (K2).

La relevancia de este checkpoint es que aplica una tecnica de cuantizacion denominada MCG (multi-core quantization con codebook) sobre las proyecciones del nucleo del modelo, compartiendo entre tres vistas (original BF16, K8 y K6) los expertos enrutados, el router, los embeddings, la tabla PLE, la torre de vision y los tensores recurrentes de DeltaNet. Esto permite disponer de un unico paquete de pesos con tres niveles de compresion del nucleo, lo que facilita el despliegue en funcion de la memoria disponible.

No obstante, se trata de un artefacto experimental: el propio autor indica que el soporte del motor para paquetes MC de Qwen4 esta en desarrollo y que la comprobacion del cargador del motor aun no se ha ejecutado, aunque el paquete haya pasado las pruebas de integridad, held-out y golden-decode. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con gated DeltaNet (atencion lineal recurrente) y torre de vision |
| Parametros totales | 28.716.182.163 (segun safetensors); nominalmente 35B en el modelo base |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados a 2 bits (K2); nucleo en BF16 (original), K8 o K6; tabla PLE en F8_E4M3 con escala BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con indices compactos descubiertos via `cuteafd-mc.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion con capas de gated DeltaNet (un mecanismo de atencion lineal recurrente) dentro de una arquitectura MoE. Incluye un modulo MTP (multi-token prediction), una tabla de embedding por capa (PLE), una torre de vision y un cabezal de vocabulario. Los expertos enrutados se organizan en un router con seleccion top-8 natural y un gate de experto compartido.

La cuantizacion se realizo con el encoder `tpurtell/GPTQModel` (LDLQ por lotes en lockstep, byte-identico a la codificacion por proyeccion) sobre la revision `c93e56b` del modelo base, que incorpora la actualizacion MTP del 7 de diciembre de 2026. El panel de calibracion `wrldsuksgo2mars/agentic-quant-panel-v3` contiene 1.426 prompts agenticos (1.135.459 tokens), 250 filas estandar (512.000 tokens) y 126 ventanas de contexto largo (250.940 tokens), sumando 1.898.399 tokens. Las activaciones de calibracion son las BF16 originales del modelo fuente, sin reconstruccion cuantizada alimentando capas posteriores. La recuperacion de filas usa las top-8 naturales y, por debajo de 1.024 filas, rellena con rangos 9-16 del router y observaciones de identidad XTX; en esta ejecucion 183 proyecciones de experto usaron filas candidatas y 42 requirieron observaciones de identidad. El error NMSE en held-out del peor modulo muestreado fue de 4,64e-02 para K2 (limite 0,08), 3,74e-04 para K6 y 3,19e-05 para K8.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, segun el modelo base Qwen4-35B-A3B.
- Procesamiento de vision a traves de la torre de vision, que se mantiene intacta en todas las vistas.
- Soporte de function calling y esquemas de llamada a herramientas, incluidos en el panel de calibracion.
- Razonamiento agentico con modo de pensamiento (etiquetas think) preservado durante la calibracion.
- Capacidades multilingues, dado que el panel incluye texto multilingue.
- Razonamiento matematico y generacion de codigo, presentes en el corpus de calibracion.
- Prediccion multi-token (MTP) mediante el modulo MTP, que se mantiene en BF16 en todas las vistas.
- Procesamiento de contexto largo mediante ventanas documentales, aunque la longitud exacta de contexto no esta disponible.

## Casos de uso

- Despliegue en GPU de consumo con memoria limitada: la vista k6-compact reduce el nucleo a 32,17 GiB, lo que permite cargar el modelo en GPUs de 48 GB o en configuraciones multi-GPU de 24 GB, a costa de una mayor perdida de fidelidad en el nucleo.
- Servicio de agentes con llamada a herramientas: el modelo conserva el modo de pensamiento y los esquemas de function calling gracias a la calibracion con prompts agenticos, lo que lo hace adecuado para pipelines de agentes que requieren razonamiento multi-paso.
- Asistencia de codigo en produccion: al mantener intactos los expertos enrutados y el cabezal de vocabulario, puede integrarse en flujos de autocompletado o revision de codigo, aunque la cuantizacion a 2 bits de los expertos introduce ruido que conviene validar.
- Procesamiento de documentos con imagenes: la torre de vision se conserva en todas las vistas, por lo que el modelo puede emplearse en tareas de extraccion de informacion de documentos escaneados o capturas.
- Analisis de contexto largo: las ventanas de contexto largo del corpus de calibracion sugieren capacidad para resumir o consultar documentos extensos, si bien la longitud maxima no esta documentada.
- Investigacion sobre cuantizacion extrema: el paquete incluye `reply-ref-00001-of-00001.safetensors` con las entradas medias por capa y experto en FP32, util para estudiar el impacto de la cuantizacion K2/K6/K8 en la fidelidad de las proyecciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el error NMSE en held-out del peor modulo muestreado: K2 4,64e-02 (limite 0,08), K6 3,74e-04 (limite 0,001) y K8 3,19e-05 (limite 0,0001).

## Requisitos de hardware

- VRAM estimada: el peso indexado del nucleo oscila entre 32,17 GiB (k6-compact) y 34,41 GiB (original); el repositorio completo ocupa 40,6 GB. Hay que sumar la memoria de activaciones y la cache KV, no cuantificada en esta ficha.
- GPU recomendadas: A100 80 GB o H100 80 GB para la vista original con margen; GPUs de 48 GB (L40S, A6000) para k6-compact; configuraciones multi-GPU de 24 GB (RTX 4090) mediante reparto de capas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) solo con reparto multi-GPU o descarga parcial a CPU; en una unica RTX 4090 no cabe el nucleo completo.
- Opciones de despliegue: el autor indica que el soporte del motor para paquetes MC de Qwen4 esta en desarrollo; la libreria declarada es `cuteafd`, con seleccion de vista mediante `CORE_VIEW`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MCG-K2-MC | 28,7B (35B nominales, ~3B activos) | no disponible | K2 expertos, nucleo BF16/K8/K6 | Apache-2.0 | Hugging Face, motor en desarrollo |
| Qwen4-35B-A3B (base) | 35B (~3B activos) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 | 35B (~3B activos) | no disponible | FP8 | Apache-2.0 | Hugging Face |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El soporte del motor para paquetes MC de Qwen4 esta en desarrollo y la comprobacion del cargador del motor no se ha ejecutado, por lo que el despliegue en produccion no esta garantizado.
- La cuantizacion a 2 bits de los expertos enrutados (K2) introduce un error NMSE de hasta 4,64e-02 en el peor modulo, lo que puede degradar tareas sensibles a la precision.
- Los sesgos conocidos del modelo base no se documentan en la informacion disponible.
- El riesgo de alucinacion no se cuantifica; al ser una cuantizacion agresiva, puede aumentar respecto al modelo BF16.
- La longitud de contexto y los idiomas soportados no estan documentados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint cuantizado.
- El paquete depende de la libreria `cuteafd` y del descubrimiento de indices compactos via `cuteafd-mc.json`, lo que limita la portabilidad a otros ecosistemas.
- El modulo MTP se mantiene en BF16, lo que anade memoria no comprimida al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-MCG-K2-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Modelo FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Encoder GPTQModel: https://github.com/tpurtell/GPTQModel
- Licencia: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-MCG-K2-MC/blob/main/LICENSE
