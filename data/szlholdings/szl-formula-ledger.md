# SZLHOLDINGS/szl-formula-ledger

## Resumen

szl-formula-ledger es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card, no contiene pesos de ningun modelo. Se trata de un puntero espejo (mirror pointer) hacia el repositorio de GitHub `szl-holdings/szl-formula-ledger`, descrito por el autor como una "pass C" de alineacion del estate SZL. La fuente de verdad declarada es el repositorio de GitHub y este espacio de Hugging Face funciona unicamente como stub de descubrimiento y alineacion.

No se dispone de informacion sobre arquitectura, tamano de parametros, longitud de contexto ni datos de entrenamiento, porque no hay artefactos de modelo publicados en este repositorio. No es, por tanto, un modelo de lenguaje evaluable: es un marcador de referencia entre plataformas.

Dado que no se han subido pesos ni se ha publicado documentacion tecnica adicional, cualquier evaluacion de capacidades, rendimiento o requisitos de hardware resulta imposible con la informacion disponible. Esta ficha documenta lo que existe —un stub de descubrimiento con fecha de creacion en diciembre de 2026— y senala explicitamente los datos que faltan.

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
| Formato de pesos | no disponible (el autor indica explicitamente que no hay pesos subidos) |

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura, corpus de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni ninguna innovacion tecnica. El repositorio se define como un stub de descubrimiento y alineacion sin artefactos de modelo.

La unica informacion estructural es de caracter organizativo: el autor lo describe como un puntero espejo hacia el repositorio de GitHub `szl-holdings/szl-formula-ledger`, dentro de una "estate alignment pass C", y afirma que la fuente de verdad permanece en GitHub. No se detalla que contiene ese repositorio de origen.

## Capacidades

- No se puede confirmar ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision, porque no hay pesos ni documentacion tecnica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio esta vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Localizacion del repositorio de origen: usar este espacio de Hugging Face como punto de entrada para llegar al repositorio de GitHub `szl-holdings/szl-formula-ledger`, que el autor declara como fuente de verdad.
- Auditoria de inventario: inventariar los repositorios de la organizacion SZLHOLDINGS en Hugging Face y distinguir stubs de descubrimiento de repositorios con pesos reales.
- Trazabilidad de alineacion interna: si se participa en el "estate SZL", usar este stub como referencia de la "pass C" de alineacion descrita por el autor.
- Verificacion de disponibilidad de artefactos: comprobar de forma programatica que este repositorio no contiene pesos antes de incluirlo en un pipeline de evaluacion o despliegue.
- Documentacion de arquitectura de informacion: emplear el patron mirror pointer como ejemplo de sincronizacion entre GitHub y Hugging Face en proyectos internos.
- Monitorizacion de repositorios: incluirlo en un sistema de seguimiento para detectar si en el futuro se publican pesos o documentacion tecnica adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos que cargar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica, al no existir artefactos de modelo.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque este repositorio no contiene un modelo, sino un puntero a un repositorio externo. Cualquier comparacion de parametros, contexto, rendimiento o licencia carece de base con la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar inferencia ni evaluar el modelo.
- La licencia no esta declarada, lo que impide determinar condiciones de uso comercial incluso si en el futuro se publicaran artefactos.
- El campo de idiomas esta vacio; no hay base para afirmar soporte de ningun idioma.
- No hay pipeline declarado en Hugging Face, lo que sugiere que la plataforma no lo reconoce como un modelo utilizable.
- La model card remite a un repositorio de GitHub externo cuya disponibilidad, contenido y licencia no se han verificado en la informacion proporcionada.
- Los recuentos de descargas y likes son cero, coherente con un stub de descubrimiento sin uso registrado.
- No debe citarse como modelo en evaluaciones comparativas ni incluirse en pipelines de produccion sin verificar antes el repositorio de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-formula-ledger
- Repositorio de origen en GitHub (referenciado en la model card, no verificado): `szl-holdings/szl-formula-ledger`
- No se han encontrado en la busqueda web papers, blogs, demos ni otros enlaces relevantes.
