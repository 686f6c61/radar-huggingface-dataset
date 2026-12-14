# SZLHOLDINGS/szl-evidence-mandate

## Resumen

szl-evidence-mandate es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card, no contiene pesos de ningun modelo. Se trata de un puntero espejo (mirror pointer) al repositorio de GitHub `szl-holdings/szl-evidence-mandate`, descrito por el autor como parte de una "SZL estate alignment pass C". La fuente de verdad declarada es el repositorio de GitHub y este espacio de Hugging Face funciona unicamente como stub de descubrimiento y alineacion.

Por tanto, no estamos ante un modelo de IA entrenado, sino ante un marcador de infraestructura. No hay informacion sobre arquitectura, parametros, contexto, datos de entrenamiento ni capacidades. El repositorio se creo y actualizo el 14 de diciembre de 2026, cuenta con cero descargas y cero likes, y no declara licencia, idiomas ni pipeline.

La relevancia de esta ficha es fundamentalmente practica: sirve para documentar que el identificador `SZLHOLDINGS/szl-evidence-mandate` no debe confundirse con un modelo descargable. Cualquier evaluacion tecnica o integracion en produccion requeriria acudir al repositorio de GitHub referenciado, cuyo contenido no forma parte de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no contiene pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el autor indica explicitamente "No weights uploaded") |

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura de red neuronal, regimen de entrenamiento, volumen de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. El repositorio se define como un stub de descubrimiento sin pesos subidos, por lo que no existe artefacto entrenado que analizar.

La unica informacion estructural es de tipo organizativo: el espacio apunta a `szl-holdings/szl-evidence-mandate` en GitHub como fuente de verdad, dentro de lo que el autor denomina "SZL estate alignment pass C". No se detalla en que consiste dicha alineacion ni si el repositorio de GitHub contiene codigo, documentacion o artefactos de modelo.

## Capacidades

- No se declara ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No se mencionan modos especiales como thinking mode, vision o audio.
- El unico proposito declarado es actuar como puntero de descubrimiento hacia un repositorio de GitHub.

## Casos de uso

- Localizacion del repositorio fuente: el stub permite descubrir el proyecto `szl-holdings/szl-evidence-mandate` en GitHub a partir de su identificador en Hugging Face, sin descargar artefactos.
- Inventario de activos organizativos: util para equipos que auditan la presencia de SZLHOLDINGS en distintos registros publicos (Hugging Face y GitHub) y necesitan mapear identificadores.
- Verificacion de disponibilidad de pesos: permite comprobar rapidamente que este identificador no ofrece pesos descargables y descartarlo en pipelines automatizados de seleccion de modelos.
- Documentacion de trazabilidad interna: sirve como referencia de que existe una "alignment pass C" dentro del estate de SZL, util para notas de arquitectura o registros de cambios organizativos.
- Prevencion de errores de integracion: al carecer de pipeline y licencia, cualquier intento de cargarlo con `transformers`, `vLLM` o `llama.cpp` fallara, por lo que el caso de uso realista es marcarlo como no desplegable en catalogos internos.
- Punto de partida para evaluacion del repositorio fuente: un investigador interesado puede usar este stub para llegar al GitHub del autor y evaluar alli el contenido real, fuera del alcance de esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable, no hay pesos que cargar.
- GPU recomendadas: no aplicable.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): ninguna, el repositorio no contiene artefactos de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la informacion proporcionada, y el objeto en si no es un modelo de lenguaje sino un stub de descubrimiento. Cualquier comparacion con modelos de parametros y contexto definidos careceria de base.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible la inferencia ni el despliegue.
- Ausencia total de licencia declarada, lo que impide determinar condiciones de uso comercial incluso si el repositorio fuente las tuviera.
- Sin pipeline, idiomas ni tags de tarea, los sistemas de catalogacion automatica pueden clasificarlo erroneamente como modelo.
- La model card remite a un repositorio externo (GitHub) cuya disponibilidad, contenido y licencia no estan verificados en esta informacion.
- Riesgo de confusion de nombre: el identificador incluye "evidence-mandate", terminos que podrian sugerir un modelo de razonamiento o verificacion, cuando en realidad es un puntero organizativo.
- No hay datos de sesgos, alucinacion ni limitaciones linguisticas porque no existe modelo subyacente que evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-evidence-mandate
- Repositorio fuente referenciado en la model card: https://github.com/szl-holdings/szl-evidence-mandate
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
