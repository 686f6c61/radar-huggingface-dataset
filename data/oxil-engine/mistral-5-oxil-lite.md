# oxil-engine/Mistral-5-OXIL-Lite

## Resumen

Mistral 5 OXIL Lite es una cuantización calibrada de 26,0 GB del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (63,3 GB en su formato nativo MXFP4), desarrollada por oxil-engine para ejecutarse en Macs con Apple Silicon de 32-36 GB de memoria unificada mediante el runtime OXIL Direct Metal 4 (versión 0.2.5 o superior). El modelo emplea una arquitectura Mixture-of-Experts con 95B parámetros totales y 7B activos (95B-A7B), y la cuantización reduce la huella de memoria un 59 % respecto al original.

La propuesta es relevante porque permite ejecutar un modelo de 95B parámetros en hardware de consumo con 32-36 GB de RAM, manteniendo un rendimiento cercano al nativo en tareas de código y matemáticas (96,9 % de acuerdo Top-1 en código, 93,8 % en matemáticas) a costa de una degradación notable en prosa abierta y multilingüismo. Incluye capacidades multimodales mediante dos módulos empaquetados automáticamente: visión (Mistral5-Vision-FP8, 1,61 GiB, ViT Pixtral en FP8 E4M3) y audio (CohereLabs/cohere-transcribe-2.0-nano, 870 MB ASR), ambos con mmap perezoso y desalojo inmediato para no ocupar RAM en reposo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Mistral 5, con cuantizacion LDLQ (~1,94 bpw) y runtime Direct Metal 4 |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 256K tokens (verificado con NIAH 10/10) |
| Tipos de cuantizacion | LDLQ (~1,94 bpw), FITQ; modulo de vision en FP8 E4M3 + UE8M0 |
| Idiomas soportados | No disponible (la model card reporta regresion en frances/multilingue, pero no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack OXIL para Direct Metal 4 (repo de 1,0 GB; el pack completo de 26,0 GB se descarga via CLI) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de 95B parámetros totales con 7B activos por token. La compresion de 63,3 GB a 26,0 GB se realiza mediante asignacion LDLQ de aproximadamente 1,94 bits por peso, calibrada por el desarrollador para proteger código y matemáticas. El runtime OXIL Direct Metal 4 (>= v0.2.5) ejecuta el modelo sobre Apple Silicon con decodificacion especulativa MTP-d3 (multi-token prediction con profundidad 3).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card no documenta innovaciones de arquitectura propias del modelo base mas alla de la naturaleza MoE; las innovaciones descritas pertenecen al pipeline de cuantizacion y al runtime (LDLQ, FITQ, MTP-d3, mmap perezoso con desalojo inmediato para los modulos multimodales).

## Capacidades

- Generacion de texto y razonamiento avanzado: 96,7 % en AIME 2025, 98,0 % en GSM8K y 90,0 % en GPQA-Diamond.
- Codigo: 96,9 % de acuerdo Top-1 con el modelo nativo y 76 % en MBPP+ Strict (EvalPlus).
- Matematicas: 93,8 % de acuerdo Top-1 con el nativo y 88,0 % en MATH-500.
- Razonamiento agéntico multi-turno: 28/30 en prueba de 34K tokens, sin respuestas vacias ni fugas.
- Contexto largo: 256K tokens con 10/10 en la escalera NIAH y velocidad estable (37,7-50,6 t/s entre 1K y 256K).
- Vision: modulo Mistral5-Vision-FP8 con ViT Pixtral en FP8 E4M3 + UE8M0, empaquetado automaticamente (se puede omitir con `--no-vision`).
- Audio: transcripcion ASR mediante CohereLabs/cohere-transcribe-2.0-nano, empaquetado automaticamente (se puede omitir con `--no-audio`).
- Capacidades multilingues: presentes pero degradadas (76,6 % de acuerdo Top-1 en frances frente al nativo).

## Casos de uso

- Desarrollo de codigo en local sobre Mac: el modelo mantiene un 96,9 % de acuerdo Top-1 con el nativo en generacion de codigo, por lo que es adecuado para autocompletado, refactorizacion y generacion de tests en un Mac de 32-36 GB sin depender de la nube.
- Razonamiento matematico y resolucion de problemas: con 96,7 % en AIME 2025 y 98,0 % en GSM8K, sirve para asistencia en problemas competitivos, verificacion de derivaciones y generacion de ejercicios resueltos.
- Agentes multi-turno con contexto largo: los 28/30 en la prueba agéntica de 34K tokens y los 256K de contexto permiten flujos de agente con muchas llamadas a herramientas y documentos extensos sin fugas ni respuestas vacias.
- Analisis de documentos largos con vision: el modulo ViT Pixtral permite procesar PDFs escaneados, capturas y diagramas junto a texto en una sola sesion de hasta 256K tokens, con el modulo de vision cargado bajo demanda (0,0 MiB en reposo).
- Transcripcion de reuniones y notas de voz: el modulo ASR Cohere transcribe audio en local y el modelo resume o extrae acciones, todo dentro del mismo runtime y sin salida a red.
- Asistencia financiera con calculo decimal: aunque con una regresion de 5 puntos (85 % frente a 90 % del OXIL 35G), sigue siendo util para extraccion de cifras, conciliacion y generacion de informes estructurados donde la precision decimal importa.
- Evaluacion y prototipado de modelos MoE en Apple Silicon: util para investigadores que necesitan medir comportamiento de un 95B-A7B en hardware de consumo antes de escalar a 48-96 GB con OXIL 35G o el nativo de 63 GB.

## Benchmarks y rendimiento

| Benchmark | OXIL Lite 26,0 GB | Referencia (nativo 63,3 GB / comunidad / OXIL 35G) |
|---|---:|---:|
| AIME 2025 (30/30) | 96,7 % | 94,2 % (ModelDNA nativo) |
| GSM8K (100/100) | 98,0 % | 97,0 % (OXIL 35G) |
| GPQA-Diamond (N=50) | 90,0 % | 87,4-91,4 % (CArouter / BenchGecko) |
| HLE solo texto (50/50, max) | 24,0 % | 24,6 % (Artificial Analysis v5.0.2) |
| 256K Ladder NIAH | 10/10 | 37,7-50,6 t/s, 0,0 MB swap |
| Agentico 34K multi-turno | 28/30 | 0 respuestas vacias, 0 fugas |
| Acuerdo Top-1 en codigo | 96,9 % (KL 0,023) | 100 % nativo (100 % Top-5) |
| Acuerdo Top-1 en matematicas | 93,8 % (KL 0,019) | 100 % nativo (100 % Top-5) |

Regresiones declaradas por el autor frente al baseline:

| Metrica | Delta vs baseline | Lite 26G vs baseline |
|---|---:|---:|
| MMLU-Pro (100, max) | -1,0 pt | 84,0 % vs 85,0 % (35G) / 85,0-88,9 % (nativo) |
| MBPP+ Strict (EvalPlus) | -1,8 / -4,0 pts | 76 % vs 77,8 % (nativo) / 80 % (35G) |
| MATH-500 (50 strat, high) | -2,0 pts | 88,0 % vs 90,0 % (35G) |
| Finance Decimal (20) | -5,0 pts | 85,0 % vs 90,0 % (35G) |
| Verbatim Diffs (34K) | -8,3 pts | 10/12 vs 11/12 (35G) |
| Acuerdo Top-1 en prosa abierta | -20,3 pts (KL 0,096) | 79,7 % vs 100 % nativo (100 % Top-5) |
| Top-1 frances / multilingue | -23,4 pts (KL 0,104) | 76,6 % vs 100 % nativo (100 % Top-5) |

Velocidad de decodificacion reportada: 45,2 t/s en M1 Max 64 GB con Direct Metal 4 + MTP-d3 (rango 37,7-50,6 t/s entre 1K y 256K, 0,0 MB de swap).

## Requisitos de hardware

- VRAM/RAM unificada: 26,0 GB de huella activa (frente a 63,3 GB del nativo MXFP4, -59 %).
- Hardware objetivo: Macs Apple Silicon con 32-36 GB de memoria unificada.
- Equipo de referencia en las pruebas: M1 Max de 64 GB.
- No cabe en GPUs consumer NVIDIA de 24 GB ni en configuraciones Apple Silicon de 16-24 GB.
- Despliegue: exclusivamente mediante el runtime OXIL Direct Metal 4 (>= v0.2.5) con los comandos `oxil upgrade`, `oxil models pull mistral5-lite` y `oxil start`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Modulos multimodales: vision 1,61 GiB y audio 870 MB, con mmap perezoso y desalojo inmediato (0,0 MiB en reposo). Se pueden omitir con `--no-vision` y `--no-audio`.
- Throughput: 45,2 t/s de decodificacion en M1 Max 64 GB; 37,7-50,6 t/s en el rango 1K-256K con 0,0 MB de swap.
- Alternativas para equipos de 48-96+ GB: OXIL 35G (`mistral5-q2.5`) o nativo 63G (`mistral5-native`), recomendados por el autor para prosa y multilingue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 OXIL Lite | 95B totales / 7B activos | 256K | 96,7 % AIME 2025, 98,0 % GSM8K, 90,0 % GPQA-D, 84,0 % MMLU-Pro | Apache-2.0 | Pack OXIL 26,0 GB via CLI |
| OXIL 35G (`mistral5-q2.5`) | 95B totales / 7B activos | 256K | Mejor en prosa y multilingue; 90,0 % MATH-500, 85,0 % MMLU-Pro, 90,0 % Finance Decimal | Apache-2.0 (derivado del mismo base) | Requiere 48-96+ GB |
| Nativo 63,3 GB (`mistral5-native`) | 95B totales / 7B activos | 256K | 100 % de acuerdo Top-1 con el original; 85,0-88,9 % MMLU-Pro | Apache-2.0 | Requiere 48-96+ GB |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales / 7B activos | No disponible | Baseline de referencia | No disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion significativa en prosa abierta: -20,3 puntos de acuerdo Top-1 (79,7 % frente al 100 % nativo, KL 0,096). No recomendado para redaccion creativa o generacion de texto largo.
- Regresion multilingue: -23,4 puntos de acuerdo Top-1 en frances (76,6 % frente al 100 % nativo, KL 0,104). El autor recomienda OXIL 35G o el nativo para cargas multilingues.
- Regresiones menores pero medibles en MMLU-Pro (-1,0 pt), MBPP+ Strict (-1,8/-4,0 pts), MATH-500 (-2,0 pts), Finance Decimal (-5,0 pts) y Verbatim Diffs (-8,3 pts).
- Riesgo de alucinacion: no se documenta una evaluacion especifica de tasas de alucinacion; el HLE solo texto del 24,0 % indica capacidad limitada en conocimiento experto de frontera.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) no tiene licencia documentada en la informacion disponible; conviene verificar la cadena de licencias antes de produccion.
- Dependencia de runtime: solo funciona con OXIL Direct Metal 4 >= 0.2.5 sobre Apple Silicon; no hay soporte documentado para CUDA, ROCm ni otros backends.
- Los modulos de vision y audio se cargan bajo demanda; en escenarios con muchas peticiones multimodales concurrentes el desalojo inmediato puede introducir latencia de carga adicional.
- El repositorio de Hugging Face ocupa 1,0 GB; el pack completo de 26,0 GB se obtiene mediante la CLI de OXIL, no directamente desde el repo.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/oxil-engine/Mistral-5-OXIL-Lite
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modulo de vision: `oxil-engine/Mistral5-Vision-FP8` (referenciado en la model card, sin URL directa)
- Modulo de audio: `CohereLabs/cohere-transcribe-2.0-nano` (referenciado en la model card, sin URL directa)
