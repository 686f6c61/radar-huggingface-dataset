# SZLHOLDINGS/szl-blocked

## Resumen

`SZLHOLDINGS/szl-blocked` es un repositorio de Hugging Face que no contiene ningun modelo entrenado ni pesos cargables. Segun la propia model card, auditada el 21 de diciembre de 2026, el repositorio alberga unicamente 12 archivos (635 915 bytes): model card, licencia, avisos, activos graficos y recibos de auditoria. El espacio de nombres corresponde a la organizacion SZLHOLDINGS, que mantiene 401 repositorios auditados en `SZLHOLDINGS/wave-logs`.

El contenido indica que el artefacto real es un kernel (no un modelo de lenguaje) que se ha trasladado al repositorio `kernels/SZLHOLDINGS/szl-blocked`, gestionado por la libreria `kernels` de Hugging Face a partir de la version 0.16. El codigo fuente de referencia vive en `github.com/szl-holdings/szl-blocked`. Las etiquetas DOI (`10.5281/zenodo.19944926`) apuntan a la serie de tesis Ouroboros.

Para un desarrollador o investigador, el dato relevante es negativo: este ID no debe seleccionarse para evaluacion de capacidades, benchmarks ni despliegue de inferencia. Si el interes es el kernel, hay que consultar el repositorio `kernels/` y la libreria `kernels>=0.17.2`; si el interes es un modelo, este repositorio no lo proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (documentacion); el grafico Orbit v2 se distribuye bajo CC BY 4.0 |
| Formato de pesos | no disponible: no hay pesos; el repositorio contiene 12 archivos, 635 915 bytes |

Datos adicionales del repositorio: ID `SZLHOLDINGS/szl-blocked`, libreria declarada `kernels`, tamano del repo 0,0 GB, 0 descargas, 0 likes, creado el 2026-11-26 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

No hay arquitectura que describir: el repositorio no incluye pesos ni codigo ejecutable. La model card lo declara explicitamente ("No model weights and no kernel source are here... Nothing in this repository can be loaded as a model or executed as code") y remite el kernel a `https://huggingface.co/kernels/SZLHOLDINGS/szl-blocked`.

Tampoco consta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del supuesto modelo. El flujo de publicacion mencionado (`hf-kernel-publish`) construye el kernel, lo verifica mediante `get_kernel` y despues actualiza este puntero; los commits de este repositorio no son revisiones del kernel. Los registros de procedencia, BOM y recibos que se conservan aqui son historicos y no cualifican la compilacion del kernel.

## Capacidades

- Generacion de texto: no disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Capacidad especial: el unico artefacto referenciado es un kernel cargable con `kernels>=0.17.2` desde el repositorio `kernels/SZLHOLDINGS/szl-blocked`, con la llamada `get_kernel("SZLHOLDINGS/szl-blocked", version=1, trust_remote_code=True)`.

## Casos de uso

- Inventario y auditoria de repositorios: usar este ID como ejemplo de ficha "card-only" en procesos de barrido de una organizacion (401 repositorios auditados en `SZLHOLDINGS/wave-logs`, ruta `mesh/2026-12-21/org-model-audit/`) para distinguir repositorios sin artefacto cargable.
- Trazabilidad de publicaciones: consultar los recibos y el BOM historicos para reconstruir que se subio antes del traslado del kernel al repositorio `kernels/`, util en revisiones de cumplimiento interno.
- Verificacion de punteros: comprobar que el punto de entrada vigente del kernel es `kernels/SZLHOLDINGS/szl-blocked` antes de integrarlo en un pipeline que use `get_kernel`, evitando intentos de carga desde un repositorio de modelo.
- Integracion de kernels en PyTorch: si el objetivo real es el kernel, instalarlo con `pip install "kernels>=0.17.2" torch` y cargarlo por version; el repositorio de modelo solo sirve como referencia documental.
- Referencia bibliografica: citar el DOI `10.5281/zenodo.19944926` (serie de tesis Ouroboros) en publicaciones o informes que enlacen a este repositorio como fuente de contexto.
- Formacion de equipos: utilizar la model card como caso practico de buena practica de transparencia: declara de forma explicita la ausencia de pesos y la ubicacion del artefacto real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos ni modelo que cargar.
- GPU recomendadas: no aplica.
- Ejecucion en GPU de consumo: no aplica.
- Opciones de despliegue: no es desplegable como modelo. Para el kernel referenciado, la via documentada es la libreria `kernels>=0.17.2` junto con PyTorch, cargando desde `kernels/SZLHOLDINGS/szl-blocked` con `version=1` y `trust_remote_code=True`.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 0,0 GB (635 915 bytes en 12 archivos), por lo que la huella en disco es despreciable.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Pesos cargables | Licencia | Disponibilidad |
|---|---|---|---|---|
| SZLHOLDINGS/szl-blocked | Puntero documental (card-only) | No | Apache-2.0 | Publico en Hugging Face |
| kernels/SZLHOLDINGS/szl-blocked | Kernel | No (kernel, no modelo) | no disponible en la informacion proporcionada | Publico en Hugging Face |
| github.com/szl-holdings/szl-blocked | Codigo fuente | No | no disponible en la informacion proporcionada | Publico en GitHub |

No se dispone de modelos comparables de la misma categoria (modelos entrenados) porque este repositorio no contiene ninguno.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo ejecutable: cualquier intento de cargarlo como modelo fallara.
- El campo de libreria (`kernels`) puede inducir a error si se interpreta como un despliegue de inferencia.
- Los registros de procedencia, BOM y recibos son historicos y no acreditan la compilacion actual del kernel.
- Los commits de este repositorio no equivalen a revisiones del kernel; la fuente de verdad es el repositorio de GitHub y el repositorio `kernels/`.
- La carga documentada requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto: conviene fijar la version (`version=1`) y revisar el origen.
- Licencia Apache-2.0 en la model card para la documentacion; el grafismo Orbit v2 queda bajo CC BY 4.0. La licencia del kernel no consta en la informacion proporcionada.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no aplica por ausencia de modelo.
- Advertencia de produccion: no usar este ID en pipelines de evaluacion o despliegue de modelos; verificar primero si el artefacto buscado es un kernel o un modelo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/SZLHOLDINGS/szl-blocked
- Repositorio de kernel en Hugging Face: https://huggingface.co/kernels/SZLHOLDINGS/szl-blocked
- Codigo fuente en GitHub: https://github.com/szl-holdings/szl-blocked
- Organizacion en GitHub: https://github.com/szl-holdings
- Registro de auditoria: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-21/org-model-audit/`
- DOI citado en las etiquetas: 10.5281/zenodo.19944926
- Activo grafico Orbit v2: https://raw.githubusercontent.com/szl-holdings/szl-brand/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/logos/orbit-v2/suite/szl-icon-32.svg
- Licencia del activo grafico: https://github.com/szl-holdings/szl-brand/blob/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/LICENSE
