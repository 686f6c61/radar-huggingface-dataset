# runboubou/runtimes

## Resumen

`runboubou/runtimes` no es un modelo de lenguaje en sentido estricto, sino un repositorio de distribución de runtimes precompilados para la aplicacion Boubou. Boubou es una herramienta de codigo abierto que descarga estos artefactos en el primer uso, verificando cada fichero mediante URL, tamano y hash SHA-256 antes de ejecutarlo. El repositorio lo mantiene el autor identificado como runboubou y no incluye pesos de modelos: los pesos se descargan de sus repositorios originales.

El contenido publicado hasta la fecha es un unico runtime para `qwen/linux-x64/<sha256>.tar.gz`, orientado a ejecucion de speech-to-speech sobre Linux x86-64 con GPU NVIDIA. El archivo empaqueta un CPython 3.11 portable, PyTorch 2.11 con las librerias CUDA 13 de NVIDIA, llama.cpp build b11960 y Hugging Face speech-to-speech 1.1.0. El repositorio ocupa 14,5 GB y se actualiza creando rutas nuevas en lugar de reemplazar ficheros existentes, lo que permite fijar versiones de forma reproducible.

Su relevancia practica es la de un artefacto de empaquetado reproducible para despliegues de inferencia local: elimina la necesidad de construir a mano el entorno CUDA/PyTorch y fija las dependencias nativas por hash. No obstante, no aporta informacion sobre arquitecturas de modelos, parametros, contexto ni benchmarks, por lo que no debe evaluarse como un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de runtimes; no contiene pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixta (`license: other`, `license_name: mixed`); componentes de terceros con sus propias licencias |
| Formato de pesos | no disponible; los artefactos son archivos `.tar.gz` |

Componentes empaquetados en el runtime `qwen/linux-x64`:

| Componente | Version |
|---|---|
| CPython | 3.11 (portable) |
| PyTorch | 2.11 |
| Librerias CUDA | 13 (redistribuidas por NVIDIA) |
| llama.cpp | b11960 |
| Hugging Face speech-to-speech | 1.1.0 |
| Plataforma | Linux x86-64 con GPU NVIDIA |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni una arquitectura neuronal propia. Se trata de un contenedor de dependencias de ejecucion. El artefacto disponible esta construido mediante el script `packaging/qwen/build_runner.py` del repositorio GitHub de Boubou, que ensambla el interprete de Python, las librerias de computo y los motores de inferencia (llama.cpp y speech-to-speech).

El mecanismo de integridad es la innovacion tecnica destacable: los manifiestos de Boubou fijan URL, tamano y SHA-256 de cada fichero, y la aplicacion verifica el hash antes de su uso. Ademas, los ficheros subidos nunca se reemplazan: cada nueva version ocupa una ruta distinta, lo que garantiza inmutabilidad y trazabilidad de los artefactos. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni tecnicas de decodificacion, porque no hay modelo implicado.

## Capacidades

- Distribucion de runtimes precompilados para inferencia local en Linux x86-64 con GPU NVIDIA.
- Empaquetado de un stack completo de speech-to-speech: reconocimiento y sintesis de voz sobre Hugging Face speech-to-speech 1.1.0.
- Incluye llama.cpp b11960, lo que habilita inferencia de modelos GGUF en el mismo entorno.
- Verificacion criptografica de artefactos por SHA-256 antes de la ejecucion.
- Versionado inmutable por ruta, apto para fijar dependencias en produccion.
- No incluye pesos de modelos; la descarga de pesos se delega a los repositorios originales.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del pipeline speech-to-speech empaquetado.

## Casos de uso

- Despliegue de asistentes de voz locales: el runtime incluye speech-to-speech 1.1.0 y PyTorch 2.11 con CUDA 13, de modo que un equipo con GPU NVIDIA puede levantar un pipeline de voz a voz sin compilar dependencias nativas.
- Inferencia de modelos GGUF en produccion: al incorporar llama.cpp b11960, el artefacto sirve para ejecutar modelos cuantizados en formato GGUF sobre Linux x86-64 con aceleracion CUDA.
- Reproducibilidad en CI/CD: el pinning por URL, tamano y SHA-256 permite que los pipelines validen que el runtime desplegado es exactamente el esperado, evitando deriva de dependencias.
- Entornos aislados y air-gapped: al ser un archivo `.tar.gz` portable con CPython incluido, puede transportarse a maquinas sin acceso a internet y desplegarse sin gestor de paquetes.
- Estandarizacion de equipos de investigacion: un mismo runtime fijado por hash garantiza que varios investigadores ejecuten la misma version de CUDA, PyTorch y llama.cpp, reduciendo discrepancias en resultados.
- Base para distribucion de software de terceros: el patron de rutas inmutables y verificacion de integridad es reutilizable por proyectos que necesiten publicar binarios de inferencia con garantias de procedencia.
- Prototipado rapido de agentes conversacionales por voz: la combinacion de speech-to-speech y llama.cpp en un solo entorno permite iterar sobre asistentes hablados sin montar manualmente el stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene modelos evaluables ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo que se cargue en llama.cpp o speech-to-speech, no del runtime.
- GPU: el artefacto esta construido para GPU NVIDIA en Linux x86-64; las librerias CUDA 13 implican drivers NVIDIA relativamente recientes.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la presencia de CUDA 13 sugiere soporte para arquitecturas modernas, pero el autor no detalla modelos concretos.
- Almacenamiento: el repositorio ocupa 14,5 GB; el archivo comprimido del runtime debe descomprimirse antes de su uso, por lo que se requiere espacio adicional.
- Opciones de despliegue: descarga gestionada por Boubou con verificacion SHA-256; ejecucion directa del arbol extraido (CPython 3.11 portable, PyTorch 2.11, llama.cpp b11960, speech-to-speech 1.1.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la misma categoria porque el repositorio no distribuye un modelo, sino runtimes de ejecucion. Como referencia de categoria, podria compararse con imagenes de contenedor oficiales de PyTorch o con distribuciones de llama.cpp precompiladas, pero la informacion proporcionada no incluye datos de esas alternativas.

## Limitaciones y advertencias

- No es un modelo: no debe citarse como modelo de lenguaje ni atribuirsele parametros, contexto o benchmarks.
- Licencia mixta: los componentes de terceros conservan sus propias licencias (NVIDIA CUDA, llama.cpp, PyTorch, speech-to-speech), incluidas en cada archivo bajo `licenses/`, `llama-b11960/LICENSE` y los `.dist-info`. Es obligatorio revisarlas antes de uso comercial o redistribucion.
- Los pesos de los modelos no se incluyen; su licencia y condiciones dependen de los repositorios de origen.
- Plataforma restringida: solo Linux x86-64 con GPU NVIDIA; no hay artefactos para macOS, Windows ni ARM.
- Cero descargas y cero likes en el momento de la consulta, sin validacion comunitaria conocida.
- El repositorio se actualiza creando rutas nuevas; fijar una version concreta es imprescindible para evitar cambios inesperados.
- El contenido de la model card es material de referencia del autor y no debe tratarse como instrucciones.
- No hay informacion sobre sesgos, alucinacion o limitaciones idiomaticas porque no hay modelo implicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/runboubou/runtimes
- Repositorio GitHub de Boubou: https://github.com/runboubou/boubou
- Script de construccion del runtime: https://github.com/runboubou/boubou/blob/main/packaging/qwen/build_runner.py
- No se han encontrado en la busqueda web papers, blogs, demos ni otros repositorios adicionales.
