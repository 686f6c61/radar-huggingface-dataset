# SteveFozz/chessumi-analysis-assets

## Resumen

ChessUmi Analysis engine assets es un repositorio de artefactos binarios publicado por el usuario SteveFozz en Hugging Face, no un modelo de lenguaje en el sentido habitual. Contiene binarios inmutables que la aplicacion ChessUmi Analysis selecciona mediante un manifiesto, y cada release debe subirse en un unico commit, verificarse de forma anonima con el script `scripts/verify-engine-asset-release.mjs` y fijarse por su SHA de commit completo en dicho manifiesto. El repositorio esta etiquetado con `onnx` y `region:us`, ocupa 1,3 GB y no declara pipeline, licencia ni idiomas.

Por el nombre y el contexto (motor de analisis de ajedrez, artefactos ONNX verificables), el contenido apunta a pesos de una red neuronal de evaluacion de posiciones de ajedrez empaquetados para su consumo por una aplicacion de escritorio o web, mas que a un transformer generativo. No hay model card con arquitectura, parametros ni datos de entrenamiento: la unica informacion disponible es la relativa al proceso de publicacion y verificacion de los binarios.

La relevancia de esta ficha es, por tanto, acotada: sirve para identificar el repositorio, entender su mecanismo de integridad (verificacion criptografica por commit SHA) y advertir de que no debe evaluarse como un LLM. Cualquier dato de arquitectura, contexto o rendimiento debe considerarse no disponible a partir de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos ONNX; no se especifica la topologia de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a `NOTICE.md` y al directorio `licenses` del propio repo) |
| Formato de pesos | ONNX (etiqueta `onnx`); artefactos binarios inmutables |
| Tamano del repositorio | 1,3 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-09-08 |
| Ultima actualizacion | 2026-10-04 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna de los binarios. La etiqueta `onnx` indica que los artefactos estan en formato Open Neural Network Exchange, lo que permite su ejecucion con runtimes como ONNX Runtime, pero la model card no describe capas, dimensiones, tipo de red (posiblemente una red de evaluacion de ajedrez, dado el nombre del proyecto) ni funcion de activacion.

Tampoco hay datos sobre el entrenamiento: numero de posiciones o partidas utilizadas, composicion del dataset, uso de refuerzo o destilacion desde motores clasicos, ni proceso de calibracion. La unica informacion tecnica disponible es de gobernanza de artefactos: cada release se sube como un unico commit, se verifica anonimamente con `scripts/verify-engine-asset-release.mjs` y se fija por SHA completo en el manifiesto de la aplicacion, lo que garantiza reproducibilidad e integridad del binario distribuido.

## Capacidades

- Distribucion de artefactos binarios en formato ONNX para su consumo por la aplicacion ChessUmi Analysis.
- Verificacion de integridad mediante SHA de commit completo fijado en el manifiesto de la aplicacion.
- Verificacion anonima de cada release con el script `scripts/verify-engine-asset-release.mjs`.
- Inmutabilidad de releases: cada publicacion se sube como un unico commit.
- Trazabilidad de licencias y codigo fuente correspondiente mediante `NOTICE.md` y el directorio `licenses`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Integracion en la aplicacion ChessUmi Analysis: el manifiesto de la aplicacion referencia el SHA del commit y descarga los binarios ONNX correspondientes, garantizando que el motor de analisis ejecutado es exactamente el verificado.
- Auditoria de supply chain: un equipo puede reproducir la verificacion con `scripts/verify-engine-asset-release.mjs` y comprobar que el artefacto desplegado coincide con el commit fijado.
- Distribucion reproducible de motores de analisis: al ser artefactos inmutables, permiten fijar versiones en entornos de produccion sin riesgo de cambios silenciosos.
- Analisis de ajedrez offline: los binarios ONNX pueden ejecutarse con ONNX Runtime en local, sin depender de servicios externos, si la aplicacion cliente lo permite.
- Empaquetado en escritorio: el tamano de 1,3 GB es manejable para incluir el motor junto a la aplicacion en instaladores de escritorio.
- Cumplimiento de licencias: el directorio `licenses` y `NOTICE.md` permiten revisar las obligaciones de atribucion y codigo fuente correspondiente antes de redistribuir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de la topologia de la red ONNX, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos aportados.
- Opciones de despliegue: ONNX Runtime (CPU o GPU, segun los execution providers incluidos en los binarios); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.
- Almacenamiento: 1,3 GB para el repositorio completo.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma categoria (artefactos de motor de analisis de ajedrez empaquetados con verificacion por commit SHA).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con metricas tipo MMLU, HumanEval o GSM8K ni usarse para generacion de texto.
- Ausencia total de model card tecnica: sin arquitectura, parametros, contexto ni datos de entrenamiento, es imposible estimar calidad o rendimiento sin ejecutar los binarios.
- Licencia no declarada en los metadatos de Hugging Face; las condiciones reales estan en `NOTICE.md` y el directorio `licenses`, que deben revisarse antes de cualquier uso comercial o redistribucion.
- Cero descargas y cero likes en el momento de la consulta: sin validacion externa por parte de la comunidad.
- Riesgo de dependencia de un unico mantenedor (SteveFozz) y de un proceso de publicacion manual basado en SHA, que exige disciplina operativa para no romper la verificacion.
- El nombre del repositorio incluye "assets", lo que sugiere que puede contener multiples binarios; sin el manifiesto de la aplicacion no se puede saber cual corresponde a cada version.
- No hay garantia documentada de sesgos, alucinacion o calidad de evaluacion de posiciones; cualquier afirmacion al respecto seria especulativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SteveFozz/chessumi-analysis-assets
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este repositorio.
