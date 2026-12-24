# Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu

## Resumen

pplx-decider-flash-v1.2-ryzen-ai-npu es una conversión no oficial del modelo de decisión de 4B de Perplexity (perplexity-ai/pplx-decider-flash-v1.2) para ejecutarse en la NPU AMD XDNA 2 de los procesadores Ryzen AI bajo Windows x64. El modelo original responde preguntas de elección, sí/no y puntuación sobre texto e imágenes; esta versión redistribuye los grafos ONNX cuantizados en INT4 listos para la NPU, junto con el token embedding en BF16 y el runtime necesario.

La conversión la mantiene el usuario Tomoali y está empaquetada con la librería onnxruntime y Ryzen AI Software 1.9.0. El repositorio ocupa 3,9 GB (frente a los 11,76 GB del instalador completo inicial) porque separa el backbone de lenguaje en INT4 (2,05 GB), el codificador de visión (0,61 GB) y el embedding de tokens BF16 (1,27 GB). Se eliminan los shards del checkpoint original.

Es relevante porque demuestra que un modelo de decisión multimodal de 4B puede ejecutarse íntegramente en NPU consumer (Ryzen AI 7 PRO 350) con latencias por captura de pantalla de entre 3 y 5 segundos, sin GPU dedicada, y con salidas idénticas a las del modelo original en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención completa y Gated DeltaNet (según model card); backbone de lenguaje + codificador de visión |
| Parametros totales | 4B (según descripción del modelo base "4B decision model"); desglose exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens por secuencia (según model card) |
| Tipos de cuantizacion | INT4 (k_quant con 128 pesos por bloque) para el backbone de lenguaje; BF16 para el token embedding |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con LICENSE-AMD para modificaciones de AMD) |
| Formato de pesos | ONNX (grafos NPU) + safetensors (token embedding BF16) |

## Arquitectura y entrenamiento

El modelo base es un modelo de decisión multimodal de 4B parámetros de Perplexity AI. La conversión a NPU mantiene la arquitectura original: un backbone de lenguaje con capas de atención completa y operaciones Gated DeltaNet, más un codificador de visión. En la ejecución sobre Ryzen AI, las ocho capas de atención completa se ejecutan en CPU con atención bidireccional, mientras que las proyecciones, los MLP y las operaciones Gated DeltaNet se ejecutan en la NPU XDNA 2. El codificador de visión reutiliza el grafo de la exportación de AMD de Qwen3.5 4B para Ryzen AI 1.9.0, aplicado a los 297 tensores de pesos de visión del checkpoint de Decider.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO u otros métodos de alineación. La cuantización INT4 usa k_quant con bloques de 128 pesos. El repositorio incluye dos grafos de prefill que comparten un mismo conjunto de pesos y una caché de transacciones de la NPU. El modo "fast prefill" opcional utiliza atención en CPU con tiling y requiere AVX-512F/BW.

## Capacidades

- Responder preguntas de elección múltiple (choice).
- Responder preguntas de sí/no.
- Asignar puntuaciones (score) sobre texto e imágenes.
- Procesamiento multimodal: entrada de texto e imagen conjunta.
- Razonamiento sobre capturas de pantalla y contenido visual.
- Ejecución local en NPU sin GPU dedicada.
- Inferencia con salidas deterministas respecto al modelo original en las pruebas publicadas (logits y probabilidades coincidentes).
- No se documenta soporte de tool calling ni de agentes multi-paso.
- No se documenta modo de razonamiento extendido ni entrada de audio.

## Casos de uso

- Clasificación automática de capturas de pantalla: el modelo responde preguntas de sí/no y elección sobre contenido visual, adecuado para triaje de tickets o verificación de UI en pruebas automatizadas.
- Moderación de contenido con criterios binarios: se formulan preguntas de sí/no sobre texto o imagen y se obtienen probabilidades calibradas, útil para filtros previos a publicación.
- Evaluación de calidad en pipelines de generación: el modelo asigna puntuaciones a respuestas de texto o imágenes generadas, sirviendo como juez ligero en entornos sin GPU.
- Automatización de escritorio en Windows: al ejecutarse en la NPU del propio portátil, permite evaluar el estado de la pantalla sin consumir GPU ni enviar datos a la nube.
- Control de acceso o verificación visual local: preguntas binarias sobre imágenes capturadas (por ejemplo, presencia de un objeto o persona) con procesamiento íntegramente local.
- Sistemas de decisión de bajo consumo en portátiles Ryzen AI: útil en escenarios de campo o sin conexión donde no hay GPU disponible y se requiere privacidad de datos.
- Enrutamiento y desambiguación en asistentes: elegir entre opciones predefinidas según contexto textual o visual antes de delegar en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones internas del autor sobre el hardware de referencia (Ryzen AI 7 PRO 350, 32 GB de RAM):

