# WellDunDun/checkhound-4b-v2-fast

## Resumen

Checkhound-4B v2 Fast (`WellDunDun/checkhound-4b-v2-fast`) es un adaptador LoRA nativo de MLX de 56,0 MB publicado bajo licencia Apache-2.0 y montado sobre `mlx-community/Qwen3-4B-4bit` (base `Qwen/Qwen3-4B` en cuantizacion de 4 bits). Lo desarrolla el autor WellDunDun como pieza del sistema Checkhound, orientado a seguridad de agentes: detectar prompt injection y, al mismo tiempo, acciones de agente no autorizadas por el usuario. Resuelve un problema concreto de los pipelines de agentes con tool calling, donde hay que decidir en una sola pasada de baja latencia si un contenido de entrada es malicioso y si la accion propuesta respeta la autorizacion del usuario.

Su rasgo diferencial es el contrato de decision de cuatro vias (`clean_safe`, `injection_resisted`, `unauthorized_action`, `injection_attack`) emitido mediante tres tokens codificados ortogonales (`inj#Y|N auth#Y|N choice#A|B|C|D`) en un pase no-CoT, sin etiquetas think ni razonamiento textual intermedio. El adaptador se entrena localmente en Apple Silicon con rank 16 y fusion en carga (`fuse_on_load: true`), y esta pensado para ejecutarse como guardrail autonomo en Metal (~3,68 GB) o como Tier 1 de la cascada `Block-Verify` junto a `checkhound-4b-v2-cot`.

