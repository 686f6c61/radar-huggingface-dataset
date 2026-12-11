# wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact

## Resumen

Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact es un artefacto de pesos cuantizados del modelo multimodal Qwen3.8-27B, empaquetado por el desarrollador independiente wallawalla47 para el motor de inferencia Infernix (C++/CUDA). El modelo base es la destilación con cuantización consciente (QAD) que NVIDIA publicó como `nvidia/Qwen3.8-27B-NVFP4-QAD`, y este artefacto la reempaqueta de forma declarada bit-exacta: conserva los códigos FP4 y FP8 originales, los escalares de bloque E4M3 y los escalares FP32 por tensor de NVIDIA, sin redondearlos a otros formatos.

El objetivo es ejecutar un modelo de 27.000 millones de parámetros con torre de visión, contexto nativo de 262.144 tokens y decodificación especulativa en una única GPU consumer RTX 5090 de 32 GB, aprovechando el soporte nativo de NVFP4 de la arquitectura Blackwell. El artefacto incluye además dos drafters (MTP y DFlash2), una cabeza de propuesta indexada de 131.072 filas para `--lm-head-draft` y, como opción separada, el drafter DSpine de Tencent para sesiones largas de agente y código.

La relevancia es doble: por un lado demuestra que un modelo multimodal de 27B puede caber y decodificar rápido en hardware consumer de gama alta; por otro, es un trabajo de hobby con advertencia explícita de autor sobre su exhaustividad y exactitud, lo que exige cautela antes de usarlo en producción. La licencia es la NVIDIA Open Model License, no una licencia de código abierto permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 64 capas: 16 capas de atención completa y 48 capas de atención lineal Gated Delta-Net (GDN); torre de visión; drafters MTP y DFlash2 |
| Parametros totales | 27.000 millones (denominación del modelo base); no se detalla desglose por componente |
| Parametros activos | no disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | 262.144 tokens (contexto nativo) |
| Tipos de cuantizacion | NVFP4 (W4A4, grupos de 16) en 205 proyecciones; FP8 E4M3 en 52 proyecciones; BF16/FP32 en embedding, normas, convoluciones, torre de visión y MTP; cabeza de propuesta en Q4 agrupado con tabla de tokens INT32 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other); el drafter DSpine es Apache-2.0 |
| Formato de pesos | `.infernix` propietario del motor Infernix (22.205.138.944 bytes); incluye `config.json` solo para el conteo de descargas del Hub |
| Dimension oculta | 5.120 |
| Vocabulario | 248.320 tokens |
| Capas | 64 (16 de atención completa, 48 GDN) |
| Cabeza de propuesta | 131.072 filas, agrupada Q4, tabla de tokens INT32 |
| Tamano del repo | 24,1 GB |
| Libreria | infernix |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es una destilación con cuantización consciente (QAD) de Qwen3.8-27B realizada por NVIDIA. La arquitectura combina 16 capas de atención completa con 48 capas de atención lineal Gated Delta-Net, una torre de visión para entrada image-text-to-text y un vocabulario de 248.320 tokens sobre una dimensión oculta de 5.120. La particularidad del checkpoint QAD de NVIDIA frente a su release NVFP4 convencional es que almacena las proyecciones de atención lineal de 38 de sus 48 capas GDN en NVFP4 (W4A4, grupos de 16), mientras que el release NVFP4 mantiene todas las proyecciones GDN en FP8; las proyecciones MLP son NVFP4 y las q/k/v/o de las 16 capas de atención completa son FP8 en ambos casos.

