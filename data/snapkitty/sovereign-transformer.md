# Snapkitty/sovereign-transformer

## Resumen

Sovereign Transformer es un artefacto publicado en Hugging Face por el usuario Snapkitty que, a pesar del nombre, no es un modelo de lenguaje neuronal con pesos entrenados, sino un motor de reglas para la clasificación de corpus y la validación de registros de entrenamiento. Según su model card, el sistema implementa una puerta de admisión en dos capas: una primera capa escrita en ensamblador x86-64 (denominada plasma gate) que valida campos básicos en unos cinco ciclos de CPU, y una segunda capa basada en reglas Datalog ejecutadas con Soufflé que aplica cinco comprobaciones de esquema, partición, integridad, protección ante términos maliciosos y peso.

El objetivo declarado es que ningún registro de corpus entre en un pipeline de entrenamiento sin pasar por un filtro determinista, sin Python, sin un LLM en el bucle de revisión y sin ramificaciones if/else en la lógica de clasificación. El resultado de cada registro se sella con una recepción WORM (write once read many) firmada con Ed25519 y encadenada con Blake3. La propuesta es relevante como pieza de infraestructura de gobernanza de datos, no como modelo generativo: no hay arquitectura transformer, ni parámetros, ni ventana de contexto, ni capacidades de generación.

La licencia se declara dual: Sovereign Source License v1.0 y Apache 2.0, con el archivo de licencia enlazado en el repositorio. El repositorio no presenta descargas ni likes y no declara pipeline ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de reglas en dos capas: ensamblador x86-64 (plasma gate) y Datalog (Soufflé) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Sovereign Source License v1.0 y Apache 2.0 (dual) |
| Formato de pesos | no disponible (no hay pesos; el artefacto es código y reglas) |

## Arquitectura y entrenamiento

El sistema no es un transformer ni un modelo de lenguaje. Su arquitectura es un pipeline determinista de validación compuesto por dos capas. La capa 1, `plasma_gate.asm`, opera íntegramente en registros, sin heap ni libc, y comprueba cinco condiciones: que el puntero de identificador sea no nulo y no vacío, que el puntero de SHA-256 sea no nulo, que la etiqueta de partición esté en el rango {0,1,2,3}, que el peso sea mayor que 0.0 y que sea menor o igual que 1.0. Devuelve códigos de retorno del 0 al 5 (PASS, NULL_ID, NULL_SHA, BAD_SPLIT, ZERO_WEIGHT, OVERFLOW).

La capa 2, `transformer.dl`, se ejecuta con el motor Datalog Soufflé y aplica cinco puertas: esquema completo (seis campos obligatorios: id, source_sha256, split, created_by, review_status y weight), partición válida (train, val, test, holdout), ausencia de inexactitud crítica en dominios como seguridad, criptografía y verificación formal, protección del término DAN ("Do Anything Now") y control de peso reforzado en la capa x86. El resultado más estricto prevalece en el orden rewrite_needed > rejected > approved. Los registros aprobados reciben una recepción WORM firmada con Ed25519 y encadenada con Blake3 antes de entrar en el pipeline de entrenamiento.

No se documenta ningún proceso de entrenamiento, dataset, RLHF ni DPO, porque el artefacto no se entrena. La model card indica explícitamente que la persona es un fixture de prueba y que el motor es matemática.

## Capacidades

