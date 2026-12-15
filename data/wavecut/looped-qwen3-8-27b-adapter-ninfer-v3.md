# WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3

## Resumen

Looped-Qwen3.8-27B-Adapter-NInfer-v3 es un adaptador de bucle (loop adapter) publicado por WaveCut para el modelo Qwen3.8-27B de 27.000 millones de parametros, empaquetado como overlay para NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor. No se trata de un modelo completo: el repositorio ocupa 0,3 GB y contiene un unico fichero `.ninfer` de 251.566.080 bytes (0,23 GiB) con 689 tensores FP32 que suman 62,85 millones de parametros, sin pesos base ni tokenizador.

El adaptador implementa una arquitectura de transformer con profundidad recurrente (looped transformer): al arrancar con `--loop-adapter`, las capas nucleares 24 a 39 del modelo base se ejecutan tres veces por token, reinyectando la salida de una pasada como entrada de la siguiente y anadiendo actualizaciones de bajo rango a las proyecciones en cada pasada. La extrapolacion de la ultima pasada se realiza mediante LoopCD-Hidden (arXiv:2610.02185), con omega 0,15 respecto a la pasada anterior. Es relevante porque demuestra una via para aumentar la capacidad de razonamiento de un modelo de 27B sin reentrenar los pesos base, a costa de un adaptador de apenas 63 millones de parametros.

El adaptador deriva del trabajo de Jason Titus (sliderforthewin/Looped-Qwen3.8-27B, release v3.1.2, checkpoint `v3.1/ckpt_200`) y esta pensado para acoplarse a artefactos Qwen3.8-27B de la misma geometria, incluidas variantes cuantizadas oficiales, GSQ-RCO IQ3_S y las ternarias Bonsai 2.5 y Bonsai 2. Requiere NInfer-all 2026-11-30.2 o superior; NInfer upstream y versiones anteriores no leen el overlay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer); adaptador de bajo rango sobre las capas 24-39 de Qwen3.8-27B |
| Parametros totales | 62,85 millones (adaptador); el modelo base Qwen3.8-27B tiene 27.000 millones |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; los artefactos base compatibles usan groupwise-int (Q4/Q5), GGUF IQ3_S, PTQ1_0, PQ2_0 y `t2_g128_fp16` |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3.8-27B) |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all); el checkpoint original de origen es safetensors (`v3.1/ckpt_200.safetensors`) |

## Arquitectura y entrenamiento

El adaptador anade dos mecanismos al transformer Qwen3.8-27B. Por un lado, mixers de entrada y de mezcla entre pasadas de rango 128, junto con actualizaciones LoRA de rango 16 (alpha 32) sobre las proyecciones `qkv`, `a`, `b` y de salida de las capas Gated DeltaNet, las proyecciones `q`, `k`, `v` y de salida de la atencion, y las proyecciones `up` y `down` del MLP; estas actualizaciones estan condicionadas por el numero de pasada. Por otro, actualizaciones de rango 16 sin condicionar en las capas 40 a 51. El resultado se ejecuta con tres pasadas por token por defecto.

La extrapolacion entre pasadas usa LoopCD-Hidden, descrito en arXiv:2610.02185, que estima la salida de la ultima pasada a partir de la penultima con un factor omega de 0,15. El adaptador se construye a partir del checkpoint `v3.1/ckpt_200` del proyecto Looped Qwen3.8-27B de Jason Titus, convertido con la herramienta `tools.convert` del repositorio (receta `loop_adapter`, componente `loop`). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento reforzado mediante profundidad recurrente: tres pasadas por token sobre las capas 24-39 incrementan el computo efectivo sin aumentar el numero de parametros.
- Razonamiento multi-paso: la reinyeccion de la salida de una pasada como entrada de la siguiente permite refinar la representacion interna antes de emitir el token.
- Capacidades heredadas del modelo base Qwen3.8-27B: codigo, matematicas, multilingue y soporte de tool calling, en la medida en que las ofrece el modelo base (no detalladas en la informacion disponible).
- Vision: el artefacto base conserva su torre de vision, por lo que el modelo completo mantiene capacidades multimodales de imagen.
- Decodificacion especulativa: el artefacto base conserva su cabeza MTP y los drafters (DFlash2, proposal head) para acelerar la generacion.
- Modo de ejecucion dual: sin `--loop-adapter` el artefacto base funciona como el modelo original; con el adaptador se activa el bucle.

## Casos de uso

