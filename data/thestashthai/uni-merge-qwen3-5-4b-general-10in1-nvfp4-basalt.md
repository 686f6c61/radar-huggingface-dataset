# thestashthai/Uni-Merge-Qwen3.5-4B-General-10in1-NVFP4-Basalt

## Resumen
Uni-Merge-Qwen3.5-4B-General-10in1-NVFP4-Basalt es un empaquetado cuantizado en NVFP4 y convertido al formato `.basalt` v2 del modelo de fusión `inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1`, construido sobre `Qwen/Qwen3.5-4B`. Lo publica el usuario `thestashthai` como un único contenedor de 5,332 GiB pensado para inferencia nativa en GPUs NVIDIA Blackwell (SM120) con el motor Basalt, sin entrenamiento adicional ni modificaciones del motor.

El modelo combina diez especialistas (cinco LLM y cinco multimodales) mediante una fusión CADS-Flow sin entrenamiento: cubre generación de código 3D, razonamiento matemático, salida estructurada, uso de herramientas, OCR de documentos, extracción de información, grounding de interfaces gráficas y razonamiento espacial. Incluye torre de visión sin cuantizar, cabeza `F8_E4M3`, drafter nativo `MTP` de una capa y el drafter de bloques `DFlash2` para decodificación especulativa.

