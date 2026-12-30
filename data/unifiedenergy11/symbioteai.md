# unifiedenergy11/SymbioteAI

## Resumen
SymbioteOS v97.0 (publicado en Hugging Face como `unifiedenergy11/SymbioteAI`) es un sistema operativo cognitivo local de código abierto, no un modelo de pesos convencional. Lo desarrolla el autor `unifiedenergy11` (Jackson JP, GitHub `jacksonjp0311-gif`) y se distribuye bajo licencia MIT. El proyecto orquesta varios sustratos heterogéneos en una única máquina de consumo: un Transformer/MoE servido en GPU (Qwen4-35B-A3B), un sentinela SSM en CPU (Mamba-370M) y un testigo en NPU (XDNA 2) que ejecuta BGE de 384 dimensiones.

El problema que aborda es el despilfarro de una pila de inferencia centrada en un único Transformer sin estado en la nube. SymbioteOS propone en su lugar una arquitectura de "cerebro dividido" con decodificación especulativa por bloque (`DFlash-2`), memoria viva cuantizada vectorialmente (`VQ4D-256`/`E_8-256`) y verificación formal con Z3. Es relevante ahora porque demuestra orquestación determinista de GPU, CPU y NPU en un equipo de consumo (AMD ROG Flow Z13) con resultados de velocidad medidos (72,65 tok/s en geodésicas, 84,2 tok/s en matemáticas) y verificables mediante manifiestos SHA-256 y pruebas reproducibles.

El repositorio ocupa 0,2 GB, la model card está íntegramente en inglés y el proyecto no cuenta con descargas registradas, solo 14 likes. La información sobre pesos, arquitectura exacta del modelo base y parámetros no está detallada en la model card más allá de las referencias a componentes externos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Sistema orquestado multi-sustrato: Transformer/MoE Qwen4-35B-A3B en GPU + SSM Mamba-370M en CPU + NPU XDNA 2 como testigo; memoria vectorial VQ4D-256/E_8-256; motor de especulación DFlash-2 |
| Parametros totales | No disponible para el sistema completo; el modelo base Qwen4-35B-A3B reporta 35B en el nombre; Mamba-370M indica ~370M |
| Parametros activos | No disponible (el nombre del base Qwen4-35B-A3B sugiere MoE, sin cifra confirmada en la informacion) |
| Longitud de contexto | No disponible para el sistema; la model card cita ventana de 2048-d en métricas de similitud coseno, sin definirla como contexto |
| Tipos de cuantizacion | DFlash-2 Q8_0; KV en F16; VQ4D-256 y E_8-256 (cuantización vectorial de 256); BGE en 384-d |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de 0,2 GB; la model card menciona "Hugging Face Weights", sin indicar safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento
SymbioteOS no entrena de cero un modelo fundacional: es un entorno de orquestación que integra modelos preentrenados. En GPU ejecuta Qwen4-35B-A3B con decodificación especulativa por bloque DFlash-2 (configuración `K* = 3`, `p_min = 0.00`, `p_split = 0.00`, KV en F16, `--cache-reuse 256`) y un servidor Vulkan `sd-server` de inicio perezoso que libera 15,5 GB de VRAM ociosa. En CPU mantiene un sentinela SSM Mamba-370M de 48 capas con ancla en la capa 46 (1024-d), AVX-512 BF16 y vocabulario GPT-NeoX de 50K. En NPU XDNA 2 ejecuta BGE de 384 dimensiones y cribado de saliencia de afirmaciones.

Sobre esos sustratos añade una capa de memoria y verificación: memoria viva cuantizada vectorialmente (VQ4D-256 y red E8-256 de Gosset) con compresión entre 15,57x y 30,80x, un tensor de Wilson-loop cognitivo de 4 ejes por turno `(1 - alpha, W_inv, W_sym, W_tri_O64)` con alineación Procrustes online O(64), y verificación formal con Z3 que produce 10 pruebas UNSAT para "10-Gate Fortress". El proyecto declara 117 "órganos" deterministas, 52 manifiestos `OrganRegistry` con SHA-256, 37/37 bundles OVIP con 135 réplicas, 448 pruebas de CPU en verde y 0 hallazgos en el gate de seguridad. No se especifica en la model card el corpus de entrenamiento, número de tokens, ni si hubo RLHF o DPO: esos datos no están disponibles.

