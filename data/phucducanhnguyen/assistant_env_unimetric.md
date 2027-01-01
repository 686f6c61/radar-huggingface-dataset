# PhucDucAnhNguyen/assistant_env_unimetric

## Resumen

`assistant_env_unimetric` no es un modelo de lenguaje, sino un entorno empaquetado (repositorio de 3,8 GB) para reproducir el estudio UniMetric en el commit `a6ab7a2` del repositorio del autor. El paquete lo publica PhucDucAnhNguyen e incluye el entorno de ejecución (`env.tar.gz`), scripts de verificación y despliegue (`restore.py`, `setup.py`, `SHA256SUMS`), código de los repositorios estudiados, enlaces con suma de comprobación a los pesos de terceros y los resultados numéricos de escala por secuencia y por configuración (JSON y tablas), además de las respuestas guardadas de un modelo de lenguaje de referencia. No contiene pesos de modelo ni imágenes de conjuntos de datos.

Su utilidad radica en la reproducibilidad: `setup.py` clona el código en los commits exactos, restaura el entorno, descarga los pesos de los autores y valida cada checksum; después, `smoke.sh` ejecuta una secuencia de KITTI de MetricBench con la red Pi3X y las respuestas guardadas del modelo de lenguaje, y recalcula la escala con los scripts propios para comparar con la ejecución almacenada. El entorno está fijado a Linux x86_64, Python 3.11 y PyTorch 2.6.0 con CUDA 12.4 (compilado sobre RHEL 9), y requiere una GPU NVIDIA de 16 GB o más.

El paquete es relevante porque permite auditar y replicar resultados de evaluación de métricas geométricas sin depender de un servicio de pago: el modelo de lenguaje de los autores era un servicio comercial no utilizado, y para vídeos nuevos se ofrece un sustituto local (Qwen3-VL-8B) mediante `scripts/vlm_local.py`. La licencia se declara como `mixed-third-party`, ya que cada dependencia conserva la suya.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de entorno y artefactos de reproducibilidad (no contiene pesos de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `mixed-third-party` (etiqueta `other`); los pesos de Pi3X y DA3-LARGE son CC BY-NC 4.0; el repositorio de UniMetric no tiene fichero de licencia |
| Formato de pesos | No aplica al paquete; el repositorio contiene `env.tar.gz`, `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`, `files/` y `data/` (JSON y tablas) |
| Tamano del repositorio | 3,8 GB |
| Plataforma soportada | Linux x86_64, Python 3.11, PyTorch 2.6.0, CUDA 12.4, RHEL 9 |
| Hardware minimo | GPU NVIDIA con 16 GB o mas |

## Arquitectura y entrenamiento

El contenido no incluye ningun modelo entrenado por el autor del paquete. Se trata de un entorno empaquetado que fija el codigo de UniMetric en el commit `a6ab7a2` y las dependencias necesarias para ejecutar el estudio, junto con los pesos de redes de geometria de terceros que el script de instalacion descarga y verifica por sha256. De las nueve redes de geometria consideradas en el estudio, el entorno solo configura dos: DA3-LARGE y Pi3X.

El componente de lenguaje del estudio original era un servicio comercial de pago, que no se ha utilizado. En su lugar se distribuyen las respuestas ya guardadas para las secuencias del benchmark y se ofrece un sustituto ejecutable en local, Qwen3-VL-8B, invocado desde `scripts/vlm_local.py`. Dicho sustituto no se descarga durante la restauracion (17,5 GB); los enlaces estan en `INSTALL.md`. No hay informacion sobre datos de entrenamiento, fases de ajuste (RLHF/DPO) ni innovaciones tecnicas del modelo, porque no se distribuye ningun modelo.

## Capacidades

- Restauracion determinista de un entorno de investigacion: clonado del codigo en commits concretos, restauracion del entorno y verificacion de checksums de todos los pesos descargados.
- Ejecucion de la tuberia de evaluacion de UniMetric sobre secuencias de KITTI del benchmark MetricBench.
- Recuperacion de la escala por secuencia con los scripts proporcionados y comparacion frente a ejecuciones guardadas.
- Consulta de los resultados numericos de escala liberados: JSON por secuencia y por ajuste, tablas derivadas y los ajustes de las 120 configuraciones publicadas.
- Uso de las respuestas guardadas de un modelo de lenguaje de referencia para las secuencias del benchmark, sin coste de API.
- Sustitucion del componente de lenguaje por un VLM local (Qwen3-VL-8B) para procesar videos que no esten cubiertos por las respuestas almacenadas.
- Prueba de humo automatizada (`smoke.sh`) que valida la instalacion de extremo a extremo con Pi3X.
- No ofrece generacion de texto, razonamiento general, tool calling, capacidades de agente ni soporte multilingue, ya que no es un modelo de lenguaje.

## Casos de uso

- Replicacion de resultados del estudio UniMetric: un equipo de investigacion ejecuta `setup.py` y `smoke.sh` para obtener una ejecucion identica a la publicada y comprobar que las cifras de escala coinciden con las guardadas; el empaquetado con checksums elimina la ambiguedad de versiones.
- Auditoria de evaluacion con modelos de lenguaje: las respuestas guardadas permiten recalcular metricas sin depender de un servicio comercial de pago, lo que hace posible auditar resultados en entornos sin acceso a API externas.
- Integracion en CI con GPU: `smoke.sh` descarga una secuencia de KITTI de MetricBench, ejecuta el comando de los autores con Pi3X y compara la escala con la ejecucion almacenada, funcionando como prueba de regresion de la tuberia de geometria.
- Extension a videos propios: sustituyendo el modelo de lenguaje por Qwen3-VL-8B con `scripts/vlm_local.py`, se procesan secuencias que no estan en el benchmark con el mismo protocolo de medicion.
- Analisis de sensibilidad de hiperparametros: el directorio `data/` incluye los ajustes de las 120 configuraciones publicadas y los resultados de escala por ajuste, lo que permite estudiar el efecto de cada configuracion sin reejecutar la red.
- Formacion de nuevos miembros del equipo: el entorno fijado a Python 3.11, PyTorch 2.6.0 y CUDA 12.4 sobre RHEL 9 reduce el tiempo de puesta en marcha de un puesto con GPU de 16 GB o mas a una instalacion reproducida.
- Comparacion de redes de geometria: con DA3-LARGE y Pi3X configuradas se puede contrastar la escala obtenida por cada red sobre la misma secuencia, siempre que se complete la ejecucion fuera de la prueba de humo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye resultados numericos de escala por secuencia y por ajuste (JSON) y las tablas derivadas, pero en la informacion proporcionada no se detallan las cifras concretas.

## Requisitos de hardware

- GPU NVIDIA con 16 GB de VRAM o mas, requisito explicito del entorno.
- No se indica que quepa en GPU de consumo; las consumer GPU con 16 GB no estan confirmadas en la informacion disponible.
- `smoke.sh` requiere GPU y descarga una secuencia de KITTI de MetricBench desde el archivo de los autores.
- El sustituto de modelo de lenguaje (Qwen3-VL-8B) requiere una descarga de 17,5 GB y no se obtiene durante la restauracion.
- Ruta de instalacion: el camino completo de la carpeta nueva puede tener como maximo 99 caracteres.
- Software: Linux x86_64, Python 3.11, PyTorch 2.6.0 con CUDA 12.4, entorno construido sobre RHEL 9.
- Latencia y throughput: no disponible.
- Opciones de despliegue: restauracion nativa con `restore.py` (solo entorno) o `setup.py` (entorno, codigo, pesos y scripts); no se mencionan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) porque no hay modelo que servir.