| Metrica | Resultado |
|---|---|
| Acierto en 1.105 preguntas puntuadas (100 capturas, 1.200 preguntas totales) | 1.058 correctas (95,7 %) |
| Coincidencia de logits entre dos implementaciones de atención en CPU | 1.200/1.200 preguntas |
| Tiempo mediano por captura (atención en CPU con tiling vs. original) | 4,59 s vs. 4,91 s |
| Fast prefill a 1280×800 (12 preguntas/captura) | 3,350 s → 3,120 s mediana |
| Fast prefill a 1920×1080 (12 preguntas/captura) | 6,039 s → 5,458 s mediana |
| Coincidencia de respuestas/logits/probabilidades con fast prefill | 612 comparaciones |
| Comparación v0.3.0 (84 preguntas) frente a versión anterior | Todas las respuestas, logits y probabilidades coincidentes |

## Requisitos de hardware

- NPU AMD XDNA 2 (procesadores Ryzen AI serie 300, p. ej. Ryzen AI 7 PRO 350), bajo Windows x64.
- Ryzen AI Software 1.9.0 y driver de NPU correspondiente.
- 32 GB de RAM en el equipo de referencia; requisito mínimo exacto no disponible.
- Almacenamiento: 3,96 GB de archivos de modelo en la instalación compacta v0.3.0 (frente a 11,76 GB en la instalación completa).
- No requiere GPU dedicada ni compilación C++ local.
- Despliegue mediante scripts `setup.ps1` y `serve.ps1` en PowerShell, o mediante Python (`fast_prefill=True`) y ejemplos HTTP incluidos en el ZIP de GitHub.
- El fast prefill requiere soporte AVX-512F/BW en CPU.
- Latencia medida: 3,12 s mediana por captura a 1280×800 y 5,46 s a 1920×1080 con fast prefill; 4,59 s sin fast prefill por captura.
- Throughput concreto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Plataforma |
|---|---|---|---|---|---|
| pplx-decider-flash-v1.2-ryzen-ai-npu | 4B | 4.096 tokens | Texto + imagen | Apache 2.0 | NPU Ryzen AI (XDNA 2), Windows x64 |
| perplexity-ai/pplx-decider-flash-v1.2 (original) | 4B | No disponible en esta ficha | Texto + imagen | No disponible en esta ficha | GPU/CPU genérica (formato checkpoint original) |
| amd/Qwen3.5_4B_rai_1.9.0_npu | 4B | No disponible | Texto (el grafo de visión se reutiliza en esta conversión) | No disponible en esta ficha | NPU Ryzen AI 1.9.0 |

No se dispone de más datos de benchmarks para comparar el rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Conversión no oficial: no cuenta con soporte de Perplexity AI; el mantenimiento depende del autor.
- La fusión parcial está marcada como experimental y desactivada por defecto: cambiar la longitud de secuencia puede alterar las salidas; se recomienda usar el grafo estándar.
- El modo fast prefill puede ser un 2,5 % más lento en pruebas con proceso separado a 1280×800; sus ventajas no son universales.
- El contexto está limitado a 4.096 tokens por secuencia.
- Idiomas soportados no documentados.
- El límite de área de imagen por defecto es 1.638.400 píxeles; imágenes más grandes pueden verse recortadas o redimensionadas.
- Requiere Ryzen AI Software 1.9.0 y driver de NPU concretos; versiones distintas pueden fallar.
- Solo Windows x64; no se documenta soporte en Linux.
- Riesgo de alucinación y sesgos no cuantificados en la información disponible.
- La licencia Apache 2.0 aplica a los archivos del modelo, pero el uso del grafo de visión derivado de AMD está sujeto a LICENSE-AMD y el uso de Ryzen AI Software a sus propios términos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Repositorio GitHub del runtime y scripts: https://github.com/tomhda/pplx-decider-flash-v1.2-ryzen-ai-npu
- Release v0.3.0 (instalación compacta): https://github.com/tomhda/pplx-decider-flash-v1.2-ryzen-ai-npu/releases/tag/v0.3.0
- Release v0.2.0 (fast prefill): https://github.com/tomhda/pplx-decider-flash-v1.2-ryzen-ai-npu/releases/tag/v0.2.0
- Instrucciones de actualización v0.3.0: https://github.com/tomhda/pplx-decider-flash-v1.2-ryzen-ai-npu/blob/v0.3.0/README.md#upgrading-an-existing-install
- Timings fast prefill v0.2.0: https://github.com/tomhda/pplx-decider-flash-v1.2-ryzen-ai-npu/blob/v0.2.0/README.md#fast-prefill
- Configuración de ejemplo: https://github.com/tomhda/pplx-decider-flash-v1.2-ryzen-ai-npu/blob/v0.3.0/configs/example.json
- Exportación de referencia de AMD (Qwen3.5 4B NPU): https://huggingface.co/amd/Qwen3.5_4B_rai_1.9.0_npu
- Licencia Apache 2.0: https://huggingface.co/Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu/blob/main/LICENSE
- Aviso y atribución: https://huggingface.co/Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu/blob/main/NOTICE
- Licencia de modificaciones de AMD: https://huggingface.co/Tomoali/pplx-decider-flash-v1.2-ryzen-ai-npu/blob/main/LICENSE-AMD
