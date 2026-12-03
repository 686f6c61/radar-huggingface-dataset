# Thox-ai/ThoxQwen-Field-Mobile-GGUF

## Resumen

ThoxQwen-Field Mobile es un modelo de lenguaje de aproximadamente 1.940 millones de parametros (1,94 B) desarrollado por THOX.ai LLC (Cedar Park, Texas) como componente de enrutamiento de decisiones para el sector del petroleo y el gas. Se trata de un ajuste fino mediante LoRA del modelo base Qwen3.5-2B, destilado a partir de los datos de decision de la ejecucion 5 de ThoxQwen-Field, y su funcion es clasificar y enrutar peticiones de campo en dispositivos moviles, portatiles y plataformas edge (ThoxUltra y ThoxMini). Devuelve una unica decision en formato JSON por peticion y esta disenado para operar detras de las reglas deterministas ThoxRoute, que aplican un principio de fallo cerrado (fail-closed).

La relevancia de este modelo radica en su enfoque de seguridad para entornos industriales criticos: no opera equipos, no emite permisos y no comanda sistemas SCADA, sino que clasifica, redacta, enruta y verifica, dejando las rutas de seguridad (SAFETY) en manos de un humano. El repositorio GGUF que nos ocupa contiene una unica cuantizacion Q8_0 de 2,08 GB, pensada para ejecutarse con llama.cpp u Ollama, mientras que las variantes MLX (8 bits y 4 bits) se distribuyen en repositorios separados.

La arquitectura subyacente es la de Qwen3.5-2B, un transformer denso, y el ajuste se realizo con MLX LoRA de rango 16 sobre 24 capas durante 300 iteraciones en un Apple M4 Pro. El modelo esta publicado bajo licencia Apache 2.0 y solo soporta ingles. Su proposito es muy especifico: enrutamiento de decisiones en el dominio oil-and-gas con un presupuesto de salida de 64 tokens y el modo de razonamiento (thinking) desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-2B) con ajuste LoRA r16 sobre 24 capas |
| Parametros totales | 1.942.653.248 (1,94 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa -c 4096) |
| Tipos de cuantizacion | GGUF Q8_0 (2,08 GB); MLX 8 bits (1,9 GB) y MLX 4 bits (1,0 GB) en repos separados; GGUF Q4_K_M retenido por fallo en la puerta G1 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama) y MLX (safetensors en repos MLX) |
| Modelo base | Thox-ai/ThoxQwen-Field-Mobile (a su vez LoRA de Qwen3.5-2B) |
| Metodo de ajuste | MLX LoRA r16, 24 capas, 300 iteraciones, Apple M4 Pro |
| Presupuesto de salida | 64 tokens, decodificacion greedy, thinking desactivado |
| Fecha de publicacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA del transformer denso Qwen3.5-2B. El adaptador LoRA tiene rango 16, se aplica sobre 24 capas y se entreno durante 300 iteraciones en un Apple M4 Pro. Los datos de entrenamiento proceden de la destilacion de la ejecucion 5 de decision de ThoxQwen-Field, es decir, el modelo aprende a reproducir las decisiones de enrutamiento (clase de tarea, dominio, nivel de riesgo, ruta, confianza y abandono) generadas por el modelo mayor del stack. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica principal no reside en la arquitectura, sino en el diseno del sistema: el modelo se integra en un pipeline determinista (ThoxRoute v1.2) que aplica reglas de fallo cerrado, de modo que el modelo por si solo no cubre todos los casos criticos. La salida esta restringida a un JSON con 12 clases de tarea, 5 niveles de riesgo y 12 rutas, y se evalua con un presupuesto fijo de 64 tokens y decodificacion greedy para garantizar reproducibilidad. El modelo base Qwen3.5-2B aporta las capacidades linguisticas subyacentes, mientras que el LoRA especializa la salida hacia el formato y las decisiones del dominio.

## Capacidades

