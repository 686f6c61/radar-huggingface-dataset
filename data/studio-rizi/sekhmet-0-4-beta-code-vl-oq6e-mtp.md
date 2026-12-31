# studio-rizi/Sekhmet-0.4-beta-Code-VL-oQ6e-mtp

## Resumen
Sekhmet-0.4-beta-Code-VL-oQ6e-mtp es una version cuantizada en 6 bits (esquema oQ6e de oMLX) del modelo Sekhmet-0.4-beta-Code-VL-MTP, un modelo de codigo con capacidades de vision e imagen-a-texto derivado de la arquitectura Qwen 3.5 y publicado por studio-rizi sobre los pesos de ragilispec. El modelo original (BF16) es un modelo Vision + MTP de 19,3 GB que esta cuantizacion reduce a 8,1 GB (factor 2,4x) manteniendo el encoder de vision y la cabeza MTP (Multi-Token Prediction), lo que permite ejecutar un modelo multimodal de codigo en equipos con memoria unificada limitada.

La relevancia de esta ficha radica en que representa un caso de cuantizacion selectiva para Apple Silicon (requiere MLX): no es un GGUF, sino un paquete MLX safetensors shardeado que conserva las capas de vision y la cabeza de prediccion multi-token a 8 bits mientras el resto de pesos usa 6 bits con ajuste de imatrix. Se publica como modelo base bajo licencia MIT, con un aviso adicional de ornith-openfrontier-beta que conviene revisar antes de uso comercial. El numero de parametros y la longitud de contexto no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language derivada de Qwen 3.5, con cabeza MTP (Multi-Token Prediction) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ6e (bits=6, mode=affine, group_size=64, imatrix de 128 muestras x 512 secuencias, oQe code adjustment); 42 entradas per-layer promovidas a 8 bit; pesos no cuantizados en BF16; 7,17 bpw efectivos |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (2 shards + model.safetensors.index.json + oq_imatrix_report.json) |
| Tamano del repositorio | 8,7 GB (pesos cuantizados ~8,1 GiB) |
| Libreria | MLX (mlx-vlm) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Qwen 3.5 en su variante vision-language, e incorpora una cabeza MTP (Multi-Token Prediction) con 29 tensores `mtp.*` que se conservan enteros en la cuantizacion. El parent BF16 declarado es `ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16`, y la model card indica que el modelo 0.4 se reconstruyo con la receta oficial `0.3-beta-Code-VL-MTP-BF16 + 0,50 x RC344 + 0,25 x RC356`, con una diferencia frente al GGUF Q8_0 publico de un rel_rmse mediano de 0,552 %, equivalente al ruido de los Q8_0.

La cuantizacion aplicada por studio-rizi usa oMLX v0.8.9 en modo oQ6 (6 bits, affine, grupo de 64) con "Enhanced Quantization" activada: una imatrix calculada sobre 128 muestras de 512 secuencias mas un ajuste de codigo oQe. El encoder de vision se mantiene (Text Only OFF) y 42 entradas por capa se promueven a 8 bits, lo que explica los ~7,17 bits por peso efectivos. No se indica datos de entrenamiento (tokens, dataset, RLHF/DPO) del parent ni del modelo original.

## Capacidades
- Generacion de texto de proposito general con foco en codigo.
- Entrada de imagen y generacion de texto (image-text-to-text) mediante encoder de vision preservado.
- Prediccion multi-token (MTP) integrada para acelerar la decodificacion autoregresiva.
- Soporte multilingue en ingles y japones.
- Conversacional (tag conversacional), adecuado para dialogos multi-turno.
- No se documenta tool calling, function calling ni modo "thinking" en la informacion disponible.

