# oahosoh/IWC-Qwen-27B-OW-V5-RP

## Resumen

IWC-Qwen-27B-OW-V5-RP es un repositorio de investigación publicado por el autor oahosoh (firmado en la model card como Y.Y.N. Li) que documenta experimentos de "in-weight computing" (IWC) y "weight-space programming" sobre un modelo basado en la familia Qwen, con aproximadamente 27B parámetros según se deduce del propio identificador. El objeto de estudio es la llamada hipótesis de representación–operador (ROH): si un estado de pesos congelado puede seleccionar y ejecutar una operación aritmética cuando el prompt proporciona las reglas pero deja en blanco el campo de la operación.

El repositorio no es un checkpoint listo para inferencia. La propia model card lo define como "research evidence and documentation repository" y aclara explícitamente que no incluye pesos completos del modelo ni endpoints públicos congelados ejecutables; el tamaño del repo en Hugging Face es de 0.0 GB. Su valor es, por tanto, documental y reproducibilidad en CPU mediante evidencias archivadas, no de despliegue.

La relevancia actual reside en el debate sobre programación en el espacio de pesos y enrutamiento endógeno: el autor publica resultados negativos y positivos acotados (selección de código operativo en 107/108 casos retenidos, ejecución con estado rank-one restaurado en 94/108, replay conjunto estricto en 93/108) y declara que los criterios preregistrados de generalización cruzada no se cumplieron. Es un caso útil para investigadores que necesitan distinguir evidencia controlada de capacidades reales de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe la arquitectura interna; el identificador sugiere base Qwen de ~27B) |
| Parametros totales | no disponible (el nombre del repo indica 27B, sin confirmacion en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio no contiene pesos completos, solo documentacion y evidencias (ZIP de reproduccion en CPU, notebook) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo subyacente ni el proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO). Lo que describe es un marco experimental de "Representation–Operator Joint Composition" (composicion conjunta de representacion y operador) en el que un host externo despacha estados de pesos congelados: el host aplica una regla fija que selecciona un estado rank-one correspondiente a una operacion aritmetica (suma o multiplicacion modulo 9) y lo instala en el modelo. El modelo nunca instala sus propios pesos.

Los experimentos documentados incluyen cadenas historicas de relacion y direccionamiento (63/64 rutas estrictas), una auditoria adversarial de direccionamiento (20/24 con direccion oculta, 2/5 puertas superadas; bajo conflicto, el objetivo de pesos gano 0/24) y un control aritmetico R12 (13/13 puertas superadas). La revision 2.3 anade R15, que compara seleccion de codigo operativo frente a ejecucion con el estado congelado en 324 casos de test (108 retenidos, 216 adicionales): seleccion semantica de codigo 323/324 (99.69%), codigo explicito en texto 267/324 (82.41%), estado rank-one correcto 265/324 (81.79%), replay conjunto estricto 264/324 (81.48%), estado aleatorio emparejado 83/324 y codigo oculto con runtime restaurado 82/324.

El autor concluye que los datos respaldan seleccion condicional de operacion, pero que no se demuestra ninguna ganancia sobre instruccion textual ni nueva capacidad aritmetica, y que las puertas de admision de texto, transferencia rank-one y replay conjunto fallaron (por ejemplo, multiplicacion en ingles 26/36 frente a un minimo de 27/36).

## Capacidades

- Seleccion condicional de codigo de operacion aritmetica a partir de reglas dadas en el prompt y una peticion en ingles (323/324 casos de test).
- Ejecucion de operaciones aritmeticas modulo 9 (suma y multiplicacion) con un estado de pesos rank-one instalado por un host externo.
- Replay conjunto estricto de seleccion y ejecucion en el 81.48% de los 324 casos de test.
- Transferencia de formato entre representaciones: filas clave-valor, frases en ingles y simbolos con Y antes de X.
- Reproduccion offline en CPU de las evidencias archivadas mediante ZIP y notebook incluidos.
- Documentacion bilingue (ingles y chino) de resultados y limites.
- No se documentan capacidades de generacion abierta, codigo, vision, audio, tool calling, agentes ni razonamiento multi-paso general; el alcance es la tarea aritmetica acotada descrita.

## Casos de uso

- Reproduccion de experimentos de programacion en el espacio de pesos: un investigador puede descargar el ZIP de evidencias y el notebook de Colab para verificar en CPU las cifras de seleccion y ejecucion sin GPU ni pesos completos.
- Estudio de enrutamiento condicional en modelos Qwen: el marco host-dispatch permite comparar un brazo rank-one frente a un brazo de instruccion textual explicita en tareas de seleccion de operador.
- Auditoria de direccionamiento adversarial: los protocolos descritos (direccion oculta, conflictos de objetivo) sirven como plantilla para evaluar robustez de mecanismos de despacho de estado en LLM.
- Diseno de controles preregistrados: el repositorio ejemplifica umbrales por celda (por ejemplo, minimo 27/36 en multiplicacion en ingles) y criterios de transferencia cruzada aplicables a otros estudios de generalizacion composicional.
- Revision metodologica para publicaciones: la distincion entre seleccion de codigo y ejecucion con estado congelado ofrece un marco para separar componentes en evaluaciones de razonamiento aritmetico.
- Formacion y docencia sobre resultados negativos: el caso documenta de forma explicita como un experimento con senales parciales positivas (99.69% en seleccion) puede no superar a un baseline textual equivalente (93.33% en el estudio de 180 casos), util como ejemplo de rigor.

