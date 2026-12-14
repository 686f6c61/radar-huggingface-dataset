# SZLHOLDINGS/evidence-typed-formula-governance

## Resumen

`evidence-typed-formula-governance` es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card, no contiene pesos de ningun modelo. Se trata de un puntero espejo (mirror pointer) a un repositorio de GitHub (`szl-holdings/evidence-typed-formula-governance`), descrito por el autor como un stub de descubribilidad y alineacion dentro de una "SZL estate alignment pass C". La fuente de verdad declarada es el repositorio de GitHub, no este espacio de Hugging Face.

Por tanto, no estamos ante un modelo de lenguaje entrenado, sino ante un artefacto de metadatos. No hay informacion sobre arquitectura, parametros, contexto, datos de entrenamiento ni capacidades. El nombre sugiere un sistema de gobernanza de formulas con tipado de evidencias, pero la model card no aporta ningun detalle tecnico que permita confirmarlo.

La relevancia de esta ficha es, por tanto, limitada y de caracter descriptivo: sirve para documentar que este identificador existe en Hugging Face, que no es desplegable como modelo y que cualquier evaluacion tecnica debe dirigirse al repositorio de GitHub referenciado. No se debe asumir ninguna funcionalidad de inferencia a partir de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card indica explicitamente "No weights uploaded") |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura. La model card no describe transformer, MoE, SSM ni ninguna otra familia de modelos, y declara que no se han subido pesos. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO.

El unico dato estructural es que el repositorio funciona como puntero a un proyecto de GitHub bajo el nombre `szl-holdings/evidence-typed-formula-governance`, enmarcado en una "SZL estate alignment pass C". No se especifica que contiene ese repositorio ni si aloja codigo, especificaciones o pesos en otro lugar.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingues.
- No se declaran modos especiales (thinking mode, vision, audio).
- El repositorio no es un modelo desplegable: es un stub de descubribilidad sin pesos.

## Casos de uso

- Localizacion del repositorio fuente: usar este identificador de Hugging Face unicamente como punto de entrada para redirigir a `szl-holdings/evidence-typed-formula-governance` en GitHub, donde reside la fuente de verdad declarada.
- Auditoria de inventario de artefactos: registrar este repositorio en un catalogo interno de activos de IA para distinguir stubs de metadatos de modelos con pesos reales.
- Trazabilidad de linaje: documentar la relacion entre el espacio de Hugging Face y el repositorio de GitHub en un sistema de gobernanza de artefactos.
- Control de cumplimiento: marcar el repositorio como no apto para inferencia en pipelines de produccion, evitando que herramientas automaticas lo confundan con un modelo cargable.
- Descubribilidad interna: emplearlo como marcador en busquedas dentro de la organizacion para localizar el proyecto de gobernanza de formulas tipadas.
- Verificacion de integridad: comprobar periodicamente que el puntero sigue apuntando al repositorio correcto y que la model card mantiene el aviso de ausencia de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable, el repositorio no contiene pesos.
- GPU recomendadas: no aplicable.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, no hay artefactos de modelo que cargar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada, y el propio repositorio no se presenta como un modelo sino como un puntero de metadatos. Cualquier comparacion con modelos de lenguaje seria improcedente.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no se puede ejecutar inferencia con el.
- La licencia no esta declarada, por lo que no se puede asumir ningun permiso de uso comercial ni de redistribucion.
- No se declaran idiomas soportados ni sesgos conocidos porque no hay modelo subyacente documentado.
- El riesgo de alucinacion no es aplicable al repositorio en si, pero si lo seria al sistema que eventualmente se documente en el repositorio de GitHub, del que no se aportan detalles.
- La model card advierte explicitamente de que la fuente de verdad es GitHub; tratar este espacio de Hugging Face como canonico puede llevar a informacion desactualizada.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) deben verificarse en el origen antes de citarlas en documentacion de produccion.
- El nombre del proyecto sugiere un sistema de gobernanza de formulas tipadas, pero no hay especificacion publica que permita evaluar su alcance real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/evidence-typed-formula-governance
- Repositorio fuente en GitHub (referenciado en la model card): `szl-holdings/evidence-typed-formula-governance` (URL no proporcionada en la informacion disponible)
