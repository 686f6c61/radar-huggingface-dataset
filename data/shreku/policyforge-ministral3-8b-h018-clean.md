# shreku/policyforge-ministral3-8b-h018-clean

## Resumen

PolicyForge · Ministral-3-8B `H-018` Clean Mirror (`ft-mistral`) es un adaptador LoRA de PEFT publicado por el usuario `shreku` para el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`. El adaptador está orientado a compilación de políticas ("policy compilation") y ejecución verificada, dentro de la pista de post-entrenamiento `ft-mistral` de la competición "White Circle Halo Competition 2026". El repositorio se presenta como un espejo bit a bit idéntico del adaptador canónico `shreku/policyforge-ministral-3-8b-h018`, con los mismos pesos y tokenizer.

El adaptador se entrena sobre un LoRA de rango 64 aplicado únicamente a la torre de lenguaje del modelo base, con el dataset `shreku/policyforge-h018-control`. El objetivo declarado es mejorar la capacidad del modelo para transformar y compilar reglas normativas (estatutos eCFR y Catala) en representaciones ejecutables verificadas, manteniendo además un rendimiento razonable en tareas generales de instrucción.

Su relevancia radica en que documenta resultados de evaluación reproducibles con métricas específicas de compilación de políticas (`real_statutes`, `dev-hard`, `screen_v2`) y con divulgación explícita de resultados adversos en conjuntos ciegos, lo que lo convierte en un caso de estudio útil sobre post-entrenamiento especializado con LoRA sobre un modelo de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base Ministral-3-8B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 8B (según nombre del modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, `adapter_model.safetensors`, ~0.7 GB de repo) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 (`r=64`) aplicado exclusivamente a la torre de lenguaje del modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` (revisión fijada `fb3313d27dd71163eb24636a1845883489b542f2`). El repositorio incluye `adapter_model.safetensors` y `adapter_config.json` con hashes SHA-256 declarados como bit-idénticos a los del adaptador canónico `shreku/policyforge-ministral-3-8b-h018`, y una revisión fijada pre-cutoff (`66602d6d47e1728b7bbad64fcb4b99b30f734fcc`).

El entrenamiento se realizó sobre el dataset `shreku/policyforge-h018-control`, con técnicas etiquetadas como `smpo` y `policy-compilation` / `execution-verified`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon métodos de alineación como RLHF o DPO. Los resultados reportados se obtuvieron en una `RTX 6000 PRO` con el entorno `halo:vllm-0.32.0-1.3.0`.

## Capacidades

- Generación de texto en inglés con el modelo base Ministral-3-8B-Instruct.
- Compilación de políticas: transformación de estatutos (eCFR, Catala) en representaciones ejecutables verificadas.
- Razonamiento de varios pasos y seguimiento de instrucciones (evaluado con IFEval).
- Razonamiento matemático (evaluado con GSM8K).
- Conocimiento general y razonamiento (evaluado con MMLU-Pro).
- Uso de herramientas (evaluado con `Tool-Use-80`, con 100% de llamadas válidas reportadas).
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Modo de razonamiento extendido, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Compilación de normativa en reglas ejecutables: el adaptador está entrenado específicamente para transformar estatutos (eCFR y Catala) en representaciones verificables, con una mejora reportada de +22,78 pp en `real_statutes` frente al modelo base.
- Validación de enmiendas normativas: el conjunto `screen_v2` (24 enmiendas) evalúa la capacidad de detectar y aplicar cambios regulatorios, con +7,29 pp sobre la base; útil en pipelines de cumplimiento normativo.
- Asistentes de cumplimiento legal en inglés: el modelo puede integrarse en herramientas que traduzcan texto regulatorio a lógica verificable, siempre con revisión humana dado el riesgo de alucinación.
- Generación de código y lógica formal: al estar orientado a compilación de políticas, es adecuado para generar expresiones en lenguajes de reglas (por ejemplo, Catala) que luego se validan con ejecución.
- Evaluación comparativa de post-entrenamiento: sirve como referencia reproducible para investigar LoRA de rango 64 sobre modelos de 8B con métricas de ejecución verificada.
- Integración en pipelines de agentes con tool calling: el modelo reporta 100% de llamadas válidas en `Tool-Use-80`, lo que permite usarlo en flujos de agente con llamadas a funciones, aunque con una tasa de falsos positivos del 9,4%.
- Tareas generales de instrucción en inglés: mantiene rendimiento en IFEval (35/42), GSM8K (187/200) y MMLU-Pro (118/200), por lo que puede usarse como modelo generalista de 8B con especialización normativa.

