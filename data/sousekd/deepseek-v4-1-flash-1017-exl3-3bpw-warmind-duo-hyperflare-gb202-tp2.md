# sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2 es un paquete de despliegue, no un modelo entrenado desde cero. Lo publica el usuario sousekd y empaqueta una cuantización EXL3 de 3 bits por peso (bpw) del checkpoint DeepSeek-V4.1-Flash-1017, original de DeepSeek-AI, cuantizado por Diffbot con ExLlamaV3. El paquete está pensado para ejecutarse en dos GPU RTX PRO 6000 Blackwell (GB202, 96 GB cada una) con tensor parallelism de grado 2 (TP2) sobre el runtime NVIDIA HyperFlare.

La aportación específica del paquete es doble: por un lado, un core firmado y verificado con claves de publisher, junto con una imagen Docker reproducible; por otro, la capa WARMIND DUO, un sidecar de steering ortogonal (orth4c) creado por jcartu que permite activar por petición un modo "abliterated" mediante el parámetro `core_parameters.steering_scale`. Con `0.0` el modelo responde en su modo estándar; con `1.0` aplica la dirección de steering completa, sin cambiar de endpoint ni de pesos.

El resultado es un artefacto de inferencia de 336,1 GB de repositorio (unos 314 GiB de descarga), con soporte de hasta 1.048.576 tokens por petición, ocho peticiones activas simultáneas y caché KV compartida en GPU. Su relevancia es práctica: demuestra cómo servir un modelo de gran tamaño en hardware de estación de trabajo profesional (no centro de datos) con cuantización agresiva, verificación de integridad y control de comportamiento en tiempo de petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base DeepSeek-V4.1-Flash; el paquete es una cuantización EXL3 con runtime HyperFlare) |
| Parametros totales | 11.178.602 (según safetensors del repo; ver advertencia en limitaciones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens por petición |
| Tipos de cuantizacion | EXL3 a 3 bits por peso (3 bpw); tag de repo "8-bit" |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), empaquetado en snapshot firmado con publisher.json; despliegue vía imagen Docker HyperFlare |
| Pipeline | image-text-to-text |
| Hardware objetivo | 2x NVIDIA RTX PRO 6000 Blackwell (GB202, SM120, 96 GB), TP2 |
| Peticiones concurrentes | hasta 8 activas, caché KV compartida en GPU |
| Tamaño del repo | 336,1 GB (~314 GiB de descarga) |
| Modelo base | diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del checkpoint original DeepSeek-V4.1-Flash-1017 en la documentación proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. El paquete de sousekd no entrena nada; transforma un checkpoint ya cuantizado en un artefacto de despliegue reproducible.

La cadena técnica es la siguiente: DeepSeek-AI publica el checkpoint original; Diffbot lo cuantiza a 3 bpw con ExLlamaV3 de turboderp; AzallazA aporta la receta de exportación TP2 y el runtime correspondiente; jcartu construye el sidecar WARMIND de steering ortogonal; y el runtime se apoya en NVIDIA HyperFlare, con recetas de Local Inference Lab y trabajo de FlashInfer/b12x. El paquete incorpora además optimizaciones de serving documentadas en los flags de ejecución: presupuesto de verificación MTP adaptativo (`--mtp-max-verification-token-budget 32`, `--mtp-adaptive-verification-alpha 0.8`), fusión de prefill por cola (`--scheduler-prefill-tail-merge`), política de scheduler interactiva con orden TTFT más corto, tablas Engram en RAM y caché de prefijo de host con presupuesto de 8 GB.

## Capacidades

- Generación de texto y conversación multi-turno con ventanas de hasta 1.048.576 tokens por petición.
- Entrada image-text-to-text según el pipeline declarado, aunque la model card no detalla el uso de visión.
- Serving concurrente de hasta ocho peticiones activas con caché KV compartida en GPU.
- Modo estándar y modo "abliterated" conmutables por petición mediante `core_parameters.steering_scale` (0.0 y 1.0 respectivamente).
- Verificación de integridad de pesos (`--verify-weights`) y comprobación de firma de publisher.
- Caché de prefijo en host configurable (8 GB en el ejemplo de la model card).
- Despliegue offline (`--offline`) con API compatible con `/v1/chat/completions`.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de chat de contexto largo en estación de trabajo: con hasta 1.048.576 tokens por petición, el paquete permite analizar documentos extensos, expedientes o bases de código completas en una sola conversación sin trocear el contexto, algo viable gracias a la caché KV compartida entre las ocho peticiones concurrentes.
- Despliegue en hardware profesional de dos GPU: equipos con dos RTX PRO 6000 Blackwell de 96 GB pueden servir el modelo en TP2 sin recurrir a clústeres de centro de datos, lo que encaja en laboratorios, departamentos de investigación o entornos de desarrollo internos.
- Evaluación comparativa de cuantizaciones: al ser un paquete firmado y reproducible con imagen Docker fijada por digest, sirve para medir el impacto de EXL3 a 3 bpw frente a otras cuantizaciones del mismo checkpoint base en condiciones controladas.
- Investigación sobre control de comportamiento: el modo WARMIND DUO permite comparar respuestas del mismo modelo con y sin steering ortogonal en la misma sesión, útil para estudiar alineación, rechazo y estilo de respuesta.
- Pipelines de generación con imágenes: el pipeline image-text-to-text habilita prototipos de descripción, extracción de información o respuesta sobre documentos escaneados, siempre que se valide el soporte real de visión del checkpoint.
- Entornos con requisitos de integridad: la firma de publisher, el fingerprint de clave y la verificación completa de pesos permiten auditar qué artefacto exacto se está ejecutando, algo relevante en despliegos regulados o internos.
- Automatización por lotes de documentos largos: con `--offline` y el scheduler interactivo, se pueden procesar colas de resúmenes o extracciones sobre textos de cientos de miles de tokens de forma desatendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un archivo `BENCHMARKS.md` dentro del repositorio, pero su contenido no se ha proporcionado, por lo que no se incluyen cifras.

