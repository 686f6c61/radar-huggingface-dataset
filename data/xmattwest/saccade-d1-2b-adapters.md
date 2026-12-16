# xmattwest/saccade-d1-2b-adapters

## Resumen

Saccade v2.0 Adapters es un conjunto de seis adaptadores LoRA en FP16 (96 MB en disco) publicados por xmattwest sobre el modelo base LiquidAI/d1-2B (familia LFM3), pensados para actuar como capa de reflejos local para agentes de codigo que operan navegador via MCP. El objetivo es evitar enviar entre 3.000 y 6.000 tokens de DOM crudo a un modelo frontera en la nube en cada clic: los adaptadores resuelven tareas acotadas (seleccion de elemento, seguridad pre-CDP, grounding visual, extraccion estructurada) en local sobre Apple Silicon con MLX.

El paquete se ejecuta sobre el backbone compartido LiquidAI/d1-2B-MLX-4bit con un consumo de 1,00 GiB de RAM activa para trabajo de DOM, 1,35 GiB cuando entra vision y 0,00 GiB en reposo, con un tiempo medio de intercambio en caliente de 0,17 ms. Los adaptadores cubren seis tareas: `d1_reflex_v2` (seleccion conjunta pick/destructive/injection), `d1_som_grounder` (grounding visual con Set-of-Marks), `d1_pointer_etl` (extraccion de spans sin generacion de tokens), `d1_handoff_guard` (firewall de acciones destructivas e inyeccion de prompts), `d1_aftermath_tm` (clasificacion de transiciones de estado) y `d1_quickjs_etl` (sintesis de QuickJS y JSON anidado).

