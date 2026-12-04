# NZM0/gemma-4-E2B-it-webgpu-turbo

## Resumen

Gemma 4 E2B IT WebGPU Turbo es una distribución personalizada del modelo Google Gemma 4 E2B IT, publicada por el desarrollador NZM0 bajo licencia Apache 2.0. No se trata de un checkpoint estándar de Transformers ni de un archivo GGUF, sino de una compilación específica pensada para ejecutarse en el navegador mediante WebGPU y shaders WGSL, a través del motor propio gemma4-js. El modelo parte del checkpoint oficial google/gemma-4-E2B-it-qat-w4a16-ct, que ya incorpora cuantización consciente del entrenamiento (QAT) en formato W4A16.

La modificación principal consiste en conservar los pesos originales del transformer QAT en un núcleo extraído (CORE) y sustituir el embedding ligado y la cabeza LM por pesos INT8/INT4 simétricos con signo, agrupados de 32 en 32 y con escalas en BF16. El módulo PLE mantiene el formato W4 con sharding por filas. No hay entrenamiento adicional: es una transformación de formato orientada al despliegue local en el navegador.

Su relevancia radica en que permite inferencia de texto totalmente local en el cliente sin servicio de inferencia alojado, con cifras medidas de 40,27 tokens/s en un Mac M4 y 4,69 tokens/s en un iPhone 16e para una generación greedy de 41 tokens. El repositorio ocupa 3,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 4 E2B IT QAT; no se detalla en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 e INT4 simétricos con signo, grupo 32, escalas BF16; PLE en W4 sharded por filas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos personalizados para gemma4-js (no Transformers, no GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base google/gemma-4-E2B-it-qat-w4a16-ct, que ya incorpora cuantización consciente del entrenamiento en W4A16. La distribución de NZM0 no reentrena el modelo: extrae los pesos del transformer en un núcleo CORE y reemplaza el embedding ligado y la cabeza LM por tensores INT8/INT4 simétricos con signo, agrupados de 32 en 32 y con escalas en BF16. El módulo PLE reutiliza el formato W4 existente con sharding por filas. Ambos modos de cabeza comparten CORE y PLE.

La innovación técnica principal es el empaquetado de pesos para ejecución en WebGPU mediante shaders WGSL, gestionado por el motor gemma4-js. El cargador requiere soporte HTTP 206 (Range) y cabecera Content-Range expuesta, de modo que el navegador descarga los tensores por partes y ejecuta la inferencia localmente. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Gemma 4 E2B IT.
- Ejecución de inferencia local en el navegador mediante WebGPU, sin servicio alojado.
- Dos modos de carga: Remote / Hugging Face (Turbo) y HTTPS Bundled.
- Cuantización INT8/INT4 con escalas BF16 para reducir el tamaño de pesos en el cliente.
- Compatibilidad con el motor gemma4-js y su interfaz web.
- Capacidades adicionales del modelo base (tool calling, agentes, multilingüismo, visión) no están documentadas en esta distribución y deben consultarse en la model card upstream.

## Casos de uso

- Demos interactivas en navegador: el modelo se carga vía WebGPU en la propia página y genera texto sin backend, útil para prototipos y demostraciones públicas sin coste de infraestructura.
- Aplicaciones de privacidad por diseño: al ejecutarse localmente en el cliente, los datos del usuario no salen del dispositivo, adecuado para asistentes de texto en entornos sensibles.
- Pruebas de motores WebGPU: sirve como banco de pruebas para gemma4-js y para validar shaders WGSL y carga por rangos HTTP 206.
- Despliegue en dispositivos Apple: las cifras medidas en Mac M4 (40,27 tokens/s) permiten generación interactiva en portátiles y equipos de sobremesa.
- Experimentación móvil: el rendimiento medido en iPhone 16e (4,69 tokens/s) permite validar viabilidad en navegadores móviles para generaciones cortas.
- Investigación en cuantización: el empaquetado INT8/INT4 con escalas BF16 y el sharding W4 del PLE son un caso de estudio para técnicas de compresión orientadas a GPU web.

## Benchmarks y rendimiento

| Métrica | Valor | Entorno |
|---|---|---|
| Throughput (build INT8 local) | 40,27 tokens/s | Mac M4 |
| Throughput (HTTPS Bundled) | 4,69 tokens/s | iPhone 16e |
| Condiciones | Generación greedy de 41 tokens, IDs idénticos | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones de velocidad del autor, no comparativas de calidad, y no constituyen benchmarks de HF Remote.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,1 GB, lo que da una referencia del peso en disco de los pesos cuantizados.
- GPU recomendadas: no disponibles; el autor solo reporta Mac M4 e iPhone 16e con WebGPU.
- Compatibilidad con GPU de consumo: no confirmada; depende del soporte WebGPU del navegador y del dispositivo.
- Opciones de despliegue: exclusivamente gemma4-js en navegador con WebGPU; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un checkpoint Transformers ni GGUF.
- Latencia y throughput: 40,27 tokens/s en Mac M4 y 4,69 tokens/s en iPhone 16e según el autor; la estabilidad en remoto y en móvil durante sesiones largas no está establecida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| Gemma 4 E2B IT WebGPU Turbo (este) | no disponible | no disponible | Apache 2.0 | Pesos gemma4-js | Navegador WebGPU |
| google/gemma-4-E2B-it-qat-w4a16-ct (base) | no disponible | no disponible | Apache 2.0 | Transformers cuantizado | Servidor / GPU |
| Gemma 4 E2B IT (upstream) | no disponible | no disponible | Apache 2.0 | Safetensors | Servidor / GPU |

La comparativa cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint Transformers ni GGUF: no puede cargarse con las herramientas habituales de inferencia.
- Requiere un navegador con WebGPU y soporte de HTTP 206 con Content-Range expuesta; sin ello el cargador falla.
- El autor no ha establecido la estabilidad en modo remoto ni en sesiones móviles prolongadas.
- Las cifras de rendimiento provienen de una única generación greedy de 41 tokens y no son benchmarks de HF Remote.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas no están documentados en esta distribución; deben consultarse en la model card del modelo base.
- Uso comercial permitido por Apache 2.0, pero sujeto a las condiciones del modelo base y a los avisos NOTICE y LICENSE del repositorio.
- No se han publicado evaluaciones de calidad ni comparativas con el modelo base sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/NZM0/gemma-4-E2B-it-webgpu-turbo
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-w4a16-ct
- Repositorio del motor: https://github.com/NZM0/gemma4-js
- Interfaz web: https://nzm0.github.io/gemma4-js/custom-webgpu-turbo/
