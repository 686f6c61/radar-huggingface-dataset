# SZLHOLDINGS/szl-invariants

## Resumen

SZLHOLDINGS/szl-invariants es un repositorio alojado en Hugging Face bajo la organizacion SZLHOLDINGS que, segun su propia model card, no contiene ningun artefacto cargable ni pesos de un modelo de lenguaje. Se trata de un puntero de redireccion: el contenido real (un kernel de computacion distribuido a traves de la libreria `kernels`) se publica en el repositorio `kernels/SZLHOLDINGS/szl-invariants`. El repositorio figura etiquetado con el pipeline `text-generation`, pero la model card aclara explicitamente que no aloja un build ejecutable.

El proyecto esta vinculado a SZL Holdings / Stephen Lutar y se distribuye con licencia Apache 2.0. La libreria `kernels` (version 0.16 en adelante) carga kernels exclusivamente desde el repositorio de kernels, por lo que este repositorio actua unicamente como aviso de migracion. La fuente de verdad del codigo es el repositorio GitHub `szl-holdings/szl-invariants`, cuyo flujo `hf-kernel-publish` compila, verifica y actualiza este puntero.

Por tanto, no estamos ante un modelo con parametros, contexto o capacidades de generacion de texto evaluables. Cualquier dato de arquitectura, entrenamiento o benchmarks es inexistente en la informacion proporcionada. La ficha se completa indicando "no disponible" en todos los campos tecnicos que no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no aloja build cargable; el kernel se distribuye via libreria `kernels`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF, DPO u otros). La model card indica que el repositorio no contiene un build cargable y que el contenido real es un kernel cargado mediante `kernels>=0.17.2` con `get_kernel("SZLHOLDINGS/szl-invariants", version=1, trust_remote_code=True)`.

La unica innovacion tecnica documentada es el mecanismo de publicacion: el flujo `hf-kernel-publish` del repositorio GitHub compila el kernel, lo verifica a traves de `get_kernel` y actualiza este puntero. Se advierte que los commits de este repositorio de modelo no son revisiones de kernel.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta capacidad multilingue.
- La unica funcionalidad descrita es la carga de un kernel mediante la libreria `kernels`.

## Casos de uso

- Migracion de integraciones: un proyecto que dependia de este repositorio debe actualizar su dependencia a `kernels>=0.17.2` y cargar el kernel desde `kernels/SZLHOLDINGS/szl-invariants`, ya que este repositorio no ofrece build ejecutable.
- Verificacion de procedencia: el flujo `hf-kernel-publish` permite comprobar que el kernel publicado ha sido compilado y verificado antes de actualizar el puntero.
- Automatizacion de CI: los equipos pueden integrar `get_kernel` en sus pipelines para validar la version del kernel antes de desplegar.
- Auditoria de licencias: al estar bajo Apache 2.0, el codigo del kernel puede revisarse y reutilizarse conforme a los terminos de dicha licencia.
- Trazabilidad de artefactos: la distincion explicita entre commits del repositorio de modelo y revisiones de kernel facilita el control de versiones en produccion.
- Documentacion interna: el aviso de redireccion sirve como referencia para equipos que localicen este repositorio por enlaces antiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos de modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `kernels` (version 0.17.2 o superior) junto con PyTorch, mediante `get_kernel`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje comparable con alternativas de la misma categoria; es un puntero de redireccion a un kernel.

## Limitaciones y advertencias

- El repositorio no contiene ningun build cargable ni pesos; intentar cargarlo como modelo fallara.
- La libreria `kernels` anterior a la version 0.16 no carga kernels desde el repositorio de kernels, por lo que se requiere actualizar a 0.17.2 o superior.
- Los commits de este repositorio de modelo no son revisiones de kernel; no deben usarse como referencia de version.
- La carga con `trust_remote_code=True` implica ejecutar codigo remoto, lo que exige revision de seguridad en entornos de produccion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no hay modelo subyacente descrito.
- La licencia Apache 2.0 cubre el codigo; el material grafico (SZL Orbit) se distribuye bajo CC BY 4.0 con aviso de marca registrada, por lo que su reutilizacion queda sujeta a condiciones distintas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-invariants
- Repositorio de kernel en Hugging Face: https://huggingface.co/kernels/SZLHOLDINGS/szl-invariants
- Codigo fuente en GitHub: https://github.com/szl-holdings/szl-invariants
- Licencia del material grafico: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/LICENSE
- Aviso de marca registrada: https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/NOTICE