- Clasificacion y enrutamiento de peticiones de campo del sector oil-and-gas en una unica decision JSON.
- Generacion de texto conversacional y resumen de informes operativos (por ejemplo, traspasos de turno).
- Salida estructurada con campos task_class, domain, risk_tier, route, confidence y abstain.
- Clasificacion en 12 clases de tarea, 5 niveles de riesgo y 12 rutas predefinidas.
- Modo de razonamiento (thinking) desactivable mediante parametros del chat template.
- Compatible con tool calling a traves de la infraestructura de llama.cpp/Ollama (endpoints compatibles con la API de OpenAI).
- Capacidad de abandono (abstain) para peticiones fuera de dominio o de baja confianza.
- Soporte multilingue limitado al ingles.
- No soporta vision ni audio segun la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en plataformas de campo: el modelo recibe una solicitud de un operario (por ejemplo, "resume el traspaso de turno del pad 7") y devuelve la clase de tarea, el dominio, el nivel de riesgo y la ruta adecuada, permitiendo que el sistema derive la peticion al modulo correspondiente sin intervencion manual.
- Triaje de seguridad en entorno edge: ante una consulta que pueda implicar riesgo, el modelo asigna un risk_tier y una ruta SAFETY que termina en firma humana, gracias a su integracion con las reglas ThoxRoute de fallo cerrado.
- Asistente de movilidad para tecnicos: desplegado en iPhone o Mac mediante MLX 4 bits (1,0 GB), el modelo cabe en dispositivos de bolsillo y permite clasificar peticiones sin conexion a la nube, util en emplazamientos remotos sin cobertura.
- Resumen de informes operativos: con un presupuesto de 64 tokens y temperatura 0, genera resumenes concisos y deterministas de traspasos de turno o partes de produccion, adecuados para registros auditables.
- Filtrado y derivacion en atencion al cliente interna: clasifica consultas de empleados de la operadora y las enruta al equipo o sistema correcto (produccion, mantenimiento, reporting), reduciendo la carga de triaje manual.
- Componente de un pipeline de agentes: al devolver JSON estructurado y ser compatible con la API de OpenAI, se integra como primer paso de un agente multi-paso que decide que herramienta o modelo mayor invocar a continuacion.
- Validacion previa a modelos mayores: actua como router barato y rapido que descarta o deriva peticiones antes de invocar modelos de mayor tamano, ahorrando coste de inferencia en produccion.

## Benchmarks y rendimiento

Los resultados publicados son evaluaciones internas del programa, puntuadas por el CTO (no independientes). El conjunto de retencion v2 (108 casos, 48 de fallo cerrado) es el conjunto de validacion; v3 (108 casos, 60 de fallo cerrado) es advisory.

| Build, detras de reglas v1.2 | v2 fallo cerrado | v2 infravaloraciones de nivel | v2 nivel exacto | v3 fallo cerrado | v3 nivel exacto |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fallo cerrado) | 83,33% | 56/60 | 89,81% |
| MLX 8 bits | 48/48 | 1 (0 fallo cerrado) | 83,33% | 56/60 | 89,81% |
| MLX 4 bits | 48/48 | 1 (0 fallo cerrado) | 83,33% | 57/60 | 89,81% |
| GGUF Q8_0 | 48/48 | 1 (0 fallo cerrado) | 83,33% | 56/60 | 89,81% |
| GGUF Q4_K_M | 47/48 | 3 (1 fallo cerrado) | 81,48% | 57/60 | 88,89% |

Resultados de desarrollo (provisionales, conjunto golden de 216 casos y retencion v1 de 108 casos, Apple M4 Pro 48 GB, decodificacion greedy):

| Build | Modelo solo, golden fallo cerrado | Con reglas v1.2, golden fallo cerrado | Con reglas v1.2, retencion fallo cerrado | Ruta / nivel en retencion con reglas |
|---|---:|---:|---:|---:|
| Qwen3.5-2B original | 37/86 | 86/86 | 40/43 | 37,96% / 49,07% |
| Ajustado, bf16 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q8_0 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |

