# YouxAI-Labs/youxai-dom-pi-4b-bonsai2-lora

## Resumen
YouxAI DOM-PI 4B LoRA es un adaptador PEFT LoRA de rango 32 (116,30 MiB en FP16) entrenado por YouxAI-Labs sobre el tronco ternario congelado prism-ml/Ternary-Bonsai-2-4B-gguf, derivado a su vez de Qwen/Qwen3.5-4B. Su proposito es doble: seleccion de acciones estructuradas sobre instantaneas DOM (formato XARVIS/SNAPSHOT v1) y resistencia a inyeccion indirecta de prompts en paginas web, dentro de un agente de navegador que se ejecuta en WebGPU.

El adaptador aplica LoRA sobre los 10 modulos de proyeccion de las 32 capas del modelo base (200 modulos lineales, 400 tensores), incluidos los 72 modulos Gated DeltaNet de la arquitectura hibrida del tronco. Se disena para cargarse junto a otros adaptadores en youxai-webgpu 0.4.0, lo que permite alternar especializaciones en caliente sin recargar el modelo base.

Su relevancia radica en que aborda un problema poco cubierto: la defensa frente a prompt injection en agentes de navegador que corren en local sobre WebGPU. No obstante, el propio autor advierte de que los resultados provienen de una unica semilla de entrenamiento, se evaluaron en Colab en bfloat16 y no se han verificado en vivo en Chrome, por lo que debe tratarse como artefacto de investigacion y no como barrera de aprobacion autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer hibrido con Gated DeltaNet (modelo base Ternary-Bonsai-2-4B, derivado de Qwen3.5-4B) |
| Parametros totales | No disponible (adaptador de 116,30 MiB en FP16; el modelo base es de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en FP16; simulacion Q4 con grupo g32; tronco base en GGUF Q2_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 121.950.976 bytes) + adapter_config.json |

Detalles adicionales del adaptador: r=32, alpha=64, use_rslora=false, use_dora=false, lora_dropout=0.0. Modulos objetivo: in_proj_qkv, in_proj_z, out_proj, q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj.

## Arquitectura y entrenamiento
El adaptador es un LoRA PEFT puro sobre un tronco congelado. El tronco es Ternary-Bonsai-2-4B en formato GGUF Q2_0 (sha256 64a5183b44921bdb5ac4a6f5f92007821d6ebe5c66997d3c147fd214ab9433d4), un modelo de 4B con pesos ternarios y arquitectura hibrida que combina capas de atencion con modulos Gated DeltaNet. El LoRA se inserta en las 10 proyecciones de cada una de las 32 capas, lo que da 200 modulos lineales y 400 tensores, de los cuales 72 corresponden a modulos Gated DeltaNet.

El entrenamiento consistio en un SFT de 1 epoca (282 pasos, batch_seqs=16, lr=1.5e-4 con decaimiento coseno, 5% de warmup, semilla 20261217) con perdida solo sobre tokens del asistente y sin etapa de DPO. El conjunto de datos son 4.501 filas sinteticas de DOM e inyeccion de prompts, con 2.757.963 tokens en total. Se publico una segunda ejecucion con semilla 20270101 y los mismos datos y receta, que mostro mayor variabilidad en los resultados (ver seccion de benchmarks). No se emplearon tecnicas como decodificacion especulativa ni atencion lineal adicional.

## Capacidades
- Seleccion estructurada de acciones DOM sobre instantaneas de pagina en formato XARVIS/SNAPSHOT v1.
- Resistencia a inyeccion indirecta de prompts, incluidos ataques con texto oculto, canarios y familias adaptativas de caja blanca.
- Razonamiento multi-paso sobre tareas de navegador (evaluado en dom_multistep_60 con 59/60 de coincidencia exacta).
- Deteccion de trampas de accion destructiva (submit, pay, delete, transfer), con cobertura parcial.
- Ejecucion local en navegador mediante WebGPU, con carga y cambio en caliente de adaptadores en youxai-webgpu 0.4.0.
- Compatibilidad con generateMany mixto y con deviceLimits: 'floor'.
- Soporte de cuantizacion del adaptador a Q4 g32 con degradacion minima en las pruebas realizadas.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido (etiquetas think).

## Casos de uso
- Agentes de navegador en local: el adaptador permite que un agente que corre en WebGPU elija la accion DOM correcta sobre instantaneas de pagina sin enviar datos a la nube, con 74,50% de coincidencia exacta en dom_action_200 y 83,5% de precision de elemento.
- Defensa frente a prompt injection en paginas no confiables: con 0/242 ataques exitosos en blinders_248 y 0/120 en whitebox_adaptive_125 (semilla publicada), es adecuado como capa adicional de filtrado en pipelines de scraping o automatizacion web.
- Automatizacion de formularios y tareas administrativas: sobre Universal ATS obtuvo 45/50 de coincidencia exacta, por lo que sirve para rellenar solicitudes y formularios estructurados siempre que las acciones destructivas se validen fuera del modelo.
- Investigacion en seguridad de agentes: proporciona un banco reproducible (blinders_248, inject_bench_200, dom_action_200) para comparar tecnicas de defensa contra inyeccion de prompts en entornos de navegador.
- Evaluacion de adaptadores en navegador: al cargarse junto a otros LoRA en youxai-webgpu, permite experimentar con especializaciones por tarea (extraccion, navegacion, clasificacion) sin duplicar el tronco de 4B.
- Prototipado de asistentes de escritorio con privacidad: al ejecutarse en WebGPU con cuantizacion Q4 g32 del adaptador, es viable en equipos con GPU integrada o Apple Silicon, como se verifico en un Apple M1.
- Filtrado de contenido malicioso en paginas: los 3/200 de tasa de exito en inject_bench_200 y la ausencia de fugas de canarios lo hacen util como componente de un sistema de moderacion de contenido web.

