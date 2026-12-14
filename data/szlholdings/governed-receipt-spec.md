# SZLHOLDINGS/governed-receipt-spec

## Resumen

`governed-receipt-spec` no es un modelo de IA propiamente dicho, sino un repositorio de tipo puntero alojado en Hugging Face por la organizacion SZLHOLDINGS. Segun su model card, se trata de un "mirror pointer" hacia el repositorio de GitHub `szl-holdings/governed-receipt-spec`, descrito como parte de una "SZL estate alignment pass C". El repositorio original en GitHub se declara como fuente de verdad, mientras que esta copia en Hugging Face funciona unicamente como stub de descubribilidad y alineacion.

El propio autor indica explicitamente que no se han subido pesos ("No weights uploaded"). Por tanto, no existe ningun artefacto de modelo, checkpoint ni fichero de parametros asociado a este identificador. El contenido disponible se limita a metadatos de gobernanza: un sello de gobernanza que enlaza al dataset `SZLHOLDINGS/commander-bridge` como indice del "estate" y a la organizacion de GitHub como fuente de registro.

Dado que no contiene pesos ni arquitectura definida, esta ficha documenta la naturaleza del artefacto y advierte de que no es utilizable para inferencia. Cualquier evaluacion de capacidades, rendimiento o requisitos de hardware resulta inaplicable. La relevancia actual es minima salvo para quien rastree el ecosistema de gobernanza de SZL Holdings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; puntero a repositorio) |
| Parametros totales | no disponible (sin pesos subidos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se han subido pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. La model card describe el artefacto como un "mirror pointer" a un repositorio de GitHub, con la funcion de stub de descubribilidad dentro de una "SZL estate alignment pass C". No se documentan datos de entrenamiento, tokens procesados, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas de inferencia.

El unico contenido estructural es el sello de gobernanza, que vincula tres elementos: el indice del estate (`SZLHOLDINGS/commander-bridge`), la fuente de registro en GitHub (`github.com/szl-holdings`) y una afirmacion de que el activo se puntua mediante un "SZL estate governance scorecard" donde la propia card es la autoridad. No hay informacion sobre que mide ese scorecard ni como se calcula.

## Capacidades

- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision, al no contener pesos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No incluye modo thinking, vision ni audio.
- Su unica funcion documentada es servir de puntero de descubribilidad hacia un repositorio externo.

## Casos de uso

- Trazabilidad de gobernanza: un equipo que audite el ecosistema SZL Holdings puede usar este stub para localizar el repositorio fuente en GitHub y el indice `commander-bridge`, verificando la cadena de custodia documental.
- Inventario de artefactos: herramientas de catalogacion que rastreen Hugging Face por organizacion pueden registrar este repositorio como nodo de un grafo de activos, enlazandolo con su origen en GitHub.
- Verificacion de licencia: dado que declara apache-2.0, un revisor legal puede confirmar los terminos del puntero, aunque la licencia del contenido real en GitHub deberia verificarse por separado.
- Deteccion de stubs en pipelines de MLOps: un sistema que valide repositorios antes de descargar pesos puede usar la ausencia de ficheros de modelo como senal para excluirlo de despliegues.
- Documentacion de arquitectura de informacion: equipos que disenen indices de activos pueden tomar este patron (puntero + sello de gobernanza) como referencia para sus propios catalogos.
- Formacion interna: util como ejemplo de lo que no es un modelo utilizable, para ilustrar a desarrolladores noveles sobre la diferencia entre un repositorio de pesos y un stub de metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable, no hay pesos que cargar.
- GPU recomendadas: no aplicable.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicable, ninguno de estos motores puede cargar el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | governed-receipt-spec | Modelos de la misma categoria (stubs de metadatos) | Modelos de texto comparables |
|---|---|---|---|
| Parametros | no disponible (sin pesos) | variable, habitualmente sin pesos | miles de millones |
| Contexto | no disponible | no aplicable | decenas de miles de tokens |
| Rendimiento | no disponible | no aplicable | benchmarks publicados |
| Licencia | apache-2.0 | variable | variable |
| Disponibilidad | solo metadatos | solo metadatos | pesos descargables |

No se identifican en la informacion proporcionada modelos comparables de la misma organizacion ni alternativas funcionales, dado que este repositorio no es un modelo. Cualquier comparacion con modelos de lenguaje reales seria enganosa.

## Limitaciones y advertencias

- No contiene pesos ni artefactos de inferencia: es inutilizable para cualquier tarea de IA.
- La fuente de verdad declarada esta en GitHub, no en Hugging Face; el contenido de esta copia puede quedar desactualizado respecto al repositorio original.
- La licencia apache-2.0 se aplica a este stub; la licencia del contenido real en GitHub debe verificarse de forma independiente.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto porque no hay modelo subyacente que los genere.
- El sello de gobernanza remite a un "scorecard" cuyo funcionamiento, criterios y resultados no se detallan; no debe interpretarse como una certificacion externa verificable.
- El identificador puede confundirse con un modelo real en busquedas automatizadas; conviene filtrar por presencia de ficheros de pesos antes de integrarlo en pipelines.
- No apto para produccion en ninguna forma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/governed-receipt-spec
- Fuente de registro en GitHub: https://github.com/szl-holdings
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