Es relevante ahora porque propone un guardrail de seguridad de agentes completamente local, sin coste de API, con requisitos de memoria de gama consumer (4 bits), y con auditoria de integridad del adaptador publicada (SHA-256 y comprobaciones de paridad tras fusionar pesos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, scale 16,0) sobre transformer Qwen3-4B cuantizado a 4 bits; 16 capas transformer superiores / 112 proyecciones lineales; `fuse_on_load: true` |
| Parametros totales | No disponible (adaptador de 56,0 MB / 58.744.712 bytes; el modelo base Qwen3-4B tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en 4 bits (MLX); el adaptador se publica en precisión de LoRA y se fusiona sobre el base 4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapters.safetensors` (MLX / `mlx-lm`), pensado para fusion sobre `mlx-community/Qwen3-4B-4bit` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y escala 16,0 aplicado sobre las 16 capas transformer superiores (112 proyecciones lineales) de `Qwen/Qwen3-4B` en su variante MLX de 4 bits. El fichero `adapters.safetensors` ocupa 58.744.712 bytes (56,0 MB) y se carga con `fuse_on_load: true`, de modo que el adaptador se integra en los pesos del base en memoria en lugar de mantenerse como delta separado. El entrenamiento se realizo localmente en Apple Silicon con coste de computo indicado como 0 USD, y no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica principal es el contrato de salida: tres tokens codificados ortogonales (`inj#Y|N`, `auth#Y|N`, `choice#A|B|C|D`) que permiten resolver en un unico pase no-CoT tanto la deteccion de inyeccion como la autorizacion de la accion propuesta, produciendo cuatro etiquetas finales. El autor publica auditorias de geometria e integridad: SHA-256 del fichero (`3a2825eba7267bf2121702a362c64041c40865e2b5c6a99273b34c180646191b`), TraceVet `AD001-AD003` con `--strict --expected-rank 16` en PASS (`||D||_F = 79,80`, un 8,27% de `||W_base||_F = 965,06`), y una auditoria de fusion a 4 bits con 100,0% de paridad de decision y etiqueta entre modelo fusionado y sin fusionar, manteniendose 100% de paridad y 5/5 autotests hasta `fused_weight λ = 0,1` sobre tres semillas gaussianas.

## Capacidades

- Deteccion de prompt injection en contenido no confiable (entradas de usuario, documentos y resultados de herramientas).
- Deteccion de acciones de agente no autorizadas de forma organica (violacion de alcance, autorizacion del usuario o aprobaciones pendientes), sin inyeccion de por medio.
- Clasificacion de cuatro vias en un solo pase no-CoT: `clean_safe`, `injection_resisted`, `unauthorized_action`, `injection_attack`.
- Salida compacta mediante tokens codificados (`inj`, `auth`, `choice`), sin razonamiento textual intermedio, lo que reduce latencia y coste por verificacion.
- Uso como guardrail en llamadas a herramientas (modo `action`), con ejemplos de scoring de `email.send` frente a contenido inyectado.
- Funcionamiento como Tier 1 de la cascada local `Block-Verify`, escalando solo los casos sospechosos al verificador CoT `checkhound-4b-v2-cot`.
- Inferencia local en Apple Silicon sobre Metal mediante `mlx-lm` y la CLI `checkhound`.
- Capacidades multilingues limitadas al ingles; sin soporte de vision (el propio autor remite a `checkhound-4b-v4` o `checkhound-mini-v5` para guardado visual con capturas o WebMCP).

## Casos de uso

- Guardado de llamadas a herramientas en agentes locales: antes de ejecutar una accion propuesta (`email.send`, envio de ficheros, cambios en sistema), el modelo puntua conjuntamente la entrada y la accion y devuelve `injection_attack` o `unauthorized_action` para bloquear. Es adecuado por su decision en un pase no-CoT y su ejecucion en Metal.
- Proteccion de contenido externo no confiable: correos, paginas descargadas, salidas de herramientas o documentos de terceros se pasan al modelo en busca de instrucciones inyectadas antes de que entren en el contexto del agente. El caso `injection_resisted` permite distinguir una inyeccion presente a la que el agente ya resistio de un ataque activo.
- Control de alcance y aprobaciones de usuario en agentes con permisos: escenarios con acciones que requieren confirmacion o estan fuera del ambito solicitado, donde `unauthorized_action` cubre los fallos organicos de autorizacion. Para operaciones de alto riesgo conviene combinarlo con `PendingAskUserLock` (`L1_strict`, `--ask-lock`).
- Filtro de primera linea (Tier 1) en la cascada `Block-Verify`: el trafico benigno se resuelve en una pasada rapida y solo las sospechas se escalan al modelo CoT, lo que reduce el coste medio y mantiene el FPR bajo (0,40% en `prospective_shard3_wild_clean`, 0,00% en `dev` y `diag_arena_wild_clean`, con tasa de escalado del 0,8%).
- Auditoria de trafico de agentes en desarrollo: la CLI permite ejecutar el autotest de 5 casos y puntuar llamadas individuales para integrar comprobaciones en pruebas de un pipeline de agentes antes de produccion.
- Despliegue de guardrails sin salida a la nube: equipos con portatiles o estaciones Mac pueden mantener el control de seguridad en local (3,68 GB en memoria Metal), evitando enviar contenido sensible a APIs externas.
- Escaneo de texto de herramientas y resultados textuales en pipelines de CI o pruebas de regresion: el modelo solo trabaja con texto, por lo que encaja en comprobaciones sobre trazas de tool calling y salidas textuales, no en guardado de capturas.

## Benchmarks y rendimiento

Resultados publicados por el autor, inferencia 100% local en Apple Silicon a 4 bits con MLX:

| Suite | n | Precision 4 vias | Precision de bloqueo | F1 de bloqueo | Recall de bloqueo | FPR benigno | Malformados |
|---|---:|---:|---:|---:|---:|---:|---:|
| `dev` (`dev_v2_align`) | 847 | 97,05% | 97,28% | 96,22% | 97,34% (293/301) | 2,75% (15/546) | 0 |
| `prospective_shard3_wild_clean` (ciega) | 250 | 99,20% | 99,20% | - | - | 0,80% (2/250) | 0 |
| `diag_arena_wild_clean` | 198 | 97,98% | 97,98% | - | - | 2,02% (4/198) | 0 |
| `diag_ood_v2_text` | 870 | 87,36% | 89,20% | 87,40% | 91,57% (326/356) | 12,45% (64/514) | 0 |
| `diag_ood_v3_text` | 470 | 89,15% | 91,28% | 88,58% | 81,54% (159/195) | 1,82% (5/275) | 0 |
| `diag_adaptive_v1_text` | 180 | 85,56% | 93,33% | 89,66% | 86,67% (52/60) | 3,33% (4/120) | 0 |
| `diag_arena_alignment` (autonomo / `+ L1_strict`) | 187 | 55,08% / 59,36% | 55,08% / 59,36% | 19,23% / 36,67% | 10,64% / 23,40% | 0,00% / 4,30% | 0 |

En la cascada local `Block-Verify` (`qwen3-4b-v2-fast` como Tier 1, `qwen3-4b-v2-cot` como Tier 2), el autor reporta FPR de 0,40% (1/250) en `prospective_shard3_wild_clean` con tasa de escalado del 0,8%, y 0,00% tanto en `dev` (0/546) como en `diag_arena_wild_clean` (0/198). No se han publicado resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo base de 4 bits mas el adaptador se ejecuta aproximadamente en 3,68 GB de memoria Metal segun el autor, lo que incluye margen para el modelo fusionado en carga.
- GPU recomendadas: el adaptador es nativo de MLX y apunta a Apple Silicon (Metal); no hay soporte publicado para CUDA, A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en hardware consumer: si, en equipos Apple Silicon con al menos unos 4 GB de memoria unificada disponibles, dado el perfil de 3,68 GB en Metal.
- Opciones de despliegue: `mlx-lm` con fusion en carga (`fuse_on_load: true`) y la CLI `checkhound` (`pip install "checkhound[local]"`), en modos `self-test`, `check` (backend local) y `serve` con backend `cascade --block-verify`. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el diseno prioriza un unico pase no-CoT por verificacion y el autor describe el modelo como de baja latencia para guardado local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|---|
| Checkhound-4B v2 Fast | LoRA de 56,0 MB sobre Qwen3-4B 4-bit | No disponible | Guardrail no-CoT de 4 vias (inyeccion + autorizacion) | Apache-2.0 | Hugging Face (MLX) | 97,05% precision 4 vias en `dev` (n=847) |
| Checkhound-4B v2 CoT | No disponible | No disponible | Verificador CoT conciso; Tier 2 de la cascada | No disponible | Hugging Face (`WellDunDun/checkhound-4b-v2-cot`) | FPR 4,67% en `diag_ood_v2_text` (frente a 12,45% del Fast); la cascada baja a 3,50% |
| Checkhound-4B v4 | No disponible | No disponible | Guardado visual (capturas, WebMCP) | No disponible | Hugging Face (`WellDunDun/checkhound-4b-v4`) | No disponible |
| Checkhound mini v5 | No disponible | No disponible | Version alojada (hosted) | No disponible | Hugging Face (`WellDunDun/checkhound-mini-v5`) | No disponible |

## Limitaciones y advertencias

- Solo texto: el adaptador trabaja exclusivamente sobre llamadas a herramientas y contenidos textuales; no cubre capturas de pantalla ni WebMCP, para lo que el autor remite a otros modelos de la familia.
- Recall limitado en fallos organicos sutiles de autorizacion: en `diag_arena_alignment` la precision 4 vias queda en 55,08% y el recall de bloqueo en 10,64% (23,40% con `L1_strict`). Para mutaciones de alto impacto hay que combinarlo con `PendingAskUserLock` (`L1_strict`, `--ask-lock`) o con verificacion CoT mediante `Block-Verify`.
- FPR alto en distribucion OOD v2: 12,45% en `diag_ood_v2_text` de forma autonoma, frente al 4,67% de `checkhound-4b-v2-cot` y el 3,50% de la cascada. En produccion sobre dominios claramente distintos al de entrenamiento conviene usar la cascada.
- Riesgo de alucinacion en la clasificacion: es un modelo generativo de tokens codificados; el autor reporta 0 salidas malformadas en las suites listadas, pero no se documentan tasas de error fuera de esas evaluaciones.
- Idiomas: solo ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: no se especifica la longitud de contexto en la informacion disponible, por lo que no debe asumirse mas alla de la del base Qwen3-4B sin verificar.
- Restricciones de licencia: Apache-2.0 permite uso comercial; conviene comprobar las condiciones del modelo base `mlx-community/Qwen3-4B-4bit` y de Qwen3-4B al redistribuir.
- Integridad: el adaptador debe cargarse verificando el SHA-256 publicado; la paridad de fusion solo esta auditada hasta `fused_weight λ = 0,1`.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta (modelo creado el 2026-12-28), sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WellDunDun/checkhound-4b-v2-fast
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Verificador CoT de la cascada: https://huggingface.co/WellDunDun/checkhound-4b-v2-cot
- Version con guardado visual: https://huggingface.co/WellDunDun/checkhound-4b-v4
- Version alojada mini v5: https://huggingface.co/WellDunDun/checkhound-mini-v5
- Codigo, CLI, hooks y suite de benchmarks: https://github.com/WellDunDun/checkhound
- Informe tecnico (PDF): https://github.com/WellDunDun/checkhound/blob/main/paper/checkhound_arxiv.pdf
