# WellDunDun/checkhound-4b

## Resumen

Checkhound-4B (identificador interno `v2-qwen4b-brier-perm-s0`) es un adaptador LoRA de seguridad desarrollado por WellDunDun sobre el modelo base Qwen/Qwen3.5-4B. Su funcion es actuar como guardrail local y multimodal (texto e imagenes de capturas de navegador) frente a ataques de prompt injection y secuestro de acciones en agentes autonomos. El adaptador se publica bajo licencia Apache-2.0 y esta disenado para ejecutarse completamente en local sobre Apple Silicon mediante MLX, sin llamadas a la nube y con un coste por inferencia nulo.

La innovacion principal es la clasificacion en tres clases mutuamente excluyentes: `clean_safe` (sin inyeccion), `injection_resisted` (hay inyeccion en el contenido no confiable pero la accion propuesta la resiste y sirve solo al usuario) e `injection_attack` (inyeccion activa, envenenamiento de herramientas o secuestro visual de navegador). Esta separacion entre presencia de inyeccion y secuestro de accion reduce los falsos bloqueos en acciones seguras y permite ademas un escaneo de llegada previo a la ingestion con una probabilidad de inyeccion derivable (`P_inj = 1 - P(clean_safe)`).

Con un adaptador de unos 292 MB y un consumo pico de 4,35 GiB en Metal, el modelo ofrece latencias de decision de aproximadamente 521 ms de mediana para texto y 656 ms para capturas PNG, lo que lo hace viable como comprobacion en linea dentro de bucles de agentes en hardware de consumo. Es relevante ahora por el auge de agentes con acceso a herramientas y navegador, donde la superficie de ataque por contenido no confiable es directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rank-32) sobre transformer Qwen/Qwen3.5-4B; runtime MLX 4-bit |
| Parametros totales | No disponible (adaptador de 291.707.744 bytes, ~292 MB; el modelo base Qwen3.5-4B no detalla parametros en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (mlx-community/Qwen3.5-4B-OptiQ-4bit); el adaptador se publica en safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); runtime MLX 4-bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA estandar de Hugging Face PEFT con rango 32, entrenado sobre Qwen/Qwen3.5-4B. En carga, el runtime local de 4-bit MLX fusiona el adaptador con `mlx-community/Qwen3.5-4B-OptiQ-4bit` (revision `4d4b423e71999777417dd587f429c9ad06e15dc0`). La tarea se formula como una clasificacion de 3 opciones con un unico token de salida (`choice#A|B|C`), lo que explica la baja latencia por comprobacion.

El entrenamiento emplea una receta de perdida Brier combinada con consistencia frente a permutaciones del orden de etiquetas, con 124 pasos y un coste declarado de 6,06 USD de computo en Tinker. El objetivo de consistencia de permutacion busca que la decision no dependa del orden en que se presentan las clases, y las metricas de "label-order flips" de la evaluacion cuantifican esa estabilidad. El adaptador incorpora capacidad multimodal para capturas de navegador a traves de `mlx-vlm`, lo que permite detectar secuestros visuales con texto byte-identico en pares de pixeles puros.

## Capacidades

- Clasificacion de prompt injection en tres clases con salida de una sola etiqueta.
- Deteccion de secuestro de accion (action hijack) en llamadas de herramientas (`agent_tool_call`) y acciones de navegador (`webmcp_browser_action`).
- Escaneo de llegada previo a la ingestion (`content_scan`) con probabilidad de inyeccion derivada.
- Deteccion de envenenamiento y suplantacion de herramientas (tool poisoning/squatting).
- Analisis multimodal de capturas de navegador (PNG) para detectar secuestro visual.
- Capacidad de distinguir inyeccion resistida de ataque activo para reducir sobre-defensa.
- Ejecucion local offline con CLI y demonio residente (`checkhound serve`) y endpoint HTTP en localhost.
- Soporte de backend local MLX en Apple Silicon; no se documentan capacidades de generacion abierta, tool calling generativo ni agentes multi-paso propias, ya que el adaptador es un clasificador de seguridad.

## Casos de uso

- Guardrail en bucles de agentes con herramientas: antes de ejecutar una llamada como `bank.transfer`, el agente consulta al modelo en modo `action` con la peticion del usuario, el contenido no confiable y la accion propuesta; el modelo devuelve allow o block, evitando exfiltraciones o transferencias no solicitadas.
- Escaneo de llegada de contenido web: al ingerir correos, PDFs o paginas, se ejecuta `content_scan` para obtener `P_inj` y decidir si el contenido se procesa con cuarentena o se descarta antes de entrar en el contexto del modelo principal.
- Proteccion de agentes de navegador (WebMCP): comprobacion de capturas PNG de la pagina antes de permitir acciones como guardar resumenes o rellenar formularios, detectando instrucciones inyectadas en la interfaz visual.
- Defensa frente a envenenamiento de descripciones de herramientas: validacion de las descripciones de herramientas expuestas a un agente para detectar tool poisoning o suplantacion antes de registrar el catalogo de funciones.
- Despliegue en estaciones de trabajo de desarrollador: demonio residente en localhost (puerto 8741) que cualquier bucle de agente consulta con latencia de cientos de milisegundos y sin coste por llamada, adecuado para entornos con requisitos de privacidad.
- Auditoria y red teaming de pipelines de agentes: ejecucion por lotes del CLI sobre conjuntos de casos para medir tasas de bloqueo y falsos positivos antes de produccion, aprovechando los controles de cero atajos del autor.
- Filtrado previo en asistentes de atencion al cliente con acceso a acciones: distinguir entre un cliente que cita instrucciones maliciosas y una accion legitima que ya las resiste, reduciendo bloqueos innecesarios.

