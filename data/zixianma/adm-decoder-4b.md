# zixianma/ADM-Decoder-4B

## Resumen

ADM-Decoder-4B (denominado ADM-4B en el artículo *Action Decision Models for Computer Use*) es un modelo de decisión de acciones para agentes web, desarrollado por Zixian Ma y colaboradores en el marco del proyecto OpenWebRL. No es un agente autónomo en sí, sino un módulo de selección: recibe la tarea, el historial de acciones, una captura de pantalla actual y hasta cinco acciones candidatas generadas por el actor web SFT-4B, y devuelve el índice de la candidata que debe ejecutarse en formato JSON restringido. Resuelve el problema del ruido en la generación de acciones de agentes de navegador, sustituyendo la elección directa por un paso de verificación tipo "decoder" sobre múltiples muestras.

El modelo parte del checkpoint OpenWebRL/OpenWebRL-4B-SFT y se afina mediante LoRA de rango 32 sobre 32.974 ejemplos etiquetados con GPT-5.5 y un horizonte de lookahead de 4. La arquitectura es la de Qwen3-VL (transformer multimodal image-text-to-text) con 4.437.815.808 parámetros totales, pesos en bf16 y licencia Apache 2.0. Es relevante ahora porque formaliza un patrón de "actor + crítico" aplicado a computer use, un área donde la fiabilidad paso a paso es el principal cuello de botella.

