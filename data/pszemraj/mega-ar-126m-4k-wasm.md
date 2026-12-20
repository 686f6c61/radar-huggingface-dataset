# pszemraj/mega-ar-126m-4k-wasm

## Resumen

`pszemraj/mega-ar-126m-4k-wasm` es una compilación para inferencia en navegador (WebAssembly) del modelo `BEE-spoke-data/mega-ar-126m-4k`, un modelo de generación de texto de 126 millones de parámetros con arquitectura MEGA-AR (atención con memoria exponencial y estado recurrente). Lo publica el usuario `pszemraj` como artefacto cuantizado a INT8 y empaquetado en tres ficheros que suman 174,3 MB, pensado para ejecutarse íntegramente en el cliente sin servidor.

El interés de esta ficha radica en que demuestra el patrón de despliegue "modelo pequeño + WASM + SIMD" para aplicaciones web que requieren privacidad de datos (todo se procesa en el dispositivo del usuario) y latencia de red nula. El modelo expone en cada paso los pesos de atención, las medias móviles exponenciales (EMA), las puertas de actualización y los logits de siguiente token, lo que permite inspeccionar el estado interno desde JavaScript.

La relevancia actual es acotada pero concreta: es un caso de referencia para llevar modelos de 100-200 M de parámetros a producción en navegador con cuantización de grupo (INT8 en grupos de 64) y sin dependencias de backend. No obstante, la model card advierte que la validación se limitó a prompts cortos y que el estado recurrente y la caché de atención permanecen en FP32, por lo que el consumo real de memoria excede el tamaño de descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MEGA-AR (transformer con atención de memoria exponencial y estado recurrente; 12 capas) |
| Parametros totales | 126 M (según el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 posiciones |
| Tipos de cuantizacion | INT8 en grupos de 64 pesos para proyecciones de atención y feedforward (TorchAO); embedding de entrada y cabeza de salida en FP16 expandidos a FP32 en carga; estado recurrente y caché de atención en FP32 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (pesos y tokenizador); MIT (módulo WebAssembly) |
| Formato de pesos | `direct.bin` (pesos empaquetados para WASM), `direct.wasm` (módulo de inferencia con SIMD), `tokenizer.json` (BPE a nivel de byte); 174,3 MB totales |

## Arquitectura y entrenamiento

El modelo base es `BEE-spoke-data/mega-ar-126m-4k`, una variante de la familia MEGA (Moving Average Equipped Gated Attention) con 12 capas y ventana de 4.096 posiciones. La arquitectura combina atención con medias móviles exponenciales (EMA) y puertas de actualización, lo que introduce un estado recurrente además de la caché de claves y valores. Esta build expone explícitamente esos componentes: pesos de atención, EMA, puertas y logits por paso, lo que permite instrumentar el modelo desde el runtime.

La cuantización se realizó con TorchAO en grupos de 64 pesos para las proyecciones de atención y feedforward, mientras que el embedding de entrada (atado a la cabeza de salida) se mantiene en FP16 y se expande a FP32 al cargar. El estado recurrente y la caché de atención se mantienen en FP32, de modo que la memoria en tiempo de ejecución supera el tamaño de descarga. El módulo WASM es de un solo hilo y usa SIMD. No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO; la model card remite al modelo base para esos datos.

## Capacidades

- Generación de texto autoregresiva en inglés mediante BPE a nivel de byte, con vocabulario de 50.304 tokens.
- Exposición del estado interno por paso: pesos de atención, EMA, puertas de actualización y logits de siguiente token.
- Control de estado entre pasos mediante `step(tokenId, position, clearEMA)`, que permite reiniciar la EMA entrante preservando claves y valores previos.
- Inferencia en navegador con WebAssembly SIMD de un solo hilo, sin backend.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según la etiqueta `language: en`.

## Casos de uso

- Autocompletado en formularios web: el modelo puede generar sugerencias de texto en el cliente sin enviar datos a un servidor, aprovechando la ventana de 4.096 posiciones y el runtime WASM para mantener la privacidad del usuario.
- Asistentes de escritura offline en aplicaciones PWA: al ejecutarse íntegramente en el navegador, funciona sin conexión y con latencia de red nula, adecuado para entornos con conectividad intermitente.
- Prototipado de técnicas de interpretabilidad: la exposición de pesos de atención, EMA y puertas por paso permite construir visualizaciones didácticas del estado interno del modelo directamente en JavaScript.
- Filtros de texto y moderación de contenido en el cliente: un modelo de 126 M puede clasificar o reescribir fragmentos cortos antes de enviarlos a un backend, reduciendo costes de servidor.
- Demos educativas de cuantización: sirve como caso de referencia para mostrar el impacto de INT8 en grupos de 64 sobre las probabilidades y el ranking de tokens, tal como advierte la model card.
- Generación de texto en entornos con restricciones de soberanía de datos: al no requerir salida a servicios externos, encaja en aplicaciones donde los datos no pueden abandonar el dispositivo.
- Evaluación de despliegues WASM+SIMD en producción: útil para medir memoria real (estado recurrente y caché en FP32) frente al tamaño de descarga y decidir si el patrón es viable para modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Descarga total de 174,3 MB (`direct.bin`, `direct.wasm`, `tokenizer.json`); el estado recurrente y la caché de atención en FP32 hacen que la memoria en tiempo de ejecución supere ese tamaño.
- Inferencia en CPU del cliente mediante WebAssembly SIMD de un solo hilo; no requiere GPU.
- Compatible con navegadores modernos con soporte de WebAssembly SIMD; no se documentan requisitos mínimos de RAM ni de versión de navegador.
- No aplica despliegue con vLLM, llama.cpp, Ollama o TGI: el artefacto está pensado para cargarse con `WebAssembly.instantiate` y `fetch` desde un módulo o worker servido en el mismo directorio.
- Latencia y throughput no disponibles; la model card solo indica que la validación cubrió prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| `pszemraj/mega-ar-126m-4k-wasm` | 126 M | 4.096 | WASM + INT8 | Apache 2.0 / MIT (WASM) | Build de navegador del modelo base |
| `BEE-spoke-data/mega-ar-126m-4k` | 126 M | 4.096 | Transformers (safetensors) | Apache 2.0 | Modelo base sin cuantizar |
| Alternativas de ~125 M en navegador | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de resultados de benchmarks que permitan comparar rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- La validación cubrió únicamente prompts cortos; el comportamiento con contextos cercanos a 4.096 posiciones no está documentado.
- La cuantización INT8 en grupos de 64 puede alterar probabilidades y rankings de tokens respecto al modelo base.
- El estado recurrente y la caché de atención en FP32 implican un consumo de memoria superior al tamaño de descarga; debe medirse en el dispositivo objetivo.
- El módulo WASM es de un solo hilo; no se aprovechan varios núcleos y el throughput queda limitado por el hilo principal o el worker.
- El modelo solo soporta inglés según la etiqueta de idioma; no hay evidencia de capacidades multilingües.
- No se documentan mitigaciones de sesgo ni evaluaciones de alucinación; al ser un modelo de 126 M, el riesgo de generación incoherente es alto en tareas abiertas.
- Licencia dual: los pesos y el tokenizador son Apache 2.0, pero el módulo WebAssembly es MIT; deben respetarse ambas condiciones en la redistribución.
- El campo `inference: false` en la model card indica que la inferencia no está soportada por los endpoints gestionados de Hugging Face; el uso previsto es local en navegador.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no debe asumirse para flujos de producción que los requieran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pszemraj/mega-ar-126m-4k-wasm
- Modelo base: https://huggingface.co/BEE-spoke-data/mega-ar-126m-4k
- Revisión del modelo base referenciada en la model card: https://huggingface.co/BEE-spoke-data/mega-ar-126m-4k/tree/9302c827eaba60274a32f88ac76e6169a98a2377
- Licencia Apache 2.0 del repositorio: ./LICENSE
- Licencia MIT del módulo WebAssembly: ./LICENSE-WASM
