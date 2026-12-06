# saimcodes/Inkling-2-Mini-LA-Quant-GGUF

## Resumen
Inkling-2-Mini-LA-Quant-GGUF es una cuantización GGUF del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el desarrollador independiente Muhammad Saim (saimcodes). El modelo base es un MoE con 128 expertos, 26.070.390.272 parámetros totales y aproximadamente 1.600 millones de parámetros activos, organizado en 24 capas físicas que se despliegan como 48 capas virtuales mediante un núcleo de bucle 3x (Loop Core). Esta versión aplica una técnica propia denominada LA-Quant (Loop-Aware Mixed-Precision Quantization) combinada con destilación forward-KL de escalas de bloque GGUF diferenciable, y está pensada para ejecutarse sin parches en llama.cpp b12818 o superior.

La relevancia de esta ficha es doble. Por un lado, demuestra que un MoE de 26B con visión y decodificación especulativa puede caber en una GPU de consumo de 12 GB (RTX 3060) con menos de 2 GB de RAM de host, gracias a cuantizaciones agresivas de 2,4 y 2,6 bits por peso. Por otro, incluye artefactos auxiliares poco habituales en cuantizaciones comunitarias: un proyector visual en F16, un drafter de decodificación especulativa DSpark en Q8_0 y una imatrix de 618 fragmentos y 13 gramos decontaminada para reproducir la cuantización.

El pipeline declarado es image-text-to-text, la licencia es Apache-2.0 y el repositorio ocupa 47,2 GB. La model card reporta métricas concretas sobre una RTX 3060 de 12 GB con 16 GB de RAM, lo que permite evaluar el compromiso entre velocidad, precisión y consumo de VRAM con bastante granularidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 128 expertos y Loop Core 3x (24 capas fisicas, 48 virtuales) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | Aproximadamente 1.600 millones |
| Longitud de contexto | 16K por defecto en los comandos de la model card; hasta 64K configurable |
| Tipos de cuantizacion | GGUF LA-Quant a 2,4 bpw y 2,6 bpw; mmproj F16; drafter DSpark Q8_0; imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b12818+) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 128 expertos, 26,1B parámetros totales y unos 1,6B activos. Su rasgo estructural más distintivo es el Loop Core 3x: 24 capas físicas se recorren tres veces para producir 48 capas virtuales efectivas, lo que aumenta la profundidad de cómputo sin incrementar el número de parámetros. El pipeline image-text-to-text se materializa mediante un proyector multimodal separado (mmproj-F16.gguf) que acompaña a los pesos principales.

La cuantización LA-Quant aplica precisión mixta consciente del bucle y una fase de ajuste de escalas de bloque mediante destilación forward-KL diferenciable, anclada en L2. Según la model card, se parte del modelo sin podar (los 128 expertos se conservan íntegros), a diferencia de variantes como LA-REAP-64E-Coder que reducen el número de expertos. El repositorio incluye una imatrix de 618 fragmentos con 13 gramos decontaminados como artefacto de reproducibilidad para recuantizar. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento con niveles de esfuerzo configurables (la model card menciona "Thinking effort level" con valores como eff=0, eff=0.2).
- Generación de código: los benchmarks reportados incluyen HumanEval-164 y MBPP-100.
- Razonamiento matemático: se reportan resultados en GSM8K-60.
- Uso de herramientas (tool calling): Tool-100 con métricas separadas para formato no restringido y gramatical.
- Comprensión de imágenes y captura de pantalla: pipeline image-text-to-text con proyector mmproj.
- Grounding visual en píxeles crudos: la model card reporta pruebas Playwright con modos `som` y `coords` sobre capturas de 1280x800.
- Decodificación especulativa mediante el drafter DSpark incluido, con `--spec-type draft-dspark`.
- Capacidades multilingües: no disponible.

