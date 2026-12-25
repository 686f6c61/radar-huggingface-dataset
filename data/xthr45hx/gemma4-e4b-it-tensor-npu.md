# xThr45hx/Gemma4-E4B-IT-Tensor-NPU

## Resumen

Gemma4-E4B-IT-Tensor-NPU es una versión cuantizada y reempaquetada de `google/gemma-4-E4B-it`, precompilada (AOT) para ejecutarse sobre la NPU Google Tensor Edge TPU de los smartphones Pixel en sus generaciones G3 a G6. Lo publica el usuario `xThr45hx` como build comunitario, sin afiliación ni respaldo oficial de Google, y lo distribuye en forma de paquetes `.litertlm` compatibles con LiteRT-LM 0.20 o superior y con la aplicación Google AI Edge Gallery (APK Tensor). El objetivo es llevar un modelo multimodal de 4B efectivos a inferencia 100 % en dispositivo sin root.

La propuesta técnica combina pesos GPTQ de 4 bits con rotación Hadamard y bloques de 128 (formato w4a16, activaciones en float de 16 bits), caché KV en int8 y un drafter MTP de 4 capas para decodificación especulativa, todo ello ejecutado en la NPU. La ventana de contexto se limita a 4096 tokens, y el reparto de aceleradores es mixto: decoder y drafter en NPU, embeddings y tablas PLE en CPU (2 bits, memory-mapped), encoder de visión en GPU (OpenCL/GL) o CPU, y encoder de audio en CPU.

Es relevante porque demuestra que un modelo de 4B parámetros efectivos con visión, audio y decodificación especulativa cabe en unos 3,8 GB y se ejecuta en hardware de consumo integrado en un teléfono, con variantes verificadas en Pixel 9 Pro XL y Pixel 11 Pro XL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decoder de 42 capas) con drafter MTP de 4 capas, encoder de visión, encoder de audio y tablas PLE |
| Parámetros totales | no disponible (modelo base E4B; no se indica el recuento total explícito) |
| Parámetros activos | no disponible (no se indica si es MoE; E4B denota 4B efectivos) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | Pesos 4 bits GPTQ con rotación Hadamard (block=128), activaciones float 16 bits (w4a16); caché KV int8 (rotada en G5/G6); drafter con capas w8 y cabeza w4; embeddings y PLE en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM ≥ 0.20); pesos base cuantizados GPTQ |
| Librería | litert-lm / litertlm |
| Pipeline | image-text-to-text |
| Tamaño por variante | G6: 3,85 GB; G5: 3,81 GB; G4: 3,82 GB; G3: pendiente de compilar |
| SoC soportados | Tensor G3, G4, G5 y G6 (Pixel 8 a Pixel 11) |
| Tamaño del repositorio | 11,5 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización y reempaquetado del base `google/gemma-4-E4B-it`. El decoder consta de 42 capas con ventana de 4096 tokens y se despliega en la NPU con pesos w4a16 (int4 con bloques de 128 y rotación Hadamard) y caché KV int8; en G5 y G6 la caché KV también va rotada. El drafter de decodificación especulativa MTP tiene 4 capas, con pesos w8 en las capas y w4 en la cabeza, y se ejecuta en la NPU verificando de forma greedy con el modelo principal. Los embeddings y las tablas Per-Layer Embeddings (PLE) se mantienen en CPU con cuantización de 2 bits procedente del bundle oficial E4B de Google, cargadas por memory-mapped. El encoder de visión corre en GPU vía OpenCL/GL o en CPU, y el encoder de audio en CPU, ambos tomados de las secciones multimodales oficiales del E4B.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset) ni si hubo fases de RLHF o DPO. Las innovaciones destacadas de esta build son la compilación AOT por generación de chip (G3/G4 comparten programas de TPU; G5 usa prefill de 8 tokens y G6 de 16, con programas dual-cluster incompatibles con G3/G4) y la combinación de cuantización w4a16 con decodificación especulativa en NPU.

## Capacidades

