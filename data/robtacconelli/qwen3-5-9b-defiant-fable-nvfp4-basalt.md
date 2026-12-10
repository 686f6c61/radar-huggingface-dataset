# robtacconelli/Qwen3.5-9B-Defiant-Fable-NVFP4-Basalt

## Resumen

Qwen3.5-9B-Defiant-Fable-NVFP4-Basalt es una cuantización NVFP4 del modelo DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, empaquetada por el usuario robtacconelli como un único fichero `.basalt` para el motor de inferencia Basalt. El modelo subyacente es un transformer de 9B parámetros de la familia Qwen3.5, afinado por DavidAU para eliminar restricciones de alineación (uncensored/heretic) y equipado con un drafter MTP (multi-token prediction) y una torre de visión. La cuantización reduce el peso a 4,41 GiB en GPU más 1,89 GiB de embedding en RAM paginada, lo que permite ejecutarlo en tarjetas de 8 GB.

La relevancia de esta ficha es doble. Por un lado, documenta un formato de cuantización de 4,5 bits (NVFP4, con valores E2M1 y escalas UE4M3 por grupo de 16) orientado específicamente a GPUs NVIDIA Blackwell (sm_120), con un pipeline de cuantización reproducible incluido. Por otro, el autor publica un parche de cuatro líneas para el kernel de decodificación GDN de Basalt, que originalmente solo soporta anchos de 2048, 2560 y 5120, y que aquí se extiende a 4096 para este modelo de 9B.

El resultado práctico es un modelo de 9B con ventana de contexto de hasta 100k tokens que corre en una RTX 5060 de 8 GB a 150-162 tok/s en contexto vacío y 96 tok/s con 98k tokens en contexto, con un coste de calidad medido de KLD 0,0385 frente a los pesos F16. Es una pieza de infraestructura más que un modelo nuevo: demuestra que es posible servir modelos de 9B con contexto largo en hardware de consumo Blackwell, a costa de aplicar un parche al motor y aceptar una pérdida de calidad algo mayor que un Q4_K_M convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención con compuertas (gated attention) y capas GDN (linear attention); 32 capas; incluye drafter MTP y torre de visión |
| Parametros totales | 9B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 100.000 tokens verificados en la configuración publicada (pool KV con espacio para ~136k posiciones en 8 GB) |
| Tipos de cuantizacion | NVFP4 (E2M1, escala UE4M3 por 16 valores, escala FP32 por matriz) en las 200 matrices de proyección; cabeza de salida NVFP4; embedding en BF16; drafter MTP en Q8_0; proyecciones a/b de GDN en BF16; normas y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero único para el motor Basalt); el modelo base está disponible también en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 32 capas y 9B parámetros que combina capas de atención con compuertas y capas GDN (Gated Delta Network, una forma de atención lineal). Sobre esa arquitectura, DavidAU aplicó un afinado orientado a eliminar el alineamiento (uncensored/heretic) y añadió un drafter MTP para decodificación especulativa, además de una torre de visión. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el afinado original; esos datos corresponden a la model card del modelo base, que no se ha proporcionado.

