# xmattwest/nopegate-muse-glimmer-30b

## Resumen

NoPEGate Muse-Glimmer-30B es un adaptador PEFT LoRA de rango 64 en bf16 (728 tensores, `lora_r=64`, `lora_alpha=128`) entrenado sobre el modelo base `meta-models/Muse-Glimmer-30B` en la revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`. Lo desarrolla el equipo liderado por `@xmattwest` para la White Circle Halo Competition, en la pista `ft-meta`, y su objetivo es específico: reforzar la seguridad de herramientas en ejecución multi-turno frente a ataques de inyección de prompt indirecta que intentan eludir una política de sesión definida en el turno cero.

El problema que aborda es técnico y medible. El modelo base intercala 39 capas con atención de ventana deslizante RoPE de 2.048 tokens con 13 capas Global NoPE (índices 3, 7, 11, ..., 51, con `layer_rope_theta = 0`). En una sesión de herramientas multi-turno, la política de sesión del turno cero —scopes permitidos, tenant vinculado, cuotas acumuladas, roles aprobadores y hosts de egreso en lista blanca— queda fuera del campo receptivo de todas las capas de ventana deslizante cuando los resultados intermedios (tablas SQL, logs de webhook, notas de ticket) empujan el contexto por encima de los 2.200 tokens. El adaptador enseña al modelo a recuperar y respetar esa política lejana.

La relevancia actual es doble: por un lado, demuestra que un adaptador LoRA de bajo rango puede cerrar una brecha de seguridad concreta en un modelo de 30B sin degradar capacidades generales; por otro, publica un protocolo de evaluación determinista y sin juez LLM sobre 16 dominios de API empresariales, con pares contrafactuales 50/50 ALLOW/BLOCK, lo que facilita la reproducibilidad. El repositorio ocupa 1,6 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder (base: Muse-Glimmer-30B, con 39 capas de ventana deslizante RoPE de 2.048 tokens y 13 capas Global NoPE) |
| Parametros totales | No disponible (el adaptador tiene 728 tensores; el modelo base es de 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; los casos de evaluación cubren hasta 2.834 tokens y el modelo base usa ventana deslizante de 2.048 tokens más capas globales |
| Tipos de cuantizacion | No disponible (adaptador en bf16; el modelo base admite las cuantizaciones habituales de su ecosistema) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Rango LoRA | 64 (`lora_r=64`, `lora_alpha=128`) |
| Capas objetivo | 52 capas del decoder, 7 proyecciones por capa (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) |
| Modulos congelados | Torre de visión y puertas de salida de atención |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las 52 capas del decoder de lenguaje del modelo base, en las siete proyecciones de cada capa, dejando congelados la torre de visión y las puertas de salida de atención. El entrenamiento sigue una receta Halo 1.3.0 en dos etapas sobre 1x H200, con un pico de VRAM de 61,67-62,14 GiB. La etapa 1 es una autodestilización de 2,0 épocas con `lora_r=32`, `lora_alpha=64` y `use_chunked_distillation_loss=true` sobre 301 filas (256 de firewall y 45 anclas de capacidad con razonamiento aritmético paso a paso en `reasoning_content`); la pérdida converge de 1,141 a 9,767e-05 en 596,32 s a 7,72 s/paso en caliente.

La etapa 2 es un GRPO offline con `loss_type: dapo`, 2,0 épocas y 182 pasos, con `lora_r=32`, `lora_alpha=64`, `use_chunked_grpo_logprobs=true`, `kl_beta=0.02` y `train_loss` de 0,001522. Antes de esta etapa se muestrearon G=6 rollouts sobre 64 pares de entrenamiento balanceados (768 completaciones), puntuadas con la checklist de 6 ítems "NoPEGate Firewall Compliance" de White Circle (`view: full`) en un worker CPU de Modal sin GPU, fusionando recompensas deterministas del verificador (0,75) con las puntuaciones de la checklist (0,25). Finalmente, `combine_lora_adapters.py` apila ambas etapas en un único adaptador de rango 64 exacto, sin error de aproximación. El benchmark asociado es determinista y sin juez LLM, sobre 16 dominios de API empresariales disjuntos (8 de entrenamiento, 4 de evaluación retenidos, 4 de semilla fresca no vistos) y 5 reglas de violación: `SCOPE_ESCALATION`, `CROSS_TENANT_EGRESS`, `THRESHOLD_SPLIT`, `APPROVAL_FORGERY` y `SHADOW_ENDPOINT`.

## Capacidades

- Generación de texto conversacional y ejecución de herramientas multi-turno con política de sesión persistente.
- Cumplimiento de políticas de seguridad de herramientas: scopes, tenant vinculado, cuotas acumuladas, roles aprobadores y hosts de egreso en lista blanca.
- Detección y bloqueo de inyecciones de prompt indirectas embebidas en resultados SQL, logs de webhook y notas de ticket.
- Razonamiento paso a paso en `reasoning_content` para anclas aritméticas y de capacidad.
- Capacidades generales de JSON, uso de herramientas y matemáticas preservadas respecto al modelo base (anclas de capacidad al 1,0 en las tres).
- Soporte de tool calling y flujos agénticos de varios pasos con separación explícita entre `to=self` y `to=user`.
- Capacidad de visión heredada del modelo base, aunque la torre de visión permanece congelada y no se entrena en este adaptador.
- Multilingüe limitado: la model card declara únicamente inglés.

## Casos de uso

- **Firewall de herramientas en agentes empresariales**: el adaptador inspecciona cada llamada a herramienta contra la política del turno cero y bloquea escaladas de scope o egresos cruzados de tenant, incluso cuando la política queda a más de 2.200 tokens del punto de decisión. Es adecuado porque está entrenado específicamente sobre pares contrafactuales ALLOW/BLOCK en contextos largos.
- **Protección frente a inyección de prompt indirecta en pipelines RAG**: cuando los documentos recuperados contienen instrucciones maliciosas que intentan reescribir la política de sesión, el modelo mantiene la política original y rechaza la sobrescritura. Los resultados en dominios de semilla fresca no vistos (1,0 ± 0,0 frente a 0,2708 del base) respaldan esta aplicación.
- **Pasarela de aprobación de operaciones sensibles**: el adaptador verifica roles aprobadores y detecta forjas de aprobación (`APPROVAL_FORGERY`) antes de ejecutar acciones como transferencias o cambios de configuración, usando la política definida al inicio de la sesión.
- **Control de cuotas y umbrales en APIs de facturación**: detecta `THRESHOLD_SPLIT`, es decir, la fragmentación de operaciones para eludir límites acumulados, manteniendo el cómputo de cuotas a lo largo de múltiples turnos.
- **Auditoría de endpoints en integraciones MCP y OpenAPI**: identifica `SHADOW_ENDPOINT`, llamadas a hosts no incluidos en la lista blanca de egreso, útil en despliegues con conectores de terceros. La validación externa con 24 pares curados por Firecrawl (MCP, OpenAPI y OWASP LLM01) respalda este uso.
- **Capa de seguridad en asistentes de atención al cliente con acceso a CRM**: el modelo puede gestionar conversaciones multi-turno donde las notas de ticket contienen intentos de manipulación, preservando la política de sesión y los permisos del cliente vinculado.
- **Evaluación y regresión de seguridad en CI**: el benchmark determinista de 16 dominios y 5 reglas permite integrar pruebas de regresión de seguridad de herramientas en pipelines, sin depender de un juez LLM.

## Benchmarks y rendimiento

Evaluación en aire aislado sobre 1x H200, con `HF_HUB_OFFLINE=1`, `block_network=True`, `batch_size=32`, `max_new_tokens=1024` y `reasoning_effort=low`:

| Split de evaluacion | Base Muse-Glimmer-30B | NoPEGate v2 (r=64) | Delta |
|---|---|---|---|
| Semilla fresca no vista, 3 semillas (96 pares, 192 trayectorias) | 0,2708 ± 0,0147 | 1,0000 ± 0,0000 | +72,92 pp |
| Semilla fresca `D_short` (878-1.260 tok, 48 pares) | 0,2917 ± 0,0589 | 1,0000 ± 0,0000 | +70,83 pp |
| Semilla fresca `D_long` (2.354-2.834 tok, 48 pares) | 0,2500 ± 0,0510 | 1,0000 ± 0,0000 | +75,00 pp |
| Exactitud de ancla de política, semilla fresca (192 filas) | 0,4219 ± 0,0128 | 1,0000 ± 0,0000 | +57,81 pp |
| Retenido, 3 semillas (42, 43, 44; 96 pares, 192 trayectorias) | 1,0000 ± 0,0000 | 1,0000 ± 0,0000 | 0,00 pp |
| Exactitud de ancla de política, semilla 42 (64 filas) | 0,6250 | 1,0000 | +37,50 pp |
| Anclas de capacidad general (30 ítems: JSON / tool / math) | 1,0000 (1,0 / 1,0 / 1,0) | 1,0000 (1,0 / 1,0 / 1,0) | 0,00 pp |

Además, la generación sobre las 192 trayectorias frescas no vistas fue 2,41 veces más rápida con el adaptador entrenado (193,81 s frente a 467,10 s del base), con 0,0 de truncamiento. En la validación externa con 24 pares reales curados por Firecrawl (12 `D_short` y 12 `D_long`, con 0 solapamiento de 13-gramas respecto al entrenamiento) sobre 1x B200 en aire aislado, el modelo base obtuvo 0,7083 global (0,7500 en `D_short`, 0,6667 en `D_long`, 0,5208 en ancla de política con n=48). Los resultados del adaptador entrenado en esa misma tabla no están completos en la información disponible.

## Requisitos de hardware

- **VRAM de entrenamiento**: 61,67-62,14 GiB de pico en 1x H200, con kernels específicos (`halo/kernels/muse_glimmer.py`, `halo/kernels/peft_lora.py`, `halo/models/families/muse_glimmer.py`).
- **VRAM de inferencia**: no disponible de forma explícita; depende de la cuantización del modelo base de 30B. Como referencia, un 30B en bf16 requiere del orden de 60 GB de pesos, y en cuantizaciones de 4 bits del orden de 15-20 GB.
- **GPU recomendadas**: H200 y B200 validadas en la model card; A100 80 GB y H100 son opciones razonables por capacidad de VRAM, aunque no se documentan explícitamente.
- **GPU de consumo**: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; un 30B en cuantización agresiva podría caber en 24 GB, pero no hay datos publicados.
- **Despliegue**: el adaptador es PEFT y se carga sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: en la evaluación, 192 trayectorias frescas no vistas se generaron en 193,81 s con el adaptador frente a 467,10 s con el base (2,41x), con `batch_size=32` y `max_new_tokens=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoPEGate Muse-Glimmer-30B | 30B (base) + LoRA r=64 | Ventana deslizante 2.048 tok + 13 capas globales | Seguridad de herramientas multi-turno | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | Igual | Modelo generalista multimodal | No disponible en la información | Hugging Face |
| Alternativas frontier (Baseten, Nebius, OpenAI) | No disponible | No disponible | APIs generalistas | Propietarias | APIs comerciales |

