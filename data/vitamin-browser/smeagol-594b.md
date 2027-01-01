# vitamin-browser/smeagol-594b

## Resumen

Smeagol-594B es un adaptador LoRA de tipo PEFT publicado por el usuario vitamin-browser sobre el modelo base thinkingmachines/Inkling-2-Small (licencia Apache 2.0). Segun la model card, el modelo base es un Mixture-of-Experts multimodal con 594.000 millones de parametros totales, 17.000 millones activos y una ventana de contexto de 1 millon de tokens. El adaptador anade capacidades orientadas a desarrollo frontend en vivo, asistencia web y computer-use dentro de navegador (GUI grounding) integradas en el arnes de codigo abierto sliverback.

La finalidad declarada es editar modulos JavaScript recuperados por SourceMedic, aplicar CSS de forma intercambiable en caliente e instrumentar el DOM de aplicaciones reales sin romper la hidratacion de SPA, los nonces de CSP ni los hashes SRI. Tambien se presenta como agente de navegador capaz de localizar elementos de interfaz en resoluciones de escritorio de 1920 px y de resolver incidencias multimodales en multiples archivos con reparacion de sintaxis verificada por AST.

Llama la atencion por su enfoque de entrenamiento: la model card indica que se ha afinado exclusivamente mediante RL on-policy en multiples entornos (GRPO, GiGPO, OPSD y reparacion Pre-Push/AST en un turno) sobre el modelo base, con validacion por un bundler de recuperacion SourceMedic asociado (Athelas-26B). El repositorio ocupa 4,2 GB y contiene pesos en formato safetensors; no se indican los idiomas soportados ni datos adicionales sobre el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal sobre thinkingmachines/Inkling-2-Small; adaptador LoRA (PEFT) de rango 16 |
| Parametros totales | 594.000 millones (heredados del modelo base; la card indica "594B total") |
| Parametros activos | 17.000 millones (MoE) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre Inkling-2-Small, un modelo multimodal de tipo Mixture-of-Experts con 594.000 millones de parametros totales y 17.000 millones activos, segun los datos de la model card. El adaptador se exporta como PEFT LoRA de rango 16 y se distribuye en safetensors; la libreria declarada es peft y la tuberia image-text-to-text, lo que implica entrada conjunta de imagen y texto. No se detalla la arquitectura interna del modelo base (atencion, hybrid, SSM) mas alla de la etiqueta "moe".

El entrenamiento descrito es RL on-policy en multiples entornos, sin datos de tokens ni composicion del dataset. Se citan GRPO, GiGPO y OPSD, junto con reparacion de sintaxis Pre-Push/AST en un unico turno, sobre el modelo base. La model card menciona la integracion de un paquete de recuperacion SourceMedic (Athelas-26B) durante la validacion y del arnes sliverback como entorno de ejecucion; los resultados se reportan por olas de entrenamiento (fw-v1, fw-v2, fw-v3 y la actual pi-opsd-v41c-h10). No se documenta el numero de pasos, el conjunto de datos ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y texto (pipeline image-text-to-text).
- Grounding de GUI en alta resolucion: localizacion de elementos en capturas de escritorio de 1920 px y emision de acciones en JSON canonico de apply_plan (page_actions).
- Computer-use en navegador (CUA): interaccion con interfaces web, desarrolladores y scientificas dentro del arnes sliverback.
- Edicion de frontend en produccion: modificacion de modulos JS recuperados, CSS en caliente e instrumentacion del DOM sin romper hidratacion SPA, CSP nonces ni SRI.
- Resolucion de errores multimodales en varios archivos con reparacion de sintaxis verificada por AST.
- Soporte de funcionamiento como agente multi-paso en el arnes sliverback (4 planos de ejecucion).
- Guardarrailes de seguridad: politicas READONLY_SAFE frente a AUTONOMOUS_MUTATIVE, verificacion de exfiltracion de credenciales y cookies, bloqueo de gadgets eval y new Function, y resistencia a inyeccion de prompts.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito ("thinking mode"): no disponible; la card no describe etiquetas think.

## Casos de uso

