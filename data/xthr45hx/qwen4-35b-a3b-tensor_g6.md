# xThr45hx/Qwen4-35B-A3B-Tensor_G6

## Resumen

Qwen4-35B-A3B-Tensor_G6 es una cuantizacion de 2 bits especifica para el NPU del Tensor G6 de Google, publicada por el usuario xThr45hx sobre el modelo base Qwen4-35B-A3B de Alibaba Qwen. El modelo combina 35.000 millones de parametros totales con 3.000 millones activos en una arquitectura MoE y se ha destilado de forma auto-supervisada (Stage 3) para que la inferencia completa se ejecute en el NPU del Pixel 11 sin fallback a CPU.

La relevancia practica esta en los datos de despliegue en dispositivo: segun la model card, ocupa unos 6,2 GB de RAM en configuracion por defecto con 73.720 tokens de contexto en un Pixel 11 Pro XL de 16 GB, y sostiene 16,3 tok/s de media durante una generacion de 21.022 tokens en bateria, con un consumo de 5,06 W a nivel de telefono. El repositorio pesa 21,4 GB y contiene pesos GGUF etiquetados como Tensor_G6.

El autor reporta ademas una prueba cualitativa de depuracion de un bug real en C (lectura fuera de limites en `g4_program.c`) ejecutada en modo avion, con verificacion independiente sobre 600.000 ficheros `.tflite` danados y 0 lecturas fuera de rango tras el parche. Estos resultados provienen unicamente de la model card, sin articulo revisado ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 30 capas DeltaNet y 11 capas de atencion "sparse-pool"; incluye bloque de lookup N-gram (`ple`), head mixer, cabeza de salida de 2 bits y drafter especulativo MTP (`L40`) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 131.072 tokens (configuracion "opt."); por defecto 73.720 tokens; 16.384 en perfiles reducidos; ventana de seleccion de pool de 8 bits hasta 128k |
| Tipos de cuantizacion | Expertos en 2 bits, densas y KV en 4 bits, escalas por fila, seleccion de pool en 8 bits, cabeza de salida en 2 bits |
| Idiomas soportados | No disponible (el campo `language` no figura en los metadatos ni en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (etiquetas `gguf`, `Tensor_G6`, `tensor-g6`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B de Alibaba Qwen, un MoE de 35B totales y 3B activos, y lo adapta a un formato ejecutable en el NPU del Tensor G6. La ruta de inferencia descrita en la model card consta de 30 capas DeltaNet, 11 capas de atencion con pool disperso (con envio unico al NPU, `atchain`, y omision de `WK1`), expertos MoE de 2 bits en el layout FreeTPU (`dnex`, `order=2`, 794.624 B por slot), un bloque de lookup N-gram (`ple`), un head mixer, una cabeza de salida de 2 bits y un drafter especulativo multi-token (`L40` + `sp_mtp` + `sp_hmm`). La model card afirma que todas las operaciones de red neuronal se ejecutan en el NPU, sin calculo de reserva en CPU.

El entrenamiento documentado es una destilacion en tres componentes contra el forward pass exacto del Tensor G6 (expertos 2-bit, KV 4-bit y seleccion de pool 8-bit hasta 128k). Job E actualizo 1.371 de 10.240 expertos en 40 capas (KL ~60k de 2,09 a 1,70; top-1 de 66,7% a 69,1%). Job S ajusto escalas por fila en 40 capas (KL 0,578 a 0,480 en <2k; 2,091 a 1,842 en ~60k; 0,720 a 0,708 en ~128k). Job D entreno el drafter MTP L40 (top-1 greedy de 56,5% a 78,0% en <2k; de 23,4% a 72,7% en ~60k). No hay datos de corpus, numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y modo conversacional (`text-generation`, `conversational`).
- Razonamiento con modo "thinking": la model card reporta una ejecucion continua de 21.022 tokens de pensamiento.
- Generacion y depuracion de codigo: caso documentado de diagnostico y parche de 3 lineas en C (`g4_program.c`).
- Tool calling de facto: el caso de exito se ejecuto dentro de OpenCode en Termux con llamadas a herramientas (`make test`, `xxd`, `od`), aunque con sandbox restringido en la primera pasada.
- Razonamiento de varios pasos con compactacion de contexto: la sesion alcanzo 57,0K, compacto y continuo hasta 51,4K (70%) manteniendo rutas de fichero y detalles del arnes de pruebas.
- Decodificacion especulativa con drafter MTP y aceptacion reportada de 70-86% en perfil por defecto.
- Capacidades multilingues: no disponible (no se documenta lista de idiomas).
- Vision, audio: no disponible.

## Casos de uso

- Asistente de programacion completamente offline en el telefono: el modelo cabe en unos 6,2 GB de RAM y ejecuta codigo y tool calling dentro de Termux/OpenCode sin conexion; el caso del parche en `g4_program.c` en modo avion demuestra la viabilidad para depuracion local.
- Analisis de ficheros binarios grandes: con 73.720 tokens de contexto por defecto (hasta 131k), el modelo puede inspeccionar volcados, `.tflite` o trazas de error extensas manteniendo referencias a rutas y casos de prueba tras la compactacion.
- Automatizacion de tareas de sistema en Android: al no usar fallback a CPU, el NPU queda disponible para tareas ligeras en paralelo, y el consumo medido de 5,06 W en el telefono completo acota el impacto en bateria.
- Evaluacion de seguridad de parsers escritos en C: la verificacion con 600.000 ficheros danados bajo paginas de guarda sugiere utilidad para generar y revisar parches de robustez en rutinas de parseo.
- Generacion conversacional prolongada en movilidad: 21.022 tokens continuos sin OOM ni cierres, con temperatura estable a 42,2 C, permite sesiones largas de chat o redaccion en viaje.
- Prototipado de inferencia en NPU de consumo: como ejemplo de flujo de destilacion a 2 bits contra un hardware concreto, sirve para exportar y validar modelos en entornos con menos de 14 GB de RAM (aunque ese escenario no esta probado segun el autor).
- Investigacion sobre especulacion MTP en dispositivo: el drafter L40 con 86,2% de aceptacion (9.732 de 11.289 predicciones validas, 1,862 tokens por pasada) es un punto de partida para medir aceleracion especulativa en NPUs moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K). Los datos que siguen son de despliegue y de una prueba cualitativa, no comparables con suites academicas.

Rendimiento en Pixel 11 Pro XL (16 GB), un solo dispositivo fisico:

| Configuracion | Slots y contexto | RAM ocupada | Tiempo de carga | Velocidad de decodificacion | Aceptacion del drafter |
|---|---|---|---|---|---|
| Por defecto | 128-152 slots, 73.720 ctx (131k opc.) | ~6,2 GB | 1,5-4,2 s | 20,2-24,1 tok/s | 70-86% |
| Reducida | 64 slots, 16.384 ctx, 3 snaps | ~4,25 GB | 0,9 s | 14,8 tok/s (primer turno) | 67,1% |
| Minima | 48 slots, 16.384 ctx, 3 snaps | ~3,67 GB | 1,6 s | 11,1 tok/s (primer turno) | 57,4% |

Prueba de resistencia en bateria (21 min 28,9 s, 21.022 tokens): 16,3 tok/s de media sostenida, 0 crashes, 0 OOM, bateria estabilizada a 42,2 C, NPU a 467 MHz en equilibrio (631 MHz de media en los 21,5 min), 5,06 W en el telefono completo y ~0,31-0,34 J por token.

Verificacion del parche (`g4_program.c`):

| Version | Lecturas fuera de limites (600.000 ficheros danados) |
|---|---|
| Codigo antiguo (2db7e0a) | 261 |
| Qwen4-35B-A3B 2-bit + parche | 0 |
| Correccion de referencia | 0 |

## Requisitos de hardware

- Telefono objetivo: Google Pixel 11 (NPU Tensor G6); las pruebas se hicieron en un Pixel 11 Pro XL de 16 GB.
- RAM: ~6,2 GB en perfil por defecto, ~4,25 GB con 64 slots y ~3,67 GB con 48 slots.
- El autor indica que en telefonos con menos de 14 GB el motor reduce contexto y slots automaticamente, pero senala que ese caso no esta probado.
- GPU de sobremesa: no disponible; la model card solo documenta ejecucion en NPU Tensor G6.
- Opciones de despliegue: runtime FreeTPU en Tensor G6 y el servidor `q4serve`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,2-24,1 tok/s en rafaga en perfil por defecto; 16,3 tok/s sostenidos; 8,8 tok/s de media en sesion de OpenCode con pensamiento y tool calls.
- Energia: 5,06 W a nivel de dispositivo y ~0,31-0,34 J/token en estado estacionario.

## Comparativa con modelos similares

Las comparaciones cuantitativas con modelos comparables no estan publicadas en la informacion disponible. El unico punto de referencia interno es el maestro de destilacion Q8_0 mencionado en la model card, del que no se ofrecen cifras globales.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tensor_G6 | 35B totales / 3B activos | 73.720-131.072 | 20,2-24,1 tok/s en NPU G6; 16,3 tok/s sostenidos | Apache-2.0 | Disponible en HF (900 descargas) |
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | No disponible en esta informacion | No disponible | Modelo base citado |
| Maestro Q8_0 de destilacion | 35B / 3B activos | No disponible | No disponible | No disponible | Usado en Stage 3 |
| Alternativas cuantizadas de 2 bits en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Todos los datos de rendimiento provienen del autor y de un unico telefono (Pixel 11 Pro XL); no hay replicacion independiente ni benchmarks academicos.
- El rendimiento no esta probado en dispositivos con menos de 14 GB de RAM, en GPUs de sobremesa, ni en otros SoCs.
- La lista de idiomas no esta documentada; la calidad multilingue y en castellano es desconocida.
- El modelo trabaja con experto en 2 bits y KV en 4 bits, lo que implica perdida de precision frente al modelo base; el autor aporta metricas KL de la destilacion, pero no evaluacion general de calidad.
- Riesgo de alucinacion no medido en la informacion disponible. En la unica prueba detallada el autor reconoce defectos menores del parche: un offset de tipo mas alla de EOF cae a `f32` en lugar de rechazar el fichero, y una comprobacion extra en `ref()` era innecesaria.
- La sesion de OpenCode se ejecuto con `make test`, `xxd` y `od` bloqueados por sandbox en la primera pasada y con pensamiento limitado a 3.000 tokens por paso; la victoria no refleja condiciones sin restricciones.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de sus condiciones; conviene revisar tambien la licencia del modelo base Qwen4-35B-A3B al redistribuir, y los creditos a FreeTPU (Apache-2.0) que exige la propia model card.
- Dependencia fuerte de un runtime especifico (FreeTPU y el layout de tiles del Tensor G6): los pesos no son portables a vLLM, llama.cpp u Ollama sin adaptacion.
- Metadatos pobres para descubrimiento: sin enlaces a benchmark, paper ni demo, y sin campo de idiomas; el repositorio ademas no tiene muestras validadas por terceros (0 likes).
- El modelo es de diciembre de 2026 y la model card aun se actualiza; los detalles tecnicos pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/Qwen4-35B-A3B-Tensor_G6
- FreeTPU (repositorio citado en la model card): https://github.com/freesilicon/freetpu
- Runtime `pixel-tensor-npu` (commit `2db7e0a`, citado en la model card): no se proporciona URL en la informacion disponible
- Modelo base Qwen4-35B-A3B (Alibaba Qwen): no se proporciona URL en la informacion disponible
- Assets de la model card: `assets/opencode_bugfix_51k.png` y `assets/opencode_600k_verify.png` (rutas relativas del repositorio)
