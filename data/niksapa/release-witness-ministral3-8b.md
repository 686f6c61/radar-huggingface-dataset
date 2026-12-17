# niksapa/release-witness-ministral3-8b

## Resumen

Release Witness: Ministral 3 8B es un ajuste fino (fine-tuning) del modelo Mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario niksapa para la competicion White Circle Halo (pista `ft-mistral`, categoria Best use of Modal). El modelo esta especializado en una tarea muy concreta: dado un cambio de comportamiento entre dos versiones fijadas de un paquete Python, un pequeno arnes de pruebas y una entrada neutra, devuelve una unica entrada literal que el evaluador ejecuta contra ambas versiones para verificar que reproduce el comportamiento antiguo y el nuevo.

El modelo parte de los pesos fusionados de Ministral 3 8B Instruct (revision `fb3313d27dd71163eb24636a1845883489b542f2`) y aplica dos etapas de LoRA Halo fusionadas en orden: un SFT inicial sobre 12 ejemplos historicos verificados y una etapa de autoentrenamiento verificado (RFT) sobre 379 casos extraidos de 65 paquetes de PyPI. La relevancia practica es acotada pero clara: automatiza la generacion de tests de regresion para cambios de API en librerias Python, una tarea donde los modelos generalistas rinden muy por debajo (11 de 156 casos en el holdout minado frente a 22 del modelo ajustado).

El modelo tiene 8.918.026.240 parametros, se distribuye en formato safetensors bajo licencia Apache 2.0 y su repo ocupa 17,9 GB. No es un modelo de proposito general: es una herramienta de nicho para ingenieria de software, orientada a pipelines de CI y validacion de releases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral 3 8B Instruct, familia Mistral 3); detalles internos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en BF16/safetensors; no se documentan cuantizaciones GGUF ni GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados de 17,9 GB en el repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ministral 3 8B Instruct-2512-BF16, un transformer de 8,9 mil millones de parametros. Sobre esos pesos fusionados se aplicaron dos etapas de LoRA Halo, fusionadas secuencialmente:

1. **witness-pilot-v3**: SFT con LoRA Halo sobre 12 ejemplos historicos verificados contra ambas releases del paquete.
2. **Autoentrenamiento verificado (RFT)**: una fabrica de casos comparo la API publica de releases consecutivas de PyPI de 65 paquetes y retuvo 379 casos cuyos controles pasaban en ambas wheels. El modelo de la etapa 1 genero 16 respuestas por caso (6.064 respuestas en total), que Halo ejecuto en un sandbox de Modal contra ambas releases. Finalmente, se entreno un LoRA Halo SFT sobre las 59 respuestas verificadas distintas (correspondientes a 54 casos).

La innovacion tecnica no esta en la arquitectura del modelo sino en el bucle de entrenamiento: la verificacion ejecutada (el grader corre la entrada generada contra las dos releases y solo cuenta si produce los resultados antiguo y nuevo especificados) actua como filtro de recompensa, de modo que el modelo aprende a emitir entradas literales que efectivamente disparan el cambio de comportamiento. No se documenta en la informacion proporcionada el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto orientada a una tarea unica: producir una entrada literal (input) que reproduzca un cambio de comportamiento entre dos releases de un paquete Python.
- Razonamiento sobre descripciones de cambios de API y sobre arneses de prueba (harness) en Python.
- Generacion de codigo y entradas de prueba en Python, condicionada a la descripcion del cambio y a una entrada neutra.
- Capacidad de razonamiento multi-paso implicita en la tarea (interpretar el diff de comportamiento, elegir una entrada y formatearla como literal ejecutable).
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni de modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- **Generacion automatizada de tests de regresion en CI**: dado un cambio de comportamiento documentado entre dos versiones de una libreria Python, el modelo produce una entrada literal que el pipeline ejecuta contra ambas versiones para confirmar que el test falla en la antigua y pasa en la nueva. Es adecuado porque fue entrenado exactamente con ese bucle de verificacion (grader contra ambas releases).
- **Validacion de releases en PyPI**: al publicar una nueva version de un paquete, un bot puede invocar al modelo con el diff de API y la descripcion del cambio para obtener un caso reproducible, reduciendo el trabajo manual de escribir tests de compatibilidad.
- **Deteccion de cambios de comportamiento no documentados**: integrado en un sistema que compara la API publica de releases consecutivas (como la fabrica de casos del entrenamiento), el modelo ayuda a convertir diferencias detectadas en casos de prueba ejecutables.
- **Revision de pull requests en librerias open source**: el modelo puede alimentar un revisor automatico que, ante un cambio de comportamiento descrito en el PR, propone una entrada minima que demuestra la diferencia entre versiones.
- **Auditoria de compatibilidad hacia atras**: para equipos que mantienen paquetes con muchos usuarios, el modelo permite generar rapidamente casos que verifiquen que un cambio no rompe el comportamiento esperado.
- **Construccion de suites de regresion para forks y parches**: al aplicar un parche a una dependencia, el modelo genera entradas que comparan el comportamiento antes y despues, util para decidir si el parche es seguro.
- **Generacion de casos para benchmarks internos de ingenieria de software**: el modelo puede usarse para poblar un dataset de casos verificados de cambios de API, reutilizable como holdout de evaluacion de otros modelos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a holdouts congelados, decodificacion greedy y vLLM 0.32.0, identicos en las semillas de evaluacion 42, 43 y 44 salvo donde se indica:

