# oahosoh/IWC-Qwen-27B

## Resumen

IWC-Qwen-27B es un proyecto de investigación independiente publicado por el usuario oahosoh que explora la computación en el espacio de pesos (*in-weight computing*) sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo entrenado desde cero, sino de un adaptador de bajo rango congelado (18 tensores, 34,4 MB) que actúa como estado de pesos escribible: con el mismo prompt y las mismas matrices Q/K, el estado seleccionado por el host determina qué instrucción selecciona el modelo a través de su cómputo nativo.

El objetivo declarado es investigar la computación reversible en el espacio de parámetros, en lugar de entrenar un modelo nuevo por cada petición. El autor reporta una precisión macro de programa del 66,09 % en datos held-out (+42,08 puntos porcentuales sobre la línea base Zero), una precisión micro de renderizado corto del 90,97 % y 792/792 comprobaciones de protección superadas. El repositorio principal no contiene los pesos completos (tamaño 0,0 GB); el bundle congelado y el runtime se distribuyen en un repositorio separado, y el compilador central permanece privado.

La relevancia actual es metodológica: propone una vía para controlar el comportamiento de un LLM de 27B mediante edición de pesos reversible y verificable, con notebooks de reproducción en CPU y GPU, sin necesidad de reentrenar. Es un proyecto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bajo rango congelado sobre Qwen/Qwen3.8-27B (transformer denso del modelo base; detalles de arquitectura del adaptador no disponibles) |
| Parametros totales | No disponible (el bundle publicado contiene 18 tensores y pesa 34,4 MB; el modelo base se descarga por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | Bundle de estado congelado de 34,4 MB (18 tensores); formato exacto no disponible. El modelo base en formato estandar de Qwen |

## Arquitectura y entrenamiento

El sistema se construye sobre Qwen/Qwen3.8-27B y utiliza actualizaciones de pesos de bajo rango congeladas. El propio autor aclara que las actualizaciones de bajo rango no son novedosas en sí mismas; la pregunta de investigación es si estados de pesos reversibles pueden codificar semántica de control computacional y alterar decisiones nativas sobre todo el vocabulario con el mismo prompt, preservando el comportamiento de guarda medido. El estado de programa (PC) se selecciona externamente por el host.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El autor indica explícitamente que el experimento no establece superioridad frente a una línea base de adaptadores emparejada, ni un compilador general, ni preservación universal. El compilador central que genera los estados de pesos permanece privado; lo público es el bundle congelado, el código del runtime, un verificador en CPU y una guía de repetición en GPU.

## Capacidades

- Generación de texto y cómputo nativo del modelo base Qwen3.8-27B (capacidades específicas del base no detalladas en la información disponible).
- Control de instrucciones mediante estados de pesos seleccionados por el host: con el mismo prompt y las mismas Q/K, distintos estados (PC0, PC1, PC2, PC3) producen salidas nativas distintas (en el ejemplo publicado: 6, 2, 4, 8, donde 8 codifica HALT).
- Reversibilidad: el autor reporta 25/25 reinicios exactos de brazo y coincidencia de hashes de logits de línea base.
- Comprobaciones de protección: 792/792 superadas según la model card.
- Verificación reproducible: notebook de verificación en CPU (descargas anónimas, SHA256, estadísticas archivadas), notebook de demo en vivo y notebook de repetición en GPU (SMOKE con 30 comparaciones o FULL con 1.470).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en edición de modelos: el bundle permite reproducir experimentos de computación en el espacio de pesos sobre un LLM de 27B sin reentrenar, usando los notebooks de verificación en CPU y de repetición en GPU publicados.
- Auditoría de reproducibilidad: el verificador offline (`verify_r3_evidence.py`) recalcula las calificaciones del cliente a partir de respuestas del servidor guardadas, útil para validar artefactos de investigación antes de su publicación.
- Control determinista de instrucciones en entornos de laboratorio: seleccionar estados PC0-PC3 desde el host para que un mismo prompt produzca decisiones nativas distintas, con reinicio exacto del estado entre peticiones.
- Docencia y formación en mecánica interna de LLMs: el ejemplo publicado (secuencia 6 → 2 → 4 → 8 → 6 con reinicio a PC0) sirve para ilustrar cómo el estado de pesos modifica la decisión nativa sin cambiar el prompt.
- Evaluación de salvaguardas: las 792 comprobaciones de protección y los controles de 0/20 aciertos de objetivo permiten estudiar si la edición de pesos preserva el comportamiento de guarda medido.
- Repetición en infraestructura propia: la guía de repetición en GPU (A100 80 GB, Python 3.12, ≥100 GB de disco libre) permite verificar localmente los resultados publicados frente a pesos fijados.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---:|---|
| Precision macro de programa (held-out) | 66,09 % | +42,08 pp sobre Zero |
| Precision micro de renderizado corto | 90,97 % | No disponible |
| Comprobaciones de proteccion | 792/792 | No disponible |
| Demo anonima R3 (5 peticiones, PC0→PC1→PC2→PC3→PC0) | Salidas nativas 6 → 2 → 4 → 8 → 6 | 5/5 nativas, 0/20 aciertos de objetivo en controles, 25/25 reinicios exactos, 50 forwards |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son métricas propias del experimento, reportadas por el servidor del autor y no replicadas de forma independiente en GPU, según la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base Qwen3.8-27B se descarga por separado y el bundle de estado congelado pesa 34,4 MB.
- GPU recomendadas: A100 80 GB para la repetición completa en GPU (SMOKE: 30 comparaciones; FULL: 1.470), según la model card.
- Requisitos de la repetición en GPU: Python 3.12 y al menos 100 GB de disco libre.
- Verificación en CPU: el notebook de verificación en CPU no requiere GPU ni token, solo descargas anónimas y comprobaciones SHA256.
- Demo en vivo: servicio GPU alojado por el autor (R36), accesible mediante notebook anónimo sin GPU local; la disponibilidad del servicio no está garantizada.
- Opciones de despliegue: notebooks de Jupyter/Colab publicados; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información disponible, y el autor indica explícitamente que el experimento no establece superioridad frente a una línea base de adaptadores emparejada.

## Limitaciones y advertencias

- Proyecto de investigación independiente, no una versión oficial de Qwen; el autor lo declara explícitamente.
- Sin licencia declarada: no hay términos publicados para uso comercial ni redistribución.
- El compilador central permanece privado; solo se publican el bundle congelado, el runtime y las herramientas de verificación.
- Los resultados reportados provienen de un ejemplo seleccionado y de salidas reportadas por el servidor del autor; no constituyen replicación independiente en GPU, nuevo holdout ni ejecución autónoma.
- El experimento no demuestra superioridad frente a una línea base de adaptadores emparejada, ni un compilador general, ni preservación universal.
- El estado de programa (PC) se selecciona externamente por el host; el sistema no decide por sí mismo qué estado aplicar.
- El repositorio principal tiene 0,0 GB y 0 descargas: los pesos del modelo base deben obtenerse por separado.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto más allá de lo indicado; la ventana de contexto del modelo base no se detalla.
- El servicio GPU alojado no garantiza disponibilidad y su uso puede incurrir en costes de cómputo.
- No se incluye grabación de pantalla en la release; la evidencia R3 contiene respuestas del servidor guardadas, no vídeo.
- La comprobación anónima previa devolvió 401 en los metadatos de R36, aunque la configuración de Gradio y las llamadas posteriores a la API pública funcionaron.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B
- Bundle de pesos congelados y runtime (OW-V1): https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V1/tree/1da05f33d205d18ab5e2d0eb97e11074039be8ba
- Space de decisiones certificadas: https://huggingface.co/spaces/oahosoh/iwc-27b-r33-certified-generalization
- Laboratorio GPU en vivo (R36): https://oahosoh-iwc-27b-r36-live-native-computing.hf.space/
- Notebook de verificación en CPU: https://huggingface.co/oahosoh/IWC-Qwen-27B/resolve/main/reproduce/IWC_OW_V1_CPU_VERIFY.ipynb
- Notebook de demo en vivo: https://huggingface.co/oahosoh/IWC-Qwen-27B/resolve/main/reproduce/IWC_OW_V1_LIVE_DEMO.ipynb
- Notebook de repetición en GPU: https://huggingface.co/oahosoh/IWC-Qwen-27B/resolve/main/reproduce/IWC_OW_V1_GPU_REPLAY.ipynb
- Evidencia R3 (ZIP): https://huggingface.co/oahosoh/IWC-Qwen-27B/resolve/main/reproduce/evidence/R3/IWC_OW_V1_R3_PUBLIC_EVIDENCE.zip
- Recibo JSON R3: https://huggingface.co/oahosoh/IWC-Qwen-27B/resolve/main/reproduce/evidence/R3/IWC_OW_V1_R3_LIVE_RECEIPT.json
- Verificador offline: https://huggingface.co/oahosoh/IWC-Qwen-27B/resolve/main/reproduce/verify_r3_evidence.py
- Vídeo de visión general (MP4 en inglés): https://huggingface.co/oahosoh/IWC-Qwen-27B/resolve/main/reproduce/video/R5/window/IWC_OW_V1_ModelCard_EN_16x9.mp4
- Vídeo corto vertical (inglés): https://huggingface.co/oahosoh/IWC-Qwen-27B/resolve/main/reproduce/video/R5/IWC_OW_V1_R5_Social_EN.mp4
- Vídeo corto (chino): https://huggingface.co/oahosoh/IWC-Qwen-27B/resolve/main/reproduce/video/R5/IWC_OW_V1_ZH_X_FIX2.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
