# OpenExplorer/Qwen-Image-2.1

## Resumen

OpenExplorer/Qwen-Image-2.1 es un paquete de despliegue completo para inferencia de generación de imagen a partir de texto (text-to-image) sobre el acelerador Horizon Matrix6P. Lo publica la organizacion OpenExplorer y deriva del modelo base Qwen/Qwen-Image-2.1 y de su variante destilada Qwen/Qwen-Image-2.1-Turbo. El repositorio (12,7 GB) no contiene un modelo entrenado desde cero, sino artefactos compilados: ficheros HBM para el BPU Matrix6P, pesos cuantizados W4 preconfeccionados con comparticion entre capas, la libreria de ejecucion HBRT4, codigo C++17 para la placa, binarios precompilados para aarch64 y un servicio HTTP compatible con la API de imagenes de OpenAI con interfaz web integrada.

Tecnicamente encadena cuatro etapas: un codificador de texto Qwen3-VL-8B de 36 capas, un DiT de 32 capas con fases de prefijo y decodificacion, y un VAE 2D con factor de aumento 16x. Toda la cadena se ejecuta sobre el BPU Matrix6P sin operadores en CPU. El dato diferencial es la latencia: 8,33 segundos de extremo a extremo para una imagen de 1024x1024 con 8 pasos, con los pesos residentes en memoria ION del BPU (11,00 GiB) y sin recarga desde disco en peticiones en caliente.

Su relevancia actual es que demuestra una implementacion de extremo a extremo de difusion cuantizada a W4 sobre hardware de borde, con un numero bajo de fallbacks al procesador y una interfaz de servidor estandar, algo poco habitual en el ecosistema de modelos de imagen abiertos. Esta pensado para desarrolladores que despliegan generacion de imagenes en dispositivos embebidos o entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Texto-a-imagen con codificador de texto Qwen3-VL-8B (36 capas), DiT de 32 capas (prefijo + decodificacion) y VAE 2D 16x |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible; el runner acepta secuencias de tokens de hasta 512 token |
| Tipos de cuantizacion | W4 en el codificador de texto y en el DiT (Static-Q v2, con QLG y Recovery en el codificador); W8 en el VAE |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | openexplorer-llm (campo `license: other` en la model card) |
| Formato de pesos | HBM compilados para BPU Matrix6P y pesos W4 preempaquetados con comparticion entre capas; no se publican safetensors ni GGUF |
| Tamano del repositorio | 12,7 GB |
| Hardware objetivo | Horizon Matrix6P (BPU), binarios aarch64 |
| Resolucion de salida | 1024x1024 (RGBA de 1024x1024x4 uint8) |
| Pasos de muestreo | 8 por defecto con planificador Turbo (`sigmas` de 8 pasos); admite secuencia `sigma` personalizada |
| Interfaz | demonio BPU `qwen_image21_matrix6p_daemon`, ejecutable `qwen_image21_matrix6p_runner`, servidor HTTP compatible con OpenAI Images y Web Studio |
| Modelos base | Qwen/Qwen-Image-2.1 y Qwen/Qwen-Image-2.1-Turbo |

## Arquitectura y entrenamiento

El paquete no documenta un entrenamiento propio: es una redistribucion compilada y cuantizada de Qwen-Image-2.1 en su variante Turbo de 8 pasos. La cadena de inferencia tiene cuatro etapas. Primero, un codificador de texto Qwen3-VL-8B de 36 capas, cuantizado a W4 con un esquema denominado QLG mas una etapa de Recovery. Segundo, un DiT de 32 capas que en la fase de prefijo procesa el condicionamiento textual para cachear el prefijo. Tercero, el bucle de decodificacion del DiT, que aplica atencion SDPA de 14 bits en dos pasadas (2-Pass 14-bit SDPA) y pesos W4 cuantizados con Static-Q v2. Cuarto, un VAE 2D en W8 que decodifica la imagen completa con factor de aumento 16x.

Las optimizaciones declaradas por el autor son la residencia permanente de todos los pesos de las cuatro etapas en memoria ION del BPU tras una carga inicial de unos 7,3 segundos, el preempaquetado de instrucciones compartidas entre capas (layer-shared prepacked instructions) y la fusion de todo el flujo en una unica pipeline de ejecucion. El resultado es una ruta completa en el acelerador, con cero operadores delegados a la CPU, y un coste de 0,20 s para el codificador de texto, 0,21 s para el prefijo del DiT, 0,958 s por paso de denoising (7,66 s para 8 pasos) y 0,25 s para el VAE. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste por preferencias como RLHF o DPO.

## Capacidades