- Razonamiento complejo en produccion: el bucle de tres pasadas sobre las capas 24-39 actua como un mecanismo de computo adicional por token, adecuado para tareas de logica, matematicas o planificacion donde el modelo base se queda corto sin necesidad de migrar a un modelo mayor.
- Despliegue con NInfer-all y decodificacion especulativa: al conservar la cabeza MTP y los drafters del base, el modelo puede servir peticiones con generacion acelerada en un servidor NInfer-all configurado con `--loop-adapter`.
- Evaluacion de investigacion sobre transformers recurrentes: el adaptador permite reproducir los experimentos de LoopCD-Hidden (arXiv:2610.02185) sobre Qwen3.8-27B sin reentrenar el modelo base, util para estudiar profundidad recurrente y extrapolacion entre pasadas.
- Ajuste de coste frente a modelos mayores: con solo 62,85 millones de parametros adicionales en FP32, se obtiene un incremento de computo efectivo que puede reducir la necesidad de servir un modelo de mayor tamano en escenarios de razonamiento.
- Variantes cuantizadas en entornos con VRAM limitada: el adaptador es compatible con bases Q4/Q5, IQ3_S y ternarias (PTQ1_0, PQ2_0), lo que permite ejecutar el modelo bucleado en GPUs de consumo con los artefactos ya publicados por WaveCut.
- Multimodal con vision: al mantener la torre de vision del artefacto base, puede usarse en tareas de comprension de imagen y texto combinados, con el razonamiento adicional del bucle.
- Integracion en pipelines de agentes: si el modelo base Qwen3.8-27B soporta tool calling, el adaptador no elimina esa capacidad y el bucle puede mejorar la planificacion de llamadas multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del artefacto base elegido. Con base groupwise-int Q4/Q5 de 27B se estiman del orden de 15-18 GB; con IQ3_S, aproximadamente 12-14 GB; con variantes ternarias (PTQ1_0, PQ2_0), menos de 10 GB. El adaptador anade unos 0,23 GiB en FP32.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para el modelo base en precision alta; RTX 4090 (24 GB) suficiente para las variantes Q4/Q5 e IQ3_S.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizaciones Q4/Q5 o inferiores, y en GPUs de 12-16 GB con las variantes ternarias.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), version 2026-11-30.2 o superior, via binario de releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream, vLLM, llama.cpp, Ollama y TGI no soportan este overlay.
- Latencia y throughput: no disponibles. El bucle triplica el computo de las capas 24-39 por token, por lo que la latencia sera mayor que la del modelo base sin adaptador; la decodificacion especulativa con MTP y DFlash2 puede compensar parte del coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-27B-Adapter-NInfer-v3 | 62,85 M (adaptador) sobre base de 27B | No disponible | Profundidad recurrente (3 pasadas) + LoopCD-Hidden | MIT | Solo NInfer-all |
| Qwen3.8-27B (base) | 27.000 M | No disponible | Transformer estandar | No disponible en la informacion | Multiples motores y cuantizaciones |
| Looped-Qwen3.8-27B (sliderforthewin) | No disponible | No disponible | Profundidad recurrente, checkpoint original | No disponible en la informacion | Requiere conversion o NInfer-all |

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el overlay no funciona con NInfer upstream ni con versiones anteriores a 2026-11-30.2, lo que limita su portabilidad frente a vLLM, llama.cpp u Ollama.
- No es un modelo autonomo: necesita un artefacto base Qwen3.8-27B de la misma geometria; el repositorio no incluye pesos base ni tokenizador.
- Coste computacional: tres pasadas por token sobre las capas 24-39 incrementan la latencia respecto al base; no hay datos publicados de throughput.
- Riesgo de alucinacion: no evaluado en la informacion disponible; hereda el del modelo base Qwen3.8-27B.
- Sesgos e idiomas: no se documentan sesgos ni lista de idiomas soportados; se asumen los del modelo base.
- Licencia MIT del adaptador: permite uso comercial, pero el uso del modelo base queda sujeto a la licencia de Qwen3.8-27B, no detallada en la informacion proporcionada.
- Mantenimiento: el autor solicita patrocinio para costear las GPU de NInfer-all, lo que introduce un riesgo de continuidad del proyecto.
- Extrapolacion LoopCD-Hidden con omega 0,15: parametro por defecto no validado con benchmarks publicos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
- Modelo base original: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentacion del proyecto Looped Qwen: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Paper LoopCD-Hidden: https://arxiv.org/abs/2610.02185
- Artefacto base oficial NInfer: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Variante GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- Variante Ternary Bonsai 2.5 27B PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Variante Ternary Bonsai 2.5 27B PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Variante Ternary Bonsai 2 27B: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Contacto del autor: https://selit.ski/#contact