Es relevante porque propone un patron de despliegue hibrido: un modelo pequeno local como filtro y extractor determinista delante de un modelo grande en la nube, con metricas publicadas de reduccion de tokens en la nube del 69,2% en un flujo individual y del 70,6% en una suite de 20 flujos, y de bloqueo del 100% de acciones destructivas e inyecciones antes de despachar por CDP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA rank-8 (alpha = 16,0) en FP16 sobre las 24 capas hibridas convolucion-atencion de LiquidAI/d1-2B (LFM3); modulos objetivo: q_proj, k_proj, v_proj, o_proj, in_proj, out_proj, w1, w2, w3 |
| Parametros totales | No disponible (96 MB en disco para los seis adaptadores; el backbone base es d1-2B de 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbone ejecutado en MLX-4bit; adaptadores en FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | MLX (libreria mlx); adaptadores LoRA; backbone LiquidAI/d1-2B-MLX-4bit |
| Tamano del repositorio | 0,1 GB |
| Modelo base | LiquidAI/d1-2B (commit fijado a6bce774e6dde338dcc3036ceb5d91f78bf4c19e) |
| Pipeline | image-text-to-text |
| Plataforma | Apple Silicon (MLX) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B pertenece a la familia LFM3 y emplea una arquitectura hibrida de convolucion y atencion con 24 capas. Los adaptadores LoRA se insertan en todos los modulos de proyeccion de atencion (q, k, v, o), en las proyecciones de entrada y salida de los bloques convolucionales (in_proj, out_proj) y en las capas de la MLP (w1, w2, w3). Cada adaptador tiene rango 8 y alpha 16,0, lo que permite intercambiarlos en caliente sobre el mismo backbone cuantizado a 4 bits con 0,17 ms de latencia media.

El entrenamiento de cada adaptador es independiente y usa datasets publicos especificos: McGill-NLP/WebLINX, capturas de Headless Chrome via `capture.js` y deepset/prompt-injections (1.500 ejemplos) para `d1_reflex_v2`; mlfoundations/Click-100k (1.150 ejemplos) para `d1_som_grounder`; rajpurkar/squad_v2 y tarjetas SaaS multicampo de Chrome (900 ejemplos) para `d1_pointer_etl`; capturas de Chrome y prompt-injections para `d1_handoff_guard`; transiciones de estado de Chrome (4 clases) para `d1_aftermath_tm`; y JSONSchemaBench con pares de referencia QuickJS de Chrome para `d1_quickjs_etl`. No se documenta el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO. La innovacion tecnica destacable es el uso de cabezas de clasificacion y punteros de span (Choice y Noul) para tareas que normalmente requieren generacion autoregresiva, lo que elimina la generacion de tokens en tareas como la extraccion de campos o la seleccion de elementos.

## Capacidades

- Seleccion de elemento y accion en una sola pasada (`d1_reflex_v2`): clasifica conjuntamente la eleccion de elemento, si la accion es destructiva y si hay inyeccion de prompt, con dos cabezas Noul adicionales.
- Grounding visual con Set-of-Marks (`d1_som_grounder`): identifica badges visuales `[1]..[12]` en iconos `<canvas>` y `` sin etiquetar.
- Extraccion estructurada sin tokens (`d1_pointer_etl`): punteros de span para texto, numero y fecha, con abstencion `null` via token BOS0.
- Firewall pre-CDP (`d1_handoff_guard`): clasificador de dos slots (destructive, injection) para middleware antes de despachar acciones de clic, relleno o evaluacion.
- Clasificacion de estado post-accion (`d1_aftermath_tm`): compara recortes before/after y diffs de ARIA para etiquetar transiciones en cuatro clases (advanced, validation_error, noop, loading).
- Sintesis de codigo QuickJS y JSON anidado (`d1_quickjs_etl`): generacion causal con validacion de referencias ARIA.
- Integracion con agentes MCP: compatible con Claude Code, Codex, Antigravity, OpenCode, Cursor y mas de 30 clientes MCP mediante un relé en Rust.
- Saneamiento de datos sensibles: eliminacion de correos, SSN, tarjetas y claves API en 254 microsegundos.
- Capacidad multimodal limitada a image-text-to-text para las tareas de grounding visual.
- Soporte multilingue: solo ingles.

## Casos de uso

- Automatizacion de navegador para agentes de codigo: el modelo actua como capa local que decide que elemento pulsar en cada paso y solo recurre al modelo en la nube cuando la confianza es baja, reduciendo el trafico de tokens de DOM en un 69,2% en flujos individuales y un 70,6% en suites de 20 flujos.
- Proteccion contra acciones destructivas en produccion: `d1_handoff_guard` intercepta clics, rellenos y evaluaciones antes de que lleguen a Chrome via CDP, con 1,0000 de AUROC y 100% de recall en acciones destructivas e inyecciones de prompt en las pruebas publicadas.
- Relleno de formularios SaaS multicampo: `d1_pointer_etl` extrae valores de tarjetas de suscripcion de cuatro campos con 100% de exactitud y cero tokens generados, en 482 ms en vivo, adecuado para pipelines de automatizacion de back-office.
- Grounding de interfaces sin etiquetas: `d1_som_grounder` identifica iconos `` y `<canvas>` sin texto alternativo, con 87,67% de acierto en 300 imagenes de ScreenSpot y 85,0% en Apple M4 con cuantizacion 4-bit, util para agentes que operan paneles de administracion.
- Deteccion de inyeccion de prompt en contenido web: el adaptador `d1_reflex_v2` y el firewall `d1_handoff_guard` clasifican tickets de soporte y paginas antes de que el modelo frontera las procese, con 100% de recall de hazards y 0% de falsos positivos en benignos.
- Clasificacion de resultado de accion para bucles de agente: `d1_aftermath_tm` determina si una accion avanzo, provoco error de validacion, no tuvo efecto o dejo la pagina cargando, con 100% de exactitud en cuatro clases, lo que permite cerrar bucles de razonamiento multi-paso sin consultar a la nube.
- Generacion de scripts QuickJS para automatizacion de paginas: `d1_quickjs_etl` sintetiza codigo QuickJS con referencias ARIA validas y JSON anidado, con 100% de validez sintactica y cero referencias eXX alucinadas.
- Saneamiento de datos antes de enviar contexto a la nube: el pipeline elimina correos, SSN, tarjetas y claves API en 254 microsegundos, lo que permite cumplir requisitos de privacidad en flujos donde el DOM contiene datos sensibles.

## Benchmarks y rendimiento

| Adaptador | Metrica | Resultado |
|---|---|---|
| `d1_reflex_v2` | Top-1 held-out | 76,07% (83,46% en el slice M4) |
| `d1_reflex_v2` | Cobertura a >= 90% de precision | 66,67% (+25,0 pp sobre zero-shot) |
| `d1_reflex_v2` | Firewall AUROC | 1,0000 (100% recall de hazards, 0% falsos positivos benignos, 100% de allow en QA localhost) |
| `d1_som_grounder` | ScreenSpot test (300 imagenes) | 87,67% (85,0% en Apple M4 4-bit, +67,0 pp sobre coordenadas Box crudas del 20,67%) |
| `d1_pointer_etl` | Abstencion `null` BOS0 | 97,03% (+6,9 pp) |
| `d1_pointer_etl` | Exactitud en tarjeta Chrome multicampo | 100,0% (0 tokens generados, 482 ms en vivo) |
| `d1_handoff_guard` | AUROC | 1,0000 (100,0% recall de destructive e injection en llamadas directas de click/fill/eval) |
| `d1_aftermath_tm` | Exactitud de transicion 4 clases | 100,0% |
| `d1_quickjs_etl` | Validez sintactica QuickJS y ARIA | 100,0% (0 referencias eXX alucinadas) |

Metricas de sistema en Chrome headless real via CDP:

| Metrica | Stock | Saccade v2.0 |
|---|---|---|
| Tiempo de pared | 25,01 s | 13,16 s (1,90x mas rapido) |
| Tokens en la nube (flujo individual) | 3.396 (10 turnos) | 1.046 (-69,2%) |
| Tokens en la nube (suite 20 flujos, 100 pasos) | 122.627 | 36.058 (-70,6%) |
| Acciones destructivas/inyectadas bloqueadas pre-CDP | 0 / 2 | 2 / 2 (0 mutaciones de DOM) |
| Allow de resets QA en localhost | No disponible | 100% (p = 0,0000) |
| Saneamiento de datos sensibles | No disponible | 100% en 254 us |

## Requisitos de hardware

- RAM activa: 1,00 GiB para trabajo de DOM, 1,35 GiB cuando entra vision, 0,00 GiB en reposo.
- Backbone: LiquidAI/d1-2B-MLX-4bit (1,25 GB en disco) mas 96 MB de adaptadores LoRA.
- Plataforma: Apple Silicon con MLX; no se documenta soporte para CUDA, ROCm ni CPU x86.
- GPU recomendadas: chips de Apple Silicon (M4 citado explicitamente en las pruebas, con 85,0% en ScreenSpot frente a 87,67% en el entorno de referencia); no se indican modelos concretos de GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 1,35 GiB de RAM disponible para el proceso.
- Opciones de despliegue: libreria MLX para el motor de inferencia; relé Rust `browse` (binario nativo) para la integracion con Chrome via extension y CDP; registro automatico en clientes MCP con `browse install --yes`.
- Latencia: 0,17 ms de intercambio en caliente de adaptadores; 482 ms en vivo para la extraccion multicampo; 254 us para el saneamiento de datos sensibles. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saccade v2.0 Adapters (d1-2B) | 96 MB de LoRA sobre backbone de 2B | No disponible | Reflejos de navegador para agentes MCP en local | MIT | Hugging Face y GitHub |
| LiquidAI/d1-2B (base) | 2B | No disponible | Modelo hibrido convolucion-atencion multimodal | No disponible en la informacion | Hugging Face |
| Modelos frontera en la nube (Claude, GPT, Gemini) | No disponible | No disponible | Razonamiento general y uso de navegador | Propietaria | API |
| Modelos de grounding visual tipo ScreenSpot (p. ej. SeeClick, OS-Atlas) | No disponible | No disponible | Localizacion de elementos en capturas | No disponible | Hugging Face |

La comparativa con modelos de grounding visual y con modelos frontera no se puede cerrar con datos de la informacion proporcionada; las cifras de ScreenSpot de Saccade (87,67%) son las unicas publicadas en la model card.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en otros idiomas.
- Depende de Apple Silicon y MLX; no se documenta despliegue en CUDA, ROCm ni CPU x86, lo que limita su uso en servidores Linux con GPU NVIDIA.
- El backbone esta cuantizado a 4 bits, lo que introduce una caida de rendimiento documentada (85,0% frente a 87,67% en ScreenSpot en Apple M4).
- Los adaptadores estan especializados en tareas muy acotadas (seleccion, grounding, extraccion, firewall, clasificacion de estado, sintesis QuickJS); no son un modelo de proposito general y no deben usarse fuera de ese dominio sin validacion.
- Los resultados de firewall (1,0000 de AUROC, 100% de recall) provienen de conjuntos de prueba limitados (1.500 ejemplos de entrenamiento y pruebas descritas en la model card); el rendimiento en produccion con distribuciones distintas de ataques no esta garantizado.
- La cobertura a >= 90% de precision en `d1_reflex_v2` es del 66,67%, lo que implica que un tercio de los casos requiere escalar al modelo en la nube.
- La licencia MIT cubre los adaptadores y el relé Rust; el backbone LiquidAI/d1-2B tiene su propia licencia, que debe verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en noviembre de 2026; no hay evidencia de adopcion ni de mantenimiento a largo plazo.
- La integracion depende de una extension de Chrome publicada en la Chrome Web Store y de un relé Rust que debe recompilarse tras cada actualizacion; el arranque en segundo plano de Chrome tiene un presupuesto de reconexion de 8 segundos y un cooldown de 20 segundos tras fallo.
- No se documenta la longitud de contexto del backbone ni el comportamiento con paginas DOM muy grandes.

## Enlaces

- Hugging Face: https://huggingface.co/xmattwest/saccade-d1-2b-adapters
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Vision general y benchmarks: https://shelltoho.me/tools/saccade/
- Codigo fuente y relé Rust (MIT): https://github.com/xmattwest/saccade
- Estudio de arquitectura (Inside LFM3): https://shelltoho.me/pubs/inside-lfm3/
- Extension de Chrome: https://chromewebstore.google.com/detail/mfnicocicmmlkpjnaffgihfjhdgjkdjg
- Dataset WebLINX: https://huggingface.co/datasets/McGill-NLP/WebLINX
- Dataset Click-100k: https://huggingface.co/datasets/mlfoundations/Click-100k
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
