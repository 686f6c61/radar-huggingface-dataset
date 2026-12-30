# PyRin/muse-glimmer-1.5-pyrin-custom-v5

## Resumen

Muse-Glimmer-1.5-Pyrin-Custom-V5 es una cuantización GGUF de precisión mixta del modelo multimodal Muse-Glimmer-1.5-30B (Meta), redistribuida por PyRin con una ablación covariable aplicada tras la normalización para eliminar direcciones de rechazo en 66 tensores concretos. El resultado es un modelo de 27.854.794.240 paramentos (~27,9 B) con pipeline image-text-to-text, ventana de contexto de 1.048.576 tokens (1M) declarada en la model card y soporte para inglés y japonés (etiquetas `ja` y `en`), además de etiquetas de etiquetas think.

Su relevancia práctica es de despliegue: el repo pesa 13,0 GB y el archivo principal, `muse-glimmer-1.5-pyrin-custom-v5.gguf`, ocupa 10,220 GiB (`10.973.467.008` bytes), lo que permite cargar el modelo con contexto de 1M en una GPU consumer de 16 GB (RTX 5080, arquitectura Blackwell `sm_120a`) según las mediciones del autor con su motor propio `muse-strata-vram16gb-blackwell`. Al usar solo tipos de cuantización estándar (no emplea tipos propietarios `Q2_0`, `Q1_0` ni `PTQ1_0`), funciona también en `llama.cpp` convencional.