- Generacion de imagenes de 1024x1024 a partir de indicaciones en chino e ingles, con 8 pasos de muestreo y planificador Turbo por defecto.
- Renderizado de texto dentro de la imagen: la model card incluye un ejemplo de rotulo de neón con la cadena "QWEN IMAGE 2.1".
- Control reproducible mediante semilla (`--seed`) y generacion de ruido gaussiano inicial de forma opcional externa (fichero F32 de 4096x64).
- Secuencias de `sigma` personalizables para ajustar la trayectoria de denoising, no limitadas al esquema Turbo de 8 pasos.
- Serializacion de indicaciones mediante el tokenizer incluido en el repositorio (directorio `Matrix6P/tokenizer/`).
- Servicio HTTP con los endpoints de OpenAI Images (`POST /v1/images/generations`, `GET /v1/models`), compatibilidad con el SDK de OpenAI para Python y autenticacion por bearer token.
- Progreso en tiempo real por SSE (`POST /api/generate_stream`), galeria persistente con endpoints de listado, borrado y descarga de imagenes, y endpoint de salud.
- Interfaz web integrada (Web Studio) con barra de progreso por etapas, historial y reproduccion de generaciones.
- Ejecucion en modo demonio persistente o en invocacion unica sin demonio (`STANDALONE=1`), con volcado de metricas por etapa en JSON.
- No se documentan capacidades de edicion de imagen, inpainting, vision de entrada ni generacion de audio.

## Casos de uso

- Generacion de imagenes en dispositivo de borde: el paquete esta pensado para ejecutarse integramente en la placa Matrix6P con 11,00 GiB de memoria ION ocupada por los pesos residentes, lo que permite servir imagenes de 1024x1024 sin GPU ni conexion a la nube, util en entornos con requisitos de privacidad o conectividad intermitente.
- Sustitucion directa de la API de OpenAI Images: al exponer `POST /v1/images/generations` y `GET /v1/models` con autenticacion bearer, las aplicaciones que ya usan el SDK de OpenAI para Python pueden redirigirse cambiando la `base_url` al servidor local, sin reescribir el codigo de integracion.
- Rotulistica y carteleria con texto en imagen: el ejemplo de la model card muestra la generacion de un rotulo de neon legible, de modo que el modelo es adecuado para carteles, marcas o etiquetas donde la fidelidad del texto es un requisito funcional.
- Ilustracion de contenidos en portal o blog en modo offline: el demonio atiende peticiones en caliente sin recargar pesos desde disco, con 8,33 s por imagen, lo que permite generar ilustraciones bajo demanda desde un servidor web local o de intranet.
- Prototipado de producto y maquetacion: el control por semilla y la posibilidad de pasar una secuencia de `sigma` propia facilitan iterar sobre variaciones de una misma indicacion y comparar configuraciones de muestreo con resultado reproducible.
- Integracion en pipelines automatizados de generacion por lotes: el ejecutable `qwen_image21_matrix6p_runner` acepta ficheros de tokens precalculados, semilla, salida RGBA sin comprimir y un JSON de metricas por etapa, lo que encaja en scripts de CI o en procesos batch que necesitan registrar latencias (`text_encoder`, `dit_prefill`, `dit_decode`, `vae_decoder`, `e2e_wall_ms`, `e2e_bpu_hw_ms`).
- Mesa de trabajo con interfaz web para operadores no tecnicos: el Web Studio con progreso por etapas, galeria e historial permite que un usuario sin conocimientos de linea de comandos genere y revise imagenes desde el navegador.
- Validacion de despliegue y benchmarking de hardware: los scripts `bench.sh` miden tres muestras pretokenizadas en 1024x1024 y permiten comparar el rendimiento en modo demonio frente al modo independiente, util para evaluar la placa antes de integrarla en un producto.

## Benchmarks y rendimiento

