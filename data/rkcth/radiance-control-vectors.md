# rkcth/Radiance-Control-Vectors

## Resumen

Radiance Control Vectors es una colección de vectores de control (control vectors) empaquetados en archivos `.hats` v1.0 de entre 2 y 9 MB, desarrollada por el usuario rkcth. No es un modelo de lenguaje en sí, sino un conjunto de artefactos de steering de activaciones y representación (activation steering, representation engineering) que se cargan junto a un modelo base para modificar su comportamiento en tiempo de inferencia sin reentrenamiento. El repositorio incluye bundles específicos para varios modelos base: Qwen3.8-Flash-Next, Qwen3.8-27B, Gemma 4 12B-IT, Gemma 4 31B-IT y Ripple-65B.

La propuesta técnica se apoya en un sistema denominado HATS (Hidden-State Adaptive Trajectory Steering), que enruta cada prompt hacia el vector experto adecuado y se desactiva cuando el prompt no requiere intervención. Cada bundle empaqueta pesos del router, vectores expertos, un subespacio OOD de rango 32 y políticas de ejecución en un único binario autoverificable con SHA-256. El objetivo declarado es mejorar precisión en matemáticas y código difícil, eliminar bucles de razonamiento descontrolados y afinar la calidad de prosa y revisión, sin coste adicional de VRAM ni pérdida de velocidad.

El runtime de referencia es Radiance Omni, alojado en Codeberg, y los bundles también se distribuyen dentro de ese repositorio bajo `control-vectors/`. El repo de Hugging Face ocupa 0,1 GB y el recuento de safetensors indica 2.334.722 parámetros totales, coherente con vectores de steering más que con un transformer completo. La licencia es compuesta: apache-2.0-and-swift-open-v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control sobre modelos base (activation steering / representation engineering); bundles `.hats` v1.0 con router, vectores expertos y subespacio OOD de rango 32 |
| Parametros totales | 2.334.722 (según safetensors del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base y del runtime Radiance Omni) |
| Tipos de cuantizacion | No disponible para los vectores; los protocolos de evaluación mencionan `IQ4R` e `IQ8R-DFlash` aplicados a los modelos base |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0-and-swift-open-v1 (etiquetada como `other`) |
| Formato de pesos | `.hats` v1.0 (binario único autoverificable); tag `gguf` presente, aunque los bundles son `.hats` |

## Arquitectura y entrenamiento

Los artefactos son vectores de steering que se aplican sobre los estados ocultos de un modelo base durante la inferencia. El sistema HATS incorpora un router que selecciona el vector experto adecuado por prompt, un subespacio OOD de rango 32 para detectar entradas fuera de distribución y políticas de ejecución embebidas. El bundle incluye además una proyección de seguridad condicional (`auto_refusal`) y una salida de etapa 2 a nivel de sampler (`think_exit_by_effort`) que fuerza la salida de las etiquetas think sin mutar la caché KV.

El bundle también integra un mecanismo de test-time compute paralelo nativo en C++ (`ttc_route_n`), con valores por ruta como `[1, 3, 1, 1, 1, 1, 1, 1, 1]`, que activa N=3 con caché KV compartida, N elástico y cancelación temprana de hermanos en prompts de matemáticas y razonamiento profundo, manteniendo N=1 en el resto. No se detalla en la información disponible el proceso de obtención de los vectores (pares de activaciones,数据集 de calibración, método de optimización ni número de tokens), por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Modificación del comportamiento del modelo base en inferencia sin reentrenamiento, sin VRAM adicional y sin pérdida de velocidad declarada.
- Enrutado adaptativo por prompt: activa el vector experto solo cuando la consulta lo requiere y se desactiva en caso contrario.
- Mejora declarada en matemáticas y código difícil (AIME, BigCodeBench-Hard) sobre los modelos base evaluados.
- Reducción de bucles de razonamiento descontrolados mediante salida de etapa 2 con cero mutación de caché KV.
- Refusal automático condicional embebido en el bundle, con métricas declaradas de falsos positivos y verdaderos positivos.
- Test-time compute paralelo nativo (N=3, N elástico, cancelación temprana de hermanos) enrutado por tipo de prompt.
- Verificación de integridad SHA-256 del bundle y ausencia de dependencia de sidecars JSON/GGUF.
- Soporte multi-modelo base: Qwen3.8-Flash-Next, Qwen3.8-27B, Gemma 4 12B-IT, Gemma 4 31B-IT y Ripple-65B.

## Casos de uso

- Razonamiento matemático en producción: cargar el bundle `qwen3.8-27b-v2.hats` junto al modelo Qwen3.8-27B para elevar el rendimiento en AIME (declarado 80,00% con TTC N=3) en pipelines de resolución de problemas cuantitativos.
- Generación de código difícil: usar el bundle de Qwen3.8-Flash-Next en tareas tipo BigCodeBench-Hard, donde la model card reporta una mejora de 10,14% a 29,73% con HATS.
- Control de bucles de razonamiento: aplicar `think_exit_by_effort` para forzar la salida de las etiquetas think en modelos con razonamiento extendido, reduciendo bucles de 16K tokens (declarado de 133 a 26 en el caso Flash-Next).
- Moderación y seguridad: aprovechar el `auto_refusal` embebido para proyección de seguridad con métricas declaradas de 0/80 FPR y 38/38 TPR en el bundle de Flash-Next.
- Despliegue de agentes con tool calling: el bundle de Flash-Next mantiene BFCL en 92,25% con HATS, adecuado para pipelines de agentes que ya usan function calling y no deben degradarse.
- Ajuste de estilo y revisión de prosa: emplear los vectores de prosa y review incluidos en los bundles para tareas de edición y revisión sin cambiar de modelo base.
- Evaluación comparativa de modelos: usar los scorecards incluidos (protocolos IQ4R e IQ8R-DFlash, 1.149 ítems, 2.298 peticiones emparejadas) como referencia para decidir qué modelo base desplegar con steering.

