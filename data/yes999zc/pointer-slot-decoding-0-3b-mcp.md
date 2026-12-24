# yes999zc/pointer-slot-decoding-0.3b-mcp

## Resumen

Pointer-Slot Decoding (PSD) es una arquitectura de ejecucion estructurada que acopla una cabeza externa de punteros en FP32 y una compuerta en cascada sobre un backbone causal estandar de 1D, de modo que las llamadas a herramientas o APIs se seleccionan por indice dentro de un catalogo en lugar de generarse token a token. El repositorio `yes999zc/pointer-slot-decoding-0.3b-mcp` publica un checkpoint de referencia de 0,3B entrenado sobre un benchmark sintetico de MCP con `K=32` entradas de catalogo, construido sobre `taobao-mnn/MNN-Pocket-0.3B` (arquitectura Qwen3, 361,6M de parametros, Apache-2.0).

El modelo resuelve un problema concreto: reducir el coste y la tasa de error de la seleccion de herramientas en entornos con catalogos cerrados, algo relevante para agentes ligeros en dispositivos perifericos. Su rasgo diferencial es la salida temprana con cero tokens decodificados cuando el modelo decide abstenerse o escalar, junto con una tasa de alucinacion fuera de catalogo del 0,00% por construccion. No es, sin embargo, un enrutador conversacional zero-shot: el checkpoint esta entrenado con 2.400 consultas sinteticas en ingles y requiere adaptacion por dominio.

El interes actual para desarrolladores e investigadores es doble: por un lado, un metodo reproducible para desplegar function calling de bajo coste en edge; por otro, un caso documentado de como una cabeza de 2,04 MB puede quedar fuera de distribucion al cambiar de dominio (BFCL v3 live), lo que ofrece una referencia honesta sobre limites de generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal 1D (Qwen3) con cabezas externas FP32 de pointer-slot decoding |
| Parametros totales | 361,6M en el backbone mas 509.984 en cabezas externas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Checkpoint cuantizado en el repo; variante 4-bit MLX (169 MiB) y W4A16 QAT mencionados en la model card |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); bundle MLX 4-bit en repo aparte |

## Arquitectura y entrenamiento

El backbone es un transformer causal estandar de atencion 1D, sin mascaras de atencion 2D personalizadas y sin ampliacion del vocabulario: se reutilizan tokens de control reservados del tokenizador con escape determinista de entrada. Sobre ese backbone se anaden dos cabezas externas en FP32 de 509.984 parametros en total (2,04 MB): una cabeza de punteros bilineal multi-etiqueta con unit-RMSNorm (1,837 MB) y una MLP de compuerta en cascada `Delta_bnd` con margen de frontera (0,203 MB). La seleccion de punteros se hace solo en la fase de prefill y la decodificacion de argumentos se restringe por gramatica, compartiendo una unica cache KV.

El entrenamiento del checkpoint de referencia es sintetico y de dominio cerrado: 2.400 consultas plantilla en ingles, con 3 plantillas fijas de `server + op + k=v` por particion, argumentos primitivos planos, sin corpus conversacional abierto ni chino. La receta de adaptacion recomendada por el autor es LoRA de un solo adaptador (`r=32`, `alpha=64`, sobre `q/k/v/o/gate/up/down`) junto con las cabezas FP32 de la etapa 1 sin congelar, sobre datos del dominio vertical, con eliminaciones contrafactuales y barajado dinamico del catalogo. En la etapa 3C de QAT W4A16, congelar esas cabezas cuesta 9,83 puntos porcentuales frente a QAT completo en A100, segun la ablacion A3.

## Capacidades

- Seleccion de herramientas y funciones dentro de un catalogo cerrado de APIs MCP (`K=32` en el benchmark de referencia).
- Salida temprana con cero tokens decodificados en los casos `abstain` y `escalate`, con aceleracion de 15,6x en abstencion en frio frente a ejecucion en frio sobre L4, y de 3,05x a 3,42x en caliente frente a `AR+GBNF`.
- Decodificacion de argumentos restringida por gramatica, lo que evita generar argumentos fuera de esquema.
- Grounding estructural en catalogo con 0,00% de alucinacion fuera de catalogo, por construccion.
- Soporte de tool calling y de MCP como caso de uso principal.
- Generacion de texto en ingles como soporte del backbone, no como tarea objetivo.
- No se documentan capacidades de vision, audio, razonamiento multi-paso abierto ni thinking mode.

## Casos de uso

