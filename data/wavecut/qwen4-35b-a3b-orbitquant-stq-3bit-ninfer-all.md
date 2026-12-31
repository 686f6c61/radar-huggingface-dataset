# WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all

## Resumen

Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all es una version cuantizada a 3 bits del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario WaveCut (proyecto NInfer-all). Se trata de un modelo MoE (mixture of experts) de 35.000 millones de parametros totales con 3.000 millones activos por token, empaquetado en un unico archivo `.ninfer` de 14,39 GiB (15,5 GB) que incluye el text model, la torre de vision, MTP y un modelo draft DFlash2 para decodificacion especulativa.

La relevancia practica de esta publicacion es que comprime el modelo base a un peso aproximado de 3 bits por parametro (routed experts entre 1,5 y 4 bits segun importancia, resto de matrices a 5 bits) mediante el formato STQ (trellis-coded, del proyecto sushi) y el cuantizador OrbitQuant, de modo que el modelo (que segun la model card lee texto, imagenes y video) cabe en una RTX 4090 de 24 GB manteniendo 262.144 tokens de contexto junto con las imagenes y los drafts.

El modelo solo es ejecutable con el runtime NInfer-all (version 2026-12-27.18 o posterior), no con llama.cpp, vLLM ni Ollama, y necesita ademas una n-gram table BF16 separada de 38,15 GiB que el servidor lee desde disco a razon de 4 KiB por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4) con MTP y modelo draft DFlash2 para decodificacion especulativa |
| Parametros totales | 35.000 millones (Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 262.144 tokens en RTX 4090 de 24 GB (con imagenes y drafts); hasta 65.536 configurados en los ejemplos de ejecucion con `--max-context 65536` |
| Tipos de cuantizacion | STQ/OrbitQuant mixta a ~3 bits: routed experts 1,5 a 4 bits segun importancia, resto de matrices 5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (Ninfer-all), mas n-gram table auxiliar `.ninfer` en BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos. Esta ficha corresponde a una version cuantizada, no a un modelo reentrenado: los pesos BF16 originales de Qwen se calibraron con el cuantizador OrbitQuant (https://github.com/iamwavecut/OrbitQuant) y se convirtieron al formato de pesos trellis-coded STQ del proyecto sushi (https://github.com/beamivalice/sushi).

El paquete integra cuatro componentes en un archivo de 14,39 GiB: el text model (14,1 GB segun la model card, sin contar la n-gram table), la torre de vision, MTP y un modelo draft DFlash2. El repo ocupa 45,8 GB en total porque incluye la n-gram table BF16 de 38,15 GiB, que el servidor NInfer-all lee por streaming desde disco (4 KiB por token) y que puede cargarse en RAM con `--ngram-residency ram` si se disponen de 41 GB libres. La decodificacion combina decodificacion especulativa con el draft DFlash2, precision mixta (3 bits en expertos, 5 bits en el resto) y el contexto de Qwen4. No se ha publicadoinformacion sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en el material proporcionado.

## Capacidades

- Generacion de texto en modelos de tipo base/chat Qwen4 (no se detallan modos de razonamiento ni etiquetas think en la informacion disponible).
- Entrada multimodal texto e imagen (pipeline `image-text-to-text`); la model card afirma que lee texto, imagenes y video.
- Decodificacion especulativa integrada mediante un draft DFlash2 propio y MTP, orientada a reducir la latencia por token.
- Ejecucion con precision mixta a nivel de matriz/expertos, cargando expertos en host RAM si la GPU no tiene VRAM suficiente (`--expert-residency host`).
- Contexto largo de hasta 262.144 tokens en una RTX 4090 de 24 GB (segun la model card), con ejemplo de despliegue configurado a 65.536 tokens.
- Soporte de tool calling, function calling, agentes y busqueda web: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia multimodal en estacion de trabajo con una sola RTX 4090 de 24 GB: cargar el `.ninfer` de 14,39 GiB y atender peticiones de texto e imagen con 262.144 tokens de contexto, escenario que el modelo base BF16 no permite en esa VRAM.
- Analisis de documentos con imagenes y tablas: gracias al contexto de 262.144 tokens y a la torre de vision, procesar PDFs escaneados con texto e imagenes en una sola pasada sin troceado.
- Procesamiento de video en tramos de frames: la model card indica lectura de video; el modelo puede recibir secuencias de imagenes junto con una pregunta textual larga.
- Servicio de chat de baja latencia: el modelo integra un draft DFlash2 y MTP para decodificacion especulativa, mas una n-gram table leida desde disco, orientado a servidores con almacenamiento rapido y una sola GPU.
- Despliegue en contenedor reproducible: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta) permite servir el modelo via `ninfer-serve` con `--ngram-table`, `--vision` y `--max-context`, adecuado para entornos CI o servidores gestionados por Docker.
- Uso en GPU de gama consumer con poca VRAM: activando `--expert-residency host`, los expertos permanecen en RAM del sistema y la GPU conserva los mas usados, permitiendo atender el modelo en tarjetas de menos de 24 GB a cambio de latencia adicional.
- Evaluacion comparativa de cuantizaciones: el autor menciona ocho versiones alternativas medidas de hasta 16,1 GB y una version 4,5 bits con la mitad de error y 6 GB mas, util para proyectos que necesitan medir el compromiso calidad/tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta datos comparativos internos del autor: de ocho versiones alternativas medidas de hasta 16,1 GB, ninguna esta tan cerca del original y solo tres son mas pequenas; la version 4,5 bits tiene la mitad de error con 6 GB mas de peso.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 14,39 GiB; cabe en una RTX 4090 de 24 GB junto con el contexto, imagenes y drafts segun la model card. Con menos VRAM, `--expert-residency host` mantiene los expertos en RAM y solo los mas usados en GPU.
- RAM recomendada: 41 GB libres si se usa `--ngram-residency ram`; sin esa opcion la n-gram table (38,15 GiB) se lee por streaming desde disco a 4 KiB por token, lo que exige almacenamiento con lectura aleatoria rapida.
- GPU recomendadas: RTX 4090 de 24 GB (caso de referencia del autor); no se indican datos para A100, H100 u otras. La documentacion menciona compilaciones CUDA 12.9 para Pascal y Volta, lo que sugiere soporte de GPUs antiguas.
- Opciones de despliegue: exclusivamente NInfer-all (binarios para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente; la arquitectura incorpora decodificacion especulativa con DFlash2 y MTP y streaming de la n-gram table desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all | 35B totales / 3B activos | 262.144 tokens en RTX 4090 | `.ninfer` / NInfer-all exclusivamente | Apache-2.0 | 14,39 GiB; ~3 bits; incluye vision, MTP y DFlash2 |
| Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all | 35B totales / 3B activos | no disponible | `.ninfer` / NInfer-all | Apache-2.0 | 6 GB mayor que la version 3 bits; mitad de error segun el autor |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache-2.0 (segun ficha; verificar en el repo base) | Referencia de calibracion; tamano mucho mayor que las versiones cuantizadas |
| Otras cuantizaciones de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | El autor declara haber medido ocho versiones alternativas de hasta 16,1 GB |

## Limitaciones y advertencias

- Dependencia estricta de un runtime propietario del ecosistema NInfer-all (2026-12-27.18 o posterior): el modelo no se puede ejecutar con vLLM, llama.cpp ni Ollama, lo que limita su portabilidad a produccion.
- Necesita una segunda descarga de 38,15 GiB (n-gram table BF16) ademas del archivo principal; sin disco rapido que soporte lecturas de 4 KiB por token la latencia puede degradarse.
- Cuantizacion agresiva a ~3 bits en routed experts (hasta 1,5 bits), con perdida de calidad no cuantificada en benchmarks publicos; el autor reconoce que la version 4,5 bits tiene la mitad de error.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni idiomas soportados.
- Licencia Apache-2.0 declarada en la model card y en los metadatos, pero al ser una cuantizacion derivada conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El proyecto solicita patrocinadores para pagar alquileres de GPU; la continuidad del mantenimiento del runtime NInfer-all no esta garantizada contractualmente.
- La model card afirma lectura de video, pero no detalla resolucion, numero de frames ni formatos admitidos.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version 4,5 bits: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all
- N-gram table: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guia de Qwen4-35B-A3B en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/qwen4-35b-a3b.html
- Mediciones: https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#orbitquant-stq
- OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Contacto del autor: https://selit.ski/#contact
