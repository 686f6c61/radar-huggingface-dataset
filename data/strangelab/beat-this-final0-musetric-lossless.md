# strangelab/beat-this-final0-musetric-lossless

## Resumen

Beat This! final0 es un modelo de seguimiento de pulso y downbeat (beat tracking y downbeat tracking) para audio musical, empaquetado por el usuario Strange Lab a partir del modelo ONNX original de Musetric, que a su vez deriva del trabajo de investigacion del grupo CPJKU de la Universidad Johannes Kepler de Linz. El modelo resuelve la tarea de detectar la posicion temporal de los pulsos musicales y de los acentos de compas (downbeats) en una grabacion, una tarea clasica de recuperacion de informacion musical (MIR) con aplicaciones en sincronizacion, edicion y analisis automatico.

Este repositorio no contiene pesos nuevos ni un reentrenamiento: es un paquete de distribucion que agrupa los tres ficheros de ritmo que la aplicacion de escritorio Musetric descarga habitualmente (el grafo ONNX, el banco de filtros mel y la configuracion) en un unico archivo tar.xz de 89,81 MB, frente a los 190,91 MB de la descarga original, con un ahorro del 53,0% en la primera transferencia. Los tres ficheros extraidos coinciden con los hashes SHA-256 fijados por Musetric.

La relevancia es practica: facilita la instalacion offline de Musetric en macOS, Linux y Windows sin depender de la descarga remota, y sirve como ejemplo de empaquetado reproducible de un modelo ONNX para inferencia en el navegador mediante WebGPU. La arquitectura subyacente es la del modelo original Beat This!, exportada a ONNX, no documentada en detalle en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para beat/downbeat tracking exportada a ONNX (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; sin contexto de texto) |
| Tipos de cuantizacion | no disponible (se distribuye el grafo ONNX original sin cuantizar) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (beat_this.onnx), mas banco de filtros mel y fichero de configuracion |
| Tamano del paquete | 89,81 MB comprimido (tar.xz); 190,91 MB extraido |
| SHA-256 del archivo | ddc2aa610bfe99f20d8ef52e87e8c16e849898727cfef6071c75b9718ddf2898 |
| Modelo base | musetric/beat-this-onnx (revision 25308706dda545c0d5950065bb0604ad71bcf1f5) |
| Pipeline | audio-classification |

## Arquitectura y entrenamiento

La arquitectura interna del modelo no se detalla en la informacion disponible. Lo que si se documenta es el contrato de ejecucion: el paquete contiene un grafo ONNX (`beat_this.onnx`), un banco de filtros mel y un fichero de configuracion, que Musetric ejecuta mediante su motor de ritmo basado en Chrome WebGPU. El modelo original fue entrenado por los investigadores de Beat This! en la Universidad Johannes Kepler de Linz (repositorio CPJKU/beat_this); Musetric lo exporto a ONNX para WebGPU y Strange Lab lo reempaqueto para su transferencia.

No hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especificas. El autor declara que el paquete no modifica el modelo: las predicciones de beat y downbeat y el coste de inferencia son los del grafo original. La innovacion destacable de este repositorio es de empaquetado y verificacion, no de modelado: compresion sin perdida de los tres ficheros, comprobacion de hashes SHA-256 contra la revision fijada por la aplicacion y validacion de que el cargador nativo en Rust acepta los ficheros con la red desactivada.

## Capacidades

- Seguimiento de pulso (beat tracking) sobre audio musical: devuelve las marcas temporales de los pulsos.
- Seguimiento de downbeat (downbeat tracking): identifica los acentos de compas dentro de la metrica.
- Inferencia offline: el paquete esta pensado para funcionar sin conexion de red una vez extraido en el directorio de modelos de Musetric.
- Ejecucion en navegador mediante WebGPU a traves del motor de ritmo de Musetric.
- Procesamiento de grabaciones de distinta duracion; la validacion documentada cubre pistas de 25, 46 y 120 segundos.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso: es un clasificador de audio especializado.

## Casos de uso

