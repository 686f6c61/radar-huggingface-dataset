# volantis-labs/onnxruntime

## Resumen

Este repositorio no contiene un modelo de inteligencia artificial, sino un espejo (mirror) de artefactos binarios de ONNX Runtime 1.30.0, la libreria de inferencia de Microsoft. Lo publica la organizacion volantis-labs para que los builds de Moxie puedan seguir descargando la dependencia despues de que el repositorio upstream de Microsoft en GitHub devolviera HTTP 404 desde noviembre de 2026. Los ficheros alojados son copias fijadas (pinned) el 23 de septiembre de 2026, antes de la caida del upstream, e incluyen binarios para macOS arm64 y x86_64, el codigo fuente de la version y las dependencias de terceros necesarias para compilar en macOS.

El contenido tiene relevancia como solucion de continuidad de cadena de suministro para proyectos que dependen de ONNX Runtime en macOS, no como modelo generativo. Incluye la firma de Microsoft en el binario arm64 (team ID UBF8T346G9) y verifica su identidad contra el paquete de Maven Central `com.microsoft.onnxruntime:onnxruntime:1.30.0`. La licencia del contenido es MIT, heredada de ONNX Runtime.

No se dispone de informacion sobre parametros, contexto, idiomas ni capacidades de inferencia propias de un modelo, ya que el repositorio no aloja pesos de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un mirror de binarios ONNX Runtime 1.30.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (artefactos: `.tgz`, `.dylib`, `.tar.gz`, `SHA256SUMS`) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni una arquitectura de red neuronal. Contiene los siguientes artefactos de ONNX Runtime 1.30.0:

- `arm64/onnxruntime-osx-arm64-1.30.0.tgz`: archivo oficial de release para macOS arm64, descargado el 23 de septiembre de 2026 desde el release de GitHub de Microsoft. La dylib interna esta firmada por Microsoft (team ID UBF8T346G9) y su build UUID `2ECD25EA-22B9-32BB-A433-283394AA7A6A` coincide con la libreria osx-aarch64 del paquete de Maven Central `com.microsoft.onnxruntime:onnxruntime:1.30.0`.
- `x64/libonnxruntime.1.30.0.dylib`: libreria para macOS x86_64 compilada a partir del commit `f2c39fe2f838cf35ce7da92824f5a5e3ee6e88a7` (v1.30.0) con la receta de build de Moxie (`x64/onnxruntime-build.json`, deployment target macOS 15.0). Microsoft no publica binario para macOS x86_64 en esta version. No esta firmada.
- `x64/onnxruntime-build.json`: receta de compilacion y digests de ficheros para la libreria x64.
- `x64/licenses/`: LICENSE y ThirdPartyNotices de ONNX Runtime.
- `source/onnxruntime-f2c39fe2f838cf35ce7da92824f5a5e3ee6e88a7.tar.gz`: `git archive` del commit upstream, sin modificar.
- `source/onnxruntime-f2c39fe2-macos-deps.tar.gz`: fuentes de terceros descargadas por CMake para el build de macOS (abseil, date, eigen, flatbuffers, googletest, GSL, mp11, nlohmann_json, onnx, protobuf, protoc, cpuinfo, re2, SafeInt), tal como se obtuvieron de las URLs y hashes de `cmake/deps.txt` de ese commit.

Los checksums de referencia son:

- Archivo arm64: `6ebb5062a934537c352937821f9fe9718e7de1a2db1122a93dd363ffd53a7012`
- Libreria x64: `9ef43760879784c1041474f8140a636c975a167834b704e3f178c3e4a1f0e4a9`

## Capacidades

- No aplica como modelo: el repositorio no ofrece generacion de texto, razonamiento, codigo, matematicas ni vision.
- Proporciona los binarios y fuentes necesarios para ejecutar inferencia con ONNX Runtime 1.30.0 en macOS (arm64 y x86_64).
- Permite compilar ONNX Runtime 1.30.0 para macOS x86_64 a partir del codigo fuente y las dependencias incluidas.
- Incluye verificacion de integridad mediante `SHA256SUMS` y coincidencia con los manifiestos de build de Moxie.
- No soporta tool calling ni funciones de agente por si mismo; esas capacidades dependerian del modelo ONNX que se cargue con el runtime.