| Medicion | Resultado |
|---|---|
| 1024x1024, 8 pasos Turbo, extremo a extremo en regimen estable | 8,33 s (8,31 s de tiempo de hardware BPU) |
| Codificador de texto (Qwen3-VL-8B, 36 capas, W4 QLG + Recovery) | 0,20 s (201,3 ms) |
| Prefijo del DiT (32 capas, W4) | 0,21 s (210,8-211,3 ms) |
| Denoising del DiT, por paso (32 capas, W4 Static-Q v2, SDPA de 14 bits en 2 pasadas) | 0,958 s por paso; 7,66 s para los 8 pasos |
| Decodificacion del VAE, 1024x1024 (2D, W8) | 0,25 s (252,2-252,7 ms) |
| Equivalencia estimada con 40 pasos | aproximadamente 39,0 s |
| Carga en frio | aproximadamente 7,3 s |
| Memoria ION del BPU con los pesos residentes | 11,00 GiB (0 recargas desde disco en peticiones en caliente) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otras metricas de generacion de imagen como FID o CLIPScore) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: Horizon Matrix6P (BPU). Los artefactos HBM y la libreria HBRT4 son especificos de esa plataforma; no se documenta ejecucion en GPU NVIDIA o AMD.
- Memoria: 11,00 GiB de memoria ION del BPU reservada de forma permanente a los pesos de las cuatro etapas.
- Almacenamiento: el repositorio ocupa 12,7 GB, que han de descargarse antes del despliegue.
- CPU de la placa: solo se usa para el demonio y la orquestacion; el autor declara cero operadores de inferencia en CPU.
- Cabe en GPU de consumo: no disponible; el paquete no esta planteado para ese entorno.
- Opciones de despliegue documentadas: demonio en placa `qwen_image21_matrix6p_daemon` lanzado con `sh run.sh --port 19500`, ejecutable independiente `qwen_image21_matrix6p_runner`, servidor HTTP `web/server.py` (requiere `pip install -r web/requirements.txt`) y cliente `client.py` con biblioteca estandar para ejemplos pretokenizados.
- Compilacion desde fuentes: `runner/build.sh` con `HBRT4_DIR=/usr/hobot` en placa o compilacion cruzada con `CXX=aarch64-linux-gnu-g++`, `BPU_INC` y `BPU_LIB`.
- Latencia y throughput: 8,33 s por imagen de 1024x1024 en regimen estable, equivalente a unas 0,12 imagenes por segundo por instancia; el autor no publica cifras de concurrencia ni de batching.
- No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI; el paquete se distribuye como binarios propios con API HTTP compatible con OpenAI.

## Comparativa con modelos similares

| Modelo | Categoria | Hardware objetivo | Pasos / latencia | Contexto o resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenExplorer/Qwen-Image-2.1 | Paquete de despliegue BPU derivado de Qwen-Image-2.1 | Horizon Matrix6P (BPU) | 8 pasos, 8,33 s por imagen 1024x1024 | 1024x1024, prompt de hasta 512 token en el runner | openexplorer-llm (`license: other`) | Repositorio de 12,7 GB en Hugging Face, 0 descargas y 1 like en el momento de la consulta |
| Qwen/Qwen-Image-2.1 | Modelo base de texto a imagen | GPU | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face, repositorio oficial |
| Qwen/Qwen-Image-2.1-Turbo | Variante destilada de 8 pasos del modelo base | GPU | 8 pasos | no disponible | no disponible en esta ficha | Hugging Face, repositorio oficial |

Los unicos modelos comparables identificados en la informacion disponible son los dos repositorios base de Qwen, que comparten la arquitectura y el planificador de 8 pasos y difieren en el formato de distribucion: pesos para GPU frente a artefactos HBM y pesos W4 preempaquetados para BPU. No se dispone de datos de parametros, licencia ni benchmarks para none de los dos como para establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- La licencia es `openexplorer-llm`, con el campo `license: other` en la model card; no se detallan en la informacion disponible las condiciones de uso comercial, los derechos de redistribucion ni las obligaciones de atribucion. Es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso en produccion.
- El paquete esta acoplado al hardware Horizon Matrix6P: los artefactos HBM, la libreria HBRT4 y los binarios aarch64 no son portables a GPU de consumo ni a servidores x86 sin recompilacion y, probablemente, sin recompilacion de los modelos para otro backend.
- La cuantizacion W4 en codificador de texto y DiT y W8 en el VAE introduce perdida de precision frente al modelo base; la model card no publica metricas de calidad (FID, CLIPScore, evaluaciones humanas) que permitan cuantificar esa degradacion.
- El consumo de 11,00 GiB de memoria ION del BPU deja poco margen para otras cargas en la misma placa; no se documenta soporte para ejecutar dos instancias.
- El runner acepta secuencias de hasta 512 token, lo que acota la longitud de las indicaciones y de la serializacion de las mismas.
- Los idiomas documentados son chino e ingles; no hay datos sobre el comportamiento con español u otros idiomas.
- No se han publicado datos de sesgo, tasas de alucinacion visual, ni evaluaciones de fidelidad de texto renderizado su comportamiento ante indicaciones adversarias.
- El esquema Turbo de 8 pasos reduce la latencia pero suele comprometer el detalle fino respecto a muestreos de mas pasos; el autor estima unas 39 s para el equivalente a 40 pasos, sin describir el metodo de estimacion.
- El repositorio tiene 0 descargas y 1 like en la fecha de consulta, lo que indica una validacion externa practicamente nula.
- La interfaz HTTP usa un bearer token de ejemplo (`sk-matrix6p-turbo`) que no debe reutilizarse tal cual en produccion; conviene restringir el acceso a la red local.
- Los binarios se ilustran con `LD_LIBRARY_PATH=".:/usr/hobot/lib"`, lo que implica rutas y librerias del fabricante cuyas versiones no se especifican en la informacion disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/OpenExplorer/Qwen-Image-2.1
- Modelo base oficial: https://huggingface.co/Qwen/Qwen-Image-2.1
- Variante destilada oficial de 8 pasos: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