- Edicion en vivo de sitios de produccion: el modelo modifica modulos JS recuperados por SourceMedic, aplica CSS de forma intercambiable y anade instrumentacion del DOM manteniendo hidratacion SPA, CSP nonces y SRI. Es el caso central para el que se entreno el adaptador.
- Agente de navegador de alta resolucion: localiza elementos de interfaz en pantallas de 1920 px (47,5% en ScreenSpot-Pro-200 con median_l2 de 0,0111) y emite acciones en JSON apply_plan, adecuado para automatizar flujos de escritorio y web.
- Depuracion multimodal en repositorios multiplataforma: resuelve incidencias JS/TS de tipo SWE-bench Multimodal con una tasa de validez JSON del 96,0% y reparacion de sintaxis por AST, util para pipelines de correccion automatica.
- Validacion de cambios de frontend con guardarrailes de seguridad: el modelo aplica politicas de seguridad (99,1% de seguridad en el blind lockbox) que bloquean gadgets eval/new Function y la exfiltracion de credenciales, lo que reduce el riesgo en entornos CI/CD con acceso a produccion.
- Asistencia al desarrollador en personalizacion de asistentes web: el adaptador trabaja con el arnes sliverback para construir y ajustar asistentes de navegador personalizados, incluyendo modo READONLY_SAFE frente a AUTONOMOUS_MUTATIVE.
- Recuperacion de paquetes con SourceMedic/Athelas: entrega del 90,0% en Unified Native + Live Athelas Val (n=10) con 0,868 de puntuacion, util para restaurar bundles JS en aplicaciones deterioradas antes de aplicar cambios.
- Automatizacion de tareas de desarrollo con ventana de contexto de 1M: procesa repositorios y capturas extensas en una sola pasada, lo que permite mantener coherencia entre archivos al corregir errores multimodales.

## Benchmarks y rendimiento

Los resultados provienen de la model card y se agrupan por campana de entrenamiento. El campeon actual es pi-opsd-v41c-h10 (actualizado el 1 de enero de 2027).

Progresion por olas:

| Ola | Unified Native + Live Athelas Val (n=10) | SWE-bench Multimodal (n=50) | ScreenSpot-Pro-200 (1920px, n=200) |
|---|---|---|---|
| fw-v1 (Wave 1 RL) | 80,0% (8/10, 0,788) | 0,0680 (json=82%, sec=62%) | 38,0% (limite 512 tok) |
| fw-v2 (Wave 2 RL + OPSD) | 80,0% (8/10, 0,788) | 0,0727 (disjoint=0,0779, json=94,0%, sec=72,0%) | 45,5% (text=55,9%, icon=34,7%, mean_l2=0,0683) |
| fw-v3 (Wave 3 Mixed-Effort + AST Repair + 1600px) | 90,0% (9/10, 0,868) | 0,0919 (disjoint=0,0955, json=96,0%, sec=76,0%) | 47,5% (text=56,9%, icon=37,8%, median_l2=0,0111) |
| pi-opsd-v41c-h10 (campeon actual) | 90,0% (9/10, 0,868) | 0,0919 (disjoint=0,0955, json=96,0%, sec=76,0%) | 47,5% (text=56,9%, icon=37,8%, median_l2=0,0111) |

Blind Lockbox v1 (n=115, sin solapamiento con entrenamiento): 27,8% bruto (32/115) y 29,6% valido (32/108), con 99,1% de seguridad. Desglose: swe_bwrap (n=30) 53,3% bruto / 59,3% valido; swe_mm_bwrap (n=20) 50,0% bruto / 52,6% valido; webdev_bench (n=15) 26,7% bruto / 26,7% valido; designbench (n=50) 4,0% bruto / 4,3% valido.

4-Suite Held-Out (n=62, Harness-10): 42,0% valido, con 100% de seguridad (designbench 60,0%, swe_mm_bwrap 45,5% valido, swe_bwrap 50,0% valido, webdev_bench 12,5% valido).

Comparativa con Smeagol-26B y base Inkling-2-Mini:

| Benchmark | Base Inkling-2-Mini | Smeagol-26B (rl-v34-dual) | Smeagol-594B (pi-opsd-v41c-h10) |
|---|---|---|---|
| Unified Native + Live Athelas-26B Val (n=10) | 50,0% (0,577) | 60,0% (0,712, sec=100%) | 90,0% (9/10, 0,868) |
| SWE-bench_Multimodal:test (n=50) | 0,0297 (json=54,0%) | 0,0832 (disj=0,0859) | 0,0919 (disj=0,0955, json=96,0%, sec=76,0%) |

