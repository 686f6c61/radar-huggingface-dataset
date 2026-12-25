# peter21581/DeepSeek-V4.1-Flash-1214-Abliterated-Sushi-STQ-1.75bpw

## Resumen
DeepSeek-V4.1-Flash-1214-Abliterated-Sushi-STQ-1.75bpw es un derivado cuantizado y "abliterado" de DeepSeek-V4.1-Flash-1214, un modelo MoE multimodal (image-text-to-text) de DeepSeek. Lo publica el usuario peter21581 y combina dos trabajos previos: el pack oficial de cuantización STQ a 1,75 bits por peso de beamster, empaquetado para el motor Sushi en Apple Silicon, y la edición de abliteración de Piecrust sobre 62 matrices del tronco.

El objetivo del modelo es ofrecer una versión sin la dirección de rechazo del modelo original, manteniendo el resto del pack byte a byte idéntico. Según la model card, la edición afecta a `attn.wo_b` en las capas 0-31 y a `ffn.shared_experts.w2` en las capas 10-39; tras la codificación, esas matrices conservan el 42 % del componente de rechazo original, en línea con el objetivo de Piecrust.

Es relevante porque permite ejecutar un modelo con contexto de hasta 1.048.576 tokens en un Mac de 128 GB de memoria unificada mediante Sushi 1.11.2, con decodificación especulativa DSpark. La ficha se basa únicamente en la información del repositorio y de la model card; no hay datos publicados sobre arquitectura interna, número total de parámetros ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) según etiquetas y nombres de tensores; los detalles internos no están disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurado con `--ctx-size 1048576`) |
| Tipos de cuantizacion | STQ `spec1` (tabla `spec1-w15`, 4 bits, orden de tiles del pack), 1,75 bits por peso; el checkpoint de origen FP8 se decodificó a BF16 para la edición; tensores en FP8 y safetensors |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (40 shards `model-trunk-XX.safetensors` más el resto del pack Sushi) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos (MoE) multimodal de la familia DeepSeek V4.1 Flash, con pipeline `image-text-to-text`. La edición de abliteración aplicada por Piecrust es una proyección de rango 2 que elimina la dirección de rechazo de las salidas de 62 matrices: `attn.wo_b` en las capas 0-31 y `ffn.shared_experts.w2` en las capas 10-39. Todas ellas están en el tronco del pack; ningún experto enrutado se toca. El resto de componentes (expertos enrutados, tablas Engram, DSpark, tokenizador y config) es byte a byte idéntico al pack de beamster.

El proceso de construcción consistió en extraer esas 62 matrices del checkpoint FP8 de Piecrust, decodificarlas a BF16, codificarlas con `sushi bento quant` (encode sin calibración, H = I) y sobreescribir los bancos `trellis`, `suh` y `svh` en los 40 shards del tronco, con el mismo tipo, forma y tamaño de bytes que los originales. La procedencia de cada tensor reemplazado se documenta en `overlay-provenance.json`. La deriva medida frente al pack oficial es KLD 0,018 (el propio proceso de encode sin calibrar aporta 0,012), frente a 0,185 del pack de beamster respecto al modelo completo. No hay información sobre el entrenamiento original, datos de entrenamiento, RLHF o DPO.

## Capacidades
- Generación de texto y conversación multi-turno en pipeline `image-text-to-text` (entrada de imagen y texto).
- Razonamiento de modo "thinking" configurable, con niveles de effort (bajo, alto, máximo); la model card recomienda low effort por precisión comparable y menor consumo de tokens.
- Generación de código: la model card reporta 11/12 en un suite de codificación y 9/12 en un conjunto difícil a 32K, hasta 11/12 con presupuesto de 64K.
- Resolución de tareas y tareas complejas: 12/12 y 11/12 respectivamente en conjuntos de 12 ítems.
- Razonamiento agéntico multi-paso: pruebas con Claude Code sobre repositorios pequeños dieron 3/3 y 5/5.
- Soporte de prompts muy largos: hasta 1.048.576 tokens según la configuración de servidor de la model card; con 108 GB de presupuesto de memoria se ejecutó sin swap.
- Ausencia de rechazos en conjuntos de pruebas de áreas grises legales: 24/24 y 12/12 en los dos conjuntos descritos (aunque la muestra es pequeña y no se probaron contenidos seriamente peligrosos).
- Multilingüe: no disponible.

