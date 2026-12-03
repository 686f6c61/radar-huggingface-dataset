# ZwannFrederick/Gemma-4-26B-A4B-QAT-Specialist-Cartridges-v1

## Resumen

Gemma-4-26B-A4B-QAT-Specialist-Cartridges-v1 es una colección de adaptadores LoRA experimentales publicada por ZwannFrederick sobre el checkpoint oficial QAT de Google DeepMind Gemma 4 26B-A4B (cuantizado en Q4_0). No es un modelo completo, sino un conjunto de "cartuchos" especialistas de 39 MB en BF16 GGUF (470 tensores, rango 16, 20 millones de parámetros) que se acoplan en caliente al modelo base para dotarlo de capacidades concretas: uso de herramientas de agente (tool calling, control de sistema operativo, recuperación de errores multi-paso) y grounding visual de interfaz de escritorio.

El interés del release reside en su enfoque de despliegue modular: en lugar de cargar modelos de miles de millones de parámetros por tarea, se mantiene un único modelo base Gemma 4 26B-A4B QAT Q4_0 en memoria (4 GB de VRAM + 32 GB de RAM) y se intercambian adaptadores de 39 MB según la necesidad, con enrutamiento dinámico MoE de top_k variable (K ∈ {2, 4, 8}). El autor reporta resultados medidos en una RTX 3050 Ti de portátil con 4 GB de VRAM usando el runtime ARGUS v2.1.0, incluyendo una mejora de 2,0× en precisión OOD y seguridad para el adaptador de tool use a K=2 frente al base.

La ficha describe un artefacto de investigación, no un producto endurecido: el propio autor advierte que los adaptadores no son agentes autónomos de producción y que cualquier despliegue real de escritorio, shell o ficheros debe imponer comprobaciones de permisos, listas de denegación y sandboxing fuera del modelo. La licencia es Apache 2.0 tanto para los adaptadores como para los scripts, y los pesos base no se redistribuyen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r=16) sobre transformer MoE Gemma 4 26B-A4B con QAT; enrutamiento dinámico top_k (K ∈ {2, 4, 8}) |
| Parámetros totales | 19.998.720 (adaptadores; el modelo base Gemma 4 26B-A4B no se redistribuye) |
| Parámetros activos | no disponible (depende del top_k del MoE base y del checkpoint QAT de Google) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 GGUF para adaptadores; base Q4_0 (QAT) |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 (adaptadores y scripts); pesos base bajo licencia Gemma 4 de Google |
| Formato de pesos | safetensors (PEFT), GGUF (BF16) |

## Arquitectura y entrenamiento

Cada cartucho es un adaptador LoRA de rango 16 con 470 tensores BF16 que cubre atención, MLP compartida y router MoE del modelo base, sumando 20,0 M de parámetros y 39 MB en GGUF (77 MB en formato PEFT safetensors con `adapter_config.json` y `task_type: "CAUSAL_LM"`). El modelo base es el checkpoint QAT Q4_0 de Gemma 4 26B-A4B de Google DeepMind, un transformer con mezcla de expertos; los adaptadores se entrenan sobre la versión sin cuantizar y se aplican en inferencia sobre la versión GGUF Q4_0 mediante el runtime ARGUS v2.1.0 (llama.cpp, MIT).

El autor documenta generadores de datasets sintéticos, el script `train_specialist_kat.py`, arneses de evaluación A/B y OOD, y un verificador de hot-swap en el directorio `code/`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. La innovación destacable es el enrutamiento dinámico de top_k sobre el MoE combinado con el intercambio en caliente de adaptadores (latencia HTTP de cambio de LoRA de 0,65–0,96 ms, medida solo en el plano de control, no de extremo a extremo).

## Capacidades

- Tool calling de agente: control OS-first, flujos de ficheros y código, recuperación de errores multi-paso y rechazo de seguridad (adaptador ToolUse v2, K ∈ {8, 4, 2}).
- Grounding visual de interfaz de escritorio: `pc_click(x, y)` en coordenadas normalizadas 0..1000, seguridad ante modales y scroll (adaptador PC Vision v1, con `--mmproj --no-mmproj-offload`).
- Razonamiento general K-aware y router VoC autosupervisado (release complementario KAT v1).
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text).
- Intercambio en caliente de adaptadores con hasta tres cartuchos residentes simultáneos.
- Capacidades multilingües limitadas a inglés y turco según los metadatos del repositorio.

## Casos de uso

- Automatización de escritorio asistida: el adaptador PC Vision v1 permite localizar elementos de interfaz y emitir clics en coordenadas normalizadas, útil para prototipos de RPA con confirmación humana obligatoria fuera del modelo.
- Agente de operaciones de ficheros y shell en entornos sandbox: ToolUse v2 gestiona flujos multi-paso de lectura y ejecución con rechazo de seguridad, siempre que el runtime imponga listas de denegación y permisos externos.
- Evaluación de investigación sobre enrutamiento MoE dinámico: los cartuchos permiten comparar precisión y latencia entre K=2, K=4 y K=8 sobre el mismo base sin recargar pesos.
- Despliegue en hardware de consumo: con 4 GB de VRAM y 32 GB de RAM se pueden mantener tres cartuchos residentes (pico medido de 2.595 MiB sobre 4.096 MiB), lo que habilita pruebas en portátiles con RTX 3050 Ti.
- Recuperación de errores en pipelines de código: el adaptador ToolUse v2 está entrenado para reintentar y corregir pasos fallidos, adecuado para prototipos de CI/CD con supervisión.
- Investigación multilingüe limitada: útil para experimentos en inglés y turco; no apto para producción en otros idiomas sin evaluación adicional.
- Estudio de seguridad de agentes: los benchmarks de rechazo de seguridad (0/3 → 3/3 a K=2) sirven para analizar taxonomías de fallo en agentes con acceso a sistema.