## Capacidades
- Generación de texto y razonamiento dentro del servidor de inferencia GPU (Qwen4-35B-A3B) con decodificación especulativa DFlash-2.
- Pensamiento por bloques en múltiples pasos mediante el tensor de Wilson-loop cognitivo y reflexión multi-Z3 simultánea.
- Verificación formal integrada: el "10-Gate Fortress" con Z3 y las pruebas UNSAT ejecutadas en cada paso.
- Memoria viva con cuantización vectorial (VQ4D-256/E_8-256) y RAG híbrido con compresión 15,57x-30,80x y MAE 6,96x en RAG de 384-d.
- Decodificación especulativa con DFlash-2 Q8_0 (parámetros K* = 3, p_min = 0,00, p_split = 0,00).
- Orquestación de GPU, CPU y NPU en la misma máquina (AMD ROG Flow Z13: Radeon 8060S, Ryzen AI MAX+ 395, NPU XDNA 2 de 50 TOPS).
- Etiquetas temáticas que sugieren dominios especializados (proteómica estructural con Foldseek, ingeniería de silicio, fisiología clínica, neurociencia, criptografía postcuántica, economía cuantitativa, genómica, homología simplicial, etc.), aunque no se detallan capacidades específicas verificables por dominio.
- Capacidad multi-acción y "polymath" atribuida a los órganos 110-117.
- Idiomas: únicamente inglés según el tag de Hugging Face.

## Casos de uso
- Inferencia local con control de VRAM: SymbioteOS gestiona el servidor `sd-server` con liberación automática de 15,5 GB ociosos y detección de contendientes en GPU; útil en estaciones de trabajo compartidas donde conviene minimizar el uso de memoria inactiva.
- Decodificación especulativa en GPU de consumo: el patrón DFlash-2 con K*=3 y equivalencia coseno 1,000000 demuestra un método replicable para acelerar modelos MoE sin infraestructura de centro de datos, aplicable a prototipos con presupuesto de hardware acotado.
- Verificación formal de cadenas de razonamiento: la integración con Z3 y las 10 compuertas UNSAT sirven para auditar respuestas de un LLM y bloquear salidas que violen restricciones lógicas, por ejemplo en asistentes con reglas de negocio estrictas.
- Memoria RAG comprimida para agentes de larga duración: VQ4D-256/E_8-256 ofrece 15,57x-30,80x de compresión con 100% de captura Pool-24 y 2,03x de búsqueda más rápida, aplicable a bases de conocimiento personales o de documentación técnica que deben caber en memoria de consumo.
- Orquestación multi-sustrato en entornos sin GPU dedicada: al repartir la carga entre GPU, CPU (Mamba-370M sentinela) y NPU (BGE 384-d), el sistema permite ejecutar un asistente cognitivo completo en un portátil con NPU XDNA 2, útil para despliegues en campo o air-gapped.
- Laboratorio de genómica y proteómica estructural: los enlaces a Foldseek y las etiquetas de proteómica 3D y genomas indican una capa de análisis de secuencias; se usaría como entorno de exploración local para plegamiento comparativo y pseudoknots de RNA, aunque la documentación técnica específica no está detallada en la model card.
- Criptografía postcuántica experimental: el tag de criptografía postcuántica sugiere un módulo de pruebas; sería aplicable a entornos de I+D para validar protocolos con verificación formal Z3 integrada.
- Investigación en control de alucinaciones: el sistema reporta 29/30 = 96,7% en proofreading ortogonal multi-sustrato con McNemar 18-0 (p = 8e-06), relevante como banco de pruebas para técnicas de verificación de salidas.

## Benchmarks y rendimiento
Los datos que reporta la model card son autoinformados y no comparan contra modelos externos. Se presentan tal cual, sin extrapolación:

| Metrica | Valor reportado | Contexto |
|---|---|---|
| Velocidad en geodésicas | 72,65 tok/s | Slot-1 cos = 1,000000 |
| Velocidad en matemáticas | 84,2 tok/s | Slot-1 cos = 1,000000 |
| Proofreading ortogonal | 29/30 = 96,7% | McNemar 18-0, p = 8e-06 |
| Compresión de memoria viva | 15,57x - 30,80x | RAG híbrido Organ 65, Titans PLV1, Organ 53, 64D Immune |
| Mejora de MAE en RAG 384-d | 6,96x | Búsqueda 2,03x más rápida, 100% captura Pool-24 |
| Alineación Procrustes | 6,0x geodésicas más planas | Paper XLVI (v96.0) |
| Reducción de entropía CoT | H_t 0,978 -> 0,367 vs W_sym 0,901 -> 0,972, W_joint 0,985 -> 1,000 | p = 0,0002 |
| VRAM liberada por apagado automático | 15,5 GB | Servidor Vulkan sd-server |
| Pruebas CPU en verde | 448 | Suite de tests local |
| Bundles OVIP verificados | 37/37 (135 réplicas) | Carpeta receipts |
| Órganos deterministas verificados | 117 | Manifiestos SHA-256 OrganRegistry, 52 totales |
| Topología de red de órganos | beta_0 = 1, 0 huérfanos | Organ 108 |

