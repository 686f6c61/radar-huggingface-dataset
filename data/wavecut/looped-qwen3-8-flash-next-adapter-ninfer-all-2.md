# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-all

## Resumen

Looped Qwen3.8-Flash-Next Adapter NInfer-all es un adaptador de bucle ("loop adapter") publicado por WaveCut sobre el modelo base Qwen/Qwen3.8-Flash-Next. No es un modelo completo: es un artefacto de 0,26 GiB (277.118.976 bytes) que se acopla en tiempo de arranque a un artefacto de Qwen3.8-Flash-Next ya cuantizado y lo convierte en un transformer recurrente en profundidad, de modo que las capas 16-31 del core se ejecutan dos veces por token. El adaptador proviene del trabajo de Jason Titus (sliderforthewin), cuyo checkpoint final `ckpt_final` tiene 70,2 millones de parámetros en FP32, empaquetados aquí como 854 tensores FP32 en 860 objetos.

Su relevancia actual es de nicho pero muy concreta: permite incrementar la profundidad efectiva de un modelo MoE grande sin añadir pesos nuevos al modelo base, a cambio de cómputo adicional por token. El artefacto está atado al fork NInfer-all de iamwavecut y solo funciona con NInfer-all 2026-12-02.2 o posterior; el NInfer upstream y las versiones anteriores no leen el fichero. Además, determina las bases compatibles (cuatro builds GGUF cuantizadas de Qwen3.8-Flash-Next) y una tabla n-gram obligatoria para el mecanismo de decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de transformer recurrente en profundidad (looped transformer) sobre Qwen3.8-Flash-Next MoE; dos pasos sobre las capas 16-31 del core |
| Parametros totales | 70,2 M (checkpoint `ckpt_final` del adaptador, FP32); el fichero publicado es de 277.118.976 bytes (0,26 GiB) |
| Parametros activos | no disponible (depende del modelo base Qwen3.8-Flash-Next) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32 sin cuantizar; el modelo base debe usar sus propias cuantizaciones (GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S, UD-IQ3_XXS) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (un único fichero de 277.118.976 bytes, SHA-256 `c3115093505b87f9638e48329715272d43fbac0e2453a05789385a0e0e495d69`), acompañado de informe de conversión, `SHA256SUMS` y `NOTICE`; no contiene pesos del base ni tokenizer |

## Arquitectura y entrenamiento

El adaptador implementa una profundidad recurrente sobre el core de Qwen3.8-Flash-Next. En lugar de ejecutar una sola vez las capas 16-31, el motor NInfer-all las atraviesa dos veces por token: la segunda pasada reentra en el core desde el estado que dejó la primera, mediante un mixer de entrada y mixers de cruce entre pasadas que operan sobre la pila de hyper-connections de cuatro flujos. Sobre las proyecciones del core, el router MoE y el experto compartido se añaden actualizaciones de bajo rango que están condicionadas por la pasada (gated) dentro del core y no condicionadas en las capas 32-39.

El desglose publicado de los componentes es el siguiente: adaptador de entrada de rango 128 sobre la pila de 10.240 valores; un mixer de cruce de pasada de rango 128 antes de cada una de las 16 capas del core; y actualizaciones de rango 16 (alpha 32) sobre los `qkv`, `z`, `a`, `b` y la proyección de salida de Gated DeltaNet, sobre las proyecciones de query, key, value y salida de la atención dispersa, sobre los logits del router y sobre `gate`, `up` y `down` del experto compartido. Todo ello suma 854 tensores FP32 empaquetados como 860 objetos, con los valores tal y como se publicaron. Por defecto aplica dos pasadas y desactiva LoopCD. No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO para este adaptador; el material disponible solo remite a la documentación matemática del proyecto.

## Capacidades

- Ejecución de las capas 16-31 del modelo base en dos pasadas por token, lo que aumenta la profundidad efectiva de inferencia sin añadir parámetros al modelo principal.
- Conservación de todas las capacidades del modelo base Qwen3.8-Flash-Next al que se acopla.
- Integración con el mecanismo de decodificación especulativa de las builds compatibles: drafter MTP con KV compartida en Q8_0 e implementación DFlash2 de incoai, junto a la tabla n-gram obligatoria.
- Control mediante bandera de arranque `--loop-adapter`; sin ella, el artefacto base se comporta como el modelo base sin bucle.
- Compatibilidad exclusiva con el fork NInfer-all (rama `master`), versión 2026-12-02.2 o superior; no soportado por NInfer upstream.
- No se documentan capacidades propias de tool calling, agentes, visión, audio o modo de razonamiento en la información disponible.

## Casos de uso

- Investigación en transformers recurrentes en profundidad: permite reproducir el experimento de Titus sobre un modelo MoE de gran tamaño sin reentrenar el base, cargando el adaptador con `--loop-adapter` sobre cualquiera de las cuatro builds GGUF compatibles.
- Evaluación de calidad frente a coste de inferencia: el segundo paso del core añade latencia por token, por lo que sirve para medir experimentalmente la ganancia de calidad de razonamiento frente al modelo base sin bucle en la misma máquina.
- Despliegue con decodificación especulativa: las builds compatibles traen drafter MTP en Q8_0 compartido y DFlash2 de incoai, y el adaptador se mantiene con el bucle, lo que permite medir el impacto del bucle en la tasa de aceptación del drafter.
- Pruebas de regresión de motores de inferencia: útil para validar que una build de NInfer-all lee correctamente el overlay, aplica el hash SHA-256 esperado y respeta el límite de 512 expertos por capa en el router.
- Reproducción de resultados publicados: la documentación del proyecto lista las mediciones hechas sobre UD-IQ2_XS, y las otras tres builds comparten geometría, lo que facilita comparar cifras reproducibles.
- Integración en pipelines de evaluación cuantizada: sirve para comprobar si un modelo grande en cuantizaciones agresivas (Q2_0, IQ2_XS) puede recuperar capacidad de razonamiento incrementando la profundidad efectiva en lugar del ancho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones realizadas sobre la build UD-IQ2_XS y remite a la documentación del proyecto, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de ningún otro benchmark en la información proporcionada.

