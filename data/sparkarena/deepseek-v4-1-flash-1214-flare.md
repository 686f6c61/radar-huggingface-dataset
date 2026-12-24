# sparkarena/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es una cuantización en 8 bits del checkpoint DeepSeek-V4.1-Flash-1214 de deepseek-ai, empaquetada por el usuario sparkarena como un "Flare core" para su despliegue en GPUs NVIDIA GB10 (DGX Spark) sobre RoCE. El paquete está diseñado para ejecutarse con paralelismo tensorial de 3 o 4 hosts (TP3 o TP4), seleccionando los ficheros de cada rango desde un manifiesto firmado, y sirve el modelo base con vision, DSpark adaptativo y hasta 1.048.576 tokens por petición.

El modelo base es de deepseek-ai y esta orientado a generación de texto con capacidades de visión, pero el artefacto publicado aquí no es un modelo entrenado desde cero: es un conjunto de pesos cuantizados y artefactos de despliegue (gráficos, kernels, estados iniciales, perfiles de firma) que comparte 449,05 GiB de pesos entre los despliegues TP3 y TP4. Es relevante ahora porque muestra una vía concreta de servir modelos de contexto muy largo en hardware consumer/prosumer (GB10) mediante cuantización 8-bit, paralelismo tensorial y validación funcional predefinida (12 checks, incluyendo un prompt de 1.048.514 tokens).

No se dispone de datos públicos en la información proporcionada sobre arquitectura interna, número de parámetros del modelo base, entrenamiento, benchmarks ni idiomas. El recuento de parámetros del modelo base está sin verificar y no debe inferirse a partir del tamaño del repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por petición (según model card) |
| Tipos de cuantizacion | 8-bit (modelo cuantizado respecto al base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 522,2 GB; 449,05 GiB de pesos compartidos entre TP3 y TP4) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura del modelo base (tipo de transformer, MoE, SSM o híbrido) ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). El artefacto publicado es una cuantización 8-bit del checkpoint DeepSeek-V4.1-Flash-1214, con relación declarada `base_model_relation: quantized`.

La innovación técnica destacable del artefacto es el formato de despliegue "Flare core" para GB10 sobre RoCE, con dos configuraciones: TP3 (3 hosts, 16 peticiones activas, prefill chunk de 6.144, 4 slots de imagen, 5 draft tokens) y TP4 (4 hosts, 32 peticiones activas, prefill chunk de 8.192, 4 slots de imagen, 7 draft tokens). Ambas soportan visión, "adaptive DSpark" y decodificación especulativa con draft tokens. El despliegue TP4 reutiliza pesos, gráficos, kernels y estados iniciales byte a byte idénticos a la release TP4 anterior. Se emplea la actualización de prefill de FlashInfer (PR 540) y un cliente Flare que selecciona los ficheros de cada rango desde un manifiesto firmado.

## Capacidades

- Generación de texto con ventana de contexto de hasta 1.048.576 tokens por petición.
- Capacidades de visión (soporte de hasta 4 slots de imagen simultáneos en ambas configuraciones).
- Decodificación especulativa con draft tokens (5 en TP3, 7 en TP4).
- "Adaptive DSpark" (mecanismo propietario del pack; detalles no disponibles).
- Streaming de respuestas.
- Compatibilidad con APIs Responses y Messages (verificado en las 12 comprobaciones funcionales).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo "thinking": no disponible en la información.

## Casos de uso