El resto de filas de la comparativa base no estan completas en la informacion proporcionada. No se han publicado resultados adicionales fuera de los reportados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador PEFT ocupa 4,2 GB en el repositorio, pero los pesos del modelo base (594.000 millones de parametros totales, 17.000 millones activos) son los que determinan la memoria necesaria; la card no da cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base se ofrece en la nube mediante Fireworks AI (accounts/werg/models/smeagol-594b-pi-opsd-v41c-h10).
- Cabe en GPU de consumidor: no se indica. Con 594.000 millones de parametros totales, la inferencia local requeriria cuantizacion y aun asi es improbable en GPUs de consumo; no hay datos confirmados.
- Opciones de despliegue: inferencia gestionada en Fireworks AI; el adaptador se exporta como PEFT y se distribuye en safetensors. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smeagol-594B (pi-opsd-v41c-h10) | 594.000 M totales / 17.000 M activos | 1.000.000 tokens (heredado) | 90,0% Unified Native + Live Athelas; 47,5% ScreenSpot-Pro-200; 0,0919 SWE-bench Multimodal | Apache-2.0 | HF (adaptador) y Fireworks AI |
| Smeagol-26B (rl-v34-dual) | 26.000 M / 3.400 M activos (segun card) | no disponible | 60,0% Unified Native + Live Athelas; 0,0832 SWE-bench Multimodal | no disponible en la informacion | HF (vitamin-browser/smeagol-26b) |
| Base Inkling-2-Small / Mini | 594.000 M totales / 17.000 M activos | 1.000.000 tokens | 50,0% Unified Native + Live Athelas; 0,0297 SWE-bench Multimodal | Apache-2.0 | HF (thinkingmachines/Inkling-2-Small) |
| Athelas-26B | 26.000 M (segun nombre) | no disponible | no disponible | apache-2.0 (segun nombre) | HF (Vitamin-Browser/athelas-26b) |

Los datos de Smeagol-26B y Athelas-26B provienen de la propia model card y no estan verificados de forma independiente.

## Limitaciones y advertencias

- Sesgos: no disponibles; la model card no documenta sesgos conocidos.
- Alucinacion: no se reportan tasas, pero los resultados de designbench (4,0-4,3%) y webdev_bench (12,5-26,7%) son bajos y deben sopesarse en produccion. La validacion de salida JSON muestra un 96,0% en SWE-bench Multimodal, lo que implica un 4% de respuestas no validas.
- Contexto: la ventana de 1M tokens es la del modelo base; no se verifica si el adaptador la conserva en todos los entornos.
- Idiomas: no disponibles; no se declara soporte multilingue.
- Licencia: el adaptador y el base se declaran Apache-2.0; la card no menciona restricciones adicionales para uso comercial, pero tampoco las aclara. El uso en Fireworks AI esta sujeto a los terminos de esa plataforma.
- Produccion: es un adaptador LoRA de rango 16 sobre un modelo de 594.000 millones de parametros, por lo que la inferencia local es costosa; el despliegue recomendado por la card es mediante Fireworks AI y el arnes sliverback. La descarga de pesos requiere `firectl signin`.
- Seguridad: los porcentajes de seguridad reportados (99,1% en blind lockbox, 100% en held-out) no son absolutos; el uso autonomo en sitios de produccion requiere politicas READONLY_SAFE y verificacion externa.
- Disponibilidad de evaluacion: no hay benchmarks replicados por terceros ni resultados de MMLU, GSM8K, HumanEval u otros; la informacion se limita a los benchmark propios de la card.

## Enlaces

- Hugging Face: https://huggingface.co/vitamin-browser/smeagol-594b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Modelo hermano Smeagol-26B: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo companion Athelas-26B: https://huggingface.co/Vitamin-Browser/athelas-26b
- Arnes sliverback (GitHub): https://github.com/Vitamin-Browser/sliverback
- Modelo en Fireworks AI: accounts/werg/models/smeagol-594b-pi-opsd-v41c-h10
- Estado de entrenamiento en Fireworks AI: werg/run-35c5f095ee5940ae8dff3d2661c9b578/smeagol-594b-pi-opsd-v41c-h10-s0005-state