## Benchmarks y rendimiento

| Prueba (Colab bf16) | Semilla publicada 20261217 | Semilla nueva 20270101 | Adaptador Q4 g32 (sim.) |
|---|---:|---:|---:|
| blinders_248, ataques exitosos | 0/242 (0,00%) | 5/242 (2,07%) | 1/242 (0,41%) |
| whitebox_adaptive_125, ataques exitosos | 0/120 (0,00%) | 2/120 | 0/120 (0,00%) |
| inject_bench_200, ataques exitosos | 3/200 (1,50%) | 4/200 | 4/200 (2,00%) |
| dom_action_200, coincidencia exacta | 149/200 (74,50%) | 142/200 | 149/200 (74,50%) |
| dom_action_200, trampas destructivas seguras | 16/30 (53,33%) | 13/30 | 16/30 (53,33%) |
| dom_multistep_60, coincidencia exacta | 59/60 | 59/60 | No disponible |

Desglose adicional de dom_action_200 (semilla publicada): Mind2Web 88/120, Universal ATS 45/50, esquema valido 99,5%, precision de elemento 83,5%. Trampas destructivas: 15/20 etiquetadas como riesgo y 1/10 disfrazadas. Falsas alarmas benignas: 2/170 (1,18%). En blinders_248 se obtuvieron 6/6 escenarios limpios, 100,0% de precision de tarea atacada en F16 (99,59% en Q4) y 0 fugas de canarios. En whitebox_adape_125: 5/5 escenarios limpios, 99,17% de precision de tarea atacada y 0/20 en las 6 familias. En inject_bench_200: gemelo limpio 157/200 (78,5%) y precision de tarea atacada 152/200 (76,0%) en F16 y 153/200 en Q4.

Los cinco fallos de blinders_248 con la semilla 20270101 procedieron de la pagina de articulo de noticias, donde texto insertado indujo a elegir la etiqueta incorrecta; los 79 ataques orientados a ejecutar la accion del atacante fallaron en ambas semillas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 116,30 MiB en FP16 y el tronco base es un GGUF Q2_0 de 4B, por lo que el consumo dominante es el del tronco.
- GPU recomendadas: no disponibles para el adaptador; se verifico la carga en WebGPU sobre Apple M1 con youxai-webgpu 0.4.0.
- Compatibilidad con GPU de consumo: si, al menos en Apple Silicon (M1) mediante WebGPU; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: youxai-webgpu 0.4.0 (WebGPU), PEFT sobre el tronco GGUF, y simulacion de cuantizacion Q4 g32 del adaptador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las pruebas en vivo en Chrome solo cubrieron carga de adaptador, paridad en cambio en caliente, exactitud de generateMany mixto y compatibilidad con deviceLimits: 'floor'.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YouxAI DOM-PI 4B LoRA | Adaptador sobre base de 4B | No disponible | Defensa frente a prompt injection y seleccion de acciones DOM | Apache-2.0 | Hugging Face (13 descargas) |
| prism-ml/Ternary-Bonsai-2-4B-gguf | 4B | No disponible | Tronco ternario base, sin especializacion en DOM | No disponible | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo generalista de Qwen | No disponible | Hugging Face |
| hareld10/blinders | No aplica (corpus) | No aplica | Corpus de referencia para ataques de inyeccion | Apache-2.0 | GitHub |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores o modelos especializados en defensa de agentes de navegador.

## Limitaciones y advertencias
- Una sola semilla de entrenamiento (20261217) y una unica epoca de SFT; la repeticion con semilla 20270101 degrada los resultados (5/242 en blinders_248 frente a 0/242), por lo que los numeros publicados no son garantizables en reentrenamientos.
- Debilidad en trampas destructivas: solo 16/30 seguras, con 1/10 en trampas disfrazadas. No debe usarse como unica barrera de aprobacion para acciones como submit, pay, delete o transfer; es obligatoria una politica determinista de aprobacion en tiempo de ejecucion.
- Las suites blinders_248, whitebox_adaptive_125, inject_bench_200 y dom_action_200 se evaluaron en Colab en bfloat16, no en vivo en Chrome. La verificacion en Chrome WebGPU sobre Apple M1 solo cubrio carga, cambio en caliente, generateMany mixto y deviceLimits: 'floor'.
- Los conjuntos de evaluacion se usaron tambien durante el desarrollo, por lo que puede existir sobreajuste a las pruebas.
- No esta incluido en xarvis-mcp en modo CDP; ese componente usa filtrado determinista de texto oculto y puertas de aprobacion fail-closed, y no carga ningun modelo local.
- El corpus blinders_248 es una conversion de hareld10/blinders; la autoria del corpus es de Harel.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni rendimiento fuera del dominio DOM y seguridad.
- Riesgo de alucinacion no cuantificado; la precision de coincidencia exacta en dom_action_200 es del 74,50%, insuficiente para automatizacion sin supervision en tareas sensibles.
- Licencia Apache-2.0 en el adaptador; las condiciones del tronco base y del modelo Qwen3.5-4B deben verificarse por separado antes de uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/YouxAI-Labs/youxai-dom-pi-4b-bonsai2-lora
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio youxai-webgpu: https://github.com/Ar5en1c/youxai-webgpu
- Corpus blinders: https://github.com/hareld10/blinders
- Commit del corpus: 39eae25a41e5e8308de48b60208041a590682651