## Casos de uso
- Automatización de navegador y pruebas E2E: el modelo puede interpretar capturas de pantalla de 1280x800 y devolver coordenadas en píxeles (`coords`) o marcadores `som`, lo que permite integrarlo en pipelines Playwright para localizar elementos y hacer clic sin selectores CSS frágiles. La model card reporta 5/5 aciertos en 2,62 s con la variante 2,4 bpw.
- Asistente de código en estación de trabajo local: con 85,4% en HumanEval-164 y 82-83% en MBPP-100 a 2,4-2,6 bpw, es viable como autocompletado o generador de funciones en un equipo con RTX 3060, sin depender de APIs externas.
- Agente con tool calling en producción ligera: el 100% en Tool-100 (tanto no restringido como gramatical) permite construir agentes que invocan funciones con esquemas JSON en servidores modestos, usando llama-server con `--jinja`.
- Atención al cliente con contexto medio: la ventana de 16K por defecto (ampliable a 64K) admite conversaciones multi-turno con historial e instrucciones de sistema extensas, manteniendo el consumo en torno a 10,4-11,6 GB de VRAM según cuantización.
- Procesamiento de documentos con capturas: al combinar visión y texto, puede extraer información de facturas, formularios o paneles de control escaneados, describiendo el contenido y respondiendo preguntas sobre él.
- Resolución de problemas matemáticos y reasoning en local: con 93,3% en GSM8K-60 a 2,4 bpw, sirve para tutoría o verificación de cálculos en entornos sin conectividad.
- Prototipado de investigación sobre MoE con bucle: el Loop Core 3x y la conservación de los 128 expertos lo convierten en un banco de pruebas accesible para estudiar el efecto de la profundidad virtual y la cuantización agresiva en un solo GPU de consumo.

## Benchmarks y rendimiento
Resultados reportados en la model card sobre RTX 3060 12 GB + 16 GB RAM con llama.cpp b12818, configuración común `-ngl 99 -np 1 -lm none -fa on -ctk q8_0 -ctv q8_0 --cache-ram 0 --jinja`:

| Modelo | Tamano | 4K pp/tg | 64K pp/tg (VRAM) | DSpark n=2 (aceptacion, VRAM) | Playwright som / coords | HumanEval-164 | MBPP-100 | Tool-100 | GSM8K-60 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Unsloth UD-IQ2_XXS | 8,49 GB | no disponible | no disponible | 50,4 tok/s (48,2%, 11983 MiB) | 5/5 (2,90 s) / 5/5 (5,29 s) | 88,4% | 82,0% | 100% / 100% | 93,3% |
| Ora 2.6bpw | 8,45 GB | 937,7 / 47,9 | 336,8 / 34,4 (11461 MiB) | 51,6 tok/s (48,1%, 12031 MiB) | 5/5 (2,70 s) / 5/5 (4,96 s) | 87,8% | 78,0% | 100% / 100% | 91,7% |
| LA-Quant-2.6bpw | 8,44 GB | 929,6 / 49,2 | 340,2 / 35,3 (11563 MiB) | 55,2 tok/s (52,8%, 11837 MiB) | 5/5 (2,73 s) / 5/5 (4,78 s) | 85,4% | 83,0% | 100% / 100% | 88,3% |
| Ora 2.4bpw | 7,76 GB | 997,7 / 49,8 | 342,2 / 35,4 (10454 MiB) | 55,7 tok/s (52,8%, 11238 MiB) | 5/5 (2,80 s) / 5/5 (5,12 s) | no disponible | no disponible | no disponible | no disponible |
| LA-Quant-2.4bpw | 7,74 GB | 957,5 / 50,9 | 343,2 / 36,1 (10396 MiB) | 61,8 tok/s (62,2%, 11172 MiB) | 5/5 (2,62 s) / 5/5 (4,95 s) | 85,4% | 82,0% | 100% / 100% | 93,3% |
| LA-REAP-64E-Coder IQ4_XS | 7,74 GB | 1090,1 / 52,2 | 352,5 / 36,7 (10415 MiB) | 54,0 tok/s (56,5%, 11199 MiB) | 5/5 (2,89 s) / 1/5 (15,58 s) | 61,6% | 46,0% | 75% / 100% | 25,0% |

Notas: pp/tg indica tokens por segundo en prefill y generación. La variante 2.4bpw destaca en velocidad de decodificación especulativa (61,8 tok/s con 62,2% de aceptación) y en menor huella de VRAM a 64K (10.396 MiB); la 2.6bpw lidera MBPP-100 (83,0%) y grounding por coordenadas (4,78 s). Frente a Unsloth UD-IQ2_XXS, la 2.4bpw cede 3 puntos en HumanEval (85,4% frente a 88,4%) pero gana en velocidad especulativa y en MBPP (82,0% frente a 82,0%, empatado) y mantiene GSM8K en 93,3%.

