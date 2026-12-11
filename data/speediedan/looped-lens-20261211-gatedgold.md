# speediedan/looped-lens-20261211-gatedgold

## Resumen

gated_gold_U es un artefacto de interpretabilidad, no un modelo de lenguaje generativo al uso. Se trata de una "lente logit corregida y con compuertas" (gated corrected logit lens) desarrollada por el usuario speediedan en el contexto del reto de interpretacion Looped Lens (interpretune/looped-lens-dynamics, issue #176, P2-Q68b). Su funcion es leer y decodificar los estados ocultos de un modelo subyacente en las visitas de coda (visitas 42-47) de un transformer con bucles, aplicando correcciones de rango 64 mezcladas mediante una compuerta softmax de regimen.

El artefacto se construye sobre la propuesta v2 de prismane16 y anade seis expertos con correccion nula en la inicializacion, de modo que el punto de partida reproduce exactamente el comportamiento de la lente logit original. Se entrena exclusivamente sobre el objetivo gold (NLL del conjunto de nombres gold, ponderado por el peso de cada fila) y se empaqueta el 11 de diciembre de 2026 para su perfilado por visita en NDIF.

Es relevante para investigadores en interpretabilidad mecanicista que trabajen con modelos recurrentes o con bucles de profundidad, porque demuestra una mejora sustancial en la legibilidad de los estados internos: el NLL gold en las visitas de coda cae de 17,34 en la inicializacion a 4,79 en el hold-out tras el ajuste. El repositorio es muy pequeno (0,1 GB) y no constituye un modelo desplegable de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente logit corregida sobre estados ocultos de un transformer con bucles; seis expertos con correcciones de rango 64 y compuerta softmax de regimen |
| Parametros totales | no disponible (artefacto de correccion, no modelo base) |
| Parametros activos | no disponible (no es MoE en el sentido habitual; seis expertos de correccion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,1 GB; formato no declarado en la model card) |

## Arquitectura y entrenamiento

La arquitectura es una lente logit corregida por visita. En cada visita de coda se aplican correcciones de rango 64 sobre la concatenacion de `[rmsn(h); rmsn(finished blocks)]`, donde `rmsn` denota normalizacion RMS. Estas correcciones se mezclan mediante una compuerta softmax de regimen calculada a partir de `rmsn(h)`. El resultado se suma a la normalizacion final del modelo sobre `h` y se decodifica con la propia cabeza del modelo subyacente. Hay seis expertos y la correccion es exactamente cero en la inicializacion, lo que garantiza que el punto de partida equivale a la lente logit sin corregir.

El entrenamiento usa 88.552 filas del almacen de estados de los issues #125/#137 (84.122 de entrenamiento y 4.430 de hold-out), con semilla 139, cuatro epocas y unicamente en las visitas 42-47. El objetivo es el NLL del conjunto de nombres gold ponderado por el peso `w` de cada fila. Se conserva la epoca 4, fijada antes de leer el ajuste. El NLL gold en hold-out para las visitas de coda 42-47 baja de 17,34 en la inicializacion a 4,79 tras el ajuste. El artefacto se perfila en NDIF dentro del issue #176.

## Capacidades

- Lectura y decodificacion de estados ocultos de un modelo con bucles en las visitas de coda 42-47.
- Correccion aprendida de la lente logit con seis expertos mezclados por compuerta de regimen.
- Perfilado por visita en NDIF (P2-Q68b).
- Evaluacion del objetivo gold NLL sobre un hold-out de 4.430 filas.
- No es un modelo generativo: no produce texto, codigo, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso como modelo autonomo.
- No se declaran capacidades multilingues.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: analizar como evoluciona la representacion interna de un transformer con bucles en las visitas de coda, usando el NLL gold como metrica de legibilidad de los estados.
- Reproduccion de experimentos del reto Looped Lens: el artefacto permite replicar el perfilado P2-Q68b en NDIF con la semilla 139 y las visitas 42-47.
- Comparacion de lentes logit: sirve como referencia corregida frente a la lente logit sin corregir, dado que la correccion nula en inicializacion permite aislar el efecto del ajuste.
- Auditoria de estados ocultos: la compuerta de regimen permite inspeccionar que expertos se activan en cada visita, lo que ayuda a diagnosticar que bloques contribuyen a la prediccion.
- Validacion de metodologias de lectura: el hold-out de 4.430 filas permite medir la generalizacion de la correccion a estados no vistos durante el entrenamiento.
- Docencia y divulgacion: ilustrar como una correccion de rango bajo sobre estados normalizados puede reducir drasticamente el NLL de una lente logit, con una caida de 17,34 a 4,79.

## Benchmarks y rendimiento

| Metrica | Inicializacion | Epoca 4 (hold-out) |
|---|---|---|
| NLL gold en visitas de coda 42-47 | 17,34 | 4,79 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,1 GB, pero el modelo subyacente sobre el que se aplica la lente no se especifica.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente si, dado el tamano del artefacto, aunque el modelo base con bucles necesario para el perfilado puede requerir mas memoria.
- Opciones de despliegue: perfilado en NDIF segun la model card; no se declaran vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gated_gold_U (este) | Lente logit corregida con compuerta | no disponible | no disponible | no disponible | Hugging Face |
| Lente logit sin corregir | Lente logit base | no aplica | no disponible | no disponible | Referencia en el reto |
| v2 de prismane16 | Lente corregida previa | no disponible | no disponible | no disponible | Citada en la model card |

No se dispone de datos de rendimiento comparables para el resto de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no debe usarse para generacion de texto, codigo ni tareas de proposito general.
- El artefacto esta especializado en las visitas de coda 42-47; su validez fuera de ese rango no esta documentada.
- El entrenamiento se limita a 88.552 filas y cuatro epocas, lo que puede limitar la generalizacion a otras distribuciones de estados.
- La licencia no esta declarada, por lo que el uso comercial queda sin autorizacion explicita.
- No se declaran idiomas soportados ni sesgos conocidos; al operar sobre estados internos, podria heredar sesgos del modelo subyacente.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la lente puede producir lecturas erroneas si los estados estan fuera de la distribucion de entrenamiento.
- Requiere el modelo base con bucles y el entorno NDIF para el perfilado; no es autonomo.
- El NLL gold de 4,79 en hold-out no garantiza fidelidad interpretativa completa; es una metrica de ajuste al objetivo, no de causalidad.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-gatedgold
- Issue del reto: interpretune/looped-lens-dynamics#176 (P2-Q68b)
- Almacen de estados: issues #125 y #137 del mismo repositorio
- Perfilado: NDIF (plataforma de perfilado remoto)