## Benchmarks y rendimiento

| Medida | Retenidos (108) | Otros test (216) | Total (324) |
|---|---:|---:|---:|
| Seleccion semantica de codigo | 107 | 216 | 323 (99.69%) |
| Codigo explicito en texto | 95 | 172 | 267 (82.41%) |
| Estado rank-one correcto | 94 | 171 | 265 (81.79%) |
| Replay conjunto estricto | 93 | 171 | 264 (81.48%) |
| Estado aleatorio emparejado | 36 | 47 | 83 |
| Restaurado, codigo oculto | 34 | 48 | 82 |
| Estado erroneo frente al objetivo pedido | 4 | 3 | 7 |

Desglose por formato en el conjunto retenido (rank-one / texto explicito, sobre 36 por celda): suma mod 9 en filas clave-valor 34/33, multiplicacion mod 9 en filas clave-valor 27/26; suma mod 9 en frases en ingles 33/33, multiplicacion mod 9 en frases en ingles 24/26; suma mod 9 con simbolos Y antes de X 22/25, multiplicacion mod 9 con simbolos Y antes de X 17/16.

Estudio secundario de 180 casos emparejados: brazo rank-one 168/180 (93.33%), instruccion textual explicita 168/180 (93.33%), operacion no especificada con runtime restaurado 54/180 (30.00%).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo completo: no disponible; el repositorio no distribuye pesos.
- Verificacion de evidencias: CPU suficiente; el autor indica explicitamente "Verify on CPU" y proporciona un notebook de Colab.
- GPU recomendadas: no disponible para el modelo base; el material publicado no requiere GPU.
- Capacidad en GPU de consumo: no aplicable al contenido distribuido (documentacion y ZIP de evidencias); no disponible para un eventual checkpoint de 27B.
- Opciones de despliegue: no hay opciones de despliegue publicadas (ni vLLM, ni llama.cpp, ni Ollama, ni TGI); la card indica que no hay endpoints congelados publicos ejecutables.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| IWC-Qwen-27B-OW-V5-RP | no disponible (nombre sugiere 27B) | no disponible | Investigacion de programacion en espacio de pesos sobre base Qwen | no disponible | Repositorio documental, sin pesos |
| IWC-Qwen-27B-OW-V4-RP | no disponible | no disponible | Predecesor V4 del mismo marco | no disponible | Repositorio documental |
| Modelos Qwen de ~27B (genéricos) | ~27B segun familia, no verificado aqui | no disponible | LLM generalista | no disponible | Checkpoints publicados |

No hay datos de rendimiento comparables publicados. El autor indica que no se demostro superioridad general de razonamiento frente a un Qwen ordinario.

## Limitaciones y advertencias

- No es un checkpoint listo para inferencia: no incluye pesos completos ni endpoints publicos ejecutables.
- Los criterios preregistrados de generalizacion cruzada (R15) no se cumplieron: fallaron la admision de texto (multiplicacion en ingles 26/36 frente a minimo 27/36), la transferencia rank-one (24/36 en la misma celda) y el prerequisito del replay conjunto.
- La seleccion de codigo y la ejecucion usan prompts distintos; el autor advierte que la brecha de precision no permite inferir mecanismos neuronales separados.
- No se demuestra ganancia sobre instruccion textual explicita (93.33% frente a 93.33% en 180 casos emparejados) ni equivalencia estadistica.
- El modelo no instala sus propios pesos: el despacho lo realiza un host con una regla fija, lo que limita las afirmaciones sobre enrutamiento endogeno.
- Bajo conflicto en la auditoria adversarial de direccionamiento, el objetivo de pesos gano 0/24 y solo 2/5 puertas se superaron.
- Las comparaciones de estado erroneo y codigo no especificado reutilizan salidas compartidas entre objetivos y no constituyen ensayos independientes.
- Licencia no disponible: no se puede confirmar el uso comercial del material distribuido.
- Idiomas limitados a ingles y chino; no hay documentacion de cobertura multilingue.
- Los resultados describen tareas aritmeticas modulo 9 en tablas acotadas; no respaldan capacidades generales de razonamiento matematico.
- Full M5, enrutamiento completamente endogeno y ausencia amplia de degradacion no estan certificados segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V5-RP
- Space de evidencias: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v5-rp
- Predecesor V4: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP
- ZIP de reproduccion en CPU: cpu_reproduce.zip (referenciado en la model card)
- Notebook de Colab: OW_V5_CPU_VERIFY.ipynb (referenciado en la model card)
- Imagen de resultados: owv5_revision2_overview.png (referenciada en la model card)