## Casos de uso
- Asistente local de codigo en Apple Silicon: al correr sobre MLX con 8,1 GiB de pesos, puede integrarse en flujos de edicion de codigo para autocompletado y explicacion de fragmentos sin salir del equipo del desarrollador.
- Explicacion de capturas y diagramas de arquitectura: el encoder de vision preservado permite subir una captura de un diagrama o una interfaz y pedir explicaciones o pseudocodigo en ingles o japones.
- Generacion de codigo a partir de mockups: la capacidad image-text-to-text posibilita convertir bocetos de UI en HTML/CSS o componentes de forma local.
- Revision de codigo con capturas de errores: el modelo puede describir el contenido de pantallas de error, consola o IDE y proponer una correccion.
- Prototipado con decodificacion acelerada: la cabeza MTP reduce el numero de pasos de decodificacion, por lo que resulta adecuada para generacion interactiva con latencia baja en Macs con memoria unificada de 16-32 GB.
- Investigacion en cuantizacion: el paquete incluye `oq_imatrix_report.json` y una receta reproducible, lo que lo hace util para reproducir y evaluar el esquema oQ6e frente a Q8_0 y BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Unicamente se reporta una metrica de fidelidad frente al GGUF Q8_0 del parent (rel_rmse mediano de 0,552 %) y el tamano resultante (19,3 GB -> 8,1 GB, 2,4x).

## Requisitos de hardware
- VRAM estimada: ~8,1 GiB solo para los pesos cuantizados; en memoria unificada de Apple Silicon el total en ejecucion sera mayor por el KV cache, pero no se publica una cifra exacta.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series); no esta pensado para GPU NVIDIA/AMD porque los pesos estan en formato MLX safetensors.
- Encaje en GPU de consumo: si encaja en Macs con 16 GB o mas de memoria unificada, teniendo en cuenta el overhead de contexto.
- Opciones de despliegue: `mlx-vlm` (`mlx_vlm.generate`) y `oMLX` v0.8.9 o superior colocando el repositorio en `model_dirs`. No es compatible con llama.cpp, vLLM ni Ollama sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sekhmet-0.4-beta-Code-VL-oQ6e-mtp (este) | No disponible | No disponible | MLX safetensors 6-bit | MIT (con aviso ornith-openfrontier-beta) | Hugging Face |
| Sekhmet-0.3-beta-Code-VL-MTP-BF16 | No disponible | No disponible | Safetensors BF16 | MIT (parent) | Hugging Face |
| Sekhmet-0.4-beta-Code-GGUF | No disponible | No disponible | GGUF | MIT | Hugging Face (repo con LICENSE) |
| Ornith-1.5-9B (base de arquitectura) | 9B (segun nombre) | No disponible | Safetensors | MIT | Hugging Face |

No se dispone de datos de benchmarks para establecer comparativas de rendimiento cuantitativas entre estas variantes.

## Limitaciones y advertencias
- Solo soporta ingles y japones; no hay evidencia de soporte para castellano.
- Al ser una cuantizacion de 6 bits, existe perdida respecto al BF16 parent, aunque se reporta un rel_rmse mediano de 0,552 % frente a Q8_0.
- La model card advierte de revisar el aviso `ornith-openfrontier-beta-notice` (archivo LICENSE incluido) antes de uso comercial o redistribucion, pese a la etiqueta MIT.
- Es una version "beta": el autor no garantiza estabilidad del API ni del comportamiento del modelo.
- Dependencia estricta del ecosistema MLX; no ejecutable en GPUs NVIDIA sin conversion.
- El tamano de parametros no esta verificado en Hugging Face y no debe inferirse del tamano de pesos.
- Riesgo de alucinacion no cuantificado; al ser modelo de codigo con vision, conviene validar el codigo generado antes de llevarlo a produccion.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/studio-rizi/Sekhmet-0.4-beta-Code-VL-oQ6e-mtp
- Modelo base BF16 (parent): https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16
- Licencia del proyecto Sekhmet 0.4: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF/blob/main/LICENSE
- Ornith-1.5-9B (arquitectura base): https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Herramienta de cuantizacion/ejecucion oMLX: no disponible como URL en la informacion proporcionada.
