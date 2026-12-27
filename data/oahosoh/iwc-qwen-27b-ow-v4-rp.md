# oahosoh/IWC-Qwen-27B-OW-V4-RP

## Resumen

IWC-Qwen-27B-OW-V4-RP es una "research preview" publicada por el autor independiente oahosoh (Y.Y.N. Li) que documenta un experimento de computacion en el espacio de pesos (weight-space programming) sobre una base Qwen de 27B. La propuesta es un selector congelado ("frozen two-stage weight-space computation") que, en lugar de introducir la direccion de enrutado en el prompt de texto, la inyecta modificando el estado de pesos tras la primera etapa, de modo que la segunda etapa lea la direccion desde la propia tabla de pesos.

El repositorio no distribuye pesos ejecutables: contiene documentacion, protocolos y evidencia historica de dos evaluaciones (M4-R10 y el reto independiente IA-R2). En el reto IA-R2 el selector congelado completo resolvio 39/48 rutas de dos etapas (81,25%), por debajo de comparadores mas simples como una edicion rank-one (45/48) o el direccionamiento explicito en texto (46/48); paso 5 de 7 puertas preregistradas, por lo que la conjuncion requerida fallo.

Su relevancia es metodologica: aporta un protocolo reproducible con controles contrafactuales, puertas preregistradas y pruebas de significacion para evaluar si la computacion "in-weight" aporta algo frente a alternativas triviales. El tamano declarado (27B) procede del nombre del experimento, no de una ficha tecnica de pesos publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer base Qwen (variante de 27B segun el nombre del experimento); capa "selector" congelada de dos etapas sobre estados de pesos (modulo L47 y L7); detalles internos no disponibles |
| Parametros totales | No disponible (el identificador indica una base Qwen de 27B; no se publican pesos ni recuento verificado) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio pesa 0,0 GB y solo contiene documentacion, auditorias y un paquete `reproduce.zip` historico para CPU |

## Arquitectura y entrenamiento

El sistema implementa una computacion congelada en dos etapas sobre el espacio de pesos de una base Qwen. En la primera etapa el modelo produce un digito de enrutado; una regla fija del host traduce un 2 unico a la direccion 1 y un 7 unico a la direccion 4 (un empate u otro digito detiene la ruta). Con esa direccion, el host instala un estado seleccionado en el modelo y ejecuta la segunda etapa, que debe leer la direccion activa desde la misma tabla B. La evaluacion exige exito conjunto: digito de enrutado correcto y digito final correcto.

No se describe un proceso de entrenamiento con gradientes: el comparador rank-one usa activaciones de prefijo de donante y una edicion en forma cerrada sin entrenamiento por gradiente. El selector incluye un componente extra en la capa L47 (ausente en los brazos L7-only y rank-one). El protocolo IA-R2 se compone de 24 familias emparejadas, cada una con dos ramas contrafactuales que comparten entradas y en las que intercambiar los codigos de enrutado de la tabla A cambia la direccion que debe leerse en la tabla B; el archivo de ejecucion registra 240 cadenas en cinco condiciones y 48 sondas B, con 467 forwards de medicion.

## Capacidades

- Computacion condicional en el espacio de pesos: enrutado por direccion inyectada en pesos en lugar de en el prompt.
- Generalizacion composicional limitada: 39/48 rutas conjuntas en IA-R2; 61/64 (95,31%) en la cohorte historica M4-R10 de cuatro familias.
- Razonamiento de dos etapas con regla fija de mapeo digito-direccion en el host.
- Evaluacion contrafactual emparejada: dos ramas por familia con entradas compartidas.
- Capacidad de documentacion y reproducibilidad: compromisos criptograficos fijados por hash (arXiv no aplica; se cita `IA_R2_COMMITMENT.json`), archivo de auditoria y readback de bytes.
- Idiomas declarados: ingles y chino.
- No se documentan: tool calling, function calling, uso como agente, vision, audio ni modo de razonamiento tipo etiquetas think.

## Casos de uso

- Validacion de metodologias de interpretabilidad: usar el protocolo IA-R2 (24 familias, dos ramas contrafactuales, puertas preregistradas) como plantilla para comprobar si una intervencion en pesos aporta algo frente a controles triviales; el resultado 39/48 frente a 45/48 rank-one y 46/48 texto explicito ilustra como un control debil puede inflar una conclusion.
- Reproduccion de auditorias: reejecutar el paquete `reproduce.zip` en CPU y verificar los digests del compromiso `aa4a18391d518040a2604c9508bcc5634104ad49` para confirmar que los bytes archivados coinciden con lo declarado.
- Diseno de evaluaciones contrafactuales: reutilizar el esquema de familias emparejadas y la prueba exacta de sign-flip unilateral (12 familias emparejadas, criterio de +10 puntos porcentuales y p <= 0,05) en estudios propios de enrutado condicional.
- Investigacion sobre direccionamiento logico: estudiar por que todos los 9 fallos conjuntos congelados se concentraron en los contextos N y X (plantillas libres y suministradas por auditor) y no en U, W ni N con plantillas fijas.
- Analisis de ablaciones de capas: comparar el selector completo con el brazo L7-only (42/48) para cuantificar el efecto del componente L47 en tareas de lectura de direccion.
- Formacion y revision por pares: disponer de un caso documentado de "resultado negativo" con 5/7 puertas superadas y conjuncion fallida, util para discutir sesgos de publicacion en investigacion de IA.

## Benchmarks y rendimiento

Cohorte historica M4-R10 (cuatro familias):

| Evaluacion | Selector congelado | Controles |
|---|---:|---|
| M4-R10, cuatro familias | 61/64 (95,31%) | Linea base y extremos aleatorios: 1/64 cada uno |

