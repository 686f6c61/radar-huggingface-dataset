# thammegowda/Inkling-2-Mini-pi-adapted-vq3dc

## Resumen

Inkling-2-Mini-pi-adapted-vq3dc es una exportación cuantizada del modelo multimodal Inkling-2-Mini (de Thinking Machines), adaptado mediante LoRA para tareas de agente y codificación, y empaquetado en el formato propietario `kidi-inkling2-vq3d-compact-v1` del motor de inferencia Kidi. Lo publica el desarrollador thammegowda, autor de Kidi, y su propósito es ofrecer un checkpoint listo para ejecutar en local sin re-cuantización, reduciendo los pesos de 19,5 GB a 8,18 GiB en un único fichero safetensors.

El modelo es un MoE con núcleo "looped" (capas 6–17 con expertos en bucle) y 24 capas en total, con torre de visión preservada. La adaptación `pi` es un LoRA de rango 32 sobre las proyecciones de atención de las 24 capas, que según la model card reduce llamadas a herramientas un 22–33% y tokens de salida un 38–40% en benchmarks agénticos frente al modelo base.

Su relevancia actual radica en que combina visión, tool calling y contexto largo (hasta ~350K tokens con caché KV VQ3D) en un único fichero de 8,18 GiB ejecutable en GPU de consumo, Apple Metal o CPU mediante un binario C++23 sin stack PyTorch. Está pensado para sesiones agénticas de codificación con capturas de pantalla y diffs de UI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con núcleo en bucle (looped-core), transformer con torre de visión; 24 capas |
| Parametros totales | no disponible (pesos cuantizados: 8,18 GiB en total) |
| Parametros activos | no disponible |
| Longitud de contexto | ~350K tokens con caché KV VQ3D (~11–12 GiB RAM/VRAM total) |
| Tipos de cuantizacion | VQ3D (expertos MoE capas 6–17), VQ4D (expertos capas 0–5 y 18–23), Q4-g32-MSE (atención densa, embeddings, LM head, torre de visión), BF16/FP32 (routers, norms, convoluciones cortas, biases) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint único `model-00001-of-00001.safetensors`, formato `kidi-inkling2-vq3d-compact-v1`); incluye `mtp.safetensors` para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con un núcleo en bucle: las capas 6 a 17 comparten expertos en un esquema recurrente, mientras que las capas 0–5 (prelude) y 18–23 (tail) tienen expertos propios. La cuantización respeta esta estructura: los expertos del núcleo usan VQ3D (codebook 3D de 256 entradas con rotación Hadamard) y los de prelude/tail usan VQ4D (codebook 4D de 256 entradas), preservando la fidelidad de las capas de entrada y salida. Las proyecciones de atención densa, embeddings y LM head se cuantizan con Q4-g32-MSE (INT4, grupo 32, escalas F16) para aprovechar Tensor Cores en prefill y decodificación fusionada.

El ajuste `pi` es un LoRA de rango 32 y alpha 64 (escala 2.0) aplicado a las proyecciones `wq_du`, `wk_dv`, `wv_dv` y `wo_ud` de las 24 capas, fusionado en FP32 y convertido a BF16 round-to-nearest-even. El dataset de ajuste citado es `harness-hub/UltraTerminal`, orientado a tareas de terminal y agentes. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset. La torre de visión (140 proyecciones lineales) se cuantiza con Q4-g32-MSE y se carga de forma perezosa solo cuando se envían imágenes. El checkpoint incluye predicción multi-token (MTP) para decodificación especulativa en Apple Metal.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (~350K tokens).
- Codificación agéntica: edición de ficheros, ejecución de tests, diffs y tareas de terminal autónomas.
- Tool calling y function calling, optimizado por el LoRA `pi` para reducir llamadas redundantes.
- Visión: inspección de capturas de pantalla de páginas web, capturas de Playwright y diffs de UI.
- Razonamiento multi-paso y agentes autónomos con modos de esfuerzo ajustables (`/set effort high`).
- Servidor compatible con API OpenAI (`kidi serve`) para integración en pipelines.
- Decodificación especulativa mediante MTP (multi-token prediction) en Apple Metal.
- Soporte de MCP (Model Context Protocol) en la interfaz web de Kidi.