## Requisitos de hardware

- GPU: dos NVIDIA RTX PRO 6000 Blackwell (GB202, SM120) de 96 GB cada una, en configuración TP2. Es el hardware objetivo explícito del paquete.
- VRAM: el modelo ocupa aproximadamente 314 GiB en disco; la model card no publica la VRAM exacta en ejecución, pero el diseño TP2 sobre 2x96 GB implica que el peso cuantizado y la caché KV deben caber en esos 192 GB agregados.
- Memoria de host: se recomienda margen amplio; el ejemplo reserva 8 GB para caché de prefijo y mantiene las tablas Engram en RAM (`--embedding-table-storage ram`), además de `FLARE_ENGINE_HEADROOM_MIB=256`.
- GPU de consumo: no cabe en GPU de consumo. El propio nombre del paquete y los tags (`rtx-pro-6000`, `sm120`) limitan el despliegue a Blackwell profesional.
- Despliegue: imagen Docker `ghcr.io/sousekd/hyperflare-ds41-exl3:20261204-77e58539`, fijada por digest SHA-256, sobre runtime NVIDIA HyperFlare. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los flags de scheduler (orden TTFT más corto, fusión de cola de prefill, presupuesto MTP adaptativo) indican optimización para latencia interactiva, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este paquete (sousekd) | 11.178.602 según safetensors | 1.048.576 tokens | EXL3 3 bpw | MIT | 2x RTX PRO 6000 Blackwell (TP2) |
| diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible | no disponible | EXL3 3 bpw | no disponible | 2x RTX PRO 6000 |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | pesos originales | no disponible | no disponible |

La comparación relevante es frente al checkpoint original y a la cuantización de Diffbot: este paquete añade firma de publisher, imagen Docker reproducible, capa WARMIND DUO y ajustes de serving, pero no cambia los pesos más allá de la cuantización heredada. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El dato de parámetros totales del repo (11.178.602) es incoherente con un repositorio de 336 GB y con un contexto de más de un millón de tokens; probablemente refleja solo una parte de los tensores o un recuento parcial. No debe usarse como tamaño real del modelo.
- El tag "8-bit" del repo contradice la cuantización EXL3 a 3 bpw descrita en la model card; conviene verificar qué metadato es correcto antes de planificar recursos.
- El modo "abliterated" (WARMIND DUO con `steering_scale` a 1.0) altera el comportamiento de rechazo del modelo; su uso en producción requiere evaluación propia de seguridad y cumplimiento.
- No hay información sobre sesgos, tasas de alucinación ni calidad por idioma del checkpoint base en la documentación proporcionada.
- La licencia MIT del paquete no garantiza que los pesos del modelo base tengan la misma licencia; debe revisarse la licencia del checkpoint original de DeepSeek-AI antes de uso comercial.
- El despliegue depende de una imagen Docker concreta y de un runtime propietario de facto (HyperFlare); no hay portabilidad documentada a otros motores de inferencia.
- La verificación de firma exige aceptar manualmente la clave de publisher o usar flags `--dangerously-*` en ejecución desatendida, lo que traslada la responsabilidad de confianza al operador.
- El paquete está atado a hardware GB202/SM120; no funcionará en GPU Ampere, Hopper ni en Blackwell de centro de datos sin validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantización de Diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Receta TP2 de AzallazA: https://github.com/AzallazA/RTX-PRO-6000-TP3-Inference-Recipes/tree/bfab09ba2867fc2006b90fca54017d3bb8163c04/DeepSeek-V4.1-Flash%20Hyperflare-tp2-exl3-20261202
- WARMIND: https://github.com/jcartu/WARMIND/tree/9c5c571e5f76879862e2db0e2c830564ee318c9c
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar/tree/1bf69d8f31e84ac08deaa6d15eb18a22137e305f
- NVIDIA HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Recetas HyperFlare: https://github.com/local-inference-lab/hyperflare-recipes
- FlashInfer/b12x: https://github.com/local-inference-lab/flashinfer
- Benchmarks del paquete: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2/blob/20261204/BENCHMARKS.md
- Notas de build: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2/blob/20261204/BUILD.md
- Licencia del paquete: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2/blob/20261204/LICENSE
- Avisos de terceros: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2/blob/20261204/NOTICE