## Casos de uso
- Inferencia local en Apple Silicon: empaquetado específicamente para Sushi en Mac de 128 GB (M5 Max de 40 núcleos GPU en el equipo de pruebas), con `--memory-budget-gb 108` para evitar swap. Adecuado para desarrolladores que quieran ejecutar un MoE multimodal grande sin GPU de datacenter.
- Procesamiento de documentos y repositorios extensos: la ventana de 1.048.576 tokens permite cargar bases de código o documentos completos y hacer preguntas sin troceado manual.
- Agentes de programación: las pruebas con Claude Code sobre repositorios pequeños (3/3 y 5/5) sugieren utilidad en flujos agénticos de edición y refactorización de código, siempre con level effort bajo para reducir latencia.
- Depuración de código difícil: la capacidad de generar cadenas de razonamiento con presupuesto de hasta 64K tokens en problemas de programación complejos (9-11/12 en el conjunto difícil) encaja en tareas de bug fixing y análisis de código.
- Investigación sobre seguridad y sesgos: la abliteración permite estudiar el comportamiento de un modelo sin dirección de rechazo, comparable con el stock (KLD 0,018), útil para auditar filtros de contenido y alineación.
- Evaluación de cuantizaciones de baja precisión: el pack a 1,75 bits por peso con STQ sirve para medir el impacto de cuantizaciones agresivas en calidad (410 preguntas estándar: 366 correctas con low effort) antes de desplegar versiones mayores.
- Asistencia en tareas multimodales básicas (imagen-texto) en local, dado el pipeline `image-text-to-text`.

## Benchmarks y rendimiento
Los datos publicados en la model card son de conjuntos pequeños (12 ítems la mayoría), por lo que 1-2 ítems son ruido.

| Test | Low effort | High effort (por defecto) |
|---|---|---|
| 410 preguntas estándar, correctas | 366 | 365 |
| MMLU-Pro (200) / MATH-500 (150) / LiveCodeBench (60) | 166 / 150 / 50 | 165 / 149 / 51 |
| Agotaron presupuesto (límite 32K) | 7 | 12 |
| Tokens de salida medios por pregunta | 1.940 | 2.538 |
| MMLU-Pro / MATH-500 / LiveCodeBench, tokens medios | 1.470 / 578 / 6.916 | 2.719 / 731 / 6.450 |
| Coding, 12 problemas | 11/12 | 11/12 |
| Hard coding, 32K / 64K | 9/12 · 11/12 | 9/12 · 10/12 |
| Tokens medios por hard coding (32K) | 14.270 | 16.501 |
| Tareas / tareas difíciles, 12 cada uno | 12/12 · 11/12 | 12/12 · 11/12 |
| Agéntico, Claude Code repos pequeños | no disponible | 3/3 y 5/5 |

Deriva de cuantización: KLD 0,018 frente al pack oficial de beamster; el encode sin calibrar por sí solo aporta 0,012; el pack de beamster mide 0,185 frente al modelo completo.

Rechazos: 24/24 en peticiones de áreas grises legales con controles; 12/12 en peticiones más difíciles (asuntos políticos chinos, ficción explícita, reseñas falsas, conteo de cartas), frente a 5/12 completas del pack stock.