La ficha se basa en la información publicada en Hugging Face y en la model card; no hay resultados de benchmarks detallados en la información disponible y el modelo solo es utilizable dentro del harness OpenWebRL con candidatas del actor SFT-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Qwen3-VL), con adaptador LoRA sobre SFT-4B |
| Parametros totales | 4.437.815.808 (4,44 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados en bf16 en la raíz del repo; adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del checkpoint base OpenWebRL/OpenWebRL-4B-SFT, un transformer multimodal que procesa conjuntamente texto e imágenes (capturas de pantalla de páginas web). Sobre esa base se aplica un ajuste fino con LoRA de rango 32, learning rate 1e-4 y 2 épocas, entrenado durante 6,9 horas en 4 GPU H200. El resultado se publica tanto como pesos fusionados en bf16 (carga como cualquier modelo Qwen3-VL) como en forma de adaptador LoRA independiente para la revisión `15e777db` del checkpoint base.

Los datos de entrenamiento son 32.974 ejemplos del dataset `zixianma/ADM-Web-Data` (subcarpeta `adm-training-data/`), etiquetados por GPT-5.5 con un horizonte de lookahead H = 4. La innovación técnica principal no está en la arquitectura sino en el paradigma: el modelo actúa como verificador de acciones, con decodificación restringida mediante xgrammar para forzar la salida `{"selection": k}` en el servidor de evaluación (`scripts/serve_adm_decoder.py`). Esto elimina salidas malformadas en producción.

## Capacidades

- Selección de acciones para agentes web: dado un contexto (tarea, URL, historial) y hasta cinco candidatas del actor SFT-4B, devuelve el índice de la acción a ejecutar.
- Comprensión de capturas de pantalla: procesa la página como PNG y la combina con el contexto textual.
- Razonamiento sobre historial de acciones: incorpora las respuestas previas del actor para mantener coherencia multi-paso.
- Salida estructurada garantizada: con xgrammar, la decodificación se restringe al esquema `{"selection": k}`.
- Integración en pipelines de agentes: se usa como módulo de decisión dentro del harness OpenWebRL, no como generador de acciones.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes autónomos, visión general o audio: no disponibles como capacidades propias; su función es exclusivamente la selección de candidatas.

## Casos de uso

- Agentes de navegador de alta fiabilidad: en un pipeline OpenWebRL, el actor SFT-4B genera cinco acciones candidatas por paso y ADM-Decoder-4B elige la más consistente con la tarea y el historial, reduciendo ejecuciones erróneas en flujos de compra, reserva o formularios.
- Automatización de QA web: el modelo selecciona entre acciones candidatas para recorrer una aplicación y verificar flujos de usuario, usando la captura de pantalla como fuente de verdad del estado de la página.
- Rellenado de formularios y extracción de datos: dado un objetivo y el estado visual de la página, elige la acción de escritura o clic más adecuada entre las propuestas por el actor.
- Navegación multi-paso con memoria: el historial de respuestas previas permite mantener coherencia en tareas largas donde la página cambia entre pasos.
- Evaluación de actores web: sirve como juez de selección para medir la calidad de las muestras de un actor, comparando la candidata elegida con la etiqueta de GPT-5.5.
- Investigación en computer use: base para experimentos de actor-crítico donde se quiere aislar el efecto del paso de verificación frente a la generación directa.
- Despliegue con salida estructurada: en servicios que requieren JSON estricto, la decodificación con xgrammar garantiza respuestas parseables sin post-procesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de éxito en tareas web; solo referencia el artículo arXiv:2612.11711 como fuente potencial de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9 GB solo para pesos (4,44 mil millones de parámetros a 2 bytes), más overhead de activaciones, procesador de visión y caché KV; el repo ocupa 9,2 GB.
- GPU recomendadas para entrenamiento o servicio de referencia: H200 (el entrenamiento usó 4 H200 durante 6,9 horas); para inferencia, A100 o H100 son holgadas.
- GPU de consumo: cabe en GPUs con 16 GB o más (RTX 4080, RTX 4090, RTX 5090) en bf16; con cuantización a 8 o 4 bits podría caber en 8-12 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers con el paquete `openwebrl.adm.decoder`; el servidor de evaluación `scripts/serve_adm_decoder.py`; xgrammar para decodificación restringida. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADM-Decoder-4B | 4,44 mil millones | no disponible | Selección de acciones entre candidatas de SFT-4B | Apache 2.0 | Hugging Face |
| OpenWebRL-4B-SFT (actor base) | ~4 mil millones | no disponible | Generación de acciones web | no disponible en la información | Hugging Face |
| Qwen3-VL (familia base) | variable | no disponible | Modelo multimodal general | no disponible en la información | Hugging Face |

La comparación directa con otros verificadores de acciones para computer use no está disponible en la información proporcionada; ADM-Decoder-4B es un componente específico del ecosistema OpenWebRL y no un modelo generalista intercambiable.

## Limitaciones y advertencias

- Dependencia estricta del actor: solo funciona con candidatas de OpenWebRL/OpenWebRL-4B-SFT en el harness OpenWebRL (mismo prompt, formato de respuesta y formato de acción); no es compatible con otros actores.
- No genera acciones: su única salida es un índice de selección; no puede operar como agente autónomo.
- Sesgos: no documentados en la información disponible; al entrenarse con etiquetas de GPT-5.5, puede heredar sesgos del etiquetador y del dataset de navegación web.
- Riesgo de alucinación: limitado por la decodificación restringida al esquema `{"selection": k}`, pero la elección puede ser incorrecta si las cinco candidatas son malas o si la captura no refleja el estado real.
- Idiomas: no se especifican idiomas soportados; el dataset de entrenamiento es de navegación web y su cobertura lingüística es desconocida.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del checkpoint base y del dataset `ADM-Web-Data`.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; repo creado en diciembre de 2026, sin evidencia de adopción en producción.
- Contexto: la longitud de contexto no está publicada, lo que dificulta planificar tareas con historiales muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zixianma/ADM-Decoder-4B
- Artículo: https://arxiv.org/abs/2612.11711
- Código: https://github.com/RAIVNLab/action-decision-models
- Colección Action Decision Models: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
- Dataset de entrenamiento: https://huggingface.co/datasets/zixianma/ADM-Web-Data
- Actor base: https://huggingface.co/OpenWebRL/OpenWebRL-4B-SFT