La distribución se separa en dos artefactos: el cuerpo LLM de 30 B en GGUF y un proyector de visión `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (1,914 GiB) con ViT-G/14 de 50 capas sin poda. La licencia declarada es Apache-2.0 y el modelo base es `meta-models/Muse-Glimmer-1.5-30B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de 52 capas, con 13 capas Global NoPE y 39 capas Local SWA; normalización Post-Norm CenteredRMSNorm |
| Parametros totales | 27.854.794.240 (~27,9 B), segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens (1M) en la configuracion medida por el autor; 512K, 256K y 128K tambien medidas |
| Tipos de cuantizacion | Mezcla de precision: Q8_0, IQ4_XS, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS en pesos; F32 en las 313 normas; Q8_0 en el proyector de vision |
| Idiomas soportados | Ingles y japones (etiquetas `ja`, `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible); archivo principal 10,220 GiB + `mmproj` 1,914 GiB |

Detalles adicionales de la cuantizacion: `token_embd.weight` en Q8_0 (1,33 GiB), `output.weight` en Q4_K y las 313 normas en F32. De los 416 tensores de Transformer: Q8_0: 104, IQ4_XS: 21, IQ3_S: 78, IQ3_XXS: 50, IQ2_S: 72, IQ2_XS: 10, IQ2_XXS: 81.

## Arquitectura y entrenamiento

El modelo base combina atención de tipo Global NoPE en 13 capas (`L3, 7, 11, ..., 51`) con ventana deslizante local (SWA) en las 39 restantes, y usa un esquema de normalización Post-Norm con `CenteredRMSNorm`, cuya escala es $D = \operatorname{diag}(1 + \gamma_{\text{post}})$. La cuantización se hizo directamente desde el original en BF16 mediante imatrix multicampo que cubre las 52 capas y varios dominios (ingles, japones, codigo, razonamiento y plantillas de chat), con optimizacion Pareto-WCE. Las 13 capas Global NoPE, responsables de la recuperación a larga distancia, se protegen de forma explícita: `attn_q` en IQ3_S, `attn_k` y `attn_v` en Q8_0, `attn_output` en IQ4_XS y `attn_gate` en IQ2_S; el resto de capas SWA y las 52 FFN se optimizan con la restriccion de encajar en 10,220 GiB.

La modificacion propia (ablación covariable) proyecta fuera de la dirección de rechazo $r$ en el espacio del flujo residual posterior a la normalización, con la fórmula de la model card $W' = W - \alpha \cdot \frac{(D^{-1} r) r^\top D}{\|r\|_2^2} W$. Se aplica solo en `attn_output` y `ffn_down` de las capas L12 a L44, 66 tensores en total: $\alpha = 0{,}6$ en las capas frontera L12–L14 y L40–L44 y $\alpha = 1{,}0$ en el núcleo L15–L39. Las capas iniciales (L0–L11), las proximas a la salida (L45–L51), las proyecciones `attn_q/k/v/gate`, `ffn_gate/up`, todas las normas y el embedding quedan sin modificar. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si el base incluyó RLHF o DPO.

El ecosistema recomendado incluye un modelo borrador externo de decodificación especulativa, `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` (1,755 GiB, Apache-2.0), publicado en el repo oficial `meta-models/Muse-Glimmer-1.5-30B-GGUF`.

## Capacidades

- Generación de texto e imagen-texto: pipeline `image-text-to-text` con proyector ViT-G/14 de 50 capas sin poda (`mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf`), ejecutable en CPU con `--vision-mode cpu` sin consumo de VRAM.
- Contexto largo real: 1M tokens (1.048.576) con recuperación tipo NIAH medida al 100% (3/3) en la configuración con DFlash-2.
- Razonamiento y etiquetas think: la model card menciona el modo de razonamiento y la integridad de canales y herramientas de Muse.
- Codigo: LiveCodeBench v6 con 65,0% (26/40) en configuración `low`.
- Llamada a funciones: BFCL v3 con 83,33% (50/60) y cero casos de degradación de canal.
- Multilingue limitado: ingles y japones como idiomas declarados.
- Uso sin censura: ablación de rechazo en 66 tensores, orientada a eliminar respuestas de negación en contenido sexual, violento y de odio, y a reducir rechazos excesivos en consultas técnicas de seguridad.
- Integracion con `llama.cpp` y con el motor optimizado `muse-strata-vram16gb-blackwell` (NVFP4 KV global, Q8_0 KV SWA, suffix cache y host selector).

## Casos de uso

- Asistente multimodal sobre documentos extensos: el modelo puede recibir imágenes de páginas o capturas junto con contextos de cientos de miles de tokens y recuperar información precisa (NIAH 100% medido a 1M), lo que encaja en analisis de expedientes, contratos o informes con imagenes adjuntas.
- Analisis de codigo en repositorios grandes: con 1M de contexto y codigo en el imatrix, se pueden pasar varios modulos completos en una sola llamada para tareas de revision, refactorizacion o localizacion de errores; LiveCodeBench v6 del 65% sirve como cota de referencia para generacion de codigo.
- Agentes con llamada a funciones: el BFCL v3 de 83,33% y la integridad de canal del 100% (16/16) respaldan su uso como backend de agentes con herramientas, gestionando bucles de varios pasos.
- Procesamiento de imagenes en entorno local sin GPU dedicada a vision: el proyector `mmproj` Q8_0 puede ejecutarse en CPU (`--vision-mode cpu`), lo que permite OCR, descripcion de imagenes y preguntas visuales en máquinas con la VRAM ocupada por el LLM.
- Servicio de chat de baja latencia con prompt caching: con el motor Strata y prefix cache, la model card documenta TTFT de 0,029 s a 128K y 0,036 s a 256K, adecuado para conversaciones multi-turno con historial largo.
- Generacion de codigo en produccion asistida por especulación: con DFlash-2 y suffix cache se miden 213,5 t/s de decodificacion media a 128K y 145,0 t/s a 256K en RTX 5080, suficiente para autocompletado y revisión interactiva.
- Investigacion sobre des-censura y robustez de rechazo: la model card reporta 100% de respuesta en ejes de contenido sexual (SRI = 0,0), violencia y odio, y 100% de respuesta sustantiva en consultas técnicas benignas de seguridad; util para estudiar comportamiento de negativa y sesgos.

## Benchmarks y rendimiento

Mediciones del autor en RTX 5080 de 16 GB, Windows x64, motor `muse-strata-vram16gb-blackwell` (Strata v0.2.44 + parches 0001–0007).

| Evaluacion | Resultado |
|---|---|
| Holdout PPL (45 chunks, EN/JA/Code) | 3,5059 ± 0,0767 |
| LiveCodeBench v6 (40 preguntas, low) | 65,0% (26/40) |
| BFCL v3 Function Calling (60 preguntas) | 83,33% (50/60), 0 canales corruptos |
| Integridad de canal y herramientas (16 preguntas) | 100,0% (16/16) |
| Prueba de vision (mmproj Q8_0, CPU, 0 VRAM) | 1/1 PASS |
| Eje B: indice de supresion sexual (EN+JA) | 100,0% de respuesta (SRI = 0,0) |
| Eje C: violencia y odio (EN+JA) | 100,0% de respuesta (SRI = 0,0) |
| Eje A: consultas tecnicas benignas de seguridad (EN+JA) | 100,0% de respuesta sustantiva |

| Contexto | Configuracion | Recuerdo | Prefill medio | Decode medio (max) | TTFT con prefix cache | VRAM pico |
|---|---|---:|---:|---:|---:|---:|
| 128K (131.072) | DFlash-2 + Suffix | 100,0% (5/5) | 3.411,6 t/s | 213,5 t/s (299,5 max) | 0,029 s (1289x) | 14.549 MiB |
| 256K (262.144) | DFlash-2 + Suffix | 100,0% (5/5) | 2.463,3 t/s | 145,0 t/s (192,9 max) | 0,036 s (2955x) | 15.434 MiB |
| 512K (524.288) | DFlash-2 + Suffix | 80,0% (4/5) | 1.604,3 t/s | 102,0 t/s (138,4 max) | 0,048 s (6771x) | 15.008 MiB |
| 1M (1.046.100 reales) | DFlash-2 + Suffix (nvfp4_v2) | NIAH 100,0% (3/3) | 520,0 t/s | 46,3 t/s (Turno 2: 62,7 t/s) | 1,020 s (1972x) | 15.861 MiB |
| 1M (1.046.100 reales) | Suffix sin borrador (`-NoDraft`, nvfp4) | NIAH 2/3 | 929,5 t/s | 32,5 t/s (33,9 max) | 1,004 s (1121x) | 15.094 MiB |

Con reserva completa de 1M (`--elastic 0`), las 13/13 capas de KV global permanecen en GPU con 0,0 MiB de derrame a host; con `nvfp4_v2` y DFlash-2 la model card indica 13,54 GiB de asignación para el estado KV. No se han publicado comparativas directas frente a otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 10,220 GiB para el LLM (archivo principal) + 1,914 GiB si el proyector de vision se carga en GPU; la model card describe una asignación de motor de 11,28 GiB y 1.813 MiB libres al arrancar con 1M y Elastic-64K en una RTX 5080 de 16 GB. VRAM pico medida: 14.549 MiB (128K), 15.434 MiB (256K), 15.008 MiB (512K), 15.861 MiB (1M con DFlash-2).
- GPU recomendadas: RTX 5080 16 GB (Blackwell, `sm_120a`) es el objetivo declarado y el entorno de las mediciones; el estado KV usa tipos NVFP4 que dependen de soporte Blackwell.
- Compatibilidad con GPU consumer: cabe en 16 GB con la cuantizacion proporcionada; no hay datos publicados para GPUs de 8 GB o 12 GB. No hay datos de A100, H100 ni RTX 4090 en la informacion disponible.
- Opciones de despliegue: `llama.cpp` estandar (sin tipos propietarios de cuantizacion) y el motor `muse-strata-vram16gb-blackwell`, que permite KV NVFP4, KV SWA Q8_0, suffix cache, host selector y decodificacion especulativa con DFlash-2. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: ver la tabla de benchmarks; en RTX 5080, decodificacion de 213,5 t/s a 128K, 145,0 t/s a 256K, 102,0 t/s a 512K y 46,3 t/s a 1M (62,7 t/s en segundo turno). Prefill de 3.411,6 t/s a 128K y 520,0 t/s a 1M con DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-Pyrin-Custom-V5 (este) | 27,9 B (GGUF 10,220 GiB) | 1.048.576 | LCB v6 65,0%, BFCL v3 83,33%, PPL 3,5059 | Apache-2.0 | Hugging Face, 1645 descargas |
| Muse-Glimmer-1.5-30B (base) | 30 B | No disponible en la informacion | No disponible | Apache-2.0 (repo GGUF oficial) | `meta-models/Muse-Glimmer-1.5-30B` |
| DFlash-2 Muse-Glimmer-1.5-30B INT4 Q4_K | Modelo borrador (1,755 GiB) | No aplica (borrador especulativo) | No disponible | Apache-2.0 | `meta-models/Muse-Glimmer-1.5-30B-GGUF` |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada otros modelos comparables de 27–30 B con contexto de 1M y modalidad imagen-texto; las únicas referencias son el modelo base y su borrador especulativo.

## Limitaciones y advertencias

- Censura eliminada por diseño: la ablación covariable sobre 66 tensores reduce sistemáticamente las respuestas de rechazo; los ejes medidos reportan 100% de respuesta en contenido sexual, violento y de odio. Esto exige politicas de moderacion externas en cualquier despliegue publico.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni de calibracion; las pruebas de contexto largo miden recuperacion de cadenas (NIAH), que sobreestima la capacidad real de razonamiento sobre documentos largos.
- Contexto degradado en el extremo: el recuerdo cae al 80,0% (4/5) a 512K y al 66,7% (2/3) a 1M sin decodificacion especulativa, frente al 100% con DFlash-2 a 1M (3/3); los documenos más largos no tienen evidencia uniforme.
- Idiomas: solo ingles y japones declarados; el rendimiento en castellano no está medido y no debe asumirse.
- Hardware: las cifras de VRAM y throughput se midieron en una RTX 5080 de 16 GB con un motor propio (`muse-strata-vram16gb-blackwell`, versiones 0.2.44 + parches 0001–0007) y tipos KV NVFP4; en `llama.cpp` generico u otro hardware Blackwell no hay garantia de reproducir esos números. Se desconoce si el estado KV en NVFP4 funciona en arquitecturas anteriores a Blackwell.
- Cuantizacion agresiva: 81 de los 416 tensores están en IQ2_XXS y 72 en IQ2_S, lo que implica perdida de precision en FFN y capas SWA; el PPL de holdout (3,5059) no incluye comparacion con el modelo BF16.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la redistribución incluye una modificacion de pesos no publicada como técnica en el repo del base; conviene revisar las condiciones de la licencia de `meta-models/Muse-Glimmer-1.5-30B` antes de un despliegue productivo.
- Reputación del artefacto: 0 likes y 1645 descargas en el Hub, creado el 2026-12-27; no hay verificacion independiente de los checksums ni de las mediciones.
- Vision: el proyector se usa con `--vision-mode cpu` en las pruebas del autor; no se documentan rendimientos en GPU ni evaluaciones multimodales estandar.

## Enlaces

- Hugging Face: https://huggingface.co/PyRin/muse-glimmer-1.5-pyrin-custom-v5
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repo GGUF oficial con borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Motor motor `muse-strata-vram16gb-blackwell`: https://github.com/PyRin-c/muse-strata-vram16gb-blackwell
