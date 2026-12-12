# SZLHOLDINGS/KHIPU-R2-estate-sft-v1

## Resumen

Amawta R2-estate-sft-v1 (identificador de repositorio `SZLHOLDINGS/KHIPU-R2-estate-sft-v1`) es un adaptador LoRA publicado por SZLHOLDINGS el 26 de noviembre de 2026. No se trata de un modelo completo, sino de un conjunto de pesos PEFT que debe cargarse sobre un modelo base. El autor declara como base `SZLHOLDINGS/KHIPU-R2`, aunque la propia model card marca el campo base como `UNKNOWN` y la relacion como no verificada, y anade que el modelo base procede de una ruta local del volumen de entrenamiento del autor, no de un identificador de Hugging Face.

El adaptador se presenta como resultado de una "cosecha del volumen de entrenamiento estate" (oleada w33, reanudacion en rango r16) y no incluye ninguna afirmacion de calidad. Los datos medidos que acompanan al repositorio son un entrenamiento de 200 pasos, 159 segundos de ejecucion en una sola GPU, con una perdida que pasa de 13,59 a 13,05 (minimo de 12,98). La relacion entre perdida final e inicial es de 0,96, es decir, el entrenamiento apenas movio la perdida, lo que sugiere un ajuste muy debil o un problema en la configuracion del mismo.

El interes de esta ficha es, por tanto, limitado y fundamentalmente documental: sirve como ejemplo de publicacion de adaptadores con trazabilidad de recibos (receipts) pero sin validacion de calidad, y como advertencia sobre la diferencia entre "existe en el Hub" y "es utilizable en produccion". El numero de descargas es de 28 y no tiene likes, lo que es coherente con un artefacto experimental de un solo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre un transformer base no confirmado |
| Parametros totales | 1.543.714.304 (pesos del adaptador en safetensors; incluye el estado completo, no solo las matrices LoRA) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA en formato PEFT, con rango declarado r16 en la reanudacion de la oleada w33. No se especifica sobre que capas se aplica el adaptador, ni el rango final efectivo, ni el valor de alpha, ni el dropout. El modelo base declarado es `SZLHOLDINGS/KHIPU-R2`, del que no se aporta arquitectura, numero de parametros ni contexto; la model card lo etiqueta explicitamente como `UNKNOWN` y senala que la relacion con el adaptador no esta verificada. La unica referencia a la escala del modelo base es el campo "scale (per repo name): UNKNOWN".

El entrenamiento registrado en `model_receipt.json` consta de 200 pasos, con una duracion de 159 segundos en una unica GPU. La perdida inicial es 13,591, la minima 12,983 y la final 13,053. No se documenta el dataset, el numero de tokens, la composicion de los datos, ni si hubo RLHF, DPO o cualquier etapa de alineamiento. No se menciona ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, etc.). La propia model card indica que no se hacen afirmaciones de calidad y que el estado de promocion es "name proposal only, not a promotion"; el modelo base Khipu permanece "gated and unpromoted" mientras se resuelve una condicion de abstencion restringida no detallada.

## Capacidades

