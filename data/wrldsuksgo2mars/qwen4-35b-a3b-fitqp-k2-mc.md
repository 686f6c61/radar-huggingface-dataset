# wrldsuksgo2mars/Qwen4-35B-A3B-FITQp-K2-MC

## Resumen

Qwen4-35B-A3B-FITQp-K2-MC es una cuantizacion multi-nucleo (MC) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario wrldsuksgo2mars. El paquete ofrece tres vistas (`original`, `k8-compact` y `k6-compact`) que comparten los expertos enrutados, los routers, los embeddings, la tabla PLE por capa, la torre de vision, las normas y las hiperconexiones; lo que cambia entre vistas es el nucleo (core), que cubre las proyecciones de DeltaNet con compuerta, la atencion, el experto compartido y la cabeza de vocabulario.

La cuantizacion emplea la familia de codigos FITQ (formato 2, layout MC de cuteafd) con expertos enrutados codificados como `fitq_q3k2` (conjunto de valores Q3) y un nucleo en `fitq_q4k6` (vista K6) o `fitq_plain8` (vista K8). El modelo esta pensado para escenarios donde la memoria es el factor limitante: la vista K6 es 3,8 GiB menor que la variante K3 del mismo modelo y 7,7 GiB menor que la K4.

Es relevante ahora porque documenta de forma transparente la perdida de fidelidad de una cuantizacion agresiva de 2 bits en un MoE de 35B con 3B activos: el autor reconoce que K2 incumple sus propios umbrales de calidad (KL ~0,09 frente al limite de 0,05, y top-1 match ~0,90 frente a 0,93) y solo lo recomienda para los entornos con menos memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) con DeltaNet con compuerta, atencion, hiperconexiones y torre de vision |
| Parametros totales | 35B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ formato 2 (layout MC): expertos `fitq_q3k2`, nucleo K6 `fitq_q4k6`, nucleo K8 `fitq_plain8`; escalas FP16 por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (hereda la del modelo base Qwen) |
| Formato de pesos | safetensors (tamano del repo: 40,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales con 3B activos que incorpora DeltaNet con compuerta, atencion clasica, hiperconexiones (hyper-connections), una tabla de embedding por capa (PLE) y una torre de vision. Esta ficha corresponde a una cuantizacion post-entrenamiento de ese modelo fuente (`Qwen/Qwen4-35B-A3B@c93e56b8`), no a un modelo entrenado desde cero.

La cuantizacion se genero con un fork de GPTQModel (`da74eacc1c`) en una unica pasada de codificacion ("one encode wrote every quantized matrix"), con rotacion de entrada de 2.048 y de 128 en entradas que un layout de tensor-parallel divide (por ejemplo, la proyeccion down de cada experto). Se usaron activaciones del propio modelo fuente: 1.426 prompts agenticos (1.135.459 tokens), 250 filas estandar (512.000 tokens) y 12 documentos largos procesados completos (251.341 tokens), para un total de 1.898.800 tokens del dataset `wrldsuksgo2mars/agentic-quant-panel-v3`. La busqueda empleo semilla 787, sigma_reg 0,025 y beam de 2.048 para expertos y 1.024 para el nucleo K6; los expertos con menos de 1.024 filas de calibracion se completaron con rangos de router 9 a 16 y, en 48 matrices, con filas identidad. El NMSE en held-out fue de 7,22e-02 para expertos (limite 0,08), 3,17e-04 para K6 (limite 0,001) y 7,58e-05 para K8 (limite 0,0001).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no evaluadas de forma independiente en esta ficha).
- Procesamiento de vision mediante la torre de vision, que se conserva sin cuantizar en las tres vistas.
- Capacidades agenticas: el conjunto de calibracion se construyo con 1.426 prompts agenticos, lo que sugiere un ajuste orientado a cargas de trabajo con uso de herramientas.
- Capacidad de prediccion multi-token (MTP): las expertos de la capa MTP estan en BF16 en la vista `original` y en K2 en las vistas compactas.
- Multilingue: no disponible (los idiomas del modelo base no se detallan en la informacion proporcionada).
- Tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU consumer con VRAM limitada: la vista `k6-compact` reduce el payload a 30,93 GiB, lo que permite ejecutar un MoE de 35B en tarjetas de 32-48 GB (por ejemplo, RTX A6000 o RTX PRO 6000) aceptando un KL de ~0,093 frente al modelo fuente.
- Investigacion sobre cuantizacion de MoE: el paquete incluye `per-module-errors.csv` con el error de calibracion de cada matriz y `reply-ref-00001-of-00001.safetensors` con la media de entrada a la proyeccion down de cada experto, lo que facilita reproducir o comparar recetas de cuantizacion.
- Evaluacion de fidelidad de cuantizaciones de 2 bits: util para medir el coste real de bajar de 3-4 bits a 2 bits en un MoE de 35B con 3B activos, usando el panel Standard-v2 del autor como referencia.
- Servicio de inferencia con vision en entornos con memoria ajustada: la torre de vision se conserva intacta en todas las vistas, por lo que tareas de descripcion de imagenes o extraccion de informacion de documentos siguen siendo viables.
- Experimentos de decodificacion especulativa: la capa MTP cuantizada en K2 en las vistas compactas puede servir de base para pruebas de draft/speculative decoding, aunque el autor midio la fidelidad sin drafter.
- Prototipado de agentes con tool calling: el ajuste se hizo sobre prompts agenticos, por lo que es un candidato razonable para validar pipelines de agentes antes de pasar a la version BF16 o a una cuantizacion menos agresiva.

