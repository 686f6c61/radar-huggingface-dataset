# oahosoh/IWC-Qwen-27B-OW-V3-RP

## Resumen

IWC OW-V3 (Frozen Weight-Space Logical Semantic Addressing) es una publicación de investigación de Y.Y.N. Li, distribuida en el repositorio de Hugging Face `oahosoh/IWC-Qwen-27B-OW-V3-RP`, que explora si una red neuronal preentrenada puede seleccionar una instrucción lógica distinta sin modificar el prompt, mediante estados de pesos congelados instalados externamente. El experimento se realiza sobre un modelo Qwen de 27.000 millones de parámetros, manteniendo fijos Q, K y el resto de pesos, y modificando únicamente un estado de pesos escribible designado.

El resultado principal reportado (ejecución R229) es de 375/432 decisiones correctas de dirección y operando (86,81%) frente a 56/432 (12,96%) de la línea base histórica R179 y 64/432 (14,81%) de un control aleatorio emparejado. No obstante, el propio autor advierte de que el criterio M3 no se ha certificado: solo 3 de 36 grupos de mapeo superaron todas las condiciones evaluadas, por debajo del umbral prerregistrado de 22/36, y la protección histórica de capacidades (shard A) tampoco se superó.

Se trata, por tanto, de una vista previa de investigación y documentación reproducible, no de un modelo independiente ni de un artefacto listo para producción. El repositorio ocupa 1,1 GB, lo que indica que no contiene los pesos completos de un Qwen de 27B en precisión nativa, sino únicamente los artefactos del experimento. Es relevante ahora porque documenta de forma explícita un enfoque de programación en el espacio de pesos (*weight-space programming*) con métricas, controles negativos y puertas de validación fallidas declaradas abiertamente, algo poco habitual en este tipo de publicaciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el experimento se realiza sobre un modelo Qwen de 27B; no se detalla la arquitectura base) |
| Parametros totales | 27B (modelo base Qwen citado como "Qwen 27B"); el repositorio de 1,1 GB no contiene pesos completos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta `language: en` en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se mencionan "frozen weight states" y estados L7–L47, sin formato de serialización indicado) |

## Arquitectura y entrenamiento

La propuesta no describe el entrenamiento de un modelo nuevo, sino un mecanismo de dirección semántica lógica sobre pesos congelados de un Qwen de 27B. El experimento instala externamente un estado de pesos congelado y compartido (componente selector en las capas L7–L47) que actúa como operador de direccionamiento: el prompt contiene una tabla de seis filas de instrucciones con una dirección activa sin especificar (`?`), y el estado de pesos instalado determina qué dirección lógica debe ejecutarse. Todo lo demás (Q/K en el ámbito medido y el resto de pesos) permanece congelado entre comparaciones emparejadas; solo cambia el estado escribible designado. En la ejecución registrada R229 no se realizaron ajustes en línea ni evaluaciones con gradientes.

El protocolo de evaluación comprende 36 mapeos generados de forma independiente, dos órdenes de filas, dos direcciones y tres condiciones de contexto en inglés, lo que da 432 decisiones por brazo medido. El criterio de éxito es un margen positivo estricto en el vocabulario completo para el dígito correcto; los empates cuentan como fallo. Se registraron catorce reinicios exactos. El autor enmarca el resultado en una interpretación de "direccionamiento semántico lógico condicional", no en invariancia universal al contexto ni en generalización entre idiomas, y declara explícitamente que el experimento no demuestra programas arbitrarios, HALT general, enrutamiento autónomo, composición arbitraria de operadores ni inteligencia general.

## Capacidades

- Direccionamiento lógico de instrucciones mediante estados de pesos congelados instalados por el host: el modelo selecciona una dirección lógica (por ejemplo, 1 o 4) en lugar de una fila física, y la respuesta sigue la dirección lógica aunque cambie el orden de las filas.
- Ejecución de la instrucción seleccionada ("WRITE 5", "WRITE 0") produciendo el operando como token único de mayor probabilidad en el vocabulario completo.
- Robustez parcial al reordenamiento de filas en la tabla de entrada (dos órdenes de filas evaluados).
- Funcionamiento bajo tres condiciones de contexto en inglés (U, W y N), con rendimiento notablemente desigual entre ellas.
- Reproducibilidad declarada: evidencia interactiva, fichero de mediciones `evidence.json` y script de verificación en CPU.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Reproducción académica de experimentos de programación en el espacio de pesos: un investigador puede clonar el repositorio, descargar `evidence.json` y ejecutar `verify.py` en CPU para comprobar las 432 decisiones por brazo y las métricas publicadas sin necesidad de GPU.
- Auditoría metodológica de resultados preliminares: el diseño con control aleatorio emparejado, criterio de margen estricto sobre vocabulario completo y puertas prerregistradas (M3-Core, protección histórica) sirve como plantilla para evaluar publicaciones de edición de modelos.
- Estudio de mecanismos de selectividad interna: usar las capas L7–L47 como punto de partida para localizar qué componentes internos codifican la selección de una instrucción frente a otra, con Q y K congelados como control.
- Docencia en interpretabilidad y representaciones internas: el ejemplo de la tabla de seis filas con dirección activa `?` permite ilustrar la diferencia entre condicionamiento por prompt y condicionamiento por estado de pesos.
- Comparación de controles negativos: la condición de "dirección incorrecta" (0/432) y el control aleatorio (64/432) pueden reutilizarse como líneas base en experimentos posteriores de direccionamiento semántico.
- Validación de reproducibilidad de artefactos: permite a un equipo verificar si los artefactos de un Space de demostración coinciden con las cifras declaradas en la model card antes de citarlos.