- Generacion de texto: es la unica capacidad declarada por el pipeline (`text-generation`), y depende enteramente del modelo base sobre el que se cargue el adaptador.
- Ajuste especifico de dominio: por el nombre del repositorio (`estate-sft`) y la procedencia (volumen de entrenamiento "estate"), el adaptador parece orientado a un dominio inmobiliario, aunque la model card no lo confirma ni lo describe.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles (`en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Razonamiento, codigo y matematicas: no disponibles como capacidades declaradas; no hay benchmarks ni evaluaciones.

## Casos de uso

- Evaluacion de adaptadores PEFT en laboratorio: cargar el adaptador sobre el modelo base `SZLHOLDINGS/KHIPU-R2` (si se dispone de acceso, dado que el modelo base esta descrito como gated) para comprobar si el ajuste produce algun cambio medible en generacion de texto. Adecuado como ejercicio de reproducibilidad, no como solucion.
- Estudio de trazabilidad de artefactos: usar el repositorio como ejemplo de publicacion con recibos (`model_receipt.json`) que registran pasos, perdida y tiempo de ejecucion. Util para disenar pipelines de auditoria de modelos.
- Analisis de curvas de perdida: el recibo permite estudiar un caso de entrenamiento con descenso minimo de perdida (relacion final/inicial de 0,96) y compararlo con ajustes correctos para detectar configuraciones defectuosas.
- Pruebas de carga de adaptadores en frameworks PEFT: validar que una herramienta interna (por ejemplo, un cargador de adaptadores o un sistema de versionado de modelos) maneja correctamente repositorios con metadatos incompletos y campos `UNKNOWN`.
- Docencia sobre riesgos de publicacion: ilustrar por que un artefacto con licencia permisiva y formato estandar no es automaticamente apto para produccion cuando carece de evaluacion, de base verificada y de documentacion de datos.
- No se recomienda ningun caso de uso en produccion (atencion al cliente, generacion de codigo, analisis documental) porque no hay evidencia de calidad, el modelo base no esta confirmado y el entrenamiento apenas modifico la perdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el registro de entrenamiento: 200 pasos, 159 segundos, una GPU, perdida de 13,59 a 13,05 (minimo 12,98). No hay MMLU, HumanEval, GSM8K ni ninguna otra metrica de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base, que no esta identificado. El adaptador en si ocupa un espacio reducido (el repositorio aparece como 0.0 GB en el listado, aunque el recuento de safetensors indica 1.543.714.304 parametros, probablemente por como se contabiliza el tamano del repo).
- GPU recomendadas: no disponible; condicionado por el modelo base.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se cargaria con la libreria `peft` sobre el modelo base en frameworks como Transformers, vLLM (con soporte LoRA) o TGI. No se documenta ninguna integracion probada.
- Latencia y throughput: no disponibles. El unico dato temporal es el de entrenamiento (159 s para 200 pasos en una GPU), que no informa sobre inferencia.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores comparables del mismo autor o del mismo dominio con datos publicos de parametros, contexto y rendimiento, y el modelo base no esta identificado, lo que impide establecer una comparacion significativa.

## Limitaciones y advertencias

- Modelo base no verificado: la model card marca el campo base como `UNKNOWN` y la relacion como no verificada; el autor indica que el base proviene de una ruta local, no de un identificador de Hugging Face. Cargar el adaptador sobre otro modelo puede producir resultados invalidos o fallos de compatibilidad.
- Entrenamiento practicamente sin efecto: la perdida pasa de 13,59 a 13,05 en 200 pasos (relacion 0,96). No hay evidencia de que el adaptador haya aprendido nada util.
- Sin evaluacion: no hay benchmarks, ni evaluacion cualitativa, ni ejemplos de generacion. La model card declara explicitamente que no hace afirmaciones de calidad.
- Sin documentacion de datos: se desconoce el dataset, su composicion, su procedencia y si contiene datos personales o con derechos de autor, lo que es especialmente relevante en un supuesto dominio inmobiliario.
- Riesgo de alucinacion: no evaluado; al depender del modelo base, hereda sus riesgos sin que exista ninguna mitigacion documentada.
- Idioma: solo se declara ingles; no hay soporte declarado de castellano.
- Estado de publicacion incierto: la model card indica que el nombre "Amawta" es solo una propuesta de registro y que Khipu sigue "gated and unpromoted" por una condicion de abstencion no resuelta.
- Licencia: apache-2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base, que no esta confirmada.
- Advertencia de produccion: no usar en produccion sin una evaluacion propia sobre el modelo base correcto y sin verificar la procedencia de los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/KHIPU-R2-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/KHIPU-R2-estate-sft-v1/blob/ddf2d0d3903d0e7e054b47ec5ce64e39751f7fb1/model_receipt.json
- Modelo base declarado (no confirmado): https://huggingface.co/SZLHOLDINGS/KHIPU-R2
- Perfil del autor: https://huggingface.co/SZLHOLDINGS