## Benchmarks y rendimiento

Panel Standard-v2 de fidelidad (medias sobre texto generado, 13.663 posiciones en decode y 12.981 en prefill, frente al modelo fuente; KL en nats, menor es mejor; medido en una RTX PRO 6000 sin drafter y con cache KV FP8):

| Nucleo | Prefill | KL decode | KL prefill | Top-1 match decode | Top-1 match prefill |
|---|---|---|---|---|---|
| K6 | exact | 0,09295 | 0,08890 | 0,8959 | 0,9013 |
| K6 | int8 | 0,09435 | 0,08932 | 0,8959 | 0,9020 |

Umbrales declarados por el autor: para K3 y K4, KL <= 0,05 y top-1 match >= 0,93; para paquetes por debajo de 3 bits, KL <= 0,08 y top-1 match >= 0,90. K2 incumple ambos conjuntos de limites. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamanos de payload indexado por vista: `original` 34,47 GiB, `k8-compact` 31,38 GiB, `k6-compact` 30,93 GiB; tamano total del repo 40,9 GB.
- VRAM estimada: no disponible de forma explicita; los payloads indican que se necesita al menos el tamano de la vista elegida mas el overhead del motor y la cache KV (FP8 en las mediciones del autor).
- GPU recomendadas: RTX PRO 6000 (usada por el autor para el panel de fidelidad); por tamano de payload, tarjetas de 40-48 GB o superiores (A100 80GB, H100, L40S 48GB) son las opciones seguras.
- Cabe en GPU consumer: no en tarjetas de 24 GB; si en RTX PRO 6000 (96 GB) y, con margen ajustado, en tarjetas de 32-48 GB con la vista `k6-compact`.
- Opciones de despliegue: motor `cuteafd` (https://github.com/tpurtell/cuteafd) seleccionando el modelo y la variable `CORE_VIEW` (`original`, `k8-compact` o `k6-compact`); el motor debe soportar FITQ formato 2 y los codigos `fitq_q3k2`, `fitq_q4k6` y `fitq_plain8`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente al fuente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQp-K2-MC (este) | 35B totales / 3B activos | no disponible | KL ~0,093, top-1 ~0,90 (K6) | Apache-2.0 | Hugging Face, motor cuteafd |
| Qwen4-35B-A3B-FITQp-K3 | 35B / 3B | no disponible | KL <= 0,05, top-1 >= 0,93 (umbral declarado) | Apache-2.0 | Referenciado por el autor; no enlazado |
| Qwen4-35B-A3B-FITQp-K4 | 35B / 3B | no disponible | KL <= 0,05, top-1 >= 0,93 (umbral declarado) | Apache-2.0 | Referenciado por el autor; no enlazado |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | no disponible | Referencia (KL 0) | Apache-2.0 | Hugging Face |

La unica ventaja de K2 frente a K3 y K4 es de memoria: la vista K6 es 3,8 GiB menor que la K3 y 7,7 GiB menor que la K4, a cambio de una perdida de fidelidad claramente mayor.

## Limitaciones y advertencias

- Calidad degradada: K2 incumple los umbrales del propio autor (KL ~0,09 frente a 0,05; top-1 ~0,90 frente a 0,93) y tambien los limites mas laxos para menos de 3 bits (0,08 y 0,90). El autor lo recomienda solo donde la memoria es mas critica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la divergencia KL de ~0,09 indica cambios en la distribucion de salida que pueden afectar a tareas sensibles a la precision.
- Sesgos: no disponibles; dependen del modelo base Qwen4-35B-A3B y no se han evaluado en esta cuantizacion.
- Contexto e idiomas: no se detallan en la informacion disponible.
- Compatibilidad de motor: requiere un motor que soporte FITQ formato 2 y los codigos empleados; no es compatible con llama.cpp, Ollama, vLLM o TGI sin soporte especifico.
- Licencia: Apache-2.0, uso comercial permitido con las obligaciones de atribucion; el codigo FITQ (Morrowmake/fitq) es Apache-2.0 con especificacion CC BY 4.0.
- Reproducibilidad: el paquete incluye registros de ejecucion (SHA-256) y errores por modulo, pero la calibracion uso activaciones del modelo fuente y un fork concreto de GPTQModel (`da74eacc1c`).
- Recuento de parametros no verificado: el tamano de 35B/3B procede del nombre del modelo base y no ha sido comprobado.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQp-K2-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Motor cuteafd: https://github.com/tpurtell/cuteafd
- Familia de codigos FITQ: https://github.com/Morrowmake/fitq