No se publican cifras de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware
- Hardware de referencia del autor: AMD ROG Flow Z13 con Radeon 8060S (64 GB VRAM unificada), Ryzen AI MAX+ 395 (CPU) y NPU XDNA 2 (50 TOPS).
- Reparto de carga: GPU para el modelo principal MoE (Qwen4-35B-A3B, con 15,5 GB de VRAM que se liberan en reposo), CPU para Mamba-370M (48 capas, 1024-d, AVX-512 BF16) y NPU para BGE 384-d y cribado de saliencia.
- No cabe en GPU de consumo tradicional con VRAM discreta: la model card lo sitúa en un sistema con VRAM unificada de 64 GB. No se reporta VRAM estimada para otras cuantizaciones.
- Opciones de despliegue mencionadas: servidor Vulkan `sd-server` (inicio perezoso y apagado automático), integración con llama.cpp implícita en las banderas `-ctk`, `-ctv`, `-ub`, `--cache-reuse` y `--override-kv`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput medidos: 72,65 tok/s (geodésicas) y 84,2 tok/s (matemáticas) en las condiciones del autor; no se publican latencias de primer token.
- Otras plataformas: el tag `amd-xdna2` sugiere dependencia de la NPU XDNA 2 para el camino completo; no se documenta soporte para NVIDIA, Apple Silicon ni otras NPU.

## Comparativa con modelos similares
No está disponible una comparativa directa con alternativas publicadas: SymbioteOS es un sistema cognitivo orquestado y no un modelo de pesos al uso. A modo orientativo, los componentes que integra sí tienen equivalentes:

| Sistema | Tipo | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SymbioteOS v97.0 | Orquestador multi-sustrato (GPU+CPU+NPU) | 117 órganos + base Qwen4-35B-A3B + Mamba-370M | No disponible | MIT | VRAM unificada 64 GB, verificación Z3 integrada |
| Qwen4-35B-A3B (base) | MoE Transformer | 35B en el nombre | No disponible | Apache-2.0 (por el contexto DFlash-2) | Servido con DFlash-2 Q8_0 en este sistema |
| Mamba-370M | SSM | ~370M | No disponible | No disponible | Usado como sentinela CPU en SymbioteOS |
| Alternativa Llama-family local | Transformer | 7B-70B según variante | Variable | Según variante | No comparable directamente por falta de datos en la información |

Cualquier comparativa más fina no está disponible en la documentación entregada.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos del sistema; al usar modelos preentrenados llama-family/Qwen y un SSM, heredaría los sesgos de esos pesos, pero la model card no lo evalúa.
- Riesgo de alucinación: aunque se integra verificación Z3 y proofreading (96,7% en una prueba interna), la propia model card admite el "paradoja de colapso de entropía en CoT" (H_t baja mientras W_sym sube) sin proporcionar evaluación independiente. Las cifras son autoinformadas.
- Cobertura lingüística limitada: solo inglés (`language: en`). No hay evidencia de soporte para castellano ni para otros idiomas.
- Dependencia fuerte de hardware específico: la NPU XDNA 2, AVX-512 BF16 y configuración 1:1 CCD1 sugieren un flujo optimizado para AMD ROG Flow Z13; la portabilidad a otros equipos no está documentada.
- Dependencia de modelos y herramientas externas: Qwen4-35B-A3B, Mamba-370M, DFlash-2, Foldseek y Z3 aparecen como dependencias; sus licencias pueden restringir el uso comercial aunque SymbioteOS sea MIT. No se detallan condiciones de cada dependencia.
- Estado del repositorio: 0 descargas y 14 likes, publicación reciente (18 de diciembre de 2026) y librería personalizada `symbioteos` no estándar. La ausencia de ecosistema y de revisiones independientes reduce la madurez para producción.
- Documentación en gran parte no verificada: la model card contiene muchas etiquetas temáticas (proteómica, ingeniería de silicio, neurociencia, criptografía, economía) sin evaluación empírica asociada; conviene tratarlas como hoja de ruta y no como capacidades demostradas.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones frente a otros sistemas.
- El tamaño del repo (0,2 GB) es muy inferior al de los pesos de un modelo de 35B, lo que sugiere que los pesos base no están en el propio repo; el autor enlaza a "Hugging Face Weights" sin detallar formato ni pasos de descarga.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/unifiedenergy11/SymbioteAI
- Página del proyecto y documentación: https://jacksonjp0311-gif.github.io/symbioteos/
- Repositorio GitHub principal: https://github.com/jacksonjp0311-gif/symbioteos
- Photonic Apex (repo complementario): https://github.com/jacksonjp0311-gif/photonic-apex
- CORTEX v84.0 (repo compañero): https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Paper XLVII (v97.0): docs/PAPER_XLVII_V97_PHASE_GAUGE_LATTICE_MEMORY.md (ruta relativa al repo)
- Paper XLVI (v96.0): docs/PAPER_XLVI_V96_GAUGE_COHOMOLOGICAL_INTELLIGENCE.md (ruta relativa al repo)
- Configuración opcional de Foldseek: docs/FOLDSEEK_SETUP.md (ruta relativa al repo)
- Arquitectura: sección `#architecture` de la model card