## Benchmarks y rendimiento

Resultados verificados reportados por el autor (`RTX 6000 PRO`, `halo:vllm-0.32.0-1.3.0`):

| Metrica | Base E0 | H-018 s303 | Delta |
|---|---:|---:|---:|
| `real_statutes` (17 eCFR + Catala) B1 | 61,86% | 84,64% | +22,78 pp |
| `dev-hard` 3-Seed Mean B1 (303/101/202) | 10,12% | 25,16% | +15,04 pp |
| `screen_v2` (24 amendments) B1 | 42,19% | 49,48% | +7,29 pp |
| IFEval (B6) | 30/42 | 35/42 | +11,9 pp |
| GSM8K (B6) | 183/200 | 187/200 | +2,0 pp |
| MMLU-Pro (B6) | 115/200 | 118/200 | +1,5 pp |
| `dev` 3-Seed Mean B1 (caveat) | 93,97% | 93,15% | -0,82 pp |
| `Tool-Use-80` (caveat) | 98,75% (FAR 3,1%) | 96,25% (FAR 9,4%, 100% valid calls) | -2,50 pp |
| `fresh_blind_v5` (24-AST sellado) | 56,06% | 51,25% (CI [-18,24, +5,33] pp) | -4,81 pp |

Nota: en `fresh_blind_v5` el resultado es inferior al base, aunque el autor indica que sigue siendo +5,97 pp por encima de `Base+H-020` (45,28%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA ocupa ~0,7 GB en disco; el modelo base de 8B en BF16 requiere aproximadamente 16 GB de VRAM (estimación estándar para 8B en BF16, no confirmada por el autor).
- GPU recomendadas: el autor reporta evaluaciones en `RTX 6000 PRO`; no se especifican otras GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; un modelo de 8B en cuantización de 4 bits podría caber en GPU de 8-12 GB, pero no hay datos del autor al respecto.
- Opciones de despliegue: el autor usa `vllm` (entorno `halo:vllm-0.32.0-1.3.0`). Al ser un adaptador PEFT, puede cargarse con la librería `peft` sobre el modelo base; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyForge H-018 (este adaptador) | LoRA r=64 sobre 8B | No disponible | `real_statutes` 84,64%; IFEval 35/42; GSM8K 187/200; MMLU-Pro 118/200 | Apache-2.0 | Hugging Face (PEFT) |
| Ministral-3-8B-Instruct (base) | 8B | No disponible | `real_statutes` 61,86%; IFEval 30/42; GSM8K 183/200; MMLU-Pro 115/200 | No disponible en la información | Hugging Face |
| `shreku/policyforge-ministral-3-8b-h018` (canónico) | LoRA r=64 sobre 8B | No disponible | Bit-idéntico a este adaptador | Apache-2.0 | Hugging Face (PEFT) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en compilación de políticas; su rendimiento en tareas generales fuera de ese dominio no está evaluado en profundidad.
- En `fresh_blind_v5` (conjunto ciego sellado) el rendimiento cae un 4,81 pp respecto al base, con intervalo de confianza que incluye valores negativos; el autor lo divulga explícitamente.
- En `Tool-Use-80` la tasa de falsos positivos sube del 3,1% al 9,4%, lo que puede provocar llamadas a herramientas no deseadas en producción.
- En `dev` 3-Seed Mean B1 hay una ligera regresión (-0,82 pp) frente al base.
- El modelo declara únicamente inglés; no hay soporte multilingüe verificado.
- Riesgo de alucinación en la generación de reglas o estatutos: al tratarse de compilación normativa, cualquier salida debe validarse mediante ejecución y revisión humana.
- La licencia Apache-2.0 permite uso comercial del adaptador, pero debe verificarse la licencia del modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` antes de desplegarlo en producción.
- El repositorio es un espejo bit a bit de otro adaptador; conviene usar el canónico `shreku/policyforge-ministral-3-8b-h018` para seguimiento de actualizaciones.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.

## Enlaces

- Hugging Face (este adaptador): https://huggingface.co/shreku/policyforge-ministral-3-8b-h018-clean
- Adaptador canónico: https://huggingface.co/shreku/policyforge-ministral-3-8b-h018
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-h018-control
- Trayectorias de agente: https://huggingface.co/datasets/shreku/policyforge-agent-trajectories
- Repositorio GitHub (rama de envío): https://github.com/shrreku/halo/tree/sub/ft-mistral
- Writeup y laboratorio interactivo: https://policyforges.lovable.app
- Publicación en X: https://x.com/shreyashh_s/status/2132383173707489483