- Servicio de atención al cliente con conversaciones de contexto muy largo: el modelo admite hasta 1.048.576 tokens por petición, lo que permite mantener historiales extensos y documentos de referencia en una sola ventana sin truncado agresivo.
- Análisis de documentos extensos con imágenes: los 4 slots de imagen por despliegue permiten procesar informes, capturas o páginas escaneadas junto al texto en una misma petición.
- Despliegue en clústeres pequeños de DGX Spark (3 o 4 nodos): el pack Flare ofrece configuraciones TP3 y TP4 validadas, con manifiestos firmados y checksums, lo que facilita la puesta en marcha reproducible en entornos de laboratorio o prosumer.
- Inferencia en streaming para interfaces interactivas: la verificación funcional incluye streaming y las APIs Responses y Messages, lo que encaja con backends de chat o asistentes.
- Evaluación comparativa de cuantizaciones 8-bit: el artefacto incluye `qualification.json` con 28 casos (TP3, tres repeticiones) y 6 casos en dos lanzamientos (TP4), útil como referencia para medir rendimiento y estabilidad en GB10.
- Integración en pipelines con paralelismo tensorial multi-host: el cliente Flare selecciona ficheros por rango desde un manifiesto, lo que permite orquestar despliegues sobre RoCE con retransmisiones de red presentes sin fallos en las ejecuciones medidas.
- Pruebas de estrés de contexto: la validación incluye un prompt de 1.048.514 tokens, lo que sirve como escenario de prueba para aplicaciones que requieren ventanas de un millón de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de cualificación del despliegue: TP3 completó 28 casos de benchmark con tres repeticiones medidas en un lanzamiento; TP4 completó 6 casos en cada uno de dos lanzamientos; ambos pasaron 12 comprobaciones funcionales (incluido un prompt de 1.048.514 tokens, streaming, visión, Responses y Messages); TP3 sostuvo 16 peticiones activas y 4 envíos simultáneos de imagen. Se produjeron retransmisiones de red en el clúster, pero ninguna petición falló en las ejecuciones medidas. Los resultados detallados están en `qualification.json` del repo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El pack declara 449,05 GiB de pesos compartidos entre TP3 y TP4 y está pensado para GPUs GB10 (DGX Spark) en clúster de 3 o 4 hosts.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) en configuraciones TP3 (3 hosts) o TP4 (4 hosts) sobre RoCE de doble riel.
- Cabe en consumer GPU: no en una sola GPU consumer; requiere clúster multi-host GB10.
- Opciones de despliegue: cliente Flare con selección de ficheros por rango desde manifiesto firmado; actualización de prefill de FlashInfer (PR 540). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de memoria y planificación: en TP3, reserva de memoria de 8 GiB, caché de tabla de embeddings de 1 GiB con pesos respaldados en disco y escalas residentes, presupuesto de verificación de 64 tokens, alfa de verificación adaptativa 0,75 y fracción de trabajo extra de checkpoint del planificador cero. En TP4, reserva de 10 GB, caché de embeddings de 16 GiB y presupuesto de verificación de 256 tokens.
- Latencia y throughput: no disponibles (solo se reportan peticiones activas sostenidas: 16 en TP3 y 32 en TP4, y casos de benchmark completados).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE (este) | no disponible | 1.048.576 tokens | cualificación TP3/TP4 sin métricas de calidad | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información.
- Riesgo de alucinación: no cuantificado en la información; aplica el riesgo habitual de modelos de lenguaje en contexto largo.
- Limitaciones de contexto o idioma: la ventana máxima es 1.048.576 tokens por petición, pero no hay datos sobre idiomas soportados ni calidad por idioma.
- Restricciones de licencia: licencia MIT declarada en el repo; debe revisarse también `LICENSE.model.md` del checkpoint base.
- El recuento de parámetros del modelo base está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir del tamaño del repo (522,2 GB).
- El despliegue está atado a hardware GB10 y a RoCE de doble riel; se observaron retransmisiones de red en la cualificación, aunque sin fallos en las ejecuciones medidas.
- El pack requiere un cliente Flare compatible que seleccione ficheros por rango desde un manifiesto firmado; no es un repositorio estándar de pesos para cargar directamente con cargadores genéricos sin seguir esas instrucciones.
- No hay información sobre tool calling, agentes, multilingüismo ni benchmarks de calidad; para producción conviene validar estas capacidades de forma independiente.
- El pack se apoya en una PR de FlashInfer (PR 540) y en una versión de driver concreta (580.178.04 en la cualificación), lo que puede afectar la reproducibilidad en otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sparkarena/DeepSeek-V4.1-Flash-1214-FLARE
- Checkpoint base (deepseek-ai/DeepSeek-V4.1-Flash-1214): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint base, revisión 8108c1f477ea07125394e8be834696f6f9b13cfe: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Release TP4 anterior: https://huggingface.co/sparkarena/DeepSeek-V4.1-Flash-1214-FLARE/tree/15f83bddc62819a7630bd8ed24073103adcee77b
- PR de FlashInfer (prefill update): https://github.com/local-inference-lab/flashinfer/pull/540
- Artefactos del repo (relativos al repositorio): `qualification.json`, `sparkrun-artifact.json`, `publisher.json`, `sparkrun-manifest.json`, `LICENSE.model.md`