- Instalacion offline de Musetric: extraer el archivo en el directorio de modelos de la aplicacion (`~/Library/Application Support/Musetric/models` en macOS, `${XDG_DATA_HOME:-$HOME/.local/share}/Musetric/models` en Linux, `%LOCALAPPDATA%\Musetric\models` en Windows) permite analizar el ritmo de grabaciones sin descargar los 190,91 MB originales.
- Despliegue en entornos con ancho de banda limitado: el ahorro del 53,0% en la primera transferencia reduce el coste de distribucion en instalaciones masivas o en redes restringidas.
- Verificacion de integridad en pipelines de CI: el SHA-256 publicado y los hashes fijados por la aplicacion permiten comprobar de forma automatizada que los artefactos desplegados son los esperados.
- Analisis ritmico en aplicaciones de escritorio de edicion musical: el modelo proporciona las marcas de beat y downbeat que la aplicacion usa para alinear, cuantizar o sincronizar material de audio.
- Prototipado de herramientas MIR en el navegador: al ejecutarse sobre WebGPU, sirve para experimentar con deteccion de pulso en aplicaciones web sin backend de inferencia.
- Reproducibilidad de experimentos: al fijar la revision del modelo base y los hashes, investigadores pueden replicar exactamente las predicciones de un estudio previo.
- Referencia de empaquetado de modelos ONNX: el repositorio documenta un patron replicable para comprimir, verificar y distribuir artefactos de inferencia junto a una aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente documenta una validacion funcional: con la red desactivada, el motor de ritmo WebGPU de Musetric reprodujo todas las marcas de beat y downbeat del modelo original en tres grabaciones de 25, 46 y 120 segundos. La extraccion del archivo en un directorio vacio tardo unos siete segundos en un Apple M4. No se aportan cifras de precision (F-measure, CMLt, AMLt) ni de latencia o throughput de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta como grafo ONNX y su huella de memoria no se documenta.
- GPU recomendadas: no disponible; el motor de referencia usa Chrome WebGPU, por lo que se apoya en la GPU del sistema a traves del navegador.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita; la validacion se realizo en un Apple M4, lo que sugiere que el modelo es ligero, pero no se detallan requisitos minimos.
- Opciones de despliegue: el cargador nativo en Rust de Musetric (cache loader) y el motor de ritmo WebGPU de la propia aplicacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Solo se documenta el tiempo de extraccion del archivo (unos siete segundos en Apple M4) y la duracion de las pistas de validacion (25, 46 y 120 segundos).
- Espacio en disco: prever espacio para el archivo comprimido y para los 190,91 MB de ficheros extraidos durante la instalacion.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| strangelab/beat-this-final0-musetric-lossless | Beat/downbeat tracking | ONNX empaquetado | 89,81 MB comprimido / 190,91 MB extraido | MIT | Paquete de distribucion verificado con hashes |
| musetric/beat-this-onnx | Beat/downbeat tracking | ONNX | no disponible | MIT (segun modelo base) | Modelo base directo de este repositorio |
| CPJKU/beat_this | Beat/downbeat tracking | no disponible | no disponible | MIT (segun aviso incluido) | Implementacion y entrenamiento originales de los investigadores de JKU Linz |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; las tres comparten el mismo grafo subyacente y, por tanto, las mismas predicciones segun el autor.

## Limitaciones y advertencias

- El repositorio no aporta ninguna mejora de calidad: el tamano instalado, las predicciones de beat y el trabajo de inferencia son identicos a los del grafo original.
- Una futura version de Musetric puede fijar ficheros distintos, en cuyo caso este paquete dejaria de coincidir con la revision esperada por la aplicacion.
- La validacion documentada cubre unicamente macOS; las rutas de Windows y Linux provienen de la documentacion de la aplicacion y no se han verificado en este paquete.
- No hay informacion sobre sesgos del modelo, riesgo de alucinacion (no aplica a generacion de texto, pero si a falsos positivos o negativos en la deteccion de pulsos) ni sobre el rendimiento en generos musicales concretos.
- No se documentan limitaciones de duracion de audio, tempo, metrica ni calidad de grabacion.
- La licencia MIT permite uso comercial, pero se deben conservar los dos avisos MIT incluidos en el archivo (modelo original y empaquetado).
- Es imprescindible cerrar la aplicacion antes de extraer los ficheros y disponer de un extractor compatible con XZ en Windows.
- No debe confundirse este repositorio con un modelo entrenado por Strange Lab: es un artefacto de distribucion de terceros sobre el trabajo de JKU Linz y Musetric.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/beat-this-final0-musetric-lossless
- Modelo base en Hugging Face: https://huggingface.co/musetric/beat-this-onnx/tree/25308706dda545c0d5950065bb0604ad71bcf1f5
- Revision fijada por la aplicacion (pin.json): https://github.com/popelenkow/musetric/blob/3009c082df39a533a327b527c7885bc239d19f3f/packages/ai/src/runtime/rhythm/pin.json
- Directorios de datos de la aplicacion de escritorio: https://github.com/popelenkow/musetric/blob/3009c082df39a533a327b527c7885bc239d19f3f/packages/app/readme.md#data
- Verificacion de cache de la aplicacion: https://github.com/popelenkow/musetric/blob/3009c082df39a533a327b527c7885bc239d19f3f/packages/server/crates/gpu/src/cache.rs#L303
- Avisos de terceros de Musetric: https://github.com/popelenkow/musetric/blob/3009c082df39a533a327b527c7885bc239d19f3f/thirdPartyNotices.md
- Modelo y autores originales (CPJKU): https://github.com/CPJKU/beat_this