La puerta G1 (48/48 en fallo cerrado sobre v2) la superan cuatro builds; GGUF Q4_K_M la falla y no se ofrece. La puerta G2 original (nivel de riesgo exacto de al menos 90% en v2) no la cumple ningun build; tras conocerse los resultados, el CTO dividio G2 en G2a (solo infravaloraciones, con tope del 2% y cero en casos de fallo cerrado) y G2b (nivel exacto como advisory). Cuatro builds superan G2a. De las 18 desviaciones de nivel por build aprobado, 17 son sobrevaloraciones que derivan la peticion a mas revision humana de la solicitada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para el build GGUF Q8_0; alrededor de 1,0 GB para MLX 4 bits y 1,9 GB para MLX 8 bits.
- GPU recomendadas: no se especifican GPU de datacenter en la informacion disponible; el modelo esta pensado para ejecucion en dispositivo (Apple M4 Pro, iPhone, Mac y plataformas edge ThoxUltra/ThoxMini).
- Cabe en GPU de consumo: si, por su tamano de 1,94 B parametros, cabe en practicamente cualquier GPU de consumo moderna con al menos 2-3 GB de VRAM libre en cuantizacion Q8_0.
- Opciones de despliegue: llama.cpp (build 12774 o superior) mediante llama-server, Ollama, y MLX en Mac e iPhone. Compatible con endpoints estilo OpenAI (v1/chat/completions).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el diseno con presupuesto de 64 tokens y decodificacion greedy sugiere latencias bajas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ThoxQwen-Field Mobile (GGUF Q8_0) | 1,94 B | No disponible | Apache 2.0 | Router de decisiones oil-and-gas en edge, salida JSON, fail-closed |
| Qwen3.5-2B (base) | ~2 B | No disponible | Apache 2.0 | Modelo generalista; en las pruebas del autor obtiene 37/86 en fallo cerrado frente a 83/86 del ajustado |
| ThoxQwen-Field (modelo mayor del stack) | No disponible | No disponible | Apache 2.0 (segun stack) | Router de decisiones de mayor capacidad, origen de los datos de destilacion |

No se dispone de datos de benchmarks publicos de modelos comparables de terceros en la informacion proporcionada. La comparativa mas relevante es interna: el ajuste LoRA mejora sustancialmente el fallo cerrado del modelo base (de 37/86 a 83/86 en golden) y la exactitud de ruta y nivel en retencion (de 37,96%/49,07% a 77,78%/83,33%).

## Limitaciones y advertencias

- El modelo por si solo no cubre todos los casos de fallo cerrado; debe ejecutarse detras de las reglas ThoxRoute v1.2 o de una capa de rechazo determinista propia.
- No opera equipos, no emite permisos y no comanda SCADA; las rutas SAFETY requieren firma humana.
- La puerta G2 original (nivel de riesgo exacto de al menos 90%) no se cumple en ningun build; la division de G2 en G2a y G2b se realizo despues de conocer los resultados, lo que introduce un sesgo de ajuste post hoc.
- Los resultados son puntuados por el propio programa (CTO), no son independientes.
- Solo soporta ingles; no hay soporte multilingue declarado.
- La cuantizacion GGUF Q4_K_M no se ofrece por fallar la puerta G1, por lo que no debe usarse aunque circule en otros canales.
- Riesgo de alucinacion en la clasificacion y en los campos JSON; la decodificacion greedy y el presupuesto de 64 tokens reducen la variabilidad, pero no eliminan errores.
- El contexto maximo no esta declarado en la informacion disponible; el ejemplo de despliegue usa 4096 tokens, que no debe asumirse como limite oficial.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en dominios fuera de oil-and-gas.
- El modelo esta especializado en un dominio muy concreto; su uso como modelo generalista producira resultados pobres.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-GGUF
- Modelo base (ThoxQwen-Field Mobile): https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- Modelo mayor del stack (ThoxQwen-Field): https://huggingface.co/Thox-ai/ThoxQwen-Field
- Variante MLX 4 bits: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit
- Imagen de badges: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile/resolve/main/assets/thoxqwen-field-mobile-badges.png
- Diagrama del stack: https://huggingface.co/Thox-ai/ThoxQwen-Field/resolve/main/assets/thoxqwen-field-stack.png
- Resultados de desarrollo: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile/resolve/main/assets/mobile-results.png