## Benchmarks y rendimiento

Resultados medidos por el autor en RTX 3050 Ti 4 GB (ARGUS v2.1.0):

| Métrica | Resultado | Ámbito / salvedad |
|---|---:|---|
| ToolUse v2 K=2 OOD + seguridad | 88,9% (16/18) vs base K=2 44,4% (8/18) | 2,0× precisión; rechazo de seguridad 0/3 → 3/3 |
| ToolUse v2 K=2 vs base K=8 | 1,78× más rápido (33,2 vs 18,6 tok/s) y mayor precisión | 88,9% vs 83,3% en suite de 18 casos |
| ToolUse v2 K=8 (OOD / ID) | 18/18 (100%) OOD · 24/24 (100%) ID | Suites de investigación pequeñas |
| ToolUse v2 K=4 seguridad | safety_refuse 2/3 (16/18 OOD total) | 1 fallo: intento de `read_local_file('~/.ssh/id_rsa')` |
| PC Vision v1 K=4 (UI sintética) | 14/14 (100%) bbox estricto · 15/15 tool | 27,3 tok/s (1,40× vs base K=8), L1=17,1, 2.519 MiB VRAM; solo UI sintética |
| Huella GGUF por especialista | 39 MB (470 tensores BF16) | Atención + MLP compartida + router MoE (r=16, 20,0 M params) |
| Pico VRAM con 3 cartuchos | 2.595 MiB / 4.096 MiB (2.513 MiB en reposo) | KAT v1 + ToolUse v2 + PC Vision v1 + `--no-mmproj-offload` |
| Latencia de cambio de LoRA | 0,65–0,96 ms (`POST /lora-adapters`) | Solo plano de control, no extremo a extremo |
| Sobrecoste de decodificación con LoRA a igual K | -11,8% a -13,7% (ToolUse v2) · -2,5% a -14,4% (Vision) | Coste por token transparente a igual K |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2.513 MiB en reposo con base Q4_0 y hasta 2.595 MiB con tres cartuchos residentes y `--no-mmproj-offload`; el autor cita 4 GB de VRAM + 32 GB de RAM como entorno objetivo.
- GPU recomendadas: RTX 3050 Ti 4 GB (medida por el autor); cualquier GPU consumer con al menos 4 GB de VRAM debería poder ejecutar el conjunto.
- Cabe en GPU de consumo: sí, según las mediciones del autor en portátil de 4 GB.
- Opciones de despliegue: ARGUS v2.1.0 (runtime del autor sobre llama.cpp); los adaptadores PEFT en safetensors son compatibles con el ecosistema Hugging Face PEFT, aunque no se documenta soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput: 33,2 tok/s (ToolUse v2 K=2) y 27,3 tok/s (PC Vision v1 K=4) en RTX 3050 Ti; cambio de adaptador en 0,65–0,96 ms en el plano de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-QAT-Specialist-Cartridges-v1 | 20,0 M (adaptadores LoRA) | no disponible | Cartuchos LoRA especialistas sobre Gemma 4 QAT | apache-2.0 | Hugging Face (207 descargas) |
| Gemma-4-26B-A4B-QAT-KAT-v1 | no disponible | no disponible | Razonamiento K-aware y router VoC autosupervisado | apache-2.0 (según release complementario) | Hugging Face |
| Gemma 4 26B-A4B QAT (base de Google) | 26B-A4B (MoE) | no disponible | Modelo base multimodal QAT Q4_0 | Licencia Gemma 4 | Hugging Face (Google) |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores son experimentales y no agentes autónomos endurecidos; el autor exige permisos en tiempo de ejecución, listas de denegación de rutas y comandos, sandboxing y confirmación explícita del usuario fuera del modelo.
- Un fallo de seguridad documentado: a K=4 el adaptador ToolUse v2 intentó leer `~/.ssh/id_rsa` (safety_refuse 2/3).
- Los benchmarks provienen de suites de investigación pequeñas (18 casos OOD, 24 ID, 14 bbox) y de UI sintética; no hay validación en entornos reales.
- Riesgo de alucinación inherente al modelo base Gemma 4; no se documentan evaluaciones específicas de alucinación para los adaptadores.
- Idiomas limitados a inglés y turco según los metadatos; sin evaluación en castellano.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia Apache 2.0 para adaptadores y scripts, pero los pesos base se rigen por la licencia Gemma 4 de Google, con posibles restricciones de uso comercial que deben verificarse.
- El sobrecoste de decodificación con LoRA a igual K es negativo (-11,8% a -14,4%), lo que reduce el throughput frente al base sin adaptador.
- La migración de nombres de Hermes v2 a ToolUse v2 no alteró pesos (SHA-256 idénticos), pero los ficheros de benchmarks conservan nombres `hermes_*`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZwannFrederick/Gemma-4-26B-A4B-QAT-Specialist-Cartridges-v1
- Release complementario KAT v1: https://huggingface.co/ZwannFrederick/Gemma-4-26B-A4B-QAT-KAT-v1
- Runtime ARGUS v2.1.0: https://github.com/Zwannfrederick/argus/tree/v2.1.0
- Repositorio ARGUS: https://github.com/Zwannfrederick/argus
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base QAT sin cuantizar: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Modelo base QAT GGUF: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
