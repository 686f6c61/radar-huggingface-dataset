# redeemarr/rasid-gpu-ort-1.20.1

## Resumen

`redeemarr/rasid-gpu-ort-1.20.1` no es un modelo de lenguaje, sino un paquete de runtime binario distribuido a traves de Hugging Face: un archivo `.tar.zst` de 1,4 GB que contiene ONNX Runtime 1.20.1 compilado con el proveedor CUDA, junto con las bibliotecas redistribuibles de CUDA 12.5.1 y cuDNN 9.10.2.21 para Linux x86-64. Lo publica el autor `redeemarr` como dependencia que la aplicacion Rasid descarga desde sus ajustes al instalar la funcionalidad "GraXpert GPU", orientada al procesado de astrofotografia.

Su relevancia es de infraestructura, no de investigacion en IA: fija una version concreta de ONNX Runtime y de las bibliotecas NVIDIA que mantiene compatibilidad con GPUs NVIDIA antiguas de la serie GTX 10 (Pascal) y, al mismo tiempo, funciona en tarjetas mas recientes. El archivo se descomprime en `~/.local/share/Rasid/graxpert/ort` y debe contener `libonnxruntime.so.1` y `libonnxruntime_providers_cuda.so`; tras la instalacion hay que reiniciar Rasid para que cargue el proveedor CUDA.

No se trata, por tanto, de un modelo con pesos entrenados, tokenizador ni capacidades de generacion: es un conjunto de bibliotecas nativas con licencias de terceros (MIT para ONNX Runtime y EULA de NVIDIA para CUDA y cuDNN).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de runtime binario: ONNX Runtime 1.20.1 con proveedor CUDA) |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` (ONNX Runtime 1.20.1 bajo MIT; CUDA 12.5.1 y cuDNN 9.10.2.21 bajo EULA de NVIDIA) |
| Formato de pesos | No aplica; se distribuye como archivo comprimido `rasid-gpu-ort-1.20.1.tar.zst` (1 368 202 350 bytes) |

## Arquitectura y entrenamiento

El contenido del repositorio es un empaquetado de bibliotecas, no un modelo entrenado. Incluye ONNX Runtime 1.20.1 con el runtime de CUDA 12.5.1 y cuDNN 9.10.2.21, generado a partir del tarball oficial de ORT GPU y de los archivos redistribuibles de NVIDIA. El proceso de construccion se documenta en el script `linux/fetch-ort.sh` del codigo fuente de Rasid.

El paquete esta orientado exclusivamente a Linux x86-64. Segun la model card, Windows utiliza DirectML y macOS utiliza Core ML, por lo que este archivo no es portable a esas plataformas. El driver de NVIDIA no se incluye: permanece en el sistema del usuario y debe estar instalado previamente. La compatibilidad declarada abarca GPUs GTX 10 (Pascal) y tarjetas NVIDIA mas modernas.

## Capacidades

- Ejecucion de inferencia ONNX en GPU NVIDIA mediante el proveedor CUDA de ONNX Runtime.
- Compatibilidad con GPUs NVIDIA de arquitectura Pascal (GTX 10) y posteriores.
- Integracion con la aplicacion Rasid como dependencia descargada desde sus ajustes al activar "GraXpert GPU".
- Procesado de astrofotografia a traves del flujo GraXpert (segun las etiquetas del repositorio).
- Verificacion de integridad mediante SHA-256 publicado: `a4047db5ee1173944a9945200d063a460b5295d1905c63347935f75ec11dfa12`.
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Procesado de astrofotografia en local: Rasid descarga este archivo al activar GraXpert GPU y lo descomprime en `~/.local/share/Rasid/graxpert/ort`, de modo que la aplicacion puede ejecutar los modelos ONNX de GraXpert sobre la GPU del usuario sin depender de la nube.
- Reproducibilidad de entorno en estaciones de trabajo Linux: al fijar ONNX Runtime 1.20.1, CUDA 12.5.1 y cuDNN 9.10.2.21 en un unico archivo con hash verificado, se elimina la variabilidad de versiones que suele romper la carga del proveedor CUDA.
- Soporte a hardware NVIDIA antiguo: el pin mantiene operativa una GTX 10 (Pascal) que las versiones mas recientes de CUDA y ORT podrian dejar fuera, lo que permite reutilizar equipos de astrofotografia ya existentes.
- Despliegue en equipos sin acceso a internet: el archivo puede descargarse una vez, transferirse por medios fisicos y colocarse manualmente en la ruta esperada, siempre que el sistema sea Linux x86-64 con driver NVIDIA instalado.
- Auditoria de licencias en entornos corporativos o academicos: el repositorio separa explicitamente la licencia MIT de ONNX Runtime de las EULAs de NVIDIA, lo que facilita revisar que solo se distribuyen archivos redistribuibles.
- Diagnostico de fallos de carga del proveedor CUDA: la model card indica que el directorio debe contener `libonnxruntime.so.1` y `libonnxruntime_providers_cuda.so`, y que hay que reiniciar Rasid tras descomprimir; sirve como lista de comprobacion en soporte tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con driver propietario instalado (no incluido en el archivo). Compatibilidad declarada con GTX 10 (Pascal) y tarjetas NVIDIA mas recientes.
- Sistema operativo: Linux x86-64 exclusivamente. Windows usa DirectML y macOS usa Core ML, por lo que este paquete no aplica en esas plataformas.
- Almacenamiento: 1,4 GB para el archivo `.tar.zst` mas el espacio de la copia descomprimida en `~/.local/share/Rasid/graxpert/ort`.
- VRAM estimada: no disponible. Depende de los modelos ONNX que ejecute GraXpert, no del runtime en si.
- Opciones de despliegue: carga directa por la aplicacion Rasid mediante ONNX Runtime con el proveedor CUDA. No es un modelo que se sirva con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no es un modelo de lenguaje y no se han proporcionado alternativas comparables en la informacion disponible. Como referencia de categoria, el propio ecosistema ONNX Runtime publica tarballs GPU oficiales, y Rasid resuelve las otras plataformas con DirectML (Windows) y Core ML (macOS), pero no se aportan datos de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo de IA generativa: no tiene pesos, tokenizador, contexto ni capacidades de generacion. Cualquier expectativa de uso como LLM es incorrecta.
- Restriccion de plataforma: solo Linux x86-64. No funciona en Windows, macOS ni arquitecturas ARM.
- Requiere un driver NVIDIA instalado en el sistema; el archivo no lo incluye.
- Licencia `other` con componente propietario: las bibliotecas de CUDA y cuDNN se rigen por la EULA de NVIDIA y solo pueden usarse con Rasid en sistemas que dispongan de GPU NVIDIA. No es una licencia permisiva para redistribucion arbitraria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creacion y actualizacion son posteriores a la fecha actual; conviene verificar la procedencia y el hash SHA-256 antes de ejecutar los binarios.
- El contenido no ha sido auditado en esta ficha; se recomienda comprobar el hash publicado y el script `linux/fetch-ort.sh` del codigo fuente de Rasid antes de desplegarlo en produccion.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque no aplica a un runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/redeemarr/rasid-gpu-ort-1.20.1
- Archivo descargable: https://huggingface.co/redeemarr/rasid-gpu-ort-1.20.1/resolve/main/rasid-gpu-ort-1.20.1.tar.zst?download=true
- ONNX Runtime (GitHub): https://github.com/microsoft/onnxruntime
- EULA de NVIDIA CUDA: https://docs.nvidia.com/cuda/eula/index.html
- EULA de cuDNN: https://docs.nvidia.com/deeplearning/cudnn/latest/reference/eula.html
