# Thox-ai/ThoxPICO

## Resumen

ThoxPICO es un adaptador LoRA sobre el modelo base google/medgemma-2-E4B-it, publicado por Thox-ai como vista previa de investigacion. Su tarea es concreta: a partir de un fragmento de estudio, extrae un registro PICO (poblacion, intervencion, comparador y resultado), donde cada campo debe ser una frase literal del texto fuente o quedar vacio. No es un modelo de proposito general, sino un extractor estructurado orientado a sintesis de evidencia.

La relevancia practica esta en la regla de frase: el runner aplica una restriccion durante la generacion que obliga a copiar solo fragmentos presentes en la fuente, lo que reduce las invenciones. Segun la model card, la build run 5 (29 de diciembre de 2026) supero las seis puertas fijadas antes de escribir el conjunto de evaluacion, con 160/160 registros validos y 120/160 exactos sobre 160 extractos sinteticos.

Los pesos se distribuyen como archivo LiteRT-LM de 6,84 GB en el repo hermano Thox-ai/ThoxPICO-LiteRT-LM, con descarga condicionada a la aceptacion de los terminos Health AI Developer Foundations. Existe ademas una version GGUF de 8 bits para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre google/medgemma-2-E4B-it (transformer); inferencia con LiteRT-LM |
| Parametros totales | No disponible (hereda los del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo; version Ollama en GGUF de 8 bits; archivo LiteRT-LM de 6,84 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | Health AI Developer Foundations (health-ai-developer-foundations) |
| Formato de pesos | LiteRT-LM (.litertlm) y GGUF (version 8 bits para Ollama) |

## Arquitectura y entrenamiento

ThoxPICO es un adaptador LoRA (Low-Rank Adaptation, arxiv:2106.09685) montado sobre google/medgemma-2-E4B-it, un modelo de la familia MedGemma 2 de Google orientado a dominios medicos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La unica indicacion sobre el proceso es que la diferencia entre la run 3 y la run 5 del producto reside en la regla de frase aplicada en tiempo de generacion: el modelo solo puede escribir frases que aparezcan en el texto fuente, nunca tokens libres fuera del extracto.

La evaluacion se realizo sobre 160 extractos sinteticos nuevos, doblemente etiquetados por un equipo que no habia visto resultados previos y congelados antes de puntuar. La comparativa entre builds muestra el efecto combinado del adaptador y la regla de frase: el modelo base publico obtiene 0/160 registros validos (envuelve la respuesta en un bloque Markdown que rompe la comprobacion estricta), el adaptador sin regla obtiene 116/160 exactos y la build run 5 con regla llega a 120/160. Las seis puertas de calidad fueron definidas antes de escribir el conjunto de prueba.

## Capacidades

- Extraccion estructurada de campos PICO (poblacion, intervencion, comparador, resultado) desde textos de estudios.
- Salida en formato de registro validable con comprobaciones de formato (valid records).
- Restriccion de frase activa: cada campo es una frase literal del extracto o queda vacio.
- Manejo de campos vacios, dejando en blanco los que no aparecen en la fuente en lugar de rellenarlos.
- Generacion de texto con el modelo base subyacente, heredando las capacidades de MedGemma 2 E4B.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Soporte multilingue: solo ingles.

## Casos de uso

- Sistematizacion de revisiones sistematicas: dado un extracto de articulo, producir un borrador de registro PICO para que un revisor lo verifique antes de incorporarlo a una tabla de evidencia. La regla de frase reduce el riesgo de que el modelo invente la intervencion o la poblacion.
- Triaje para cribado de literatura: procesar extractos de resumenes de estudios candidatos y extraer PICO como paso previo a la seleccion por criterios de inclusion.
- Alimentacion de bases de datos de evidencia: generar registros con estructura uniforme que luego entran en un pipeline de control de calidad, aprovechando la tasa de 160/160 registros validos.
- Validacion cruzada con revisores humanos: la marca de discrepancia en campos inventados o vacios guia la cola de revision, ya que la card documenta una tasa de 3,8% de invenciones y 1,6% de campos olvidados.
- Educacion y formacion en lectura critica: un alumno ve un borrador PICO generado y discute por que un campo quedo vacio o mal asignado.
- Protoitos de investigacion en dispositivos THOX: la model card indica que la intencion es ejecutar en las placas ThoxMD (16 GB) y ThoxPhD (32 GB), aunque no se han medido todavia latencias ni memoria en ellas.
- Ejercicio sin descarga: la web thox.ai/thoxmd#evidence-review permite practicar la revision humana con un estudio ficticio y una clave de respuestas fija.

## Benchmarks y rendimiento

Evaluacion independiente del archivo LiteRT-LM sobre 160 extractos sinteticos, puntuada una sola vez:

| Metrica | Run 3 | ThoxPICO run 5 |
|---|---|---|
| Registros validos | 95,6% | 100,0% |
| Registros exactos (cuatro campos correctos) | 34,4% | 75,0% |
| Campos rellenos exactos | 71,2% | 91,7% |
| Campos inventados sobre los que debian estar vacios | 12,8% | 3,8% |
| Campos olvidados sobre los que debian estar rellenos | 3,0% | 1,6% |

| Build | Valid records | Exact records | Exact filled fields | Invented | Missed |
|---|---:|---:|---:|---:|---:|
| ThoxPICO run 5 | 160/160 | 120/160 | 465/507 | 5/133 | 8/507 |
| Mismo archivo sin regla de frase | 153/160 | 119/160 | 447/507 | 5/133 | 8/507 |
| Adaptador sin convertir, sin regla | 151/160 | 116/160 | 440/507 | 6/133 | 8/507 |
| Build run 3 | 153/160 | 55/160 | 361/507 | 17/133 | 15/507 |
| Modelo base publico | 0/160 | 20/160 (con un bloque Markdown eliminado) | 345/507 (con un bloque eliminado) | no comparable | no comparable |

Puertas fijadas antes del conjunto de prueba: validos al menos 98% (PASS, 160/160), al menos al nivel del adaptador sin convertir (PASS, 120 vs 116), por encima del base publico (PASS, 120 vs 20), inventados como maximo 5% (PASS, 5/133 = 3,8%, un punto por debajo del limite), olvidados como maximo 3% (PASS, 8/507 = 1,6%), al menos al nivel de la run 3 (PASS, 120 vs 55).

No hay datos de MMLU, HumanEval, GSM8K ni benchmarks generales en la informacion disponible. Los resultados de la tabla corresponden al archivo LiteRT-LM, no a la version Ollama.

## Requisitos de hardware

- VRAM estimada: no disponible directamente. El archivo LiteRT-LM ocupa 6,84 GB. La version GGUF de 8 bits para Ollama se desprende del tamano del modelo base.
- GPU recomendadas: no disponibles en la model card. El runtime LiteRT-LM esta disenado para CPU.
- Encaje en GPU de consumo: no confirmado. El repo no publica requisitos de memoria ni pruebas en GPU.
- Dispositivos objetivo: ThoxMD (16 GB) y ThoxPhD (32 GB), aunque la card indica explicitamente que no se ha medido nada en esas placas.
- Opciones de despliegue: LiteRT-LM via litert-lm-api==0.20.1 y script thoxpico.py; Ollama con "ollama pull Thox-ai/thoxpico" y el script thoxpico_ollama.py.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card solo compara builds internas de ThoxPICO y el modelo base publico, no modelos alternativos de terceros. Los datos disponibles son los del modelo base google/medgemma-2-E4B-it, que sobre los mismos 160 extractos obtiene 0/160 registros validos y 20/160 exactos.

| Build | Parametros | Registros exactos (160) | Contexto | Licencia |
|---|---:|---:|---|---|
| ThoxPICO run 5 | No disponible (base E4B) | 120/160 | No disponible | HAI-DEF |
| Adaptador sin convertir, sin regla | No disponible | 116/160 | No disponible | HAI-DEF |
| MedGemma 2 E4B base publico | 4B efectivos (Etiqueta E4B) | 20/160 | No disponible | HAI-DEF |

No hay otras alternativas de extraccion PICO evaluadas en la informacion disponible.

## Limitaciones y advertencias

- Uno de cada cuatro registros (40 de 160) contiene al menos un error; los errores se concentran en intervencion (19), comparador (15) y poblacion (12), con solo 1 en resultado.
- La puerta de campos inventados se supero por un solo punto (5/133 frente al limite de 26). El intervalo de confianza al 95% va de 1,6% a 8,5%, por lo que la tasa real puede estar por encima del 5%.
- La regla de frase garantiza la forma, no el juicio: una frase puede ser literal del texto y estar colocada en el campo equivocado.
- El adaptador sin convertir se puntuo sin la regla de frase, lo que hace que esa puerta sea mas facil de lo que aparenta.
- Todo el texto de prueba es sintetico; ningun clinico ni estadistico ha revisado los datos, las reglas ni los limites.
- No hay mediciones de velocidad, memoria ni temperatura en las placas ThoxMD ni ThoxPhD.
- Uso restringido: los terminos HAI-DEF condicionan la descarga y el uso. Revisar las condiciones antes de integrar en produccion.
- Uso con datos de pacientes no permitido: la card indica usar solo texto publicado o sintetico, nunca datos de pacientes.
- El modelo solo trabaja en ingles.
- El modelo base publico envuelve las respuestas en bloques Markdown, lo que invalida el registro bajo la comprobacion estricta; esta es una diferencia de formato, no de calidad de extraccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxPICO
- Repositorio del archivo LiteRT-LM y runner: https://huggingface.co/Thox-ai/ThoxPICO-LiteRT-LM
- Version Ollama: https://huggingface.co/Thox-ai/thoxpico (pull "Thox-ai/thoxpico")
- Script para Ollama: https://huggingface.co/Thox-ai/ThoxPICO/resolve/main/thoxpico_ollama.py
- Ejercicio en navegador: https://www.thox.ai/thoxmd#evidence-review
- Papel de LoRA: https://arxiv.org/abs/2106.09685
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Resultados agregados (CSV): https://huggingface.co/Thox-ai/ThoxPICO/resolve/main/assets/aggregate-results.csv
- Version Ollama y resultados: https://huggingface.co/Thox-ai/ThoxPICO/resolve/main/OLLAMA-PREVIEW.md
