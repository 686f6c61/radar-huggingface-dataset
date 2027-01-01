# Xylolabs/GLM-4.7-Flash-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tensix-BFP4 es una cuantización en bloque de punto flotante (BFP4) del modelo zai-org/GLM-4.7-Flash, empaquetada en formato de baldosas para aceleradores Tenstorrent Tensix (arquitectura Blackhole). La publica Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye bajo licencia MIT heredada del modelo base. El objetivo es ejecutar un modelo MoE de gran tamaño en hardware de bajo consumo: el peso empaquetado ocupa 20,691 GB y el despliegue medido sobre dos chips p300c a 180 W TDP alcanza 90,7 W en decodificación trazada.

La relevancia práctica está en que no es un checkpoint para GPU convencional: los pesos están empaquetados como `bfloat4_b` (formato de bloque con un bit de signo, dos bits de exponente compartido y un bit de mantisa), con MLA, MLP denso y MLP enrutado/compartido cuantizados y el resto en bf16/float32. Requiere el ecosistema `tensix-runner`/`ttnk`/`tt-metal` (versión v0.5.3 o posterior para decodificación trazada); para usar en Transformers hay que desempaquetar las baldosas a BF16 con `python -m tensix_bfp.packed unpack`.

El autor reporta una divergencia media KL de 0,093059 respecto al BF16 del modelo base, medida sobre 16.288 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm4_moe_lite`), cuantizacion BFP4 por bloques con MLA |
| Parametros totales | no disponible (el recuento del Hub es sin verificar y no refleja el tamaño real) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones del autor usan `max_seq=4224`) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en MLA, MLP denso y MLP enrutado/compartido; resto en `bf16` y `float32` |
| Idiomas soportados | en, zh (las pruebas de KL incluyen además coreano) |
| Licencia | MIT (heredada del modelo base; `NOTICE` documenta la revisión de origen y los cambios) |
| Formato de pesos | pesos empaquetados en baldosas para Tensix (`bfp4-packed/`); desempaquetables a BF16 para safetensors/Transformers |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-4.7-Flash, un transformer MoE con atención de latente multi-cabeza (MLA) y capas MLP tanto densas como enrutadas y compartidas. Esta versión no reentrena ni hace fine-tuning: aplica cuantización post-entrenamiento (el repositorio de herramientas se llama `tensix-bfp-gptq`) y reempaqueta los tensores en el diseño de baldosas que consumen los núcleos Tensix a través de `ttnn`/`tt-metal`. La innovación destacable es precisamente esa doble operación: BFP4 reduce el peso a 20,691 GB empaquetados y el empaquetado por baldosas evita transposiciones en tiempo de ejecución.

No hay información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni detalles del proceso de cuantización (calibración, número de grupos, recorte) más allá de la cifra de KL y de la descripción de qué módulos quedan en bf16/float32. El runner soporta decodificación trazada (`--trace`) y paralelismo de tensor (TP4) sobre cuatro chips.

## Capacidades

- Generación de texto autoregresiva en inglés y chino.
- Razonamiento y generación de código heredados del modelo base GLM-4.7-Flash; el autor no publica evaluaciones específicas de estas capacidades tras la cuantización.
- Integración en agentes de programación mediante instrucciones de arranque rápido para `tensix-runner`.
- Ejecución en aceleradores Tenstorrent Blackhole (`p300c`) con 1, 2 o 4 chips, incluyendo decodificación trazada y TP4.
- Alias corto `glm4.7:flash` en el entorno oTensix.
- Soporte de ventana de hasta 4.224 posiciones en las mediciones publicadas; no se documenta el máximo del modelo base.
- No se documentan tool calling, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en servidores Tenstorrent: dos chips p300c generan 74,01 tok/s con contexto de 4.096 tokens consumiendo 90,7 W (0,930 J/token), lo que permite desplegar un MoE grande en un presupuesto térmico de nodo de borde.
- Sustitución de GPU en clústeres de aceleradores propietarios: el checkpoint está pensado para TT-QuietBox 2 y máquinas con Blackhole `p300c`, con TP4 trazado que sostiene 46,78 tok/s a 4.096 tokens de contexto.
- Servicio de chat en inglés y chino para cargas internas: con 2.665,8 tok/s de prefill (pp512) y 92,66 tok/s de decodificación a contexto 0 sobre dos chips, es viable atender peticiones interactivas moderadas sin GPU.
- Evaluación de cuantización de 4 bits en producción: la métrica de KL (0,093059 sobre 16.288 posiciones en inglés y coreano) permite comparar el impacto de BFP4 frente al BF16 antes de fijar el despliegue.
- Validación de pipelines `tensix-runner` en CI: el flujo de descarga, compilación de kernels y ejecución con `--chips 1` proporciona una prueba reproducible de extremo a extremo en hardware Tensix.
- Investigación en formatos de bloque de punto flotante: el repositorio separa pesos empaquetados y utilidades (`tensix_bfp.packed unpack`), lo que facilita experimentar con `bfloat4_b` y comparar contra cuantizaciones alternativas.
- Prototipado de agentes de código en oTensix: el alias `glm4.7:flash` permite apuntar un agente existente al modelo sin cambiar su configuración.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor en Blackhole `p300c` a 180 W TDP, batch 1, decodificación simple, `max_seq=4224`:

| Carpeta | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | traced | 2.665,8 | 92,66 | 74,01 | 90,7 | 0,930 |
| `bfp4-packed/` | 1 | traced | 1.900,6 | 75,64 | 59,33 | 48,8 | 0,633 |
| `bfp4-packed/` | 4 | eager | 531,96 | 8,12 | 8,05 | 149,8 | 18,341 |
| `bfp4` (TP4) | 4 | traced | 616,40 | 56,52 | 46,78 | 164,3 | 2,926 |

Calidad de la cuantización:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLA, MLP denso, enrutado y compartido en `bfloat4_b`; resto `bf16`/`float32` | 20,691 | 0,093059 |

La KL se calcula sobre 16.288 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano). La consistencia numérica del TP4 en modo eager se verificó con un PCC mínimo de 0,999934. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole, probados en chips `p300c` (TT-QuietBox 2); no hay soporte documentado para GPU NVIDIA, AMD ni CPU.
- Configuraciones validadas: 1 chip (75,64 tok/s a contexto 0), 2 chips (92,66 tok/s, 90,7 W) y 4 chips en TP4 trazado (56,52 tok/s).
- Memoria: el peso empaquetado ocupa 20,691 GB; se necesita capacidad agregada en los chips más espacio para KV cache hasta 4.224 posiciones. No se proporciona un desglose de VRAM por chip.
- Despliegue: `tensix-runner` (v0.5.3 o posterior), `tensix-kernels` (rama `v0.5.3`), `tt-metal`/`ttnn` y `tt-forge`; el descriptor de malla se selecciona con `TT_MESH_GRAPH_DESC_PATH` (`p300_mesh_graph_descriptor.textproto`) y `TT_VISIBLE_DEVICES`.
- La primera ejecución compila los kernels, por lo que la latencia de arranque es notablemente superior a la de régimen estacionario.
- Uso fuera de Tensix: desempaquetar con `python -m tensix_bfp.packed unpack` y cargar en Transformers 5.22.2 o superior; no se documentan cifras de rendimiento en ese modo.
- Eficiencia energética destacada: 0,633 J/token con un chip y 0,930 J/token con dos, frente a 2,926 J/token del TP4 trazado.

## Comparativa con modelos similares

| Modelo | Formato | Hardware | Rendimiento publicado | Contexto | Licencia |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tensix-BFP4 (este) | BFP4 empaquetado, 20,691 GB | Tenstorrent Blackhole `p300c`, 1–4 chips | 92,66 tok/s (2 chips); KL 0,093059 vs BF16 | 4.224 posiciones medidas | MIT |
| zai-org/GLM-4.7-Flash | BF16 original | GPU (no documentado aquí) | no disponible | no disponible | MIT |
| `bfp4` (TP4) del mismo autor | BFP4 sin empaquetado Tensix | 4 chips Blackhole | 56,52 tok/s trazado; 8,12 tok/s eager | 4.224 posiciones medidas | MIT |

No se dispone de datos de otros modelos comparables (mismo tamaño o misma tarea) en la información proporcionada; la única comparación directa es con el modelo base BF16 y con la variante TP4 sin empaquetar del mismo autor.

## Limitaciones y advertencias

- La cuantización introduce divergencia medible: KL media de 0,093059 frente a BF16, con impacto no evaluado en tareas de razonamiento o código.
- El checkpoint está empaquetado para Tensix; cargarlo en otra plataforma exige desempaquetar a BF16, con lo que se pierde la ventaja de tamaño y probablemente parte del rendimiento energético.
- No afiliación con Tenstorrent Inc.: Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Solo se declaran inglés y chino como idiomas soportados; las mediciones de KL incluyen coreano, pero no hay evaluación de calidad multilingüe más amplia.
- El autor no publica parámetros totales ni activos, longitud de contexto máxima del modelo base, ni resultados de benchmarks estándar; cualquier cifra de tamaño debe tomarse del repo (20,7 GB) y no del recuento del Hub.
- La cuantización solo afecta a MLA y a las MLP; el resto permanece en bf16/float32, por lo que el ahorro de memoria es parcial.
- El modo eager en 4 chips degrada la decodificación a 8,12 tok/s y 18,341 J/token: conviene usar decodificación trazada.
- El prompt recomendado para agentes apunta a `Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix`, un ID distinto del de esta ficha; conviene verificar cuál es el repositorio vigente antes de automatizar descargas.
- El modelo lleva 12 descargas y 0 likes, sin validación independiente de terceros.
- Restricciones de licencia: MIT permite uso comercial, pero el `NOTICE` debe conservarse con la atribución y los cambios documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-tenstorrent-tensix/
- Detalles de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
