# SweatyCrayfish/SelfEvolve-135M

## Resumen

SelfEvolve-135M es un modelo de lenguaje de 135 millones de parametros construido sobre el backbone congelado de HuggingFaceTB/SmolLM2-135M, desarrollado por el autor Viktor Veselov bajo el identificador SweatyCrayfish. Su propuesta principal es el aprendizaje continuo sin replay: la arquitectura permite incorporar nuevos temas de forma secuencial a lo largo del tiempo sin reentrenar sobre datos antiguos, filtrando ademas flujos de datos ruidosos o contradictorios antes de actualizar pesos y absteniendose de responder cuando la consulta queda fuera de lo aprendido.

El modelo combina cinco componentes tecnicos: crecimiento modular de adaptadores (spawning de expertos con bloqueo de los ya completados), enrutado mediante representaciones del backbone congelado, filtrado por umbral de ruido, evolucion de pesos padre-hijo validada en un conjunto de retencion, y un verificador interno con observador que devuelve la cadena "UNKNOWN (Observer Abstained)" ante prompts fuera de distribucion. Se distribuye como checkpoint unico con codigo personalizado bajo licencia Apache-2.0 y solo soporta ingles.

Su relevancia actual reside en que aborda un problema abierto en modelos pequenos: como aprender de forma continua sin olvidar y sin reutilizar datos previos, algo relevante para despliegues en dispositivos con presupuesto de memoria muy reducido donde el reentrenamiento completo no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone SmolLM2-135M congelado) con adaptadores modulares estilo LoRA/MoE y modulos de enrutado, verificacion interna y observador |
| Parametros totales | 135M en el backbone; el autor indica un scorer de consistencia interna compartido de aproximadamente 0,3M adicionales. El numero total exacto no esta disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 con fichero NOTICE obligatorio de atribucion a Viktor Veselov |
| Formato de pesos | safetensors con codigo personalizado (requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura parte de un backbone SmolLM2-135M completamente congelado. Sobre el se anaden adaptadores tipo LoRA que actuan como expertos modulares: cuando llega un tema nuevo, el sistema crea un adaptador nuevo y bloquea los anteriores, de modo que el conocimiento previo no se sobrescribe. El enrutado entre adaptadores se realiza con representaciones del backbone congelado, sin depender de etiquetas de tema en tiempo de inferencia. Antes de aplicar cualquier actualizacion de pesos, un filtro de ruido descarta datos aleatorios o contradictorios.

El proceso de entrenamiento se estructura en ciclos de evolucion padre-hijo: se generan variantes candidatas de pesos, se evaluan contra comprobaciones de validacion retenidas y solo se conservan las mejoras verificadas. El modelo incorpora ademas un verificador interno que refina las predicciones y comprueba la consistencia de la respuesta antes de emitirla, y un observador que decide la abstencion cuando el prompt no encaja con lo aprendido. El autor no detalla el volumen de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre el backbone SmolLM2-135M.
- Aprendizaje continuo de nuevos temas de forma secuencial sin replay de datos anteriores.
- Enrutado automatico entre expertos sin etiquetas de tema en inferencia.
- Rechazo de flujos de datos ruidosos o contradictorios durante el entrenamiento incremental.
- Abstencion explicita ante prompts fuera de distribucion mediante la salida "UNKNOWN (Observer Abstained)".
- Verificacion interna de consistencia de respuestas y devolucion de puntuaciones por campo en la API answer().
- Devolucion estructurada con diccionario que incluye answer, abstained, adapter e internal_consistency.
- No se reportan capacidades de tool calling, uso de agentes, vision ni audio.

## Casos de uso

- Base para investigacion en aprendizaje continuo: el modelo permite experimentar con protocolos secuenciales de temas y medir retencion sin replay, usando la API answer() y las metricas de abstencion como senal de evaluacion.
- Sistemas de respuesta con abstención controlada: en dominios donde responder erroneamente es costoso (por ejemplo, reglas internas de una organizacion), el mecanismo de observador permite devolver "UNKNOWN" en lugar de alucinar, con una tasa de abstencion reportada del 72,2% en temas no entrenados.
- Despliegue en dispositivos de borde: con un backbone de 135M y un checkpoint de aproximadamente 0,5 GB, el modelo puede ejecutarse en hardware de memoria muy reducida donde no cabe un modelo de miles de millones de parametros.
- Ingesta incremental de documentacion tecnica: el ciclo de filtrado de ruido y evolucion padre-hijo permite incorporar nuevos lotes de datos validos descartando entradas contradictorias antes de actualizar los adaptadores.
- Generacion de respuestas cortas sobre conocimiento cerrado de un dominio: los ejemplos de la model card muestran preguntas sobre valores concretos de reglas internas con salida directa y campo adapter para trazabilidad del experto usado.
- Prototipos de sistemas de conocimiento personalizable en entornos con presupuesto de GPU consumer, aprovechando el bajo tamano del modelo y el formato safetensors con transformers.

## Benchmarks y rendimiento

Datos extraidos de la model card del autor (protocolo de 3 temas secuenciales no vistos, semillas 20, 50 y 80):

| Version | Precision de memoria global (media +/- desv.) | Abstencion en tema desconocido | Rechazo de flujo de ruido |
|---|---|---|---|
| Base sin entrenar | 0,0% +/- 0,0% | 0,0% | 0% |
| LoRA fine-tuning estandar | 31,9% +/- 2,0% | 0,0% | 0% |
| Adaptadores modulares + enrutado con base congelada | 65,6% +/- 5,7% | 0,0% | 66,7% |
| SelfEvolve-135M sin verificacion interna | 65,6% +/- 5,7% | 27,8% | 66,7% |
| SelfEvolve-135M completo | 70,0% +/- 2,7% | 72,2% (100% en semillas 20 y 80) | 66,7% |

Benchmarks publicos a escala SmolLM2-135M:

| Version | SimpleQA Net Score (+1 acierto / -1 fallo / 0 abstención) | SimpleQA Abstention | GSM8K Math (20 test) | ARC-AGI (Exact / Cell) |
|---|---|---|---|---|
| Base sin entrenar | -100,0 | 0,0% | 0,0% | 0,0% / 5,1% |
| LoRA fine-tuning estandar | -100,0 | 0,0% | 0,0% | 0,0% / 5,1% |
| SelfEvolve-135M | -52,0 (+48,0 puntos) | 48,0% | 0,0% | 0,0% / 5,1% |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa aproximadamente 0,5 GB en el repositorio, lo que corresponde a pesos en precision alta del backbone de 135M mas adaptadores; con cuantizacion a 8 bits o 4 bits la huella se reduce teoricamente por debajo de 0,2 GB, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: el tamano y el rango de parametros lo situan en hardware consumer (tarjetas con 4 GB o mas de VRAM), aunque la model card no indica GPU recomendadas. En GPU de centro de datos como A100 o H100 se ejecutaria sobradamente pero no es el regimen objetivo.
- Cabe en GPU consumer: si, en tarjetas con poca VRAM dado el tamano de 135M y un repositorio de 0,5 GB, siempre que se use el entorno compatible con codigo personalizado.
- Opciones de despliegue: via transformers con AutoModelForCausalLM y trust_remote_code=True, que es el metodo documentado por el autor. Debido a los modulos personalizados de enrutado, observador y verificacion interna, no esta documentado el soporte en vLLM, lama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfEvolve-135M | 135M (backbone) + ~0,3M de scorer | no disponible | 70,0% +/- 2,7% en retencion secuencial de 3 temas; 72,2% de abstencion OOD | Apache-2.0 con NOTICE de atribucion | Hugging Face, checkpoint unico |
| SmolLM2-135M (base) | 135M | no disponible | 0,0% en el protocolo de retencion secuencial del autor | Apache-2.0 | Hugging Face |
| LoRA fine-tuning estandar sobre SmolLM2-135M | 135M + adaptador | no disponible | 31,9% +/- 2,0% en el mismo protocolo; 0% de abstencion | Apache-2.0 | No es un checkpoint publicado concreto |

## Limitaciones y advertencias

- El modelo se apoya en un backbone de 135M: no aporta razonamiento aritmetico de varios pasos ni razonamiento en rejilla 2D, como muestran los 0,0% en GSM8K y ARC-AGI.
- Requiere trust_remote_code=True al cargarse con transformers por los modulos de enrutado, observador y verificacion interna; revisar el codigo personalizado antes de produccion.
- El scorer de consistencia interna es una red compartida de unos 0,3M de parametros; el autor advierte que escalar a mas de 10 temas se beneficia de cabezas de consistencia por adaptador.
- Solo soporta ingles, segun el campo language del repositorio.
- El mecanismo de abstencion puede devolver "UNKNOWN" en consultas legitimas fuera del conjunto aprendido y degradar la cobertura util en produccion.
- La evaluacion publica se limita a pruebas pequenas (20 ejemplos en GSM8K) y metricas internas del autor, sin validacion independiente.
- La licencia Apache-2.0 exige un fichero NOTICE con atribucion obligatoria a Viktor Veselov en cualquier reuso, fork o trabajo derivado.
- Al ser un modelo nuevo (creado y actualizado el 2 de enero de 2027) con 0 descargas y 0 me gusta, no existe evidencia externa de estabilidad en produccion.
- Riesgo de alucinacion en consultas dentro de distribucion: el Net Score de SimpleQA es -52,0, lo que indica mas respuestas incorrectas que correctas cuando no se abstiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SweatyCrayfish/SelfEvolve-135M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