## Benchmarks y rendimiento

Resultados de la ejecución R229 sobre 432 decisiones por brazo:

| Condición | U (144) | W (144) | N (144) | Total (432) | Grupos en todas las condiciones (36) |
|---|---:|---:|---:|---:|---:|
| Estado congelado compartido L7–L47 | 144/144 | 143/144 | 88/144 | 375/432 (86,81%) | 3/36 |
| Línea base R179 | 31/144 | 12/144 | 13/144 | 56/432 (12,96%) | 0/36 |
| Control aleatorio emparejado | 34/144 | 19/144 | 11/144 | 64/432 (14,81%) | 0/36 |
| Dirección incorrecta (derivada) | 0/144 | 0/144 | 0/144 | 0/432 (0%) | 0/36 |

Protección histórica (shard A):

| Métrica | Línea base R179 | Estado congelado compartido |
|---|---:|---:|
| Márgenes positivos protegidos | 208/212 | 207/212 |
| KL ≤ 0,05 | 274/288 | 275/288 |
| Filas de conservación | 60/60 | 60/60 |
| Todos los márgenes positivos | 310/384 | 303/384 |

Puertas científicas declaradas: M3-Core FAIL (se exigían al menos 22/36 grupos de mapeo y tres tests exactos emparejados de una cola con p ≤ 0,05/3; se observó 3/36 y p = 0,125 en cada comparación). La protección histórica shard A no se superó y el shard B no se ejecutó. La medición R231 se detuvo por presupuesto de tiempo antes del diagnóstico. No se publican benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para el experimento completo: no disponible. El experimento se referencia sobre un Qwen de 27B con pesos congelados, pero la model card no indica el hardware utilizado ni el consumo medido.
- GPU recomendadas: no disponible en la documentación.
- Encaje en GPU de consumo: no disponible. Nótese que un modelo de 27B en BF16 requiere del orden de decenas de GB de memoria, lo que excede la mayoría de GPU de consumo; no obstante, este dato es una estimación general y no aparece en la información proporcionada.
- Despliegue: el único procedimiento de despliegue documentado es la verificación en CPU mediante el script `verify.py` del Space, más la inspección de `evidence.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWC OW-V3 (este repositorio) | sobre Qwen 27B | no disponible | 375/432 (86,81%) en tarea de direccionamiento; M3-Core FAIL | Apache 2.0 | Hugging Face, repo de 1,1 GB |
| Qwen 27B base | 27B | no disponible | no disponible en la información | no disponible | no disponible en la información |
| Línea base R179 (mismo grupo) | sobre Qwen 27B | no disponible | 56/432 (12,96%) | no disponible | referenciada históricamente |
| Control aleatorio emparejado (mismo grupo) | sobre Qwen 27B | no disponible | 64/432 (14,81%) | no disponible | interno al experimento |

No se dispone de datos sobre métodos alternativos de edición de modelos o adaptación tipo LoRA en la información proporcionada. El autor declara explícitamente que el experimento no afirma superioridad sobre condicionamiento por prompt ni sobre LoRA.

## Limitaciones y advertencias

- M3 no está certificado: solo 3/36 grupos de mapeo superaron todas las condiciones frente al umbral prerregistrado de 22/36, y las tres comparaciones exactas emparejadas dieron p = 0,125 (frente a 0,05/3 exigido).
- Dependencia fuerte del contexto lingüístico: los resultados son muy altos en las condiciones U (144/144) y W (143/144) pero caen a 88/144 en la condición N, lo que invalida la lectura de invariancia al contexto o generalización entre idiomas.
- Protección histórica incompleta: shard A no superada (207/212 y 303/384 frente a línea base) y shard B no ejecutada; la puntuación agregada no debe presentarse como certificación de protección.
- Alcance limitado: no demuestra programas arbitrarios, HALT general, enrutamiento autónomo, composición arbitraria de operadores, certificación M4 ni invariancia semántica universal.
- Las cifras son decisiones de dirección y operando, no puntuaciones de ejecución completa de programas.
- La comparación de "dirección incorrecta" reutiliza la otra pasada grabada sobre el mismo prompt y no constituye un cuarto brazo medido independiente; no es un control independiente.
- La ejecución R231 se detuvo por presupuesto de tiempo antes del diagnóstico, por lo que falta ese punto de evidencia.
- El único idioma declarado es inglés, lo que limita su uso en entornos en castellano u otros idiomas.
- No es un modelo independiente ni de uso general: es una vista previa de investigación con fines de documentación y reproducibilidad; no debe desplegarse en producción.
- Aunque la licencia declarada es Apache 2.0, el repositorio no contiene pesos completos (1,1 GB) y las restricciones aplicables al modelo Qwen base no se detallan en la información proporcionada.
- Riesgo de alucinación no evaluado en la documentación; no hay mediciones de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V3-RP
- Evidencia interactiva (Space): https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v3-m3-preview
- Mediciones (`evidence.json`): https://oahosoh-iwc-qwen-27b-ow-v3-m3-preview.static.hf.space/evidence.json
- Script de verificación en CPU: https://oahosoh-iwc-qwen-27b-ow-v3-m3-preview.static.hf.space/verify.py