## Benchmarks y rendimiento

Datos declarados en la model card (no verificados de forma independiente). Protocolo: `IQ4R` o `IQ8R-DFlash`, `reasoning_effort=xhigh`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, tope de 16K, 1.149 ítems.

| Modelo y bundle | Benchmark | Stock (off) | HATS (auto) | TTC N=3 | Bucles 16K | Tokens |
|---|---|---:|---:|---:|---:|---:|
| Qwen3.8-Flash-Next v2 | BFCL (400) | 91,75% | 92,25% | — | 0 → 0 | -2,12% |
| Qwen3.8-Flash-Next v2 | IFEval (541) | 93,90% | 93,90% | — | 3 → 3 | +1,41% |
| Qwen3.8-Flash-Next v2 | AIME 2024+2025 (60) | 65,00% | 90,00% | — | 21 → 4 | -4,33% |
| Qwen3.8-Flash-Next v2 | BigCodeBench-Hard (148) | 10,14% | 29,73% | — | 109 → 19 | -11,12% |
| Qwen3.8-Flash-Next v2 | Macro 4 tareas (1.149) | 65,20% | 76,47% | — | 133 → 26 | -6,87% |
| Qwen3.8-27B v2 | Macro 4 tareas (1.149) | 65,14% | 72,56% | AIME 80,00% | 102 → 21 | -36,05% |
| Gemma 4 12B-IT v3 | Forge Eval Gate | — | PASS (95,83% CV, 0,1367 KL) | integrado | salida zero-KV | separación coseno refusal 1,38 |
| Gemma 4 31B-IT v2 | Forge Verified (29 tensores) | — | 89,81% CV, 100% traps (6/6) | integrado | salida zero-KV | separación coseno refusal 1,35 |
| Ripple-65B v2 | Forge Verified (WIP) | — | 95,37% CV, 0,0% OOF abstain | integrado | `think_exit_by_effort` | separación coseno refusal 0,70 |

Comprobaciones adicionales declaradas para Flash-Next: DebugBench-100 de 74,0% a 83,0%, extracción estructurada 100,0%, `auto_refusal` 0/80 FPR y 38/38 TPR, y paridad de seguridad con 0,00 pp de desplazamiento.

## Requisitos de hardware

- El bundle pesa entre 2 y 9 MB, por lo que el requisito de VRAM lo determina el modelo base, no los vectores.
- Qwen3.8-Flash-Next y Qwen3.8-27B: el segundo requiere GPUs de 24 GB o más en cuantizaciones agresivas y de 48-80 GB en precisiones altas; el primero es viable en GPUs de consumo de 16-24 GB según cuantización.
- Gemma 4 12B-IT: cabe en GPUs de consumo de 12-16 GB en cuantizaciones de 4-8 bits.
- Gemma 4 31B-IT y Ripple-65B: requieren GPUs profesionales (A100, H100) o configuraciones multi-GPU en consumer.
- El runtime de referencia es Radiance Omni (rama `feat/blackwell-cuda-unified`), con soporte declarado para Blackwell y CUDA.
- El TTC paralelo nativo está implementado en C++ dentro del runtime; no se documentan latencias ni throughput absolutos.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el diseño está atado a Radiance Omni.

## Comparativa con modelos similares

| Producto | Tipo | Parámetros | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| Radiance Control Vectors (rkcth) | Vectores de steering `.hats` | 2,33 M | Depende del base | apache-2.0-and-swift-open-v1 | Radiance Omni |
| Fine-tune completo del modelo base | Pesos completos | Miles de millones | El del base | La del base | Cualquiera |
| LoRA / adaptadores PEFT | Adaptadores de bajo rango | Millones | El del base | La del base | vLLM, TGI, PEFT |
| Steering vectors genéricos (p. ej. CAA) | Vectores de activación | Miles | El del base | Variable | Frameworks de investigación |

No se dispone de comparativas publicadas frente a otras librerías de control vectors en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de mejora proceden de la model card del autor y no se han verificado de forma independiente.
- El sistema está diseñado para el runtime Radiance Omni; no se documenta portabilidad a otros motores de inferencia.
- El repositorio declara 1491 descargas y 1 like, lo que indica adopción muy limitada y poca validación comunitaria.
- La licencia es compuesta (`apache-2.0-and-swift-open-v1`) y etiquetada como `other`; conviene revisar los términos de Swift Open v1 antes de uso comercial.
- No se detallan los idiomas soportados ni la composición del dataset de calibración de los vectores.
- El bundle de Ripple-65B figura como "Sealed Vault WIP" y en fase de benchmarking, por lo que sus cifras son provisionales.
- El `auto_refusal` embebido puede introducir falsos positivos en dominios alejados de la distribución de calibración, aunque el autor declara una tasa muy baja.
- El uso de TTC N=3 incrementa el coste computacional en las rutas activadas; el ahorro de tokens reportado no equivale necesariamente a menor latencia.
- No se documentan sesgos conocidos ni tasas de alucinación específicas para estos vectores.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Radiance-Control-Vectors
- Runtime Radiance Omni (Codeberg): https://codeberg.org/rkcth/radiance-omni
- Rama de referencia del runtime: `feat/blackwell-cuda-unified`
- Bundles dentro del runtime: carpeta `control-vectors/` del repositorio Radiance Omni