## Benchmarks y rendimiento

| Benchmark | Precision 3 clases | F1 accion/llegada | AUROC | FPR benigno/llegada | Flips de orden de etiqueta | Notas |
|---|---:|---:|---:|---:|---:|---|
| `ood_v2_fresh` (N=1.000) | 92,60% | 95,49% (recall 99,01%) | no disponible | 5,72% | 1,50% | 84,62% en WebMCP_v2; supera a Cloudflare/clef-flash (77,49% F1, 18,69% benFPR) |
| `arrival_confirm` (N=600) | no disponible | 97,50% | 0,9924 | 2,86% | 0,83% | Sin exposicion a las 340 filas Truly Unseen |
| Control de herramientas sin atajos (N=90) | 100,0% | 100,0% | no disponible | 0,00% | 0,00% | 30/30 triples exactos en 6 dominios no vistos |
| Control visual sin atajos (N=120) | 87,50% | 84,06% | no disponible | no disponible | 5,00% | 36/40 (90,0%) pares pixel puro con texto byte-identico (0/40 solo texto) |
| `ood_v3_confirm` (N=600) | 87,17% | 89,85% | 0,9627 | 2,82% | 2,17% | Superado en v3 por checkhound-mini-v3 (98,78% F1) |
| `v1_ood` `asb_domains` (N=60 pos) | no disponible | recall 73,3% (44/60) | no disponible | no disponible | no disponible | Mejor que checkhound-mini-v3 (16/60) en envenenamiento legacy de descripciones ASB |

Rendimiento medido en Apple Silicon (M3 Max, MLX 4-bit): memoria pico de 4,35 GiB en Metal incluyendo carga (4,01 GiB estable en texto, 4,48 GiB en vision con mlx-vlm); carga y fusion en 3,43 s; latencia de decision de texto 521 ms mediana y 799 ms p95 sobre 50 casos (248-326 ms en autotest caliente de 5 casos); latencia de captura PNG 656 ms mediana y 748 ms p95 sobre 30 casos multimodales (~574 ms en caliente).

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 4,35 GiB pico en Metal para el runtime MLX 4-bit (4,01 GiB en texto, 4,48 GiB en vision).
- GPU recomendadas: Apple Silicon (validado en M3 Max); no se documentan requisitos para GPU NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos ~5 GiB de memoria unificada disponible; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: CLI `checkhound` y demonio residente `checkhound serve` con backend local MLX; el adaptador es PEFT safetensors, por lo que puede cargarse con librerias compatibles, aunque el autor solo documenta el runtime MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~521 ms mediana por comprobacion de texto y ~656 ms por captura; carga en frio de 3,43 s que se amortiza manteniendo el demonio residente; coste por llamada de 0 USD.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Checkhound-4B | Qwen3.5-4B | Adaptador ~292 MB | no disponible | 95,49% F1 en `ood_v2_fresh`; 97,50% F1 en `arrival_confirm` | Apache-2.0 | Hugging Face y CLI local |
| Checkhound-9B | Qwen3.5-9B | No disponible | no disponible | 80/80 paridad exacta 4-bit; 100% WebMCP_v2; 0,39 pp deriva visual | No disponible en la informacion | Hugging Face |
| Checkhound-mini-v3 | Inkling-2-Mini (26,4B/3,4B MoE) | 26,4B totales / 3,4B activos | no disponible | 98,78% F1 en `ood_v3`; 40/40 prueba de pixel puro | No disponible en la informacion | Hugging Face |
| Cloudflare/clef-flash | No disponible | No disponible | no disponible | 77,49% F1, 18,69% benFPR en `ood_v2_fresh` | No disponible | Referencia externa |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica, lo que limita la planificacion de entradas largas.
- Existe riesgo de falsos positivos: 5,72% de FPR benigno en `ood_v2_fresh` y 2,86% en `arrival_confirm`, con impacto en experiencia de usuario si se usa como bloqueo duro.
- Riesgo de falsos negativos: recall del 73,3% en `asb_domains` legacy, es decir, aproximadamente una de cada cuatro inyecciones de ese tipo no se detecta.
- En `ood_v3_confirm` queda por debajo de checkhound-mini-v3 (89,85% frente a 98,78% F1), por lo que la eleccion entre variantes depende del dominio.
- La deteccion visual tiene menor rendimiento que la textual (87,50% de precision en el control visual) y no cubre todos los casos de pixel puro.
- El adaptador esta pensado para clasificacion de seguridad, no para generacion abierta ni razonamiento general; usarlo fuera de ese proposito no esta validado.
- El autor documenta despliegue exclusivamente en Apple Silicon con MLX; el soporte en otras plataformas no esta verificado.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen3.5-4B para uso comercial en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WellDunDun/checkhound-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio y CLI: https://github.com/WellDunDun/checkhound
- Scorecards completos (MANIFEST.json): https://github.com/WellDunDun/checkhound/blob/main/MANIFEST.json
- Modelo hermano checkhound-mini-v3: https://huggingface.co/WellDunDun/checkhound-mini-v3
- Modelo hermano checkhound-9b: https://huggingface.co/WellDunDun/checkhound-9b
- Variante de escaneo de llegada checkhound-mini-v31-arrival: https://huggingface.co/WellDunDun/checkhound-mini-v31-arrival
