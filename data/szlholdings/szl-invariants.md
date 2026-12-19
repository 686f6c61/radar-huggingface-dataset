# SZLHOLDINGS/szl-invariants

## Resumen

SZLHOLDINGS/szl-invariants es un repositorio alojado en Hugging Face que, pese a estar etiquetado con el pipeline `text-generation`, no contiene ningun modelo de lenguaje cargable. La model card indica explicitamente que el repositorio "no contiene ninguna build cargable" y que actua unicamente como puntero a un kernel publicado en el repositorio oficial de kernels de Hugging Face (`kernels/SZLHOLDINGS/szl-invariants`).

El proyecto pertenece a SZL Holdings (Stephen Lutar) y se distribuye bajo licencia Apache 2.0. Su proposito real es servir como punto de entrada para la libreria `kernels` (version 0.16 o superior), que carga kernels desde el repositorio de kernels y no desde repositorios de modelos. El codigo fuente de referencia se encuentra en el repositorio de GitHub `szl-holdings/szl-invariants`, cuyo flujo `hf-kernel-publish` compila el kernel, lo verifica mediante `get_kernel` y actualiza este puntero.

Por tanto, no existe informacion sobre arquitectura, parametros, contexto ni datos de entrenamiento: no es un modelo de IA en sentido estricto, sino un artefacto de infraestructura para distribucion de kernels. Es relevante unicamente para desarrolladores que integren la libreria `kernels` y necesiten localizar el kernel correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un puntero a un kernel) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene builds cargables; tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene pesos, configuracion de modelo ni artefactos de entrenamiento. La model card describe un mecanismo de redireccion: la libreria `kernels` (0.16 y posteriores) carga kernels exclusivamente desde el repositorio de kernels de Hugging Face, y este repositorio de modelo mantiene un puntero actualizado por el workflow `hf-kernel-publish` del proyecto en GitHub.

El uso indicado por el autor es mediante `get_kernel("SZLHOLDINGS/szl-invariants", version=1, trust_remote_code=True)` con `kernels>=0.17.2` y PyTorch instalados. Los commits de este repositorio de modelo no constituyen revisiones del kernel.

## Capacidades

- No es un modelo generativo: no dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues.
- Su unica funcion es servir de puntero para la carga de un kernel mediante la libreria `kernels`.

## Casos de uso

- Integracion de kernels personalizados en PyTorch: un desarrollador que necesite el kernel de SZL Holdings puede cargarlo con `get_kernel("SZLHOLDINGS/szl-invariants", version=1, trust_remote_code=True)` tras instalar `kernels>=0.17.2`, evitando depender de builds locales.
- Verificacion de builds en CI: el flujo `hf-kernel-publish` del repositorio de GitHub compila el kernel, lo valida con `get_kernel` y actualiza este puntero, lo que permite auditar que la version publicada corresponde al codigo fuente.
- Descubrimiento de artefactos: investigadores que localicen este repositorio por su etiqueta `text-generation` pueden comprobar rapidamente que no contiene un modelo y redirigirse al repositorio de kernels correcto.
- Gestion de dependencias en entornos de investigacion: fijar la version del kernel (`version=1`) permite reproducibilidad en experimentos que dependan de esa implementacion concreta.
- Auditoria de licencias: al estar bajo Apache 2.0, el puntero y el kernel asociado pueden revisarse para cumplimiento en proyectos comerciales.
- Documentacion interna de equipos: sirve como referencia de que el repositorio de modelo no debe clonarse ni descargarse esperando pesos, sino que la carga debe hacerse a traves de la libreria `kernels`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo que ejecutar).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: la unica via documentada es la libreria `kernels` (version 0.17.2 o superior) junto con PyTorch, mediante `get_kernel`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque este repositorio no contiene un modelo de lenguaje, sino un puntero a un kernel. Cualquier comparacion con modelos de la categoria `text-generation` seria enganosa.

## Limitaciones y advertencias

- El repositorio no contiene ninguna build cargable; descargarlo esperando pesos o un modelo funcional produce un resultado vacio (tamano del repo: 0.0 GB).
- La etiqueta de pipeline `text-generation` es enganosa: no hay generacion de texto posible.
- Los commits de este repositorio no son revisiones del kernel; la fuente de verdad es el repositorio de GitHub `szl-holdings/szl-invariants`.
- El uso de `trust_remote_code=True` en `get_kernel` implica ejecutar codigo remoto; debe revisarse antes de emplearlo en produccion.
- La carga requiere `kernels>=0.17.2` y PyTorch; versiones anteriores de la libreria no localizan el kernel en este puntero.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de marca registrada de SZL Holdings limita el uso de la imagen y la marca.
- No hay informacion sobre sesgos, alucinacion ni limitaciones linguisticas porque no existe un modelo de lenguaje asociado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-invariants
- Repositorio de kernels (destino real): https://huggingface.co/kernels/SZLHOLDINGS/szl-invariants
- Codigo fuente en GitHub: https://github.com/szl-holdings/szl-invariants
- Recursos de marca SZL: https://github.com/szl-holdings/szl-brand
- Licencia de la marca (CC BY 4.0): https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca registrada: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
