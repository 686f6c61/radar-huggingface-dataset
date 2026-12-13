# subham8247/gpt-oss-20b-sales-research-lora

## Resumen
El modelo `subham8247/gpt-oss-20b-sales-research-lora` es un adaptador LoRA de tipo experto (expert LoRA) sobre `unsloth/gpt-oss-20b-BF16`, la copia en BF16 del modelo abierto `openai/gpt-oss-20b`. Lo desarrolla subham8247 como participacion en la competicion White Circle Halo, pista de post-entrenamiento `ft-gpt-oss`, y esta orientado a un unico dominio: la investigacion comercial (sales research o GTM) sobre empresas.

Resuelve un problema concreto: responder preguntas de un vendedor sobre financiacion, contratacion, tecnologia y adquisiciones de una empresa mediante busqueda web y lectura de bolsas de empleo y articulos de prensa. El agente invoca herramientas (`web_search`, `fetch_page`, `search_job_board`) y devuelve un objeto JSON cuyos elementos incluyen enlaces de respaldo.

El adaptador se entrena con GRPO asincrono en Halo 1.3.0 y no incluye ninguna fase de SFT previa. Es relevante porque demuestra un flujo completo de RL con verificacion de recompensa sobre un entorno de herramientas real, con un incremento medido de 0,361 a 0,447 en la tarea de evaluacion respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA experto sobre transformer MoE (base `gpt-oss-20b`, BF16) |
| Parametros totales | no disponible (adaptador LoRA de 0,5 GB; el modelo base `gpt-oss-20b` es de 21B segun su model card original) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (ventana de entrenamiento y servicio) |
| Tipos de cuantizacion | no disponible (se sirve en BF16 tras fusionar el adaptador) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, PEFT `LORA_WITH_EP_EXPERT_LORA`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA nativo de experto: afecta a las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`, y a las proyecciones de puerta, subida y bajada de cada experto, almacenadas como `gate_up_proj` y `down_proj`. Su `adapter_config.json` declara el tipo PEFT `LORA_WITH_EP_EXPERT_LORA`, que PEFT estandar no reconoce y que vLLM 0.32.0 no puede cargar como adaptador, por lo que es necesario fusionarlo con el modelo base mediante el script de Halo. El rango es 16, alfa 32, dropout 0,05.

El entrenamiento usa GRPO asincrono en Halo 1.3.0 con perdida `dapo`, lote de 8 tareas x 8 muestras por paso (64 episodios), tasa de aprendizaje 1e-5 constante tras 3 pasos de calentamiento, temperatura 1,0 y top_p 1,0. Se ejecuta en tres etapas sobre 5 GPU B300 en Modal (una para el servidor de rollout vLLM y cuatro para el entrenador), con unas 1.280 minutos de tiempo de pared en total. La etapa 1 entrena tareas de tecnologia de equipo y financiacion durante 150 pasos; la etapa 2 entrena cinco familias durante 45 pasos; la etapa 3 entrena las seis familias (incluidas adquisiciones) durante 80 pasos sobre 392 tareas. La recompensa de entrenamiento penaliza llamadas repetidas a herramientas (0,03 cada una), refetch sin hallazgos nuevos (0,02) e items de lista no respaldados (0,05 o 0,02). La busqueda usa un indice web congelado (Linkup Pause) y los attention sinks se entrenan en vivo.

## Capacidades
- Razonamiento agentico multi-paso con hasta 20 turnos por episodio (30 en las etapas 2 y 3).
- Uso de herramientas: `web_search` (busqueda web), `fetch_page` (obtencion de texto plano de una pagina) y `search_job_board` (lectura de la bolsa de empleo publica de una empresa).
- Respuesta estructurada: devuelve un unico objeto JSON cuyos items llevan enlaces.
- Seis tipos de pregunta: que equipos usan una tecnologia, que empresa de cinco contrata mas para una funcion, que startups de un pais levantaron ronda en una ventana de fechas, que empresas adquirio un comprador en una ventana de fechas, que productos de una categoria usa una empresa y si una empresa usa un producto concreto.
- Capacidad de verificacion de fuentes mediante enlaces en la salida.
- No cubre vision, audio ni generacion de codigo como capacidades entrenadas.

## Casos de uso
- Investigacion de cuentas para ventas (account research): el agente responde que tecnologias usa un equipo de una empresa objetivo consultando web y bolsas de empleo, y devuelve JSON con enlaces para que el comercial verifique cada dato.
- Priorizacion de leads por contratacion: dado un conjunto de cinco empresas, el modelo compara su volumen de contratacion para una funcion concreta usando `search_job_board`, lo que permite ordenar prospectos por senal de crecimiento.
- Deteccion de rondas de financiacion: consulta startups de un pais que hayan cerrado ronda en una ventana de fechas, util para equipos de venture capital o de desarrollo de negocio que necesitan un primer filtro con fuentes.
- Mapeo competitivo de adquisiciones: identifica que empresas ha comprado un adquirente en un periodo, apoyandose en noticias y paginas corporativas, para analisis de consolidacion de mercado.
- Enriquecimiento de CRM: el JSON con enlaces encaja en pipelines que rellenan campos de tecnologia, financiacion o contratacion de cuentas, con trazabilidad de la fuente.
- Analisis de stack tecnologico: determina si una empresa usa un producto concreto o que productos de una categoria emplea, util para prospeccion de herramientas SaaS.
- Automatizacion de briefings previos a reunion: el agente recopila financiacion, contratacion y adquisiciones recientes de una cuenta y entrega un resumen estructurado con referencias.

## Benchmarks y rendimiento
Evaluacion sobre las 223 tareas de test del config `discovery_v1`, una muestra por tarea y semilla, media sobre las semillas 0, 1 y 2:

| Modelo | Puntuacion media |
|---|---|
| Base `unsloth/gpt-oss-20b-BF16` | 0,361 |
| Este adaptador (etapa 3, paso 80) | 0,447 |

Por semillas: base 0,364, 0,367 y 0,354; adaptador 0,449, 0,447 y 0,444. Una medicion pareada con el lanzador de entrenamiento sobre las mismas 223 tareas y 3 muestras por tarea dio 0,376 para el base y 0,448 para el adaptador. El autor no reporta intervalos de confianza.

## Requisitos de hardware
- El adaptador pesa 0,5 GB, pero debe fusionarse con el modelo base `gpt-oss-20b` en BF16 antes de servirse, por lo que el requisito real es el del modelo fusionado.
- Entrenamiento realizado en 5 GPU B300 (una para rollout vLLM, cuatro para el entrenador) en Modal.
- Para inferencia se recomienda servir con `vllm serve` usando la linea de `competition/SUBMISSION.md`, con plantilla de chat harmony, parsers de herramientas y razonamiento de gpt-oss y ventana de 65.536 tokens.
- vLLM 0.32.0 no carga el adaptador directamente; es obligatorio fusionarlo con `scripts/after_training/merge_peft_adapters.py`.
- VRAM estimada, GPU consumer compatibles, latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre gpt-oss-20b) | LoRA sobre 21B aprox. | 65.536 | 0,447 | Apache 2.0 | Hugging Face |
| Base `unsloth/gpt-oss-20b-BF16` | 21B aprox. | 65.536 | 0,361 | Apache 2.0 | Hugging Face |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Entrenado exclusivamente en ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Especializado en un unico dominio (investigacion comercial GTM); fuera de ese entorno su rendimiento no esta caracterizado.
- Depende de un indice web congelado (Linkup Pause) durante el entrenamiento; en produccion con busqueda real el comportamiento puede diferir.
- Riesgo de alucinacion en items de lista no respaldados por paginas; el entrenamiento penaliza estos casos, pero la recompensa es parcial y no garantiza verificacion total.
- El adaptador no es cargable por PEFT estandar ni por vLLM 0.32.0 como adaptador; requiere fusion previa.
- La recompensa de evaluacion omite terminos que si estan en la de entrenamiento, por lo que las puntuaciones no son directamente comparables entre si.
- Entrenamiento sin semilla fija: reejecutar las recetas produce un adaptador distinto, con puntuacion esperada similar pero no verificada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `gpt-oss-20b` tiene sus propias condiciones que deben respetarse.
- El adaptador es de diciembre de 2026 y tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/subham8247/gpt-oss-20b-sales-research-lora
- Codigo (rama `work`): https://github.com/subhamde8247/halo
- Repositorio Halo: https://github.com/whitecircle/halo
- Write-up: https://huggingface.co/spaces/subham8247/sales-research-gpt-oss-20b
- Dataset de tareas: https://huggingface.co/datasets/subham8247/gtm-research-rl
- Bolsas de empleo congeladas: https://huggingface.co/datasets/subham8247/gtm-research-frozen-boards
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
