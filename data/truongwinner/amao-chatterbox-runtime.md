# Truongwinner/amao-chatterbox-runtime

## Resumen

`Truongwinner/amao-chatterbox-runtime` no es un modelo de IA en sentido estricto, sino un paquete de distribucion (bundle) de terceros publicado en Hugging Face. Contiene un runtime de Python embebido para Windows x64 (Python 3.11.9 con PyTorch 2.6.0 y `chatterbox-tts`, entre otras dependencias) junto con dos clips de voz de referencia en formato WAV. Su proposito es servir como componente descargable de la aplicacion de escritorio Amao para un motor de voz local opcional.

El repositorio no incluye pesos de modelo: segun la model card, la aplicacion descarga los pesos desde el repositorio del modelo original y las bibliotecas CUDA/cuDNN directamente desde los wheels oficiales de PyTorch, verificando cada archivo con hashes SHA-256 fijados. El tamano del repositorio es de aproximadamente 0,5 GB, correspondiente al zip del runtime y a los dos clips de audio.

Su relevancia es limitada fuera del contexto de la aplicacion Amao: no es un modelo autonomo, no tiene pipeline declarado ni idiomas documentados, y las descargas y likes registrados son cero en el momento de la consulta. Se documenta aqui como ficha tecnica del artefacto publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es un runtime empaquetado, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | `other` / `third-party-bundle` (licencias de terceros incluidas en `THIRD-PARTY-LICENSES/` dentro del zip) |
| Formato de pesos | No aplica (sin pesos en el repositorio; incluye un zip con Python embebido y archivos WAV de referencia) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura de red neuronal ni proceso de entrenamiento que describir. El contenido del repositorio es un entorno de ejecucion empaquetado:

- `chatterbox-runtime-win64-py3.11.9-torch2.6.0cu124-nonvidia.zip`: Python 3.11.9 embebible para Windows x64 con su directorio `site-packages`, que incluye PyTorch 2.6.0, el paquete `chatterbox-tts`, el marcador de agua PerTh y sus dependencias.
- `chatterbox/refs/ref_af_sky.wav` y `chatterbox/refs/ref_am_liam.wav`: dos clips breves de voz de referencia.

El zip no incluye las DLL de CUDA ni cuDNN; la aplicacion Amao las descarga desde `download.pytorch.org` (wheel `torch-2.6.0+cu124`) y verifica cada archivo contra hashes SHA-256 fijados. Tampoco incluye los pesos del modelo, que se descargan desde el repositorio upstream del modelo. El bundle incorpora un directorio `THIRD-PARTY-LICENSES/` con un `INDEX.txt` y los textos completos de las licencias de cada componente de terceros.

## Capacidades

- No es un modelo de IA, por lo que no ofrece capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- Proporciona un entorno Python embebido para Windows x64 con PyTorch 2.6.0 y `chatterbox-tts`, orientado a ejecutar un motor de voz local (sintesis de voz) dentro de la aplicacion Amao.
- Incluye dos clips de voz de referencia en WAV (`ref_af_sky.wav` y `ref_am_liam.wav`) para el motor de voz.
- Incluye el marcador de agua PerTh como dependencia.
- No hay soporte documentado de tool calling, agentes, capacidades multilingues ni modos especiales.

## Casos de uso

- Integracion en la aplicacion de escritorio Amao: el bundle se usa como componente de descarga para habilitar el motor de voz local opcional en Windows x64, sin que el usuario tenga que instalar Python ni PyTorch manualmente.
- Distribucion reproducible de un entorno de voz local: el zip fija versiones concretas (Python 3.11.9, PyTorch 2.6.0, `chatterbox-tts`) y la aplicacion verifica las DLL de CUDA/cuDNN con SHA-256, lo que reduce la variabilidad del entorno en maquinas de usuario final.
- Clonacion o condicionamiento de voz con clips de referencia: los dos WAV incluidos sirven como referencias para el motor `chatterbox-tts` en tareas de sintesis de voz condicionada por hablante.
- Auditoria de licencias de terceros: el directorio `THIRD-PARTY-LICENSES/` con `INDEX.txt` permite revisar las licencias de cada componente antes de redistribuir o desplegar el bundle en un entorno corporativo.
- Base para empaquetar runtimes similares: el patron (Python embebido + `site-packages` + verificacion de hashes + descarga de pesos y CUDA en tiempo de ejecucion) es reutilizable para otras aplicaciones de escritorio que necesiten motores locales.
- No es adecuado como dependencia de servidor Linux ni como libreria para pipelines de datos: el zip esta compilado para Windows x64 y el bundle esta pensado para el cliente de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo `chatterbox-tts` que la aplicacion descarga por separado y de si se ejecuta en GPU (CUDA 12.4) o en CPU.
- GPU recomendadas: no disponible. El bundle declara soporte para CUDA 12.4 mediante el wheel `torch-2.6.0+cu124`, pero no especifica GPU minimas ni recomendadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el bundle esta pensado para ejecutarse dentro de la aplicacion Amao en Windows x64 con el Python embebido. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa aproximadamente 0,5 GB; a ello hay que sumar las DLL de CUDA/cuDNN y los pesos del modelo que se descargan en tiempo de ejecucion.

## Comparativa con modelos similares

No disponible. El artefacto es un runtime empaquetado para una aplicacion concreta, no un modelo, por lo que no existen alternativas directamente comparables en la misma categoria. Como referencia, el modelo subyacente que la aplicacion descarga por separado es `chatterbox-tts`, pero sus especificaciones no se incluyen en este repositorio.

## Limitaciones y advertencias

- No es un modelo autonomo: es un componente de descarga de la aplicacion Amao y no esta pensado para uso independiente.
- No contiene pesos de modelo ni DLL de CUDA/cuDNN; sin la aplicacion Amao y sin acceso a `download.pytorch.org` y al repositorio upstream del modelo, el bundle no es funcional por si solo.
- Plataforma limitada a Windows x64 (Python 3.11.9 embebido); no hay build para Linux ni macOS.
- Licencia `other` / `third-party-bundle`: el uso, la redistribucion y el uso comercial estan sujetos a las licencias de cada componente de terceros incluidas en `THIRD-PARTY-LICENSES/`. Es obligatorio revisar `INDEX.txt` y los textos completos antes de cualquier despliegue en produccion.
- Sin pipeline declarado, sin idiomas documentados y sin datos de benchmarks; no hay evidencia publicada de calidad, latencia o sesgos.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no hay documentacion de mantenimiento ni de soporte.
- Riesgo de seguridad en la cadena de suministro: el bundle descarga codigo y bibliotecas en tiempo de ejecucion; la verificacion SHA-256 mitiga la manipulacion, pero conviene auditar el proceso de la aplicacion que realiza esas descargas.
- El marcador de agua PerTh incluido puede afectar a la salida de audio generada; hay que tenerlo en cuenta si se usa en contextos donde se requiera audio sin marca de agua.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Truongwinner/amao-chatterbox-runtime
- Wheel oficial de PyTorch referenciado en la model card: https://download.pytorch.org (wheel `torch-2.6.0+cu124`)
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