La aportación técnica de esta ficha es el proceso de cuantización. Se aplicó NVFP4 a las 200 matrices de proyección (MLP, GDN y atención con compuertas) mediante redondeo al más cercano con búsqueda de escala (`fp4q_rows` de Basalt), eligiendo la escala de mínimo error cuadrático para cada grupo de 16 valores. En 176 de las 200 matrices el error se ponderó con la matriz de importancia de mradermacher para este mismo modelo; las proyecciones de salida de GDN quedaron sin ponderar porque llama.cpp almacena sus columnas de entrada en otro orden. No se usó GPTQ ni entrenamiento consciente de la cuantización. Adicionalmente, el autor publica un parche (`basalt-9b-support.patch`) que extiende el kernel de decodificación GDN de Basalt, limitado a anchos 2048/2560/5120, al ancho 4096 de este modelo, más tres variables de entorno para ajustar los márgenes de memoria en tarjetas de 8 GB.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 100k tokens.
- Descripción y comprensión de imágenes mediante la torre de visión incluida (BF16), con opción de procesamiento en CPU (`--vision cpu`, ~5 s por imagen de 640×480).
- Decodificación especulativa mediante drafter MTP, que acelera la generación.
- Recuperación de información en contexto largo: el autor reporta un test de retrieval con 98k tokens que localiza un código oculto al inicio del contexto.
- Servidor compatible con las APIs de OpenAI y Anthropic, lo que permite integrarlo con Open WebUI y Claude Code.
- Modo uncensored: el modelo base está afinado para reducir rechazos y restricciones de alineación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local de chat con contexto largo en GPU de consumo: con 100k tokens de ventana y 96 tok/s a 98k de contexto en una RTX 5060 de 8 GB, es viable montar un asistente personal que mantenga conversaciones y documentos extensos en memoria sin depender de la nube.
- Procesamiento de documentos largos: analizar contratos, informes o bases de código de decenas de miles de tokens en una sola pasada, aprovechando el test de retrieval de 98k tokens verificado por el autor.
- Descripción de imágenes en local: la torre de visión en BF16 permite generar texto a partir de capturas o fotografías, procesando la imagen en CPU si la VRAM es escasa.
- Integración con herramientas de desarrollo: al hablar las APIs de OpenAI y Anthropic, puede conectarse a Claude Code u otras interfaces compatibles para tareas de asistencia en programación, con la salvedad de que la calidad de código del modelo base no está medida en la información disponible.
- Investigación sobre cuantización: el repositorio incluye `quantize_nvfp4.py` y el parche del kernel, lo que lo convierte en una base reproducible para estudiar el impacto de NVFP4 frente a Q4_K_M en modelos de 9B.
- Despliegue en entornos con requisitos de contenido permisivo: el carácter uncensored del modelo base lo hace adecuado para investigación creativa o generación de ficción sin filtros, siempre asumiendo los riesgos asociados.
- Prototipado de agentes con contexto largo: la ventana de 100k y el servidor compatible con APIs estándar permiten construir pipelines de agentes multi-paso que mantengan el estado en el contexto.

## Benchmarks y rendimiento

Calidad medida contra los pesos F16 del mismo modelo (GGUF de mradermacher), con el método wikitext KLD de Basalt: wikitext-2 test, 100 fragmentos de 512 tokens, puntuando la segunda mitad (25.500 tokens).

| Modelo / cuantización | KLD medio | Mismo token top-1 | PPL (F16: 7,60) | PPL vs F16 |
|---|---|---|---|---|
| Este fichero (Basalt NVFP4) | 0,0385 | 89,7% | 7,85 | +3,3% |
| DavidAU Q4_K_M (llama.cpp) | 0,0262 ± 0,0004 | 92,2% ± 0,2% | 7,71 | +1,4% |
| mradermacher i1-Q4_K_M (llama.cpp) | 0,0269 ± 0,0004 | 92,1% ± 0,2% | 7,73 | +1,7% |

Velocidad medida en RTX 5060 8 GB (PCIe), contexto de 100k tokens íntegramente en VRAM, KV cache `nvfp4`, MTP activado, frente a llama.cpp Q4_K_M (fork TurboQuant, KV `turbo3`, MTP) en la misma tarjeta:

| Métrica | llama.cpp Q4_K_M | Basalt, este fichero |
|---|---|---|
| Generación, contexto vacío | 88-90 tok/s | 150-162 tok/s |
| Generación, 44k tokens en contexto | 60 tok/s | 119 tok/s |
| Generación, 78k tokens en contexto | 48 tok/s | 107 tok/s |
| Generación, 98k tokens en contexto | 41 tok/s | 96 tok/s |
| Lectura de prompt de 98k tokens | ~82 s | 18 s |
| VRAM con 98k tokens en contexto | 7,2 GB | 6,9 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria: el formato NVFP4 y el motor Basalt dependen de esa arquitectura.
- VRAM: 4,41 GiB del modelo en GPU más 1,89 GiB de embedding en RAM paginada; con 98k tokens de contexto el consumo total medido es de 6,9 GB.
- Cabe en GPUs de consumo Blackwell de 8 GB (RTX 5060 probada) aplicando el parche y las variables de entorno `BASALT_CHUNK_ROWS=1024`, `BASALT_POOL_SPARE_MIB=256`, `BASALT_LOAD_MARGIN_MIB=0` y `--vram-reserve-mib 320`.
- En tarjetas de 12 GB o más basta con `bin/basalt serve ... --max-context 100000 --kv nvfp4` sin ajustes extra.
- Requisitos de compilación: CUDA 13, CMake y Ninja; el parche se aplica contra el commit `94498041` de Basalt.
- Despliegue: exclusivamente mediante el motor Basalt (no hay GGUF de esta cuantización en el repo); el servidor expone APIs compatibles con OpenAI y Anthropic.
- Throughput medido: 150-162 tok/s en contexto vacío y 96 tok/s a 98k tokens en RTX 5060; lectura de 98k tokens en 18 s (5.500 tok/s con chunks de 1024).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (Qwen3.5-9B Defiant Fable NVFP4 Basalt) | 9B | 100k | 0,0385 | Apache 2.0 | Solo motor Basalt, GPU Blackwell |
| DavidAU Qwen3.5-9B Defiant Fable Q4_K_M (llama.cpp) | 9B | no disponible | 0,0262 | Apache 2.0 | GGUF, amplia compatibilidad |
| mradermacher i1-Q4_K_M del mismo modelo | 9B | no disponible | 0,0269 | Apache 2.0 | GGUF, amplia compatibilidad |

La comparativa se limita a las cuantizaciones del mismo modelo base porque la información disponible no incluye datos de modelos alternativos de otros autores. Frente a las versiones Q4_K_M, esta cuantización pierde aproximadamente 1,4 veces más divergencia KL, pero ofrece 1,7-2,3 veces más velocidad de generación y 4,5 veces más velocidad de lectura de prompt en la misma tarjeta, a cambio de requerir hardware Blackwell y un parche del motor.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell (sm_120) y CUDA 13; no funciona en arquitecturas anteriores ni en CPU.
- El Basalt estándar no carga el fichero: es imprescindible aplicar `basalt-9b-support.patch` contra el commit `94498041`; cualquier actualización del motor puede romper la compatibilidad.
- En tarjetas de 8 GB hay que usar las tres variables de entorno del parche; sin ellas no queda espacio para la caché KV.
- La calidad es inferior a un Q4_K_M convencional: KLD 0,0385 frente a 0,0262-0,0269, es decir, un 3,3% de degradación de perplejidad frente al 1,4-1,7% de las alternativas.
- El modelo base es uncensored/heretic: puede generar contenido que otros modelos rechazarían, con los riesgos legales y de reputación que ello implica en producción.
- Riesgo de alucinación inherente a un modelo de 9B; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe homogéneo.
- La licencia Apache 2.0 se hereda del modelo base, pero el carácter uncensored puede entrar en conflicto con políticas de uso de plataformas de despliegue.
- El procesamiento de imágenes en CPU tarda unos 5 s por imagen de 640×480, lo que limita casos de uso de visión en tiempo real.
- Solo 72 descargas y 1 like en el momento de la consulta: ecosistema muy pequeño, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robtacconelli/Qwen3.5-9B-Defiant-Fable-NVFP4-Basalt
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- GGUF F16 de referencia (mradermacher): https://huggingface.co/mradermacher/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- GGUF i1 con matriz de importancia (mradermacher): https://huggingface.co/mradermacher/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Commit de referencia del parche: `94498041ef95302b0b8d7b1d2471d87550a7ac2a`