## Requisitos de hardware
- VRAM estimada: 7,74 GB (2.4bpw) y 8,44 GB (2.6bpw) solo para pesos; con contexto de 16K y drafter DSpark, la model card reporta 11.172 MiB (2.4bpw) y 11.837 MiB (2.6bpw) en RTX 3060.
- A 64K de contexto sin DSpark: 10.396 MiB (2.4bpw) y 11.563 MiB (2.6bpw).
- GPU recomendadas: RTX 3060 12 GB como objetivo declarado; cualquier GPU con 12 GB o más (RTX 4070, RTX 4080, RTX 4090, A100, H100) debería ejecutarlo con mayor margen y throughput.
- Cabe en GPU de consumo: sí, en modelos de 12 GB o superiores; con 8 GB no hay confirmación en la información disponible.
- RAM de host: la model card indica menos de 2 GB con `-lm none -np 1 -ctk q8_0 -ctv q8_0 --cache-ram 0`; sin `-lm none` en Windows 11, el RSS puede inflarse hasta unos 9,7 GB.
- Opciones de despliegue: llama.cpp b12818 o superior (llama-server), con soporte de `--mmproj`, `--spec-type draft-dspark`, `-fa on`, cuantización de caché KV q8_0 y plantilla Jinja. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Throughput estimado: 50,9 tok/s de generación y 957,5 tok/s de prefill a 4K con 2.4bpw; 49,2 tok/s y 929,6 tok/s con 2.6bpw. Con DSpark n=2, 61,8 tok/s (2.4bpw) y 55,2 tok/s (2.6bpw).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP-100 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| LA-Quant-2.4bpw (esta ficha) | 26,1B totales / ~1,6B activos | 16K-64K | 85,4% | 82,0% | 93,3% | Apache-2.0 | GGUF en HF |
| LA-Quant-2.6bpw | 26,1B totales / ~1,6B activos | 16K-64K | 85,4% | 83,0% | 88,3% | Apache-2.0 | GGUF en HF |
| Unsloth UD-IQ2_XXS | 26,1B totales / ~1,6B activos | no disponible | 88,4% | 82,0% | 93,3% | Apache-2.0 (heredada) | GGUF en HF |
| Ora 2.6bpw | 26,1B totales / ~1,6B activos | no disponible | 87,8% | 78,0% | 91,7% | no disponible | GGUF en HF |
| LA-REAP-64E-Coder IQ4_XS | 26,1B (podado a 64 expertos) | no disponible | 61,6% | 46,0% | 25,0% | Apache-2.0 | GGUF en HF |

Las alternativas comparadas son otras cuantizaciones del mismo modelo base, no arquitecturas distintas. La variante LA-REAP-64E-Coder, al podar de 128 a 64 expertos, pierde de forma acusada en código, matemáticas y grounding visual, lo que respalda la decisión de LA-Quant de conservar los 128 expertos.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; la model card no documenta evaluación de sesgos ni de toxicidad.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo conversacional y de razonamiento, es esperable en tareas abiertas, pero no hay datos específicos.
- Idiomas soportados: no disponible; no se puede garantizar calidad fuera del inglés sin evaluación propia.
- Cuantización agresiva: 2,4 y 2,6 bpw están por debajo de los 4 bits habituales; la model card muestra una caída de HumanEval de 85,4% frente al 88,4% de UD-IQ2_XXS, y GSM8K baja a 88,3% en 2.6bpw. Para tareas sensibles a precisión conviene validar con la variante de mayor bpw o con pesos sin cuantizar.
- Dependencia de versión: requiere llama.cpp b12818 o superior; versiones anteriores pueden no soportar `--spec-type draft-dspark` ni el formato LA-Quant.
- Consumo de VRAM ajustado: en RTX 3060 12 GB con DSpark y 16K de contexto se llega a 11.172-11.837 MiB, dejando poco margen para el compositor gráfico de Windows; la model card recomienda `-np 1 -lm none` para evitar inflar la RAM de host.
- Repositorio de 47,2 GB: la descarga completa es pesada; conviene bajar solo los archivos necesarios (`hf download` selectivo).
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones del modelo base thinkingmachines/Inkling-2-Mini; conviene revisar la model card original por si añade restricciones adicionales.
- Autoría comunitaria: la cuantización la mantiene un desarrollador individual, no el equipo del modelo base; la reproducibilidad depende de los artefactos publicados (imatrix, SHA256SUMS) y del repositorio GitHub saim-x/inkling-prune.

## Enlaces
- Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-Quant-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de código, cuantizador y benchmarks: https://github.com/saim-x/inkling-prune
- Informe técnico: https://github.com/saim-x/inkling-prune/blob/main/docs/TECHNICAL_REPORT.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