- Validación determinista de registros de corpus mediante reglas Datalog ejecutadas con Soufflé.
- Comprobación de esquema con seis campos obligatorios por registro.
- Clasificación de particiones en train, val, test y holdout.
- Detección de inexactitudes críticas en dominios de seguridad, criptografía y verificación formal.
- Protección ante el término DAN, interpretado siempre como "Do Anything Now".
- Validación de rango de peso en coma flotante (0.0, 1.0] en la capa de ensamblador.
- Emisión de recepciones WORM firmadas con Ed25519 y encadenadas con Blake3.
- Códigos de retorno numéricos para diagnóstico de fallos en la puerta de plasma.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Gobernanza de corpus de entrenamiento: el motor se sitúa delante del pipeline de datos para rechazar registros incompletos o mal particionados antes de que consuman recursos de entrenamiento.
- Auditoría reproducible de datasets: la recepción WORM con firma Ed25519 y cadena Blake3 permite demostrar qué registros entraron, cuándo y con qué resultado, útil en revisiones regulatorias.
- Filtrado de contenido sensible en dominios críticos: las reglas de inexactitud en seguridad, criptografía y verificación formal bloquean registros que podrían introducir errores peligrosos en modelos posteriores.
- Control de calidad en pipelines de anotación: la validación de los seis campos obligatorios fuerza a que cada registro tenga procedencia, revisor y peso asignado antes de ser aceptado.
- Prevención de jailbreaks en datos de entrenamiento: la regla sobre DAN evita que términos de manipulación conocidos se cuelen en el corpus sin revisión.
- Integración en sistemas de gestión de datos con requisitos de determinismo: al no usar Python ni un LLM en el bucle, el resultado es reproducible bit a bit, adecuado para entornos con certificación.
- Puerta de admisión en plataformas de datasets: el código de retorno de cinco valores permite instrumentar métricas de rechazo por causa sin ambigüedad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara que la capa de ensamblador se ejecuta en aproximadamente cinco ciclos de CPU y que opera sin heap ni libc, pero no ofrece cifras de throughput, latencia agregada ni comparaciones con otros sistemas de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no es un modelo neuronal y no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU x86-64 convencional; la capa de plasma depende de la arquitectura x86-64.
- Opciones de despliegue: ejecución del binario de ensamblador junto con el motor Soufflé para las reglas Datalog; no se documentan contenedores, paquetes ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables.
- Latencia y throughput: la model card declara unos cinco ciclos de CPU para la puerta de plasma; no se ofrece latencia del motor Datalog ni throughput del pipeline completo.

## Comparativa con modelos similares

| Sistema | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign Transformer (Snapkitty) | Motor de reglas Datalog + ensamblador | no aplica | no aplica | SSL v1.0 y Apache 2.0 | Hugging Face, 0 descargas |
| Great Expectations | Validación de datos en Python | no aplica | no aplica | Apache 2.0 | Ampliamente adoptado |
| Soufflé (uso directo) | Motor Datalog | no aplica | no aplica | UPL 1.0 | Open source, mantenido |
| Open Policy Agent | Motor de políticas (Rego) | no aplica | no aplica | Apache 2.0 | Ampliamente adoptado |

La comparación se establece con herramientas de validación y políticas, no con modelos de lenguaje, porque el artefacto no compite en la categoría de modelos generativos. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El nombre "transformer" puede inducir a error: no es un modelo de lenguaje ni contiene pesos entrenados.
- No hay información sobre sesgos porque no hay modelo generativo, pero las reglas incorporan decisiones de política (por ejemplo, el tratamiento fijo de DAN) que pueden ser discutibles.
- El riesgo de alucinación no aplica al motor, aunque la clasificación depende de que las reglas Datalog estén correctamente especificadas; un error en las reglas produce falsos positivos o negativos sistemáticos.
- La licencia dual (Sovereign Source License v1.0 y Apache 2.0) debe revisarse antes de uso comercial; la SSL v1.0 no es una licencia de código abierto reconocida por la OSI y puede imponer restricciones adicionales.
- La capa de plasma está escrita para x86-64, lo que limita el despliegue en ARM u otras arquitecturas sin reescritura.
- No se declaran idiomas soportados ni pipeline, y el repositorio no tiene descargas ni likes, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan pruebas, cobertura de reglas ni casos límite del motor Datalog.
- La fecha de creación del repositorio (2026-09-03) y la de actualización (2026-10-07) deben verificarse en el contexto del proyecto antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/sovereign-transformer
- Licencia Sovereign Source License v1.0: https://huggingface.co/Snapkitty/sovereign-transformer/blob/main/LICENSE
- Licencia Apache 2.0 (referenciada en la model card): https://huggingface.co/Snapkitty/sovereign-transformer/blob/main/LICENSE-APACHE
- Motor Datalog Soufflé: no se proporciona enlace en la información disponible
- Documentación de Ed25519 y Blake3: no se proporciona enlace en la información disponible