Su relevancia es práctica: ofrece un paquete listo para desplegar en un solo archivo con contexto declarado de 262.144 tokens y aceleración especulativa integrada, aunque arrastra restricciones de licencia derivadas de uno de los especialistas fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen35`, 32 capas, `embedding_length=2560`, `feed_forward_length=9216`, con torre de visión, `MTP` nativo y drafter `DFlash2` |
| Parametros totales | 4B (denominación del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 `compressed-tensors` W4A16, grupo 16; 200 matrices cuantizadas y 538 tensores sin cuantizar; cabeza `F8_E4M3` |
| Idiomas soportados | No disponible |
| Licencia | `other` (restricciones OpenRAIL-M heredadas de `OCRia-1`; resto de componentes Apache 2.0) |
| Formato de pesos | `.basalt` v2 (`BASALTMF`), archivo único de 5.332 GiB, 9 secciones |

## Arquitectura y entrenamiento
El modelo base es `Qwen/Qwen3.5-4B`, un transformer de 32 capas con dimensión de modelo 2560 y dimensión de feed-forward 9216. Sobre él, `inclusionAI` aplica una fusión CADS-Flow de 10 especialistas sin entrenamiento adicional (paper arXiv:2612.38977), mezclando cinco modelos de lenguaje (3D-Coder, Qwen3.8-4B-Distill, h2o-lightning-4b, NeoHorse-1-4B y OCC-4B) y cinco multimodales (OCRia-1, LightOnOCR-3-4B, NuExtract3, WePocketModel1.0-4B y ZoomGain-4B).

Este repositorio no realiza entrenamiento ni ajuste fino: aplica cuantización NVFP4 W4A16 por grupos de 16 con `compressed-tensors` y empaqueta todo en `.basalt` v2. Añade decodificación especulativa mediante un drafter de bloques `DFlash2` de 6 capas `sliding_attention` (`block_size=8`, `target_layer_ids=[1,5,9,13,17,21,25,29]`) junto a un drafter `MTP` nativo de una capa. La torre de visión se mantiene sin cuantizar.

## Capacidades
- Generación de texto y razonamiento general.
- Razonamiento matemático y código, incluyendo código 3D.
- Modalidad imagen-texto a texto: entrada de imágenes con torre de visión dedicada.
- OCR de documentos y extracción estructurada de información.
- Grounding de interfaces gráficas (GUI grounding).
- Razonamiento espacial sobre imágenes.
- Salida estructurada en formatos como JSON.
- Uso de herramientas y llamadas a funciones (según el especialista NeoHorse-1-4B incluido en la fusión).
- Decodificación especulativa integrada (`DFlash2` y `MTP`) para reducir latencia en Blackwell.
- Modo de razonamiento extendido: no confirmado en la información disponible (el modelo base Qwen3.5 lo contempla, pero la model card no lo detalla).

## Casos de uso
- Digitalización de documentos y facturas: el modelo puede recibir imágenes escaneadas y devolver texto o campos estructurados, gracias a la combinación de capacidades OCR y extracción de los especialistas fusionados.
- Automatización de flujos con interfaces gráficas: el grounding de GUI permite localizar elementos en capturas de pantalla para agentes de escritorio o RPA.
- Asistencia en código en producción: el componente de código 3D y el de tool use permiten integrarlo en pipelines de desarrollo, revisión y generación de código con llamadas a herramientas.
- Análisis de documentación técnica con contexto largo: sus 262.144 tokens de ventana permiten procesar manuales o repositorios completos en una sola pasada.
- Agentes multimodales con razonamiento espacial: tareas como interpretar planos, diagramas o layouts donde se requiere relacionar objetos y posiciones.
- Salida estructurada para integración de APIs: el especialista de structured output puede forzar respuestas JSON para validación automática en backend.
- Investigación en fusión de modelos: sirve como referencia reproducible de una fusión 10-en-1 cuantizada para comparar con el checkpoint sin cuantizar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo pesa 5.332 GiB en NVFP4 W4A16; con la torre de visión y los drafters, el uso esperado ronda los 6-8 GiB, aunque la cifra exacta no está publicada.
- GPU recomendadas: NVIDIA Blackwell (SM120) para soporte nativo de NVFP4 y del motor Basalt; GPUs anteriores no están soportadas de forma nativa según el autor.
- ¿Cabe en consumer GPU? Sí en principio, en tarjetas Blackwell con 12 GiB o más (por ejemplo, RTX 5070 Ti o superiores), aunque la compatibilidad exacta no está documentada.
- Opciones de despliegue: motor Basalt `v0.10.0+` (`.basalt` v2, MIT). No se indica soporte de llama.cpp, vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; se espera mejora con la decodificación especulativa (`DFlash2` + `MTP`), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-General-10in1-NVFP4-Basalt (este) | 4B | 262.144 | NVFP4 W4A16 / `.basalt` v2 | `other` | Empaquetado `.basalt` con drafters; solo motor Basalt |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | No disponible | safetensors (sin cuantizar) | `other` | Fusión original sin cuantizar; formato estándar |
| thestashthai/Uni-Merge-Qwen3.5-2B-General-10in1-NVFP4-Basalt | 2B | No disponible | NVFP4 / `.basalt` v2 | Sin restricciones de `OCRia-1` (según el autor) | Variante más pequeña y permisiva |
| Qwen/Qwen3.5-4B | 4B | No disponible | safetensors | Apache 2.0 | Base sin fusión ni capacidades OCR específicas |

## Limitaciones y advertencias
- Licencia no permisiva: hereda la `ocria-1-license` de `llamaindex/OCRia-1`, que restringe el uso comercial en organizaciones con más de 2 M USD de ingresos o financiación y prohíbe servicios competidores.
- `inclusionAI/ZoomGain-4B` no publica un tag de licencia explícito upstream.
- Uso reducido en el ecosistema: el repositorio no tiene descargas ni likes en el momento de la consulta, y se ha creado muy recientemente.
- Dependencia fuerte del motor Basalt: el formato `.basalt` v2 no es estándar y no se documenta compatibilidad con otros runners.
- Restricción de hardware: la cuantización NVFP4 y el motor están orientados a NVIDIA Blackwell (SM120); en otras arquitecturas no hay soporte nativo indicado.
- Riesgo de alucinación y sesgos: no hay evaluación publicada de los especialistas fusionados ni del modelo resultante.
- Idiomas soportados no declarados, por lo que no se garantiza cobertura multilingüe.
- Al ser una fusión de diez especialistas sin entrenamiento, el rendimiento por dominio puede degradarse respecto a cada especialista original.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/thestashthai/Uni-Merge-Qwen3.5-4B-General-10in1-NVFP4-Basalt
- Modelo base de fusión: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Drafter DFlash2: https://huggingface.co/SpaceB-Lab/Qwen3.5-4B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Paper de la fusión: https://arxiv.org/abs/2612.38977
- Variante 2B: https://huggingface.co/thestashthai/Uni-Merge-Qwen3.5-2B-General-10in1-NVFP4-Basalt
- Especialistas fusionados:
  - https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
  - https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
  - https://huggingface.co/h2oai/h2o-lightning-4b
  - https://huggingface.co/TokenRhythm/NeoHorse-1-4B
  - https://huggingface.co/occ-ai/OCC-4B
  - https://huggingface.co/llamaindex/OCRia-1
  - https://huggingface.co/lightonai/LightOnOCR-3-4B
  - https://huggingface.co/numind/NuExtract3
  - https://huggingface.co/tencent/WePocketModel1.0-4B
  - https://huggingface.co/inclusionAI/ZoomGain-4B
