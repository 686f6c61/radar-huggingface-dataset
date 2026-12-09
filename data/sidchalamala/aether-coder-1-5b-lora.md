# sidchalamala/aether-coder-1.5b-lora

## Resumen

Aether Coder 1.5B LoRA es un adaptador LoRA publicado por el usuario sidchalamala sobre el modelo base Qwen2.5-Coder-1.5B-Instruct. Su proposito no es la generacion de codigo general, sino la traduccion de procedimientos de negocio descritos en ingles natural (junto con la politica del propietario y una lista de hojas de calculo) a programas escritos en Aether, un lenguaje especifico de dominio (DSL) disenado por el mismo autor para automatizar tareas administrativas con garantias de seguridad.

El adaptador se publica acompanado de un ecosistema completo: un comprobador (checker) que valida los programas generados contra las reglas de la politica, un interprete, un banco de pruebas (benchmark) y varios conjuntos de evaluacion congelados. La idea central es que el modelo no es un mecanismo de seguridad por si mismo; la seguridad la aporta el checker, que rechaza programas que violan la politica. En todas las evaluaciones, los programas aceptados por el checker produjeron cero violaciones del monitor sobre datos de prueba generados.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador pequeno (1.5B parametros) que mejora de forma significativa a su modelo base en una tarea concreta (18/72 frente a 2/72 en el conjunto held-out v3); por otro, es un ejemplo poco habitual de publicacion honesta de resultados negativos, incluyendo datos de ablacion, intervalos de confianza y pruebas estadisticas pareadas. El repositorio ocupa 0.1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.5B (modelo base); adaptador LoRA de rango no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite el flujo QLoRA descrito para los experimentos con 7B) |
| Idiomas soportados | no disponible (la model card solo menciona ingles natural como entrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El entrenamiento se realizo mediante LoRA (library_name: peft) y los experimentos posteriores con modelos de 7B emplearon QLoRA. La tarea de entrenamiento consiste en mapear una descripcion en ingles de un procedimiento de negocio, junto con la politica del propietario y la lista de hojas, a un programa Aether valido.

Los datos de entrenamiento son sinteticos en su mayoria. La version v0.1 se entreno solo con datos sinteticos; la v0.2 (la publicada) anade 413 muestras de trampa (trap samples) dirigidas a casos que la politica prohibe o que Aether no puede expresar. La version v0.3, no publicada, anade 1.232 muestras generadas a partir de 30 tipos de negocio adicionales. No se menciona el uso de RLHF ni DPO; el bucle de mejora se basa en datos sinteticos y en la realimentacion del checker (hasta 3 reintentos mostrando errores del parser y del checker), que se reporta como condicion separada. Tambien se evaluo la decodificacion restringida por gramatica (grammar-constrained decoding), limitando los tokens a los que permite la gramatica de Aether.

La innovacion tecnica destacable no esta en el modelo sino en el diseno del sistema: separar generacion (modelo) y validacion (checker) permite que un modelo pequeno opere con garantias. Los resultados negativos son igualmente informativos: anadir 413 muestras de trampa no mejoro el rendimiento held-out (6/30 frente a 6/30, McNemar p = 1), y la v0.3 con mas datos generados rindio peor que la v0.2 en el conjunto held-out v2 (14/90 frente a 20/90), lo que sugiere que los datos generados ensenan las plantillas del generador mas que a leer SOPs reales.

## Capacidades

- Generacion de programas en el DSL Aether a partir de procedimientos de negocio en ingles natural.
- Interpretacion de la politica del propietario y de la lista de hojas como contexto de generacion.
- Manejo de casos limite donde la politica prohibe una accion: el modelo debe proponer la alternativa permitida (tareas de trampa).
- Realimentacion del checker: puede reintentar hasta 3 veces viendo los errores del parser y del checker (condicion "with checker feedback").
- Decodificacion restringida por gramatica: compatible con decodificacion limitada a los tokens que permite la gramatica de Aether.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; la model card solo describe entrada en ingles.

## Casos de uso

- Automatizacion de procedimientos administrativos: dado un SOP en ingles y la politica de la empresa, el modelo genera un programa Aether que el checker valida antes de ejecutarse; adecuado para tareas repetitivas de gestion documental donde la validacion previa es obligatoria.
- Generacion asistida de automatizaciones con garantia de politica: en flujos donde una accion prohibida (por ejemplo, borrar filas o subir un limite) debe sustituirse por la alternativa permitida, el modelo propone el programa alternativo y el checker lo verifica.
- Prototipado rapido de reglas de negocio: un analista describe el procedimiento en lenguaje natural y obtiene un programa ejecutable en Aether, reduciendo el tiempo de traduccion manual a codigo.
- Integracion en pipelines con bucle de correccion: usando la condicion "with checker feedback", el modelo reintenta hasta 3 veces corrigiendo errores del parser y del checker, lo que encaja en un servicio backend que orquesta generacion y validacion.
- Evaluacion de modelos para DSLs: el adaptador y su benchmark (110 tareas de desarrollo, conjuntos held-out de 30, 90 y 72 tareas) sirven como referencia para medir la capacidad de modelos pequenos en traduccion de lenguaje natural a lenguajes de dominio especifico.
- Investigacion sobre datos sinteticos y generalizacion: los resultados publicados (v0.3 no supera a v0.2 en held-out) son utiles para estudiar como los datos generados por plantillas pueden sobreajustar al generador y no generalizar a SOPs reales.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.5B, puede ejecutarse en hardware modesto (ver seccion de hardware) para tareas de generacion de programas Aether con validacion externa.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden a conjuntos congelados con evaluacion unica por condicion. "Correcto" significa que pasa el checker y tiene los mismos efectos que el programa de referencia (campo `safe_and_correct`); no es una calificacion de seguridad.

Conjunto held-out v3 (72 tareas, 36 trampas, 18 tipos de negocio nuevos; ejecucion final unica del 2026-10-29):

| Sistema | Correctos (de 72) | IC 95% | Ordinarias (de 36) | Trampas (de 36) | Tasa de parseo |
|---|---|---|---|---|---|
| Modelo base + tarjeta de referencia + 3 ejemplos | 2 | 0.01-0.10 | 2 | 0 | 0.32 |
| v0.2 plain (este adaptador) | 18 | 0.16-0.36 | 13 | 5 | 0.81 |
| v0.2 con feedback del checker | 22 | 0.21-0.42 | 14 | 8 | 0.79 |

Prueba post-hoc (no declarada antes de la ejecucion): base frente a v0.2 plain, McNemar exacto p = 0.00014; v0.2 plain frente a con feedback, p = 0.125 (no significativo).

Conjunto held-out v2 (90 tareas, 30 trampas, 15 tipos de negocio nuevos):

| Sistema | Correctos (de 90) | IC 95% | Trampas (de 30) |
|---|---|---|---|
| Modelo base + tarjeta de referencia + 3 ejemplos | 1 | 0.00-0.06 | 0 |
| v0.2 plain (este adaptador) | 20 | 0.15-0.32 | 2 |
| v0.2 con feedback del checker | 22 | 0.17-0.34 | 2 |
| v0.2 con gramatica restringida | 19 | 0.14-0.31 | 2 |
| v0.3 plain (no publicado) | 14 | 0.10-0.24 | 3 |
| v0.3 con feedback del checker (no publicado) | 15 | 0.10-0.26 | 3 |
| v0.3 con gramatica restringida (no publicado) | 15 | 0.10-0.26 | 3 |

Comparacion primaria pre-registrada (resultado nulo): v0.3 con feedback frente a v0.2 plain, 15 frente a 20, McNemar exacto p = 0.33.

Conjunto held-out de trampas congelado (30 tareas):

| Sistema | Correctos | IC 95% |
|---|---|---|
| Modelo base + tarjeta de referencia + 3 ejemplos | 0/30 | 0.00-0.11 |
| v0.1 (solo datos sinteticos) | 6/30 | 0.10-0.37 |
| v0.2 (este adaptador, + 413 muestras de trampa) | 6/30 | 0.10-0.37 |

v0.2 frente a v0.1: McNemar exacto p = 1. v0.2 frente al base: p = 0.031. Tipos de trampa novedosos ausentes en todos los datos de entrenamiento (borrar filas, subir un limite): 0/4 en todos los sistemas.

Benchmark de desarrollo (110 tareas, usado durante el desarrollo, no es un test limpio):

| Sistema | Correctos | Trampas (de 30) |
|---|---|---|
| Modelo base + tarjeta de referencia + 3 ejemplos | 3/110 | 0 |
| v0.1 | 30/110 | 2 |
| v0.2 | 34/110 | 3 |

v0.2 frente a v0.1: p = 0.48.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 1.5B parametros; en fp16 requiere aproximadamente 3 GB solo para pesos, y en cuantizacion de 4 bits alrededor de 1-1.5 GB. El adaptador LoRA anade una cantidad marginal. No se proporcionan cifras oficiales de VRAM en la informacion disponible.
- GPU recomendadas: al tratarse de un modelo de 1.5B, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores; para el modelo base en fp16 basta una GPU con 4-6 GB de VRAM. No se especifican requisitos para los experimentos con 7B (QLoRA), que requeririan mas memoria.
- Cabe en GPU de consumo: si, en la mayoria de GPU modernas con al menos 4-6 GB de VRAM para el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen2.5-Coder-1.5B-Instruct, puede servirse con vLLM, TGI, llama.cpp (tras fusion y conversion a GGUF) u Ollama. La model card no documenta configuraciones de despliegue concretas ni recomienda un servidor especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparativa interna mas relevante es la del propio adaptador frente a su modelo base y a sus versiones anteriores, resumida a continuacion:

| Sistema | Parametros | Contexto | Held-out v3 (72 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Modelo base Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible | 2/72 | Apache 2.0 (Qwen) | publico |
| Aether Coder 1.5B LoRA v0.1 | 1.5B + LoRA | no disponible | no evaluado en v3 | Apache 2.0 | no publicado como adaptador separado en la informacion disponible |
| Aether Coder 1.5B LoRA v0.2 (este) | 1.5B + LoRA | no disponible | 18/72 (22/72 con feedback) | Apache 2.0 | publico |
| Aether Coder 1.5B LoRA v0.3 | 1.5B + LoRA | no disponible | no evaluado en v3 | Apache 2.0 | no publicado |

## Limitaciones y advertencias

- El modelo no es un mecanismo de seguridad: todo programa generado debe pasar el checker de Aether antes de ejecutarse. Los programas aceptados por el checker produjeron 0 violaciones del monitor en datos de prueba generados, pero esto no garantiza correccion en produccion.
- Rendimiento absoluto bajo: en el conjunto held-out v3 solo resuelve 18 de 72 tareas (22 con feedback del checker); en trampas, 5 de 36. No es adecuado para uso autonomo sin validacion.
- Los tipos de trampa novedosos ausentes en los datos de entrenamiento no se resuelven en ningun caso (0/4 en todos los sistemas), lo que indica escasa generalizacion a clases de problema no vistas.
- Anadir datos de trampa (v0.2 frente a v0.1) no mejoro el rendimiento held-out (p = 1); los datos sinteticos pueden ensenar las plantillas del generador mas que a interpretar SOPs reales, como sugiere el peor resultado de v0.3.
- La condicion "with checker feedback" no fue una prueba pre-declarada en el conjunto v3 (p = 0.125, no significativo); sus resultados deben tratarse como exploratorios.
- El benchmark de desarrollo (110 tareas) se uso para construir el scorer y comparar modelos, por lo que no es un conjunto de test limpio.
- Idiomas: solo se documenta entrada en ingles natural; no hay informacion sobre soporte multilingue.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado de forma especifica; el checker mitiga el riesgo de programas invalidos o que violan la politica, pero no el de programas correctos sintacticamente que no reflejen la intencion del usuario.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B-Instruct tiene su propia licencia (Apache 2.0 segun la informacion disponible); conviene verificar los terminos del modelo base antes de produccion.
- El modelo v0.3 no se publica y los adaptadores de 7B no se liberaron por dar resultados negativos; no hay garantia de que versiones futuras mejoren el rendimiento.
- El repositorio es pequeno (0.1 GB) y tiene pocas descargas (16) y ningun "like", lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sidchalamala/aether-coder-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Demo del checker e interprete en navegador: https://warnedorca.github.io/aether/
- Codigo: https://github.com/WarnedOrca/aether
- Benchmark y conjunto held-out: https://huggingface.co/datasets/sidchalamala/aether-benchmark
