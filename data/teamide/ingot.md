# TeamIDE/Ingot

## Resumen

Ingot no es un modelo de lenguaje, sino un formato y una herramienta de compresion sin perdidas para ficheros de modelos. Un fichero `.ingot` se decodifica al fichero original byte a byte, con el mismo SHA-256: safetensors BF16 a unos 10,5 bits por peso y cuantizaciones GGUF (Q8_0, K-quants) con un tamano tambien reducido. Esta desarrollado por TeamIDE y su codigo es C11 puro sin dependencias externas.

El proyecto incluye tres componentes: el formato `.ingot` y su CLI/biblioteca, IngotTS (shards de datos de entrenamiento comprimidos con un decodificador Zstandard propio) y los kernels CUDA para K80 (sm_37) que decodifican tensores `.ingot` en la GPU durante la carga. La decodificacion es en streaming, de modo que un descargador puede reconstruir el fichero original mientras el `.ingot` se esta descargando.

Es relevante ahora porque reduce el coste de almacenamiento y distribucion de pesos de modelos sin introducir perdida adicional respecto a la cuantizacion ya aplicada, y porque ataca un punto concreto de la infraestructura de IA open source: el transporte de ficheros de decenas o cientos de gigabytes. La ficha se publica en Hugging Face como repositorio de codigo y formato, no como modelo con pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta y formato de compresion sin perdidas de ficheros de modelos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No es un modelo; comprime ficheros BF16 safetensors (~10,5 bits por peso) y cuantizaciones GGUF (Q8_0, K-quants) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0-or-later (fichero LICENSE en el repositorio) |
| Formato de pesos | No aplica; el formato propio es `.ingot`, que decodifica a safetensors BF16 y a GGUF |

## Arquitectura y entrenamiento

No procede entrenamiento: Ingot es un compresor de ficheros de modelos. La implementacion esta en C11 sin dependencias, se compila con `make` y se prueba con `make test` (suites de C y comprobaciones de CLI con GCC o Clang). Los kernels CUDA se construyen con `make -C ingot cuda` y requieren `nvcc 11.4` con soporte para `sm_37` (NVIDIA Tesla K80).

El codigo vive en el directorio `ingot/` y la raiz del repositorio actua como include root (`#include "ingot/core/..."`). Los proyectos externos lo integran como submódulo en `third_party/ingot` y compilan con `-Ithird_party/ingot`. La especificacion del formato esta en `ingot/FORMAT.md` y los detalles de la CLI y la biblioteca en `ingot/README.md`. No se aportan datos sobre el algoritmo interno de compresion ni sobre ratios medidos por familia de cuantizacion.

## Capacidades

- Compresion y descompresion exacta de ficheros de modelos: la decodificacion de un `.ingot` reproduce el fichero original byte a byte, con identico SHA-256.
- Soporte de safetensors en BF16 con una tasa de aproximadamente 10,5 bits por peso.
- Soporte de cuantizaciones GGUF, incluidas Q8_0 y K-quants, con reduccion de tamano adicional.
- Decodificacion en streaming: un descargador puede reconstruir el fichero original mientras llega el `.ingot`.
- IngotTS: compresion de shards de datos de entrenamiento con un decodificador Zstandard propio.
- Kernels CUDA para K80 (sm_37) que decodifican tensores `.ingot` en la GPU en el momento de la carga.
- CLI (`ingot/build/ingot`) y biblioteca reutilizable en proyectos C.
- Sin capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes: no es un modelo.

## Casos de uso

