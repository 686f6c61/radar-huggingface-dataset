# shreku/policyforge-ministral3-8b-h018-clean

## Resumen

PolicyForge (`ft-mistral`) es un ajuste fino del modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` (licencia Apache 2.0) desarrollado por el equipo liderado por `@shrreku` en el marco de la competicion denominada "White Circle Halo Competition". El objetivo declarado del ajuste es la compilacion verificada de politicas: transformar especificaciones normativas (estatutos, enmiendas, contratos) en programas ejecutables y validables en un entorno tipo sandbox. El modelo se distribuye con pesos en formato safetensors y un tamano de repositorio de 0,7 GB.

La relevancia del trabajo no reside tanto en el modelo final como en la metodologia experimental que documenta: el autor compara el ajuste de pesos (candidato `H-018 s303`) con el prompting explicito (`Base + H-020`) sobre el mismo modelo base, y reporta que el ajuste de pesos supera al prompting en `+5,97 pp` en la tarea sellada `fresh_blind_v5`. Asimismo, el autor declara honestamente una perdida de rendimiento en esa misma tarea (`-4,81 pp` frente al base) y en Tool-Use-80 (`-2,50 pp`), lo que convierte la model card en un ejercicio de divulgacion de resultados negativos poco habitual.

No se dispone de informacion sobre la arquitectura interna mas alla de que hereda la del modelo base Ministral-3-8B, ni sobre el numero total de parametros, la longitud de contexto o los idiomas soportados, mas alla de lo que se pueda inferir del modelo original. La model card no incluye esos datos de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Ministral-3-8B-Instruct-2512-BF16) |
| Parametros totales | no disponible (el nombre del modelo sugiere 8B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repo (el modelo base es Apache 2.0) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,7 GB |
| Modelo base | `mistralai/Ministral-3-8B-Instruct-2512-BF16` @ `fb3313d27dd71163eb24636a1845883489b542f2` |
| Dataset de entrenamiento | `h018_control.jsonl` (593 filas, SHA-256 `c1fdd696...`) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `Ministral-3-8B-Instruct-2512-BF16` de Mistral AI. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, contexto) ni el numero exacto de parametros; unicamente se infiere el orden de magnitud (8B) por el nombre del checkpoint. Los pesos se publican en BF16 y el repositorio ocupa 0,7 GB, lo que es coherente con un ajuste de bajo rango o una publicacion parcial de pesos, aunque este extremo no se explicita.

El entrenamiento se realizo sobre un dataset propio de 593 filas (`h018_control.jsonl`) con cero conflictos canonicos declarados en el "firewall" del pipeline. El autor no especifica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion metodologica destacable es el protocolo de evaluacion: verificacion en sandbox con programas AST, comparacion multi-semilla (`303/101/202`), validacion de merge BF16 (`cos=0.8382, proj=0.8448, ret_err=0.5626`) y una evaluacion ciega prospectiva (`fresh_blind_v5`) sobre 24 programas AST. Tambien se documenta un ablation con Ministral-3-14B (`v9_4_r32`) que paso la verificacion estricta BF16 pero colapso GSM8K de 188 a 28/200, y fue rechazado antes de la evaluacion ciega.

## Capacidades

- Compilacion de politicas: transformacion de especificaciones normativas (estatutos, enmiendas, contratos) en programas ejecutables verificables en sandbox.
- Razonamiento multi-paso sobre documentacion normativa y contractual.
- Generacion de codigo orientada a contratos ejecutables y validacion AST.
- Tool calling: la evaluacion `Tool-Use-80` reporta una tasa de llamada del 100 % (aunque con un aumento de falsos positivos del 3,1 % al 9,4 %).
- Capacidades heredadas del modelo base Ministral-3-8B-Instruct (generacion de texto, matematicas e instrucciones), con mejoras reportadas en IFEval, GSM8K y MMLU-Pro.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Compilacion de normativa a codigo verificable: el modelo traduce clausulas de estatutos y enmiendas a programas ejecutables que se validan en un sandbox con comprobacion AST, lo que permite auditar automaticamente el cumplimiento normativo. Es adecuado porque el ajuste se entreno especificamente sobre esta tarea (`real_statutes`, `screen_v2`).
- Validacion de contratos y politicas internas: dado un contrato, el modelo genera un programa que comprueba condiciones (fechas, importes, clausulas de rescision) y devuelve un veredicto ejecutable. La mejora de `+22,78 pp` en `real_statutes` respalda este uso.
- Automatizacion de auditoria regulatoria: integrado en un pipeline que recibe documentos normativos y produce artefactos ejecutables para revision humana, aprovechando la mejora en `screen_v2` (`+7,29 pp`).
- Generacion de codigo asistida en produccion: el modelo soporta tool calling al 100 % en la evaluacion, lo que permite integrarlo en pipelines CI/CD para generar y validar parches de codigo sujetos a contratos.
- Razonamiento sobre documentacion larga multi-tabla: util para tareas de consulta cruzada entre tablas normativas, aunque el autor advierte de una caida en `cross_table_multi_key_lookup` (`0,8292 → 0,6177`) que limita este caso en entornos no vistos.
- Evaluacion comparativa de tecnicas de ajuste: el modelo y su model card sirven como referencia metodologica para equipos que comparan ajuste de pesos frente a prompting en modelos de 8B, dado el detalle de los controles y las semillas publicadas.
- Prototipado de asistentes legales o administrativos: con la cautela de validar siempre las salidas, el modelo puede generar borradores de reglas ejecutables para revision por expertos.

## Benchmarks y rendimiento

Resultados reportados en la model card (entorno `vllm-0.32.0-1.3.0`, RTX PRO 6000 WS, decodificacion greedy):

| Metrica | Base E0 | H-018 s303 | Delta |
|---|---:|---:|---:|
| `dev-hard` 3-Seed Mean B1 | 0,1012 | 0,2516 | +15,04 pp |
| `real_statutes` B1 (17 estatutos) | 0,6186 | 0,8464 | +22,78 pp |
| `screen_v2` B1 (24 enmiendas) | 0,4219 | 0,4948 | +7,29 pp |
| IFEval (42) | 30 | 35 | +11,9 pp |
| GSM8K (200) | 183 | 187 | +2,0 pp |
| MMLU-Pro (200) | 115 | 118 | +1,5 pp |
| `dev` 3-Seed Mean B1 | 0,9397 | 0,9315 | -0,82 pp |
| Tool-Use-80 Overall | 0,9875 (FAR 3,1 %) | 0,9625 (FAR 9,4 %) | -2,50 pp |
| `fresh_blind_v5` (24 AST) | 0,5606 (inv 6,60 %) | 0,5125 (inv 4,17 %, IC 95 % [-18,24, +5,33] pp) | -4,81 pp |
| `Base + H-020` (prompt control) | 0,5606 | 0,4528 (inv 14,93 %) | -10,78 pp |

El autor advierte explicitamente de que la metrica `fresh_blind_v5` no debe presentarse como titular, ya que la caida esta impulsada por `cross_table_multi_key_lookup` y su intervalo de confianza cruza cero. Los resultados principales que el autor considera validos son los de Check #8 (`dev-hard`, `real_statutes`, `screen_v2` y los tres benchmarks B6).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un modelo de 8B en BF16 requiere del orden de 16 GB de VRAM solo para pesos, mas overhead de contexto y KV cache; en cuantizacion de 4 bits, del orden de 5-6 GB, aunque estas cifras no las confirma el autor.
- GPU recomendadas: la model card cita RTX PRO 6000 WS como hardware de evaluacion. No se especifican otras GPU.
- Cabe en GPU de consumo: no confirmado por el autor. Por tamano (8B), es plausible en GPUs con 16-24 GB, pero no hay dato oficial.
- Opciones de despliegue: la evaluacion se realizo con vLLM (`vllm-0.32.0-1.3.0`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyForge (este modelo) | no disponible (8B por nombre) | no disponible | Ajuste fino para compilacion de politicas verificada | no disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Ministral-3-14B (ablation `v9_4_r32`) | 14B | no disponible | Ajuste rechazado por colapso en GSM8K | no disponible | No publicado como release |

No se dispone de datos de benchmarks de terceros ni de modelos comparables adicionales en la informacion proporcionada. La comparativa con el modelo base es la mas relevante y se detalla en la seccion de benchmarks.

## Limitaciones y advertencias

- Generalizacion limitada en tareas ciegas: `fresh_blind_v5` cae `-4,81 pp` frente al base, con un intervalo de confianza que cruza cero. El autor recomienda no usar esta metrica como reclamo principal.
- Regresion en tool use: la tasa de falsos positivos en llamadas a herramientas sube del 3,1 % al 9,4 %, y el rendimiento global baja `-2,50 pp`.
- Ligera perdida en el conjunto `dev` (`-0,82 pp`), que el autor califica de "honest dip".
- El prompting explicito no sustituye al ajuste: el control `Base + H-020` empeora el resultado (`-10,78 pp`) y duplica los programas invalidos (6,60 % → 14,93 %).
- El ablation con 14B colapso GSM8K (188 → 28/200), lo que sugiere fragilidad del pipeline de ajuste ante cambios de escala.
- Licencia del repo no declarada: aunque el modelo base es Apache 2.0, la ausencia de licencia explicita en el repositorio genera incertidumbre para uso comercial.
- Sin descargas ni likes: no hay evidencia de uso en produccion ni validacion independiente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado por el autor; el uso en dominios normativos exige validacion humana.
- Idiomas soportados: no disponibles; no se confirma soporte de castellano.
- Contexto maximo: no disponible, lo que impide evaluar su idoneidad para documentos normativos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shreku/policyforge-ministral3-8b-h018-clean
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