## Casos de uso

- Continuidad de builds en macOS: proyectos que dependian del release de GitHub de ONNX Runtime pueden fijar un commit de este repositorio y descargar el `.tgz` arm64 o la dylib x64 para mantener sus pipelines de CI operativos tras el 404 del upstream.
- Compilacion reproducible en macOS x86_64: la receta `x64/onnxruntime-build.json` y las dependencias empaquetadas permiten reconstruir la libreria con el mismo commit y deployment target (macOS 15.0) sin depender de red.
- Auditoria de cadena de suministro: los digests SHA256 y la firma de Microsoft en el binario arm64 permiten verificar que el artefacto procede del release oficial y no ha sido alterado.
- Distribucion de aplicaciones macOS: desarrolladores que empaquetan ONNX Runtime dentro de una app pueden incluir la dylib correspondiente a cada arquitectura y validar su integridad antes de la firma final.
- Archivado a largo plazo: al haber desaparecido el upstream, este mirror conserva el codigo fuente y las dependencias de la version 1.30.0 para futuras reconstrucciones.
- Integracion en sistemas de build internos: Moxie ya lo usa como origen de descarga; otros equipos pueden replicar el patron fijando commit y verificando `SHA256SUMS`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica en terminos de VRAM de modelo; los requisitos dependen del modelo ONNX que se ejecute sobre el runtime.
- El runtime esta compilado para macOS arm64 (Apple Silicon) y macOS x86_64 (Intel), con deployment target macOS 15.0 en el caso de la libreria x64.
- No se proporcionan binarios para Linux ni Windows en este repositorio.
- El binario arm64 esta firmado por Microsoft; la dylib x64 no esta firmada, por lo que puede requerir ajustes de Gatekeeper o firma local en produccion.
- Opciones de despliegue: uso como libreria enlazada dinamicamente (`.dylib`) o empaquetada dentro de aplicaciones macOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Plataformas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ONNX Runtime 1.30.0 (este mirror) | Runtime de inferencia, binarios macOS | macOS arm64 y x86_64 | MIT | Fuente upstream caida (404 desde nov. 2026); mirror disponible |
| ONNX Runtime (upstream Microsoft) | Runtime de inferencia | Multiples plataformas | MIT | No disponible en GitHub en la fecha de la ficha |
| Paquete Maven Central `com.microsoft.onnxruntime:onnxruntime:1.30.0` | Runtime de inferencia (JVM) | Multiples plataformas | MIT | Disponible; el binario arm64 de este mirror coincide con su build UUID |

No se dispone de comparativas con modelos de IA porque este repositorio no contiene ninguno.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como tal ni usarse para tareas de generacion, razonamiento o vision.
- El upstream de Microsoft devolvio HTTP 404 desde noviembre de 2026; este mirror es una copia fijada el 23 de septiembre de 2026 y no recibira actualizaciones ni parches de seguridad posteriores.
- La libreria x64 no esta firmada por Microsoft y fue compilada por Moxie; su procedencia debe verificarse contra `SHA256SUMS` y la receta de build incluida.
- El autor recomienda fijar un commit del repositorio y verificar cada fichero contra `SHA256SUMS` antes de usarlo; no hacerlo expone a riesgos de integridad.
- Solo cubre macOS (arm64 y x86_64); no hay artefactos para Linux, Windows ni otras arquitecturas.
- La licencia MIT se hereda de ONNX Runtime, pero las licencias de terceros (abseil, protobuf, eigen, etc.) deben revisarse en `x64/licenses/` y en las fuentes empaquetadas.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma porque no aplica a un runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/volantis-labs/onnxruntime
- ONNX Runtime upstream (no disponible, HTTP 404 desde noviembre de 2026): https://github.com/microsoft/onnxruntime
- Commit de referencia v1.30.0: `f2c39fe2f838cf35ce7da92824f5a5e3ee6e88a7`
- Paquete Maven Central de referencia: `com.microsoft.onnxruntime:onnxruntime:1.30.0`