| Modelo | v10: 20 casos escritos a mano | m-holdout2: 156 casos minados | v3: 10 casos de la era piloto |
|---|---:|---:|---:|
| Stock Ministral 3 8B BF16 | 9 | 11 | 1 |
| witness-pilot-v3 | 10 | 12 | 4 |
| Este modelo | 9-10 | 22 | 5 |

Notas sobre los resultados:

- Ninguno de los holdouts frescos comparte paquete con el entrenamiento ni con splits anteriores.
- La mejora se concentra en casos minados de cambios de API (22 de 156 frente a 11 del modelo base); en casos escritos a mano el modelo esta a la par del stock (9-10 de 20).
- El rango 9-10 en v10 se debe a que la reproduccion sin tokens mide 9 de 20 y la evaluacion en Modal midio 10 de 20: una generacion greedy borderline cambia con el no determinismo de servicio de vLLM, y el resto de veredictos es identico.
- En el split v3 de la era piloto, este modelo anade un caso resuelto a los cuatro del adaptador piloto, sin perdidas.
- Una regla de promocion pre-registrada exigia una ganancia de al menos tres casos en v10, que este modelo no cumplio; se eligio para envio por el resultado en m-holdout2, y el writeup lo indica explicitamente.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 8,9 mil millones de parametros en BF16, los pesos ocupan aproximadamente 17,8 GB, por lo que se requiere al menos 18-20 GB de VRAM para inferencia sin cuantizar; con cuantizacion de 8 bits el requisito baja a unos 9-10 GB, y con 4 bits a unos 5-6 GB (estimaciones derivadas del tamano, no documentadas por el autor).
- **GPU recomendadas**: A100 40/80 GB o H100 para BF16 sin problemas; RTX 4090 (24 GB) es suficiente para BF16 en inferencia con margen ajustado.
- **Consumer GPU**: si cabe en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB o menos seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales en el repo.
- **Opciones de despliegue**: el autor evaluo con vLLM 0.32.0; al ser un modelo de la familia Mistral 3 con pesos safetensors, es compatible con vLLM y TGI; llama.cpp y Ollama requeririan conversion a GGUF, no documentada en la informacion disponible.
- **Latencia y throughput**: no disponibles. El modelo se evaluo con decodificacion greedy y no se reportan metricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Release Witness: Ministral 3 8B (este modelo) | 8.918.026.240 | no disponible | 22/156 en m-holdout2; 9-10/20 en v10; 5/10 en v3 | apache-2.0 | Hugging Face (24 descargas) |
| Ministral 3 8B Instruct-2512-BF16 (modelo base) | ~8,9 mil millones | no disponible | 11/156 en m-holdout2; 9/20 en v10; 1/10 en v3 | apache-2.0 (segun el modelo base) | Hugging Face (modelo oficial de Mistral AI) |
| witness-pilot-v3 (etapa intermedia del mismo autor) | ~8,9 mil millones | no disponible | 12/156 en m-holdout2; 10/20 en v10; 4/10 en v3 | apache-2.0 | no disponible como repo independiente |

La comparativa se limita a los tres modelos evaluados en la model card. No se dispone de datos de otros modelos comparables en la misma tarea (generacion de entradas de regresion para cambios de API en Python) en la informacion proporcionada.

## Limitaciones y advertencias

- **Tarea muy acotada**: el modelo esta especializado en generar una unica entrada literal para un cambio de comportamiento entre releases de Python; no debe esperarse rendimiento de proposito general.
- **Rendimiento en casos escritos a mano**: en el holdout v10 el modelo esta a la par del stock (9-10 de 20), por lo que la mejora no es universal y depende del tipo de caso (minado frente a manual).
- **No determinismo en servicio**: una generacion greedy borderline cambia de veredicto segun el no determinismo de vLLM; en produccion conviene fijar semillas y validar con el grader.
- **Regla de promocion no cumplida**: el autor indica que el modelo no alcanzo la ganancia minima pre-registrada en v10 y se selecciono por el resultado en m-holdout2; esto sugiere que la mejora es fragil y dependiente del split.
- **Riesgo de alucinacion**: como cualquier modelo generativo, puede producir entradas que no reproducen el cambio descrito; el diseno exige un grader que ejecute la entrada contra ambas releases, por lo que nunca debe confiarse la salida sin verificacion.
- **Idiomas y contexto**: no se documentan los idiomas soportados ni la longitud de contexto; no asumir capacidades multilingues ni ventanas largas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (Ministral 3 8B Instruct) para confirmar compatibilidad.
- **Poca validacion externa**: el repo tiene 24 descargas y 0 likes en el momento de la consulta; no hay evaluacion independiente publicada.
- **Caveat de produccion**: el modelo se entreno con 12 ejemplos iniciales y 59 respuestas verificadas en la etapa RFT; el volumen de datos es pequeno y puede limitar la generalizacion a paquetes o tipos de cambio no representados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niksapa/release-witness-ministral3-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de Halo: https://github.com/whitecircle/halo
- Competicion White Circle Halo: no disponible como enlace en la informacion proporcionada
- Paper o blog tecnico del modelo: no disponible en la informacion proporcionada