- Generación de texto y conversación multi-turno (chat) en el dispositivo.
- Comprensión de imagen (entrada image-text-to-text) mediante encoder de visión.
- Procesamiento de audio mediante encoder de audio en CPU.
- Decodificación especulativa con drafter MTP de 4 capas para acelerar la generación.
- Razonamiento y generación de código: no disponible de forma explícita en la información proporcionada, aunque el pipeline es text-generation.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Asistentes conversacionales locales en Pixel: la ventana de 4096 tokens permite mantener conversaciones multi-turno razonables sin salir del dispositivo; la ejecución en NPU sin root facilita su integración en apps mediante Edge Gallery o LiteRT-LM.
- Descripción y accesibilidad de imágenes: el encoder de visión (GPU/CPU) permite generar descripciones de fotos capturadas en el teléfono, útil para lectores de pantalla o etiquetado automático de galería.
- Transcripción y respuesta a audio: el encoder de audio en CPU permite procesar notas de voz o grabaciones breves y responder sobre ellas, sin enviar datos a la nube.
- Chat offline en dispositivos Pixel: al no requerir red ni root, sirve para escenarios sin cobertura o con requisitos de privacidad estrictos (viajes, entornos corporativos).
- Inferencia acelerada en NPU con decodificación especulativa: el drafter MTP reduce el número de pasos de decodificación, adecuado para apps que necesitan respuestas interactivas en tiempo real.
- Evaluación de hardware Edge TPU en distintas generaciones: los bundles G4/G6 verificados y el G5 pendiente de prueba permiten comparar rendimiento (tokens/s con y sin drafter) entre Pixel 9, 10 y 11.
- Prototipado con LiteRT-LM: al ser bundles `.litertlm` estándar, se pueden integrar en pipelines de la librería litert-lm para experimentar con cuantización w4a16 y caché KV int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo ronda 3,8 GB por variante (G4: 3,82 GB; G5: 3,81 GB; G6: 3,85 GB); requiere además memoria para caché KV int8 y secciones multimodales.
- GPU recomendadas: no aplica como acelerador principal; la ejecución es en NPU Google Tensor G3-G6. El encoder de visión puede usar GPU OpenCL/GL del dispositivo.
- Compatibilidad con GPU de consumo: no aplica; el destino son smartphones Pixel (8, 9, 10, 11), no GPUs de escritorio.
- Opciones de despliegue: LiteRT-LM ≥ 0.20, Google AI Edge Gallery (APK Tensor G5/G6), app Box o ejemplo TPU de Google. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.litertlm`.
- Latencia y throughput: no se publican tokens/s específicos para este modelo; sí se citan cifras de otros modelos del runtime (p. ej., LFM2.5-8B-A1B a ~31 tok/s en G6 y ~10-12 tok/s sostenidos en G4) que no corresponden a Gemma4-E4B.
- Requisito crítico: la app debe incluir `libLiteRtDispatch_GoogleTensor.so`. En Pixel 9 (G4) y Pixel 8 (G3) la Edge Gallery de Play Store no lo incluye, por lo que hay que instalar el APK Tensor desde GitHub Releases.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Plataforma | Licencia | Estado |
|---|---|---|---|---|---|---|
| Gemma4-E4B-IT-Tensor-NPU | E4B (total no disponible) | 4096 | w4a16 GPTQ + KV int8 + drafter MTP | NPU Google Tensor G3-G6 | apache-2.0 | G4/G6 verificados; G5 sin probar; G3 pendiente |
| `google/gemma-4-E4B-it` (base) | E4B | no disponible | original | General / LiteRT-LM | apache-2.0 | Oficial de Google |
| LFM2.5-8B-A1B | 8B (A1B activos) | hasta 128k (en runtime alternativo) | no disponible | NPU Tensor vía runtime de terceros | no disponible | Citado por el mismo autor en su runtime |
| Bonsai-27B | 27B | no disponible | ~1,2 bits/weight | NPU Tensor G6 | no disponible | Citado por el autor |

La comparativa con alternativas equivalentes de 4B en NPU no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una build comunitaria de `@xThr45hx`, no una release oficial de Google; no está afiliada ni respaldada por Google.
- La variante G5 (Pixel 10) no se ha ejecutado en un Pixel 10; solo está compilada con los mismos pesos verificados.
- La variante G3 (Pixel 8) no está construida todavía (solo compilados los programas).
- Contexto limitado a 4096 tokens, insuficiente para tareas de contexto largo (documentos extensos, agentes con memoria amplia).
- Requiere una app con `libLiteRtDispatch_GoogleTensor.so`; la Edge Gallery de Play Store no lo incluye en G3/G4.
- Los programas dual-cluster de G5/G6 no son compatibles con G3/G4; hay que usar el build correspondiente al chip.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Riesgo de alucinación propio de un modelo de 4B efectivos: no se publican benchmarks que permitan acotarlo.
- Restricciones de licencia: apache-2.0 en este repositorio, aunque conviene verificar las condiciones del modelo base y de los componentes multimodales de Google.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos agénticos sin validación previa.
- Los embeddings/PLE en 2 bits y el drafter en w8/w4 pueden introducir degradación de calidad frente al modelo base en tareas sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xThr45hx/Gemma4-E4B-IT-Tensor-NPU
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Runtime pixel-tensor-npu (GitHub): https://github.com/xThr45hx-npu/pixel-tensor-npu
- Issues del runtime: https://github.com/xThr45hx-npu/pixel-tensor-npu/issues
- Google AI Edge Gallery (releases con APK Tensor): https://github.com/google-ai-edge/gallery/releases
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