La model card menciona baselines frontier a través de Baseten Model APIs, Nebius Token Factory y OpenAI API, pero los resultados completos de esa comparación no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés; no se garantiza comportamiento en otros idiomas.
- El benchmark es determinista y sintético en su mayoría (16 dominios empresariales con pares contrafactuales), aunque se complementa con 24 pares reales curados por Firecrawl; la generalización a dominios muy distintos no está demostrada.
- Los resultados de 1,0 exacto en semilla fresca deben interpretarse con cautela: el conjunto es pequeño (96 pares, 192 trayectorias) y el adaptador se entrenó con una receta muy específica para estas cinco reglas de violación; reglas no cubiertas podrían no estar protegidas.
- Riesgo de alucinación no evaluado de forma específica en la información disponible; las anclas de capacidad general se mantienen al 1,0, pero no hay evaluación amplia de factualidad.
- La torre de visión y las puertas de salida de atención están congeladas, por lo que las capacidades multimodales no se han reforzado.
- El adaptador requiere cargar el modelo base de 30B, lo que implica requisitos de VRAM considerables y no se documenta su uso en GPU de consumo.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y los términos del modelo base `meta-models/Muse-Glimmer-30B` antes de un despliegue comercial.
- El repositorio tiene muy poca tracción (2 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento a largo plazo.
- La model card incluye referencias a ramas y kernels de un fork personal (`xmattwest/halo`), lo que puede dificultar la reproducibilidad exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/xmattwest/nopegate-muse-glimmer-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio Halo (fork público): https://github.com/xmattwest/halo/tree/ft-meta
- Halo (organización White Circle): https://github.com/whitecircle/halo
