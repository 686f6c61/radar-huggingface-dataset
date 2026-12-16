# Xylolabs/deit-base-distilled-patch16-224-QC

## Resumen

`Xylolabs/deit-base-distilled-patch16-224-QC` es una compilación cuantizada del modelo de clasificación de imágenes `facebook/deit-base-distilled-patch16-224` (Data-efficient image Transformer, DeiT), empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El autor, Xylolabs, publica el modelo como build estático W8A16 (pesos en 8 bits, activaciones en 16 bits) orientado a inferencia en el borde sobre hardware Qualcomm con entrada fija de 1x3x224x224 píxeles y clasificación sobre las 1.000 clases de ImageNet-1K.

El modelo resuelve el problema de desplegar un transformer de visión en aceleradores NPU de bajo consumo (Hexagon HTP v68) con un formato listo para `onnxruntime-qnn`, evitando la conversión manual de pesos y la compilación de grafos. Su relevancia radica en que ofrece un artefacto reproducible y medible (16,53 FPS y 60,511 ms de latencia mediana en un QCS6490 DragonWing) con una licencia permisiva Apache-2.0 heredada del modelo original.

La arquitectura subyacente es un Vision Transformer con destilación (DeiT-base, patch de 16x16, 224x224), sin parámetros activos tipo MoE. La ficha se centra en el artefacto cuantizado publicado, no en el modelo base de Facebook.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-base distilled, patch 16x16, 224x224) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estatico |
| Idiomas soportados | No disponible (tarea de vision, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (contexto QNN compilado para Hexagon HTP v68) |
| Tamano del repositorio | 0,1 GB |
| Tamano del binario | 130,05 MB |
| Libreria | onnxruntime (runtime onnxruntime-qnn) |
| Pipeline | image-classification |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68) |

## Arquitectura y entrenamiento

El modelo base es DeiT-base distilled, un Vision Transformer que divide la imagen de 224x224 en parches de 16x16 (196 tokens) y los procesa con atención multi-cabeza. La variante "distilled" añade un token de destilación que aprende de un teacher CNN (RegNet) durante el entrenamiento, lo que permite alcanzar precisión competitiva con menos datos y sin preentrenamiento masivo en datos etiquetados externos. El modelo original se entrenó sobre ImageNet-1K para clasificación en 1.000 clases.

Sobre ese modelo, Xylolabs aplica una cuantización W8A16 y compila el grafo a un contexto QNN estático para la NPU Hexagon HTP v68, en modo `burst`. El artefacto incluye un fichero de evaluación (`eval.npz`) y un script de inferencia (`run_edge_vision_qc.py`). No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF/DPO (no aplica a un modelo de clasificación).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecución en modo `burst` sobre hardware QCS6490 DragonWing.
- Build estático W8A16 con fidelidad medida de 0,997956 de similitud coseno frente al modelo FP32.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de visión).
- No dispone de modo thinking, visión adicional, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo se ejecuta en la NPU Hexagon de un QCS6490 con 60,511 ms de latencia mediana, adecuado para cámaras industriales o IoT que necesitan etiquetar escenas localmente sin nube.
- Control de calidad en líneas de fabricación: con 16,53 FPS en el QCS6490, permite inspeccionar piezas en tiempo real y descartar defectos por clase ImageNet.
- Sistemas de vigilancia con presupuesto energético: al delegar la inferencia en la NPU y no en la CPU, reduce el consumo en cámaras con batería o alimentación limitada.
- Clasificación previa en pipelines de visión: usar el modelo como filtro rápido de primer nivel antes de modelos más pesados (detección, segmentación) en un dispositivo empotrado.
- Prototipado de aplicaciones de visión en Qualcomm: el artefacto incluye script de inferencia y fichero de evaluación, lo que facilita validar el despliegue antes de integrar en producto.
- Benchmarking de cuantización W8A16: el binario y la métrica de similitud coseno (0,997956) sirven para comparar pérdida de precisión frente a FP32 en el mismo hardware.
- Educación e investigación en edge AI: ejemplo reproducible de compilación QNN de un transformer de visión, con comandos de descarga y ejecución documentados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al hardware QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 130,05 MB | 16,53 FPS | 60,511 ms | 0,997956 |

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet-1K) en la información disponible. El autor remite a `BENCHMARKS.md` para el desglose completo de precisión, que no está incluido en los datos proporcionados.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing). No está pensado para GPU convencional.
- VRAM/RAM estimada: el binario pesa 130,05 MB; el consumo de memoria en NPU no está detallado en la información disponible.
- GPU recomendadas: no aplica; el artefacto está compilado para Hexagon, no para CUDA/ROCm.
- Cabe en hardware de borde Qualcomm con HTP v68; no se indica compatibilidad con otras generaciones de HTP.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con descarga vía `huggingface-hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de visión).
- Latencia y throughput medidos: 60,511 ms de latencia mediana y 16,53 FPS en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/deit-base-distilled-patch16-224-QC | No disponible | 1x3x224x224 | 16,53 FPS, 60,511 ms (QCS6490, W8A16) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| facebook/deit-base-distilled-patch16-224 | No disponible en la informacion | 1x3x224x224 | No disponible | Apache-2.0 | Hugging Face (modelo base) |
| Otras variantes DeiT cuantizadas para edge | No disponible | 1x3x224x224 | No disponible | Variable | No disponible |

La comparativa se limita al modelo base de Facebook y a variantes genéricas; no se dispone de datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está compilado específicamente para Hexagon HTP v68; no es portable a otras NPU o GPU sin recompilación.
- La entrada es fija (1x3x224x224); no admite resoluciones variables ni lotes dinámicos en este build estático.
- Solo clasifica en las 1.000 clases de ImageNet-1K; no es un modelo generativo ni de propósito general.
- La cuantización W8A16 introduce una pérdida de fidelidad frente a FP32 (coseno 0,997956), que puede afectar a clases poco representadas.
- No se publican métricas de precisión top-1/top-5 en la información disponible, por lo que no se puede evaluar el impacto real de la cuantización en exactitud.
- Sesgos conocidos: hereda los sesgos del dataset ImageNet-1K del modelo base; no se detallan análisis de sesgo en la información proporcionada.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas confiadas en imágenes fuera de distribución.
- Licencia Apache-2.0 permisiva para uso comercial, con obligación de conservar avisos y NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto comunitario sin afiliación con Qualcomm (marcas Qualcomm, Dragonwing y Hexagon citadas como trademarks).
- No se documenta soporte multilingüe ni de texto; cualquier uso fuera de clasificación de imágenes no está respaldado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/deit-base-distilled-patch16-224-QC
- Modelo base: https://huggingface.co/facebook/deit-base-distilled-patch16-224/tree/a0fc9b37fdb6
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, no incluido en los datos)
- Licencia y NOTICE: NOTICE (referenciado en la model card, no incluido en los datos)
