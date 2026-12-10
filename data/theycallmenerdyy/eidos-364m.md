# theycallmenerdyy/Eidos-364M

## Resumen

Eidos-364M es un modelo publicado en Hugging Face por el usuario theycallmenerdyy bajo licencia MIT. Por el nombre se infiere un tamano de aproximadamente 364 millones de parametros, lo que lo situa en la categoria de modelos pequenos, aptos para entornos con recursos limitados. Sin embargo, la model card publicada no contiene ninguna descripcion tecnica, ni arquitectura, ni datos de entrenamiento, ni capacidades declaradas: unicamente incluye la linea de licencia.

El modelo no cuenta con descargas ni likes en el momento de la consulta, y no tiene pipeline declarado, lo que impide determinar su tarea principal (texto, vision, audio u otra). Tampoco se declaran idiomas soportados. Se trata, por tanto, de una publicacion sin documentacion tecnica verificable.

Su relevancia actual es muy limitada desde el punto de vista de evaluacion: sin model card, sin benchmarks y sin ejemplos de uso, no es posible recomendarlo para produccion ni compararlo con alternativas consolidadas. Esta ficha recoge la informacion disponible y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 364M (inferido del nombre, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card. No se especifica si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o cualquier otra variante. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El unico dato objetivo disponible es el identificador del repositorio, que sugiere un tamano de 364 millones de parametros. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa y no se incluye en esta ficha.

## Capacidades

- Generacion de texto: no confirmada, no disponible en la documentacion.
- Razonamiento, codigo o matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

No se puede confirmar ninguna capacidad concreta del modelo a partir de la informacion proporcionada.

## Casos de uso

Dado que no se documentan capacidades ni tarea principal, no es posible recomendar casos de uso concretos y verificables. A continuacion se indican escenarios potenciales que requeririan validacion previa por parte del usuario:

- Experimentacion academica con modelos de ~364M de parametros: util como objeto de estudio para comparar tecnicas de entrenamiento, siempre que el usuario valide primero el comportamiento real del modelo.
- Pruebas de integracion en pipelines de inferencia locales: por su tamano reducido podria caber en hardware modesto, pero la ausencia de formatos de pesos documentados impide confirmar el flujo de carga.
- Fine-tuning sobre dominios especificos: la licencia MIT facilita la adaptacion, aunque se desconoce la calidad del modelo base.
- Evaluacion comparativa de modelos pequenos: podria servir como punto de referencia en estudios de escalado, previa verificacion de su rendimiento.
- Despliegue en entornos con restricciones de memoria: el tamano inferido (~364M) sugiere viabilidad en GPU de consumo, pero no hay datos de cuantizacion ni de latencia.
- Uso educativo: para ilustrar el ciclo de publicacion de modelos en Hugging Face y la importancia de una model card completa.

En todos los casos, el usuario debe realizar una evaluacion propia antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo denso de ~364M en precision FP16 requeriria del orden de 0,7-1 GB solo para pesos, pero esto no esta confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano inferido sugiere que podria caber en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se documentan formatos de pesos compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable porque se desconocen arquitectura, contexto, rendimiento y formato del modelo. A modo de referencia de categoria (modelos pequenos de ~300-400M de parametros), podrian citarse alternativas consolidadas como Qwen2.5-0.5B o SmolLM2-360M, pero la comparacion carece de base tecnica sin datos del modelo evaluado.

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| Eidos-364M | ~364M (inferido) | no disponible | MIT | minima (solo licencia) |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | completa |
| SmolLM2-360M | 360M | 8K | Apache 2.0 | completa |

La tabla anterior se ofrece solo como contexto de categoria; los datos de Eidos-364M no estan verificados.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan arquitectura, entrenamiento, datos ni evaluaciones.
- Riesgo elevado de comportamiento impredecible: sin informacion sobre sesgos, alineamiento o filtros de seguridad.
- Riesgo de alucinacion: desconocido, no evaluado por el autor.
- Idiomas soportados no declarados: no se puede garantizar calidad en castellano ni en ningun otro idioma.
- Longitud de contexto desconocida: imposible planificar casos de uso con contexto largo.
- Formato de pesos no documentado: dificulta la integracion con frameworks estandar.
- Licencia MIT: permite uso comercial y modificacion, pero la ausencia de garantias tecnicas traslada todo el riesgo al usuario.
- Cero descargas y cero likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion independiente exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/theycallmenerdyy/Eidos-364M
