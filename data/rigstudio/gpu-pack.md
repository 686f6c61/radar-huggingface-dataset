# rigstudio/gpu-pack

## Resumen

`rigstudio/gpu-pack` no es un modelo de inteligencia artificial, sino un paquete de distribución de software: una copia sin modificar del archivo `onnxruntime-linux-x64-gpu_cuda12-1.32.0.tgz`, publicado como asset oficial de la versión 1.32.0 de ONNX Runtime en el repositorio de GitHub de Microsoft. El repositorio lo mantiene el usuario `rigstudio` y sirve como componente opcional que la aplicación Editrig (editrig.app) descarga para ejecutar efectos de IA con aceleración CUDA en Linux.

El paquete contiene exclusivamente los binarios de ONNX Runtime compilados para Linux x64 con soporte CUDA 12, con un tamaño de 464.621.578 bytes (aproximadamente 443 MiB). No incluye ningún archivo de NVIDIA: el runtime de CUDA, cuBLAS, cuRAND y cuDNN se descargan directamente desde los servidores de NVIDIA bajo su propia licencia y no se replican en este repositorio.

Su relevancia es logística más que algorítmica: permite a Editrig distribuir de forma reproducible (con hash SHA-256 verificable) el runtime necesario para inferencia ONNX acelerada por GPU, sin depender de descargas directas desde GitHub en el momento de la instalación. No hay pesos, arquitectura de red ni datos de entrenamiento asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un runtime de inferencia ONNX) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (el paquete no incluye pesos) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT (ONNX Runtime, Microsoft) |
| Formato de pesos | no disponible; el artefacto es un archivo `.tgz` con binarios de ONNX Runtime 1.32.0 para Linux x64 con CUDA 12 |

## Arquitectura y entrenamiento

No procede. El repositorio no contiene un modelo entrenado ni una arquitectura de red neuronal. Contiene el archivo `onnxruntime-linux-x64-gpu_cuda12-1.32.0.tgz`, que es una copia literal del asset publicado por Microsoft en el release v1.32.0 de ONNX Runtime. Según la model card, nada del contenido fue compilado ni modificado por Editrig.

El archivo ocupa 464.621.578 bytes y su SHA-256 es `78d4893569fb3a9ed61cb860a89241133c33e09b08d25043a1b6e72bd918099b`. El repositorio completo ocupa 0,5 GB. No hubo entrenamiento, ajuste fino ni proceso de alineación (RLHF/DPO) alguno, porque no existe un modelo subyacente.

## Capacidades

- Distribución de los binarios de ONNX Runtime 1.32.0 para Linux x64 con soporte CUDA 12.
- Ejecución de modelos en formato ONNX con aceleración por GPU NVIDIA mediante CUDA, siempre que el usuario instale por separado el runtime de CUDA, cuBLAS, cuRAND y cuDNN desde los servidores de NVIDIA.
- Verificación de integridad mediante el hash SHA-256 publicado en la model card.
- No incluye capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo, porque no contiene pesos de ningún modelo.
- No incluye archivos de NVIDIA; estos se descargan desde `developer.download.nvidia.com` bajo los términos de licencia de NVIDIA.

## Casos de uso

- Instalación de Editrig en Linux con GPU NVIDIA: la aplicación descarga este paquete para disponer de ONNX Runtime con CUDA y ejecutar efectos de IA localmente sin compilar el runtime desde el código fuente.
- Empaquetado reproducible en entornos offline: el hash SHA-256 publicado permite verificar que el archivo descargado coincide con el asset oficial de Microsoft antes de desplegarlo en máquinas sin acceso a GitHub.
- Integración en imágenes de contenedor o instaladores: el `.tgz` puede incluirse como capa de una imagen Docker o como recurso de un instalador para evitar descargas en tiempo de ejecución.
- Auditoría de cadena de suministro: al ser una copia sin modificar de un release oficial, facilita comparar el binario distribuido con el original de Microsoft y documentar su procedencia.
- Despliegue de inferencia ONNX en servidores Linux x64 con GPU: cualquier aplicación que use la API de ONNX Runtime con el execution provider de CUDA puede emplear estos binarios, siempre que la versión de CUDA del sistema sea compatible con la build CUDA 12.
- Referencia de licencias: el repositorio incluye `licenses/onnxruntime-LICENSE.txt` y `licenses/ThirdPartyNotices.txt`, útiles para cumplir con las obligaciones de atribución de ONNX Runtime y de sus dependencias de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo, no hay métricas de precisión, latencia ni throughput asociadas al repositorio. El rendimiento de inferencia dependerá del modelo ONNX que se cargue y del hardware NVIDIA disponible, no de este paquete.

## Requisitos de hardware

- El paquete en sí no requiere GPU para descargarse ni almacenarse; ocupa aproximadamente 0,5 GB en disco.
- Para ejecutar inferencia con el execution provider de CUDA se necesita una GPU NVIDIA compatible con CUDA 12 y los controladores correspondientes.
- El runtime de CUDA, cuBLAS, cuRAND y cuDNN debe instalarse por separado desde los servidores de NVIDIA; no está incluido en el repositorio.
- Sistema operativo: Linux x64 (el asset es `onnxruntime-linux-x64-gpu_cuda12-1.32.0.tgz`).
- No se especifican GPU recomendadas, VRAM mínima, latencia ni throughput en la información disponible.
- Opciones de despliegue: uso directo de la librería ONNX Runtime desde Python, C++, C# u otras bindings oficiales; integración en Editrig; inclusión en imágenes de contenedor. No aplica llama.cpp, Ollama, vLLM ni TGI, que son herramientas para modelos de lenguaje y no para este artefacto.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no contiene un modelo. Como referencia de artefactos equivalentes, cabría comparar con el asset oficial `onnxruntime-linux-x64-gpu_cuda12-1.32.0.tgz` del release v1.32.0 de Microsoft en GitHub, del cual este repositorio es una copia sin modificar; y con otros paquetes de distribución de ONNX Runtime para plataformas distintas (Windows, macOS, Linux ARM), que no están incluidos aquí.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona, no procesa imágenes ni audio. Cualquier expectativa de capacidades de IA es incorrecta.
- Solo cubre Linux x64 con CUDA 12; no sirve para Windows, macOS, Linux ARM ni para GPUs sin CUDA 12 compatible.
- No incluye los componentes de NVIDIA (CUDA runtime, cuBLAS, cuRAND, cuDNN), que deben obtenerse por separado y están sujetos a la licencia de NVIDIA, no a la MIT.
- La licencia MIT cubre ONNX Runtime; el código de terceros incluido se rige por `licenses/ThirdPartyNotices.txt`, que conviene revisar antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni de mantenimiento continuado.
- La fecha de creación indicada es 2026-12-15, posterior a la mayoría de referencias públicas; conviene verificar la vigencia del enlace y del hash antes de confiar en él en producción.
- No se especifica pipeline, idiomas ni parámetros porque no aplican; cualquier ficha que los solicite debe tratarlos como no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rigstudio/gpu-pack
- Release oficial de ONNX Runtime v1.32.0: https://github.com/microsoft/onnxruntime/releases/tag/v1.32.0
- Asset original descargado: https://github.com/microsoft/onnxruntime/releases/download/v1.32.0/onnxruntime-linux-x64-gpu_cuda12-1.32.0.tgz
- Servidor de descargas de NVIDIA: https://developer.download.nvidia.com
- Aplicación Editrig: https://editrig.app
