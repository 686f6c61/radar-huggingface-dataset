# unigilby/Flint-1.1-SiOQ-L0-sm12x

## Resumen

Flint-1.1-SiOQ-L0-sm12x es un paquete de pesos cuantizados en formato SiOQ del modelo Flint 1.1, desarrollado por el usuario unigilby a partir del modelo base RecursiveSI/flint-v1.1. No se trata de un modelo entrenado desde cero, sino de una distribucion derivada: un contenedor canonico de 16 KiB alineados, pensado para ejecutarse en GPUs NVIDIA Blackwell (sm_12x) y Volta (sm_70) mediante el runtime TensorFold (rama `sioq`).

El repositorio ocupa 22,9 GB y esta etiquetado como `moved`: la model card indica que todo el catalogo SiOQ se ha consolidado en la organizacion OpenSiOQ, donde Flint 1.1 se publica como un unico repositorio universal con subcarpetas por nivel (`L0/`). La relevancia actual de este paquete es logistica y de despliegue: elimina la duplicacion por ABI de hardware y permite ejecucion zero-copy sobre dos arquitecturas de GPU distintas con un mismo artefacto.

La informacion publicada es muy escasa: no hay datos de arquitectura interna, numero de parametros, contexto ni benchmarks del modelo base. La ficha recoge lo disponible y marca explicitamente como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: RecursiveSI/flint-v1.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SiOQ (contenedor canonico alineado a 16 KiB, `SIOQ_ABI_CANONICAL = 16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SiOQ (contenedor propio; libreria `tensorfold`; tamano de repo 22,9 GB) |

Datos adicionales del repo: pipeline `text-generation`, libreria `tensorfold`, 106 descargas, 0 likes, creado y actualizado el 2026-12-15.

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del modelo base Flint 1.1 (tipo de transformer, atencion, numero de capas, dimensiones) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El modelo base declarado es `RecursiveSI/flint-v1.1`, pero no se aportan detalles tecnicos sobre el.

La innovacion documentada en este repositorio es de empaquetado y ejecucion, no de arquitectura de red: SiOQ v0.9.3 define un contenedor canonico con alineacion de 16 KiB que se carga en modo zero-copy tanto en Blackwell sm_12x como en Volta sm_70. El objetivo declarado es evitar la duplicacion de artefactos por ABI de hardware, de modo que un unico paquete sirva a varias generaciones de GPU. La ejecucion depende del runtime TensorFold, rama `sioq`, disponible en GitHub.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, audio, vision): no disponible.

## Casos de uso

- Despliegue en GPU Blackwell (sm_12x) con un contenedor canonico: el paquete esta alineado a 16 KiB y disenado para carga zero-copy, lo que reduce el trabajo de preparacion de pesos al arrancar el servicio de inferencia.
- Portabilidad entre generaciones de GPU: al compartir el mismo artefacto entre sm_12x y sm_70, un equipo puede validar el modelo en Volta y llevarlo a Blackwell sin regenerar ni reconvertir pesos.
- Servicios de generacion de texto autoalojados: con licencia Apache 2.0 y un repo de 22,9 GB, es apto para despliegues internos con requisitos de licencia permisiva, siempre que se verifique el rendimiento real del modelo base.
- Integracion en pipelines con TensorFold: el runtime se distribuye como rama especifica de GitHub, por lo que encaja en entornos que ya usan ese stack y quieren anadir un modelo de texto sin introducir otro motor de ejecucion.
- Evaluacion comparativa de formatos cuantizados: el paquete sirve como referencia para medir el coste de carga, el uso de memoria y el throughput de SiOQ frente a GGUF o safetensors en el mismo modelo base.
- Archivado y trazabilidad de artefactos: al estar marcado como `moved` hacia `OpenSiOQ/Flint-1.1`, permite rastrear la migracion de un despliegue antiguo al repositorio universal consolidado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 22,9 GB, lo que da un orden de magnitud del peso en disco, pero no se indica el desglose por cuantizacion ni el overhead de ejecucion.
- GPU recomendadas: NVIDIA Blackwell (sm_12x) y Volta (sm_70), segun la model card. No se mencionan otros modelos concretos (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en ninguna GPU consumer.
- Opciones de despliegue: runtime TensorFold, rama `sioq` (https://github.com/gilby/TensorFold/tree/sioq). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria ni datos de rendimiento del modelo base que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- El repositorio esta marcado como `moved`: su ubicacion activa es `OpenSiOQ/Flint-1.1` (subcarpeta `L0/`). Descargar desde aqui puede llevar a una version no mantenida.
- La model card no documenta arquitectura, parametros, contexto ni idiomas; no es posible evaluar el modelo solo con esta ficha.
- No hay benchmarks publicados, por lo que no se puede estimar calidad, riesgo de alucinacion ni sesgos conocidos.
- El formato SiOQ y el runtime TensorFold son propietarios y poco extendidos: la ejecucion depende de una rama concreta de un repositorio de GitHub, lo que implica riesgo de mantenimiento y de compatibilidad de versiones.
- La compatibilidad de hardware declarada se limita a sm_12x y sm_70; no consta soporte para otras arquitecturas.
- Licencia Apache 2.0: permisiva para uso comercial, pero debe verificarse que el modelo base `RecursiveSI/flint-v1.1` aplique la misma licencia y no imponga restricciones adicionales.
- El repo tiene 106 descargas y 0 likes, senal de adopcion muy baja y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio actual: https://huggingface.co/unigilby/Flint-1.1-SiOQ-L0-sm12x
- Nueva ubicacion: https://huggingface.co/OpenSiOQ/Flint-1.1
- Organizacion OpenSiOQ: https://huggingface.co/OpenSiOQ
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Runtime TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
