# neugi-com/smar-atom

## Resumen
SMAR Atom es un ajuste fino en Q5_K_M de llama.cpp sobre la base Qwen3.5-0.8B, publicado bajo el identificador `neugi-com/smar-atom` con un único fichero GGUF de 580,8 MB (580 781 920 bytes, SHA-256 `162449ac507387d38091f2e883059ca36b8aa6973950be82287aa366af938c56`). Está orientado a inferencia en CPU sin GPU y a documentos cortos de oficina en indonesio, con cambio de código hacia inglés.

El caso de uso declarado es asistencia local y offline dentro del arnés de agentes MotherShip, con aprobación humana para acciones que impliquen dinero o salidas del dispositivo. El propio autor exige un "publish gate" a cargo de Rangga Prayoga Hermawan; a fecha de la información disponible la model card se presenta como borrador listo para publicación, no como lanzamiento efectivo.

Es relevante como ejemplo de ficha que documenta tanto resultados favorables como fallos medidos, y porque publiga perfil de inferencia completo: 14,4 tok/s de decodificación y 67,1 tok/s de prompt en proxy de 2 hilos y contexto 1024, con pico de RSS de 748 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | basada en Qwen3.5-0.8B (transformer); detalles completos no disponibles |
| Parametros totales | clase sub-1B (cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 en el perfil medido; máximo oficial no disponible |
| Tipos de cuantizacion | Q5_K_M GGUF (fichero único de 580,8 MB) |
| Idiomas soportados | indonesio (principal) e inglés (cambio de código) |
| Licencia | other (propuesta Apache 2.0 para componentes NeuGI, pendiente de auditoría final; términos del modelo base incluidos en el paquete de publicación) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
SMAR Atom es un ajuste fino realizado por NeuGI sobre la arquitectura del modelo base Qwen3.5-0.8B, del que hereda la estructura transformer. No se detalla en la información disponible la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron mezclas de datos sintéticas o destilación. Sí se indica que el candidato corresponde a una versión "DPO v1 release candidate", por lo que el proceso incluiría optimización directa por preferencias, aunque no se publican hiperparámetros ni métricas de esa fase.

La innovación declarada no es arquitectónica sino de despliegue: un único GGUF cuantizado en Q5_K_M para CPU, verificable por SHA-256, pensado para ejecutarse en equipos de oficina sin GPU y dentro de un arnés con aprobación humana. La cuantización se evaluó en la puerta de publicación (3 de diciembre de 2026): BFCL v4 obtuvo 14,90 % con el candidato Q5_K_M frente a 14,68 % del BF16 fusionado, lo que indica que la cuantización no degradó de forma medible esa prueba concreta.

## Capacidades
- Generación de texto en indonesio, orientada a documentos breves de oficina (resúmenes, extracción, borradores).
- Resumen verificado en tareas de documentos de cooperativas: tres tiradas con salida idéntica y correcta de tres puntos.
- Extracción de información y apoyo a la redacción de borradores.
- Cambio de código indonesio-inglés: el autor lo declara como objetivo, pero no hay tabla de evaluación que lo respalde.
- Llamada a herramientas: capacidad limitada; BFCL v4 de 14,90 % en el candidato Q5_K_M.
- Orquestación de agentes dentro de MotherShip como "cerebro orquestador y redactor", no como agente autónomo.
- Ejecución offline en CPU con llama.cpp, validable por suma de comprobación.
- No se declaran capacidades de visión, audio, matemáticas avanzadas ni razonamiento extendido con etiquetas think.

## Casos de uso
- Resumen de documentos de cooperativa: el modelo genera tres puntos en indonesio sobre actas breves, con resultados idénticos en tres ejecuciones y un tiempo de pared mediano de 5,95 s (incluida la carga) en el proxy de CPU.
- Apoyo administrativo a pymes locales: redacción de borradores, extracción de campos de facturas y registros de existencias en equipos portátiles baratos sin GPU.
- Orquestador local con aprobación humana: MotherShip lo usa para enrutar tareas hacia herramientas mayores y solo permite acciones sobre dinero, publicación o irreversibles tras validación humana.
- Despliegue en oficinas de cooperativas y servicios públicos con datos sensibles: el modelo corre offline y sus ficheros se verifican por SHA-256 antes de ejecutarse, lo que encaja con requisitos de privacidad de nómina y contabilidad.
- Punto de partida para desarrolladores que quieran bifurcar y ajustar un modelo local para escuelas, clínicas y oficinas de aldea.
- Asistencia con acceso por voz: el emparejamiento previsto con SWARAI apunta a interfaces habladas en indonesio informal; el modelo en sí solo procesa texto.
- Laboratorio de evaluación reproducible en CPU: su perfil medido (2 hilos, contexto 1024, temperatura 0) sirve para comparar cuantizaciones y rendimiento en hardware muy modesto.

## Benchmarks y rendimiento

| Prueba | Configuración | Resultado | Referencia |
|---|---|---|---|
| BFCL v4 | Q5_K_M | 14,90 % | 14,68 % BF16 fusionado |
| Resumen de documento indonesio | 3 tiradas, temp 0 | 3/3 con tres puntos correctos | salida idéntica entre tiradas |
| Redacción de carta formal | mismo banco | respaldo corto, sin remitente, destinatario, fecha ni estructura | puntuación FAIL en el banco público EVAL-ID |
| Decodificación | proxy CPU de 2 hilos, contexto 1024, temperatura 0 | 14,4 tok/s mediana (tarea de resumen); 13,0 tok/s en la tarea de carta | tiempo de pared mediana: 5,95 s resumen y 4,68 s carta, incluida la carga |
| Prompt | mismo perfil | 67,1 tok/s mediana; 71,3 tok/s en la tarea de carta | — |
| Memoria | mismo perfil | pico de RSS de 748 MB; 746 MB en la tarea de carta | — |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. El autor advierte que las cifras anteriores proceden de un perfil proxy con `taskset` de 2 CPU, no de hardware real y no son una promesa para cualquier dispositivo.

## Requisitos de hardware
- VRAM: no aplica, es una ficha orientada a CPU. En memoria del sistema, pico de RSS medido de 748 MB en el perfil proxy.
- GPU recomendadas: no se especifican; el diseño es exclusivamente CPU y no requiere GPU.
- Equipos aptos: portátiles baratos y ordenadores de oficina con 2 hilos de CPU disponibles; la validación física en dispositivos económicos está pendiente y es un hito financiado.
- Opciones de despliegue: cualquier compilación de llama.cpp que lea GGUF Q5_K_M; ejemplo del autor: `llama-cli -m smar-atom-q5_k_m.gguf -t 2 -c 1024 --temp 0`.
- Latencia y throughput: 14,4 tok/s de decodificación y 67,1 tok/s de prompt en mediana de tres tiradas, con tiempo de pared mediano de 5,95 s y 4,68 s incluida la carga del modelo.
- Verificación previa: el SHA-256 del GGUF debe coincidir con el valor publicado antes de usarlo con datos de nómina o contabilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMAR Atom (Q5_K_M) | clase sub-1B, base Qwen3.5-0.8B | 1024 en perfil medido; máximo no disponible | BFCL v4 14,90 %; 14,4 tok/s decodificación en proxy CPU | other (propuesta Apache 2.0 NeuGI, pendiente de auditoría) | borrador, supeditado a puerta de publicación |
| SMAR Zero | 8B | no disponible | no disponible | Apache 2.0 | público en `neugi-com/smar-zero` |
| Proxy Qwen3-0.6B (evidencia retirada) | clase sub-1B | no disponible | cifras retiradas el 30 de diciembre de 2026 | no especificada | no especificada |

No se dispone en la información proporcionada de comparativas con otros modelos sub-1B cuantizados de la misma categoría. El autor descarta explícitamente que SMAR Atom sea SMAR Zero o un modelo genérico renombrado.

## Limitaciones y advertencias
- Estado de publicación: el artefacto no está publicado todavía; la model card lo describe como candidato sujeto a una puerta de publicación controlada por Rangga Prayoga Hermawan. No existe enlace de descarga hasta que esa puerta se apruebe.
- Llamada a herramientas: BFCL v4 de 14,90 % es un valor bajo; el uso como agente autónomo con acceso a dinero o acciones irreversibles está fuera de alcance y requiere aprobación humana.
- Redacción formal: la redacción de cartas formales falla de forma consistente en el banco de pruebas (tarea semilla marcada como FAIL en `../eval/EVAL-ID.md`), con salidas sin remitente, destinatario, fecha ni estructura.
- Contexto: el perfil medido se limita a 1024 tokens; no está soportado el análisis de documentos largos en ese perfil y no consta un máximo oficial distinto.
- Aritmética y precisión: al ser un modelo sub-1B, cualquier cálculo que afecte a dinero debe comprobarse antes de ejecutar acciones; el autor no reclama fiabilidad aritmética.
- Idioma y cambio de código: no hay tabla de evaluación para indonesio informal ni para el cambio de código; el autor advierte que no se reclama calidad de "Jaksel" ni de cambio de código hasta que exista esa evaluación.
- Licencia: aparece como "other"; se propone Apache 2.0 para los componentes NeuGI, pero la auditoría final está pendiente y los términos del modelo base deben consultarse en el paquete de publicación, sin agruparse de forma silenciosa.
- Datos de rendimiento: las cifras de velocidad proceden de un proxy restringido con 2 hilos y contexto 1024, no de un móvil físico ni de un emulador; no se garantizan en otro hardware.
- Alcance fuera de uso: no debe emplearse para decisiones autónomas financieras, legales, médicas ni fiscales, ni para enviar datos privados fuera del dispositivo.
- Tracción: no se declara ningún piloto, ingreso ni usuario; la distribución se realiza a través de neugi.com y Gumroad y la tracción está pendiente de los hitos financiados.

## Enlaces
- Hugging Face: https://huggingface.co/neugi-com/smar-atom
- Modelo base: Qwen3.5-0.8B (no se ha proporcionado enlace directo en la información disponible)
- Modelo relacionado público: `neugi-com/smar-zero` (Apache 2.0, checkpoint de investigación de 8B)
- Banco de evaluación público en indonesio: `../eval/EVAL-ID.md` (ruta relativa citada en la model card; sin URL directa disponible)
- Distribución: neugi.com y Gumroad (sin URL concreta en la información disponible)
- No se han proporcionado enlaces a papers, blogs, repositorios de código o demos adicionales.