## Requisitos de hardware

- El adaptador en sí ocupa 0,26 GiB en disco y 70,2 millones de parámetros en FP32; la VRAM dominante la determina el modelo base Qwen3.8-Flash-Next cuantizado.
- Tabla n-gram obligatoria: la recomendada, Edge0-ngram-table-FP8-NInfer-all, ocupa 48,38 GiB; la alternativa IQ4_NL, de 26,92 GiB, existe pero no se recomienda y solo debe usarse si falta espacio en disco.
- GPU: no se especifican modelos concretos; el proyecto publica imágenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y una variante `cuda12.9` para Pascal y Volta, lo que sugiere soporte de tarjetas antiguas mediante la build CUDA 12.9.
- No cabe, por sí solo, en GPUs de consumo: el adaptador no es el cuello de botella, pero las tablas n-gram y los pesos del base sí; no hay datos de VRAM mínima ni de throughput o latencia publicados.
- Motor de despliegue: únicamente NInfer-all (releases de GitHub del fork iamwavecut/ninfer-all o imagen Docker). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Versión mínima del motor: NInfer-all 2026-12-02.2; las versiones anteriores y NInfer upstream ignoran el fichero.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamaño | Uso del bucle | Licencia | Requisitos |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-Adapter-NInfer-all (este) | Adaptador FP32 con bucle | 0,26 GiB / 70,2 M parámetros | Core capas 16-31 a dos pasadas por token | MIT | Base cuantizado + tabla n-gram + NInfer-all ≥ 2026-12-02.2 |
| Looped Qwen3.8-Flash-Next (sliderforthewin) | Checkpoint original del bucle | `ckpt_final` 70,2 M FP32 | El mismo esquema, origen | no disponible | no disponible |
| Qwen3.8-Flash-Next (base, sin bucle) | Modelo MoE de producción | no disponible | Una sola pasada | no disponible | Without `--loop-adapter` funciona como base |
| Builds compatibles (GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S, UD-IQ3_XXS) | Pesos base cuantizados | no disponible | Sin bucle propio; el adaptador las recurre | no disponible | Tabla n-gram obligatoria; base coder IQ1_M no admite el adaptador |

La comparativa cuantitativa de rendimiento frente a estos artefactos no está disponible en la información proporcionada. Un dato relevante: la build Coder IQ1_M con expertos podados no acepta el adaptador porque su router puntúa 256 expertos por capa, mientras que las actualizaciones del adaptador asumen 512.

## Limitaciones y advertencias

- Dependencia fuerte del motor: solo funciona en NInfer-all 2026-12-02.2 o posterior; el NInfer upstream y las versiones anteriores no leen el fichero, lo que impide usarlo con el motor estándar ni con otros frameworks.
- Requiere modelo base: el repositorio no contiene pesos del base ni tokenizer; el adaptador no es ejecutable por sí solo.
- Tabla n-gram obligatoria: 48,38 GiB adicionales en la variante FP8; la opción IQ4_NL de 26,92 GiB se desaconseja explícitamente salvo falta de disco.
- Incompatibilidad con la build Coder IQ1_M de expertos podados por la discrepancia 256 frente a 512 expertos en el router.
- Coste de cómputo: dos pasadas sobre las capas 16-31 incrementan el coste por token; por defecto con dos pasadas y sin LoopCD.
- El mecanismo de decodificación especulativa asociado requiere también un drafter MTP en Q8_0 compartido y la implementación DFlash2 de incoai, lo que añade complejidad y artefactos a mantener.
- Las mediciones publicadas se hicieron solo con UD-IQ2_XS; las otras tres builds comparten geometría, pero no hay cifras propias publicadas.
- Sesgos y riesgo de alucinación: no se documentan en la información disponible; dependen íntegramente del modelo base.
- Idiomas soportados y longitud de contexto: no disponibles; se heredan del modelo base.
- Licencia MIT declarada para el adaptador; no se ha especificado en la información proporcionada la licencia de los pesos base, que condiciona el uso comercial del conjunto.
- El proyecto depende de donaciones para pagar alquileres de GPU de varios cientos de dólares mensuales, según indica el propio autor, lo que supone un riesgo de continuidad del soporte.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-all
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Documentación del adaptador looped de Qwen3.8-Flash-Next: https://iamwavecut.github.io/ninfer-all/docs/looped-flash.html#looped-qwen38-flash-next
- Fork NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Checkpoint original del bucle, de sliderforthewin: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Build compatible GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Build compatible UD-IQ2_XS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all
- Build compatible GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Build compatible UD-IQ3_XXS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all
- Tabla n-gram FP8 (recomendada): https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL (no recomendada): https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Contacto del autor del fork: https://selit.ski/#contact