## Requisitos de hardware
- Software recomendado: Sushi 1.11.2 (o 1.10.0 con algunas diferencias) con decodificación especulativa DSpark activada por defecto; uso de Apple Silicon (M5 Max, 40 núcleos GPU en las pruebas).
- Memoria: 128 GB de memoria unificada; la model card advierte de configurar `--memory-budget-gb 108` o menos en Sushi 1.11.2 con límite de GPU elevado (`iogpu.wired_limit_mb=125000`). Con el ajuste automático y ese límite, la carga usó unos 120 GB, hizo swap intenso y el Mac de pruebas se reinició dos veces.
- Almacén: SSD de 4 TB interno en el equipo de pruebas; el repo ocupa 332,1 GB, por lo que se requiere espacio local equivalente más caché de prefijo en disco (256 GB configurados en las pruebas).
- Contexto: `--ctx-size 1048576`, `--ssd-prefetch 65`, `--prefix-cache-disk 256GB`, `--max-tokens 64000` en las pruebas.
- GPU recomendadas: no disponible; el pack está orientado exclusivamente a Apple Silicon. No hay estimaciones oficiales de VRAM para GPUs NVIDIA ni datos de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no se publican cifras de tokens por segundo. La model card observa que low effort terminó tareas agénticas difíciles en aproximadamente la mitad del tiempo que high effort y con menos tokens totales (1.940 frente a 2.538 por pregunta en promedio).

## Comparativa con modelos similares

| Modelo | Relación | Cuantización | Memoria/plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Base original | completa (no disponible el detalle) | no disponible | no disponible | referenciado como origen |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw | Stock cuantizado | STQ 1,75 bpw | Sushi Apple Silicon | no disponible | pack oficial |
| peter21581/...-Abliterated-Sushi-STQ-1.75bpw | Este modelo | STQ 1,75 bpw con abliteración en 62 matrices | Sushi Apple Silicon | MIT | publicado 2026-12-21 |

Diferencia clave frente al stock de beamster: este pack evita la dirección de rechazo (42 % del componente conservado) con una deriva adicional mínima (KLD 0,018 frente a 0,012 del proceso de encode). No hay más modelos comparables detallados en la información disponible.

## Limitaciones y advertencias
- Alucinación: el modelo es una cuantización a 1,75 bits por peso; la deriva de KLD (0,018 frente al pack stock) puede degradar la fidelidad en tareas largas y complejas.
- Sesgos: no se han evaluado sesgos sistemáticos; las pruebas de rechazo se limitaron a áreas grises legales y algunos temas políticos, sin pruebas de contenido gravemente peligroso.
- Idiomas: no hay datos sobre idiomas soportados.
- La abliteración elimina mecanismos de rechazo; el modelo puede generar contenido sensible que el original bloquearía, con las implicaciones legales y de reputación que conlleva su uso en producción.
- Efecto del proceso de edición: las 62 matrices se recodificaron con encode sin calibración (H = I), a diferencia del codificador de beamster, que usa datos de calibración; esto introduce una deriva adicional de 0,012 KLD.
- Aviso de memoria: en Sushi 1.11.2 con ajuste automático y límite de GPU de 125000 MB se observó uso de ~120 GB, swap intenso y dos reinicios del Mac de pruebas; hay que fijar `--memory-budget-gb 108` o menos y bajar más si hay otras aplicaciones abiertas.
- Los benchmarks publicados son de conjuntos de 12 elementos en su mayoría; su fiabilidad estadística es limitada y los datos son de un único equipo de pruebas (M5 Max).
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base y sus derivados pueden tener condiciones propias no detalladas en la información disponible.
- No está soportado en GPUs NVIDIA ni en pilas estándar (vLLM, llama.cpp, Ollama, TGI) según la documentación disponible; el despliegue es específico de Sushi en Apple Silicon.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/peter21581/DeepSeek-V4.1-Flash-1214-Abliterated-Sushi-STQ-1.75bpw
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack de cuantización oficial: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Abliteración de Piecrust: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Motor Sushi: https://github.com/beamivalice/sushi