- Distribucion de pesos en Hugging Face: publicar safetensors BF16 como `.ingot` para reducir el ancho de banda de descarga un 30-35 % respecto al BF16 puro (10,5 frente a 16 bits por peso), manteniendo verificacion por SHA-256.
- Descarga progresiva con carga en streaming: un cliente descarga el `.ingot` y va reconstruyendo el fichero original a medida que llegan los bloques, lo que permite solapar descarga y verificacion.
- Almacenamiento de quantizaciones GGUF: archivar Q8_0 y K-quants comprimidos en almacenamiento de objetos, reduciendo el espacio sin perder la capacidad de regenerar el GGUF original para `llama.cpp`.
- Integracion en pipelines de CI para modelos: versionar artefactos `.ingot` en el repositorio de artefactos y descomprimir en el paso de despliegue, verificando el SHA-256 contra el valor esperado.
- Carga de tensores en GPU en hardware antiguo: usar los kernels CUDA sm_37 en instancias con Tesla K80 para decodificar tensores `.ingot` directamente en el dispositivo durante la carga, evitando una descompresion previa en disco.
- Reduccion del coste de egreso en clústeres de investigacion: servir `.ingot` desde un nodo de almacenamiento y dejar que cada nodo de computo reconstruya los pesos localmente.
- Empaquetado de datos de entrenamiento: usar IngotTS para comprimir shards de entrenamiento con el decodificador Zstandard propio del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona las tasas de compresion aproximadas: aproximadamente 10,5 bits por peso para safetensors BF16 y reducciones adicionales para Q8_0 y K-quants en GGUF. No hay datos de throughput de compresion, velocidad de decodificacion en CPU ni rendimiento de los kernels CUDA sm_37.

## Requisitos de hardware

- VRAM: no aplica; Ingot no es un modelo. El consumo depende del tensor que se decodifique en GPU.
- GPU para los kernels CUDA: NVIDIA Tesla K80, arquitectura `sm_37`, con `nvcc` 11.4 como requisito de compilacion.
- Compilacion y ejecucion en CPU: cualquier maquina con GCC o Clang capaz de compilar C11, sin dependencias externas.
- Opciones de despliegue: CLI `ingot` compilada con `make`, biblioteca integrada como submódulo en `third_party/ingot`, y kernels CUDA compilados con `make -C ingot cuda`.
- Latencia y throughput: no disponibles.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no se documenta en la informacion disponible. El resultado de la decodificacion es un fichero safetensors o GGUF identico al original, por lo que es utilizable por las herramientas que aceptan esos formatos.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion disponible. Como referencia de categoria, existen otros formatos y utilidades de compresion de modelos (compresion sin perdidas de safetensors y GGUF con Zstandard, gzip o xz, o enfoques de compresion consciente de cuantizacion), pero no se dispone de datos medidos de Ingot frente a ellos para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0-or-later: la integracion en productos propietarios o servicios en red puede verse afectada por las obligaciones de copyleft del AGPL. Revisar el fichero NOTICE y la politica de contribuciones (CLA y DCO) si se va a contribuir o redistribuir.
- No es un modelo: no genera texto, no razona, no soporta tool calling ni agentes. La ficha se incluye en la categoria de modelos por proceder de un repositorio de Hugging Face.
- Requisito de `nvcc` 11.4 y arquitectura `sm_37`: los kernels CUDA estan orientados a Tesla K80, hardware antiguo y con soporte limitado en versiones modernas de CUDA. No se documenta compatibilidad con otras arquitecturas (`sm_80`, `sm_86`, `sm_89`, `sm_90`).
- Comportamiento en errores no documentado en la informacion disponible: no se especifica si la decodificacion interrumpida o con datos corruptos puede detectarse de forma fiable ni que garantias de integridad ofrece aparte del SHA-256 del fichero completo.
- Mantenimiento: el proyecto se desarrollo inicialmente en Foundry y se congelo alli en el commit 42d7c5b0; todo el desarrollo nuevo ocurre en este repositorio, lo que implica que las referencias a Foundry pueden quedar obsoletas.
- Metadatos de Hugging Face incompletos: 0 descargas, 0 likes, pipeline, licencia e idiomas no disponibles en la ficha del repositorio. No hay evidencia publica de adopcion ni de revision independiente.
- No se dispone de mediciones propias de ratio de compresion, velocidad ni consumo de memoria en ningun escenario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TeamIDE/Ingot
- Foundry (desarrollo original yubicacion congelada de `ingot/` en 42d7c5b0): https://github.com/dcherrera/Foundry
- Documentacion del proyecto en el repositorio: `ingot/README.md`
- Especificacion del formato: `ingot/FORMAT.md`
- Licencia: `LICENSE` y `NOTICE` en el repositorio
- Politica de contribuciones: `CONTRIBUTING.md` y `CLA.md` en el repositorio