## Casos de uso

- Agente de codificación en terminal: `kidi agent` apunta a un workspace y el modelo resume la arquitectura del repositorio, ejecuta la suite de tests y aplica parches, aprovechando el contexto de ~350K tokens para mantener sesiones largas sin truncar.
- Revisión de diffs de UI: el modelo recibe capturas de pantalla y compara el estado visual antes y después de un cambio, gracias a la torre de visión Q4-g32-MSE cargada bajo demanda.
- Automatización de pruebas con Playwright: captura pantallas del navegador, las inspecciona y genera o corrige selectores y aserciones en el código de test.
- Servidor de API interno: `kidi serve` expone un endpoint compatible con OpenAI en el puerto 18097 para que herramientas existentes (IDE, CI) consuman el modelo sin reescribir clientes.
- Asistente de terminal autónomo: tareas de una sola pasada (`-p "..."`) como auditar dependencias, generar informes o ejecutar migraciones controladas.
- Despliegue en portátil Apple Silicon: con `-d mps --mtp` el modelo corre en Metal con decodificación especulativa, adecuado para desarrollo offline sin GPU dedicada.
- Workbench web local: `kidi agent --web` ofrece árbol de ficheros, editor CodeMirror, visor de diffs y terminal integrada con controles de modelo, precisión y esfuerzo en vivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas relativas del ajuste `pi` frente al modelo base: reducción de llamadas a herramientas del ~22–33% y de tokens de salida del ~38–40% en benchmarks agénticos. No se especifican los benchmarks concretos ni los valores absolutos.

## Requisitos de hardware

- VRAM/RAM estimada: ~11–12 GiB totales para contexto de ~350K con caché KV VQ3D (~6,0 KiB/token, ~5× menor que BF16). El checkpoint pesa 8,18 GiB (8,01 GiB LLM + 174 MiB visión).
- GPU recomendadas: NVIDIA con CUDA 13+ (compilación `make release-cuda`); Apple Silicon con Metal (`-d mps`); CPU como fallback.
- Cabe en GPU de consumo: sí, con 12 GiB o más de VRAM para contexto largo; con contexto corto el requisito baja del tamaño del checkpoint más la caché.
- Opciones de despliegue: Kidi (binario C++23 único, sin PyTorch ni Python ML), instalable vía pip (`kidi[hf]`) o compilación desde fuente. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en el formato propietario.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP está disponible solo en Apple Metal según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-vq3dc | no disponible (8,18 GiB cuantizado) | ~350K con KV VQ3D | Apache 2.0 | safetensors Kidi | Visión + agentes, motor Kidi |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (19,5 GB BF16) | no disponible | no disponible | safetensors BF16 | Sin ajuste `pi`, sin cuantización |
| harness-hub/Inkling-2-Mini-pi-adapted | no disponible | no disponible | no disponible | safetensors + LoRA | Ajuste `pi` sin fusionar |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para una comparación cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El formato `kidi-inkling2-vq3d-compact-v1` es propietario de Kidi: no es cargable directamente en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La cuantización VQ3D/VQ4D introduce pérdida de precisión frente a BF16; no se documenta la degradación exacta en benchmarks.
- El ajuste `pi` está orientado a agentes y terminal; su comportamiento en tareas generales de chat o generación creativa no está evaluado.
- No se especifican los idiomas soportados; el dataset de ajuste (`UltraTerminal`) sugiere predominio del inglés.
- Riesgo de alucinación y de ejecución de comandos destructivos en modo agente: la model card menciona controles de permisos (`/permissions`) pero no detalla salvaguardas.
- La decodificación especulativa MTP solo está disponible en Apple Metal según la documentación.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay validación comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia y licencia del modelo base `thinkingmachines/Inkling-2-Mini` no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/thammegowda/Inkling-2-Mini-pi-adapted-vq3dc
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo adaptado: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Repositorio Kidi: https://github.com/thammegowda/kidi
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