El trabajo de wallawalla47 no reentrena el modelo: reempaqueta los pesos para Infernix preservando los códigos empaquetados FP4, los escalares de bloque E4M3 y los escalares FP32 por tensor de peso y de entrada tal como los almacena el checkpoint, y los ejecuta con la aritmética de NVIDIA (activaciones de 4 bits en las capas NVFP4 y activaciones estáticas de 8 bits en las capas FP8 durante el prefill, con los escalares de entrada calibrados de NVIDIA; activaciones de 16 bits en decodificación y verificación). Los tensores BF16 (embedding, normas, visión, MTP) son los del checkpoint. El artefacto incorpora decodificación especulativa mediante un drafter MTP (la capa decodificadora del checkpoint, con `mtp.fc` y tres normas tomadas de `nvidia/Qwen3.8-27B-NVFP4` revisión `482ca0f3`) y un drafter DFlash2 copiado byte a byte de una conversión anterior del autor, además de una cabeza de propuesta indexada para `--lm-head-draft`. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión incluida en el artefacto.
- Razonamiento y generación de código, según la denominación del modelo base Qwen3.8-27B (no se detallan evaluaciones específicas en la información disponible).
- Decodificación especulativa con drafter MTP y drafter DFlash2 para acelerar la generación.
- Cabeza de propuesta indexada de 131.072 filas para `--lm-head-draft`, orientada a acelerar la selección de tokens.
- Drafter DSpine opcional (Tencent) para sesiones largas de agente y código, distribuido como artefacto independiente en la carpeta `drafter/`.
- Modo de ablación de rechazos opcional mediante sidecar `refusal-cut-v1-q38-27b-qad` con puerta para `--dynamic-ablation on`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Inferencia local de un modelo multimodal de 27B en una RTX 5090: el artefacto está empaquetado específicamente para caber en los 32 GB de una RTX 5090 y ejecutarse con Infernix, lo que permite desplegar un modelo image-text-to-text de gran tamaño en una estación de trabajo consumer sin clúster multi-GPU.
- Procesamiento de documentos largos con imágenes: con 262.144 tokens de contexto nativo y torre de visión, el modelo puede ingerir contratos, informes o expedientes completos con figuras y tablas en una sola pasada, manteniendo coherencia entre turnos.
- Asistentes de código en sesiones prolongadas: el drafter DSpine opcional está pensado explícitamente para sesiones largas de agente y código, de modo que se puede activar para reducir la latencia de decodificación en tareas de refactorización o generación iterativa.
- Investigación sobre cuantización NVFP4: al conservar códigos y escalares de NVIDIA sin redondear, el artefacto sirve como referencia para comparar perplejidad y velocidad frente a otras conversiones (el autor reporta menor perplejidad y mayor velocidad de decodificación que su conversión NInferV3 y que su conversión NVIDIA anterior en Infernix).
- Evaluación de decodificación especulativa: la combinación de MTP, DFlash2 y cabeza de propuesta indexada permite medir el impacto de distintas estrategias de drafting sobre el throughput en hardware Blackwell.
- Prototipado de agentes con contexto largo: la ventana de 262.144 tokens y la decodificación acelerada facilitan bucles de razonamiento multi-paso con historial extenso, aunque la licencia y el estado de hobby del artefacto desaconsejan usarlo como base de producción sin validación previa.
- Ajuste fino experimental sobre un backbone cuantizado: la carpeta `loop-adapter/` incluye el adaptador de bucle Looped Qwen3.8-27B (Jason Titus, MIT), lo que permite experimentar con la técnica de looping sobre este checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta comparaciones cualitativas del autor: en Infernix, este artefacto exacto obtuvo menor perplejidad que la variante NInferV3 y que su conversión NVIDIA anterior, y decodificó más rápido. No se aportan cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 22.205.138.944 bytes (unos 20,7 GiB) y está diseñado para ejecutarse en una única RTX 5090 de 32 GB, dejando margen para caché KV y estados de atención lineal.
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo declarado; se requiere arquitectura Blackwell por el soporte nativo de NVFP4. No se documenta compatibilidad con A100, H100 ni otras GPU en la información disponible.
- Cabe en GPU consumer: sí, en RTX 5090. No se indica compatibilidad con GPU consumer de menor VRAM.
- Motor de despliegue: Infernix (C++/CUDA), compilado desde GitHub `main` en el commit `3ad591aa` o posterior, o una release de Windows posterior a `windows-2026.11.18`. Las compilaciones anteriores rechazan cargar el artefacto porque no conocen sus pesos `nvfp4_mul`.
- Opciones de despliegue alternativas: la variante NInferV3 del mismo checkpoint puede ejecutarse con NInfer (y también con Infernix). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; solo se afirma cualitativamente que la decodificación es más rápida que en las conversiones previas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact | 27B | 262.144 | `.infernix`, NVFP4 + FP8 bit-exacto | NVIDIA Open Model License | Hugging Face, requiere Infernix |
| wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3 | 27B | 262.144 (heredado del base) | Formato NInfer, escalares redondeados, cabeza Q8, embedding FP8 | NVIDIA Open Model License | Hugging Face, ejecutable en NInfer e Infernix |
| nvidia/Qwen3.8-27B-NVFP4-QAD | 27B | 262.144 | Checkpoint QAD de NVIDIA con GDN en NVFP4 en 38 capas | NVIDIA Open Model License | Hugging Face (modelo base) |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | 262.144 | NVFP4 con todas las proyecciones GDN en FP8 | NVIDIA Open Model License | Hugging Face |

## Limitaciones y advertencias

- Trabajo de hobby: el autor advierte explícitamente que el artefacto, la receta de conversión, el motor y buena parte de la model card se hicieron con IA y que es probable que no estén completos ni sean del todo exactos.
- Dependencia estricta del motor: solo carga en Infernix desde el commit `3ad591aa` o releases de Windows posteriores a `windows-2026.11.18`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Licencia restrictiva: NVIDIA Open Model License, no una licencia de código abierto permisiva; hay que revisar sus términos antes de cualquier uso comercial. El drafter DSpine se distribuye aparte bajo Apache-2.0.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin evaluación propia.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual ni de tasas de alucinación; al ser un modelo conversacional de 27B, el riesgo existe y debe mitigarse con verificación externa.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Sidecar de ablación de rechazos: la carpeta `ablation/refusal-cut-v1-q38-27b-qad` permite reducir rechazos con `--dynamic-ablation on`; su uso altera el comportamiento de seguridad del modelo y debe evaluarse con cuidado en producción.
- Precisión de activaciones variable: el artefacto usa activaciones de 4 bits en prefill y de 16 bits en decodificación y verificación, con una ruta rápida de residuo de dos términos para la MLP en lotes de varias peticiones; el comportamiento puede diferir del checkpoint BF16 original.
- Sin benchmarks publicados: no hay datos objetivos de calidad que respalden el uso en producción frente a alternativas.
- Fecha del artefacto: creado en noviembre de 2026 y actualizado en diciembre de 2026, con solo 152 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Modelo del que se toman `mtp.fc` y normas: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Variante NInferV3 del mismo checkpoint: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3
- Conversión NVIDIA anterior del autor: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- README del drafter DSpine: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact/blob/main/drafter/README.md