Reto IA-R2 (24 familias emparejadas, 48 rutas conjuntas):

| Condicion | Primera etapa /48 | Conjunto /48 | Tasa conjunta | Ambas ramas /24 | U /12 | W /12 | N /12 | X /12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Selector congelado completo | 41 | 39 | 81,25% | 19 | 12 | 12 | 7 | 8 |
| Solo L7 | 44 | 42 | 87,50% | 20 | 12 | 12 | 8 | 10 |
| Edicion rank-one | 45 | 45 | 93,75% | 22 | 12 | 12 | 12 | 9 |
| Direccion explicita en texto | 46 | 46 | 95,83% | 23 | 12 | 12 | 12 | 10 |
| Restaurado, direccion omitida | 2 | 0 | 0,00% | 0 | 0 | 0 | 0 | 0 |

Puertas preregistradas:

| Comprobacion | Requerido | Observado | Resultado |
|---|---:|---:|---|
| Exito conjunto | >= 40/48 | 39/48 | Fallo |
| Exito conjunto en cada contexto | >= 9/12 cada uno | U 12, W 12, N 7, X 8 | Fallo |
| Ambas ramas contrafactuales correctas | >= 18/24 | 19/24 | Paso |
| Ventaja conjunta sobre restaurado sin direccion | >= 16 rutas | 39 | Paso |
| Sondas B con direccion prevista | >= 40/48 | 43/48 | Paso |
| Ventaja en respuesta final sobre cada ruta fija | >= 12 rutas | 16 y 18 | Paso |
| Respuestas correctas de ruta opuesta | <= 8/48 | 1/48 | Paso |

Comparacion exploratoria prespecificada en N y X: selector congelado 15/24 frente a edicion rank-one 21/24 (diferencia de -25 puntos porcentuales; prueba exacta de sign-flip unilateral sobre 12 familias emparejadas, p = 1,00 en la direccion de ventaja del selector; no se cumplio ni el +10 pp ni p <= 0,05). Resultados por direccion fija: 23/48 en direccion 1 y 21/48 en direccion 4, reobtenidos al repuntuar las mismas sondas B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se distribuyen pesos ni se especifica configuracion de ejecucion.
- GPU recomendadas: no disponibles. La evidencia historica se ejecuto en un paquete CPU (`reproduce.zip`, bundle R10/R11).
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se publican endpoints de pesos ejecutables; el material distribuido es documentacion, auditorias y un paquete de reproduccion en CPU.
- Latencia y throughput: no disponibles. Unica cifra operativa registrada: 467 forwards de medicion en el archivo de ejecucion (240 cadenas, cinco condiciones, 48 sondas B).
- Complejidad del protocolo: 240 cadenas y cinco condiciones por ejecucion completa; el coste real depende de la base Qwen de 27B subyacente, no cuantificada en la documentacion.

## Comparativa con modelos similares

| Modelo / metodo | Parametros | Contexto | Resultado IA-R2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWC-Qwen-27B-OW-V4-RP (selector congelado completo) | No disponible (base Qwen 27B) | No disponible | 39/48 (81,25%) | No disponible | Solo documentacion y evidencia |
| IWC QWEN OW-V4, brazo L7-only | No disponible | No disponible | 42/48 (87,50%) | No disponible | Incluido en la misma documentacion |
| Comparador rank-one sin gradiente | Edicion en forma cerrada sobre la base | No disponible | 45/48 (93,75%) | No disponible | Metodo descrito; sin artefacto publico |
| Direccion explicita en texto | Prompt sobre base restaurada | No disponible | 46/48 (95,83%) | No disponible | Prompt, no modelo |
| Base Qwen de 27B (restaurada) | 27B segun denominacion | No disponible | 0/48 con direccion omitida | No disponible | No verificada de forma independiente |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos publicos estandar como MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- No es un modelo desplegable: el release es una research preview con documentacion y evidencia historica; no hay pesos ejecutables ni endpoints publicos.
- Resultado negativo en el reto independiente: 39/48 frente a 45/48 (rank-one) y 46/48 (texto); no se demuestra ventaja del selector completo.
- Fallo en dos de siete puertas preregistradas, incluido el umbral de exito conjunto (>= 40/48); la conjuncion requerida no se cumplio.
- Los nueve fallos conjuntos se concentran en los contextos N y X (instrucciones atipicas o suministradas por el auditor); el rendimiento no es uniforme entre tipos de contexto.
- El control restaurado sin direccion (0/48) no basta por si solo para atribuir beneficio al selector completo, ya que comparadores mas simples lo superan.
- La "independencia" del reto IA-R2 se refiere a la preparacion del challenge; ningun tercero reejecuto de forma independiente los extremos congelados.
- La licencia no esta indicada: no se puede asumir uso comercial ni redistribucion.
- Idiomas limitados a ingles y chino declarados; el contexto y el formato de pesos no estan documentados.
- Metrics con denominadores distintos (61/64 en M4-R10 y 39/48 en IA-R2) no son comparables como antes/despues.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al tratarse de una base Qwen sin ajuste documentado, no hay garantias de comportamiento seguro.
- La prueba estadistica exploratoria (p = 1,00) no establece equivalencia ni superioridad en sentido inverso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP
- Demo / experimento en Hugging Face Spaces: https://huggingface.co/spaces/oahosoh/iwc-qwen-27b-ow-v4-rp
- Paquete historico R10/R11 para CPU: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP/resolve/main/reproduce.zip
- Compromiso fijado del reto IA-R2: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V4-RP/blob/aa4a18391d518040a2604c9508bcc5634104ad49/audits/owv4-ia-r2-730cc7668fbf4b95/IA_R2_COMMITMENT.json