- Enrutado de llamadas a servidores MCP en un asistente local: el modelo recibe el catalogo completo de herramientas y devuelve el indice de la operacion y los argumentos tipados sin generar texto libre, lo que permite una capa de ejecucion determinista.
- Control de domotica por voz o texto con catalogo fijo de dispositivos: el autor reporta 98,33% / 98,4% en el benchmark de smart-home tras adaptacion por dominio sobre MLX 4-bit empaquetado.
- Automatizacion de escritorio sobre controles GUI discretos: el mismo mecanismo de punteros apunta a botones y campos de un inventario de UI, evitando salidas fuera de la lista de controles disponibles.
- Seleccion de habilidades roboticas en un catalogo cerrado de primitivas: el estructural grounding limita la accion a una de las habilidades declaradas y permite desviar al operador cuando la compuerta devuelve `escalate`.
- Filtro de absteccion previo a un modelo grande: el cero-token early exit descarta consultas fuera de dominio en 0,6 ms de decodificacion equivalente, reduciendo el coste de un enrutador en dos niveles.
- Investigacion sobre cuantizacion y cabezas de grounding: el checkpoint sirve como punto de partida reproducible para medir el impacto de congelar cabezas en QAT W4A16 (ablacion A3) y para comparar metodos de calibracion de umbrales.
- Prototipado de function calling en hardware periferico: el bundle MLX 4-bit de 169 MiB y el checkpoint de 0,6 GB permiten ejecutar agentes de un solo proposito en portatiles o equipos embebidos.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Benchmark MCP `K=32` (entrenamiento) | Alucinacion fuera de catalogo 0,00%; error de vecino cercano 0,00% |
| BFCL v3 live, zero-training (`n=2.190`, `mean K=2.93`, `TEST n=1.122`) | Cobertura de ejecucion por defecto 0,6% |
| BFCL v3 live, AUROC de score unico | 0,32-0,54 |
| BFCL v3 live, `p_exec@FPR<=5%` | Cobertura 3,7% con 51,2% de riesgo de error |
| BFCL v3 live, AURC | 0,57-0,62 frente a accept-all 0,61 |
| BFCL v3 live, pointer top-1 sin compuerta | 66,3% frente a 42,1% aleatorio |
| Benchmark smart-home tras LoRA (MLX 4-bit empaquetado) | 98,33% / 98,4% |
| Aceleracion de abstencion en frio vs. ejecucion en frio (L4) | 15,6x |
| Aceleracion de abstencion en caliente vs. `AR+GBNF` (0,3B y 4B) | 3,05x-3,42x |
| Ablacion A3, congelar cabezas en QAT W4A16 (A100) | Perdida de 9,83 pp |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,6 GB; el bundle MLX 4-bit reducido ocupa 169 MiB, lo que permite ejecucion en memoria unificada de equipos pequenos.
- GPU recomendadas: la model card cita mediciones en NVIDIA L4 (aceleracion de abstencion) y A100 (ablacion de QAT); no se detallan GPUs de developement adicionales.
- Cabe en GPU consumer: por tamano de pesos (menos de 1 GB en 4-bit), es viable en cualquier GPU consumer con mas de 2 GB de VRAM, aunque no se han publicado mediciones especificas en RTX 4090 o similares.
- Opciones de despliegue: transformers con el checkpoint publico; MLX para Apple Silicon mediante el repo aparte de 4-bit; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles como cifras absolutas; solo se publican ratios relativos de aceleracion de abstencion (15,6x en frio y 3,05x-3,42x en caliente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pointer-slot-decoding-0.3b-mcp | 361,6M + 509.984 en cabezas | no disponible | Pointer-slot decoding sobre Qwen3 0,3B | Apache-2.0 | Hugging Face, ModelScope, MLX 4-bit |
| taobao-mnn/MNN-Pocket-0.3B | 361,6M | no disponible | Modelo base sin cabezas PSD | Apache-2.0 | Hugging Face |
| Modelos de function calling de 0,3B a 1B de proposito general | no disponible | no disponible | Generacion autoregresiva de llamadas | variable | variable |

La comparacion con alternativas genericas de function calling no se puede cerrar con datos publicados en la informacion disponible: no hay cifras de MMLU, HumanEval ni BFCL de los modelos base contra los que contrastar.

## Limitaciones y advertencias

- No es un enrutador conversacional zero-shot: solo hay 2.400 consultas sinteticas en ingles, 3 plantillas por particion y argumentos primitivos planos.
- El rendimiento fuera de distribucion cae drasticamente: en BFCL v3 live la cobertura por defecto es del 0,6% y el AUROC se mueve entre 0,32 y 0,54.
- La recalibracion de umbrales no recupera precision utilizable: en `p_exec@FPR<=5%` solo se alcanza 3,7% de cobertura con 51,2% de riesgo de error.
- La compuerta de absteccion y escalado depende del dominio; los umbrales deben reajustarse con datos del vertical objetivo.
- El 0,00% de alucinacion fuera de catalogo no implica seguridad: las acciones destructivas, los limites de rutas y los permisos deben comprobarse en una capa de politicas externa.
- Congelar las cabezas FP32 de la etapa 1 degrada el QAT W4A16 en 9,83 puntos porcentuales; entrenar solo las cabezas con backbone congelado sirve para sondas rapidas, no para cambios de idioma o de estilo conversacional.
- Idioma unico: ingles. No hay evidencia de transferencia a castellano ni a otros idiomas.
- Longitud de contexto no documentada: no se puede planificar el numero de entradas de catalogo o el historial de conversacion sin medirla.
- El repositorio registra 0 descargas y 1 like en la fecha de consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yes999zc/pointer-slot-decoding-0.3b-mcp
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Pagina del proyecto: https://psd.bakeyzhang.dev
- Codigo y benchmarks en GitHub: https://github.com/yes999zc/pointer-slot-decoding
- Paper en PDF v1.2.4: https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.2.4/paper_en.pdf
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25436807
- Bundle MLX 4-bit: https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit
- Mirror en ModelScope: https://www.modelscope.ai/models/CONG_ZHANG/pointer-slot-decoding-0.3b-mcp