## Comparativa con modelos similares

No hay modelos comparables en la informacion disponible: el artefacto es un entorno empaquetado junto con resultados de evaluacion, no un modelo con pesos, por lo que no procede comparar parametros, contexto ni rendimiento con modelos de lenguaje o de geometria.

| Aspecto | assistant_env_unimetric | Alternativas |
|---|---|---|
| Tipo de artefacto | Entorno y artefactos de evaluacion (3,8 GB) | No disponible |
| Pesos del modelo | No incluidos (solo enlaces con sha256 a terceros) | No disponible |
| Redes configuradas | 2 de 9 (DA3-LARGE, Pi3X) | No disponible |
| Licencia | Mixed third-party; pesos CC BY-NC 4.0 | No disponible |

## Limitaciones y advertencias

- No contiene pesos de modelo ni imagenes de conjuntos de datos; solo el entorno, scripts, enlaces a pesos, resultados numericos y respuestas guardadas.
- Solo dos de las nueve redes de geometria del estudio estan configuradas: DA3-LARGE y Pi3X.
- El entorno esta restringido a Linux x86_64, Python 3.11, PyTorch 2.6.0 con CUDA 12.4 (RHEL 9) y exige GPU NVIDIA de 16 GB o mas.
- La ruta de la carpeta de instalacion no puede superar los 99 caracteres; rutas mas largas pueden romper el flujo de `setup.py` y `smoke.sh`.
- El modelo de lenguaje original es un servicio de pago y no se ha usado; las respuestas guardadas cubren solo las secuencias del benchmark, y el sustituto Qwen3-VL-8B no se descarga durante la restauracion.
- La prueba de humo solo cubre una secuencia con Pi3X; no cubre DA3-LARGE ni el modelo de lenguaje sustituto.
- Riesgo de licencia: el repositorio de UniMetric no incluye fichero de licencia; los pesos de Pi3X y DA3-LARGE son CC BY-NC 4.0, lo que restringe el uso comercial. La licencia declarada es `mixed-third-party`.
- Las librerias CUDA y cuDNN incluidas con PyTorch se rigen por los terminos propietarios de NVIDIA y no por una licencia de codigo abierto.
- No hay informacion sobre sesgos, alucinacion ni rendimiento en idiomas, dado que el artefacto no es un modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_unimetric
- Codigo de UniMetric: https://github.com/yanglei18/UniMetric
- Estudio UniMetric: https://phucnda.github.io/assistant/papers/unimetric/
- Instrucciones adicionales y enlaces de descarga (INSTALL.md): no disponible (ruta citada en la model card, sin URL publicada en la informacion proporcionada)
