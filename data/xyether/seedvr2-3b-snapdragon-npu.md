# XYETHER/SeedVR2-3B-Snapdragon-NPU

## Resumen

SeedVR2-3B-Snapdragon-NPU es una conversión de despliegue del modelo de restauración de imágenes SeedVR2-3B de ByteDance, publicada por el usuario XYETHER. No se trata de un modelo entrenado desde cero, sino de una exportación a ONNX del transformer original, dividida en 32 grafos estáticos de 256 tokens y cuantizada con pesos mixtos W4/W8 por grupos y activaciones A16. El VAE de imagen emplea W8A16. El objetivo es ejecutar la restauración de imágenes en la NPU Hexagon de SoCs Snapdragon, un escenario donde el modelo original en PyTorch no es viable.

La relevancia de esta ficha es doble: por un lado documenta una técnica concreta de portado de un modelo de difusión de restauración a aceleradores móviles Qualcomm; por otro, deja claro que el paquete publicado son solo los grafos ONNX corregidos, sin contextos QNN precompilados ni runtime propietario, por lo que no es un artefacto listo para usar. El autor lo etiqueta explícitamente como experimental y no oficial.

El modelo base SeedVR2-3B es un restaurador de imágenes y vídeo de ByteDance con arquitectura transformer de difusión, 3B parámetros y licencia Apache-2.0. Esta conversión conserva esa licencia, pero limita su alcance a inferencia de una sola imagen mediante mosaicos (tiles) de 256 tokens, no a vídeo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (SeedVR2) exportado a 32 grafos ONNX estáticos de 256 tokens; VAE de imagen separado |
| Parametros totales | 3B (modelo base SeedVR2-3B); no se detalla el desglose por componente en la conversión |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de vídeo/imagen y 58 tokens de texto (formas estáticas); dimensión oculta 2560 |
| Tipos de cuantizacion | Transformer: W4/W8 mixto por grupos con activaciones A16; VAE: W8A16; decoder opcional W8A16 con GroupNormalization |
| Idiomas soportados | no disponible (modelo de imagen; el texto de condicionamiento usa 58 tokens fijos) |
| Licencia | Apache-2.0 (el runtime o SDK de Qualcomm tiene términos propios) |
| Formato de pesos | ONNX (opset 21 en el decoder opcional), con operadores de cuantización del dominio Microsoft y SimplifiedLayerNormalization de ONNX Runtime |

## Arquitectura y entrenamiento

La conversión no entrena nada: parte del checkpoint transformer de SeedVR2-3B (hash `98669fd2c06df5eca88baf68cd5c478775c8e61fc110e598c52b350145ea2660`, coincidente con Comfy-Org SeedVR2) y del VAE (hash `20678548f420d98d26f11442d3528f8b8c94e57ee046ef93dbb7633da8612ca1`). El transformer se exporta y se parte en 32 bloques ONNX en orden de ejecución, cada uno con forma estática de 256 tokens y 2560 dimensiones ocultas. La normalización RMS se reescribió con el operador SimplifiedLayerNormalization de ONNX Runtime para evitar la inestabilidad observada tras la cuantización. La cabeza y la cola incluyen condicionamiento fijo y los componentes de inferencia de un solo paso.

La cuantización es mixta: pesos W4/W8 agrupados en el transformer con activaciones A16, y W8A16 en el VAE. El decoder opcional `decoder_256_w8a16_groupnorm.onnx` sustituye 30 secuencias de normalización descompuestas por GroupNormalization de ONNX, preservando las escalas de cuantización de frontera; elimina redondeos intermedios, por lo que la salida no es idéntica bit a bit al decoder original. El grafo usa opset 21 y operadores de cuantización del dominio Microsoft, con SHA-256 `fa55e9f0f3bba65566caf72279eb550f2c507e5622e9befa4be3ba3dd6474359` y 52.830.295 bytes.

## Capacidades

- Restauración de imágenes: reconstrucción de detalle, reducción de ruido y mejora de resolución sobre una sola imagen de entrada.
- Inferencia por mosaicos: el pipeline procesa tiles de 256 tokens, lo que permite cubrir salidas de hasta 1992 × 2560 en el dispositivo probado.
- Condicionamiento de texto fijo: 58 tokens de texto integrados en los grafos de cabeza y cola.
- Ejecución en NPU Hexagon mediante el execution provider QNN de ONNX Runtime, con fallback a CPU desactivado en los grafos del acelerador.
- Decoder alternativo más rápido para Snapdragon 8 Gen 3 (HTP v75), con GroupNormalization.
- No soporta vídeo general: es una conversión de inferencia de imagen única, no un export del modelo de vídeo.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Restauración de fotografía en móvil: integrado en una app Android con pipeline propio, el modelo restaura retratos y fotos de usuario en la NPU sin enviar la imagen a la nube, lo que reduce latencia de red y preserva privacidad.
- Mejora de imágenes escaneadas: digitalización de documentos y fotos antiguas con reconstrucción de detalle, usando los tiles de 256 tokens para cubrir resoluciones altas.
- Preprocesado para pipelines de visión: restaurar imágenes antes de pasarlas a un modelo de OCR o de clasificación, aprovechando que la salida alcanza 1992 × 2560.
- Prototipado de despliegue en aceleradores Qualcomm: servir como referencia de cómo partir y cuantizar un transformer de difusión para HTP, útil para equipos que porten otros modelos.
- Evaluación de cuantización W4/W8 en NPU: comparar la calidad del decoder baseline frente al decoder con GroupNormalization (PSNR de 55,7 dB entre ejecuciones y 61,4–63,0 dB en tiles del decoder) para decidir compromisos de velocidad y fidelidad.
- Investigación sobre artefactos de cuantización: el repositorio documenta inestabilidad en la normalización RMS y su mitigación con SimplifiedLayerNormalization, un caso práctico para quien depure conversiones ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones puntuales del autor:

| Medicion | Dispositivo | Resultado |
|---|---|---|
| Retrato completo 1992 × 2560, decoder baseline | Snapdragon 8 Gen 2 (SM8550, HTP v73, 8 GB) | 267 s |
| Retrato completo 1992 × 2560, decoder baseline | Snapdragon 8 Gen 3 (SM8650, HTP v75) | 189 s |
| Retrato completo 1992 × 2560, decoder GroupNorm | Snapdragon 8 Gen 3 (SM8650, HTP v75) | 165 s |
| Decoder baseline, 3 tiles latentes | Snapdragon 8 Gen 3 | 464–469 ms por tile |
| Decoder GroupNorm, 3 tiles latentes | Snapdragon 8 Gen 3 | 276–278 ms por tile |
| PSNR entre ejecuciones (189 s vs 165 s) | Snapdragon 8 Gen 3 | 55,7 dB (pico 255, diferencia máxima 4/255) |

El autor advierte que son ejecuciones separadas, no un A/B controlado de extremo a extremo, y que los resultados varían con la imagen, el estado térmico y el runtime.

## Requisitos de hardware

- SoC validado: Snapdragon 8 Gen 2 (SM8550, HTP v73, 8 GB de RAM) con ONNX Runtime 1.29.0, ONNX Runtime QNN EP 2.7.0 y QAIRT 2.51.0.
- Segundo dispositivo probado: un Snapdragon 8 Gen 3 (SM8650, HTP v75) para el decoder opcional.
- Memoria: no se publica una cifra de VRAM o RAM dedicada; el repo ocupa 2,2 GB y la ejecución se probó en un teléfono con 8 GB de RAM.
- Contextos QNN: se usaron contextos precompilados específicos del SoC que no se incluyen en el repositorio; generarlos requiere el tooling de Qualcomm y validación propia.
- No cabe en GPU de consumo mediante este paquete: los grafos dependen de SimplifiedLayerNormalization de ONNX Runtime y del execution provider QNN, no son un ONNX genérico.
- Despliegue: ONNX Runtime con QNN EP en Android; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia: 267 s por retrato de 1992 × 2560 en Gen 2 y 165 s en Gen 3 con el decoder optimizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-3B-Snapdragon-NPU (esta ficha) | 3B | 256 tokens, imagen única | W4/W8 + A16, W8A16 en VAE | Apache-2.0 | ONNX para NPU Snapdragon, sin contextos QNN incluidos |
| ByteDance-Seed/SeedVR2-3B | 3B | vídeo e imagen | pesos originales en precisión completa | Apache-2.0 | Hugging Face, PyTorch |
| Comfy-Org SeedVR2 | 3B | vídeo e imagen | formatos para ComfyUI | Apache-2.0 | Hugging Face, ComfyUI |

La comparación se limita al modelo base y su empaquetado para ComfyUI, ya que no se dispone de datos de otras conversiones móviles equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Conversión experimental y no oficial: el autor no reclama calidad cuantitativa sobre un conjunto representativo de datos.
- No es un modelo ONNX genérico: usa SimplifiedLayerNormalization de ONNX Runtime y requiere runtime y código de soporte compatibles.
- No incluye contextos QNN precompilados ni bibliotecas de runtime de Qualcomm; no se puede copiar en una app estándar para que funcione.
- No incluye pipeline de tiles, script de inferencia ni aplicación lista para usar; los scripts de conversión, cuantización y GroupNormalization tampoco se publican.
- Solo probado en dos teléfonos (SM8550 y SM8650); otros dispositivos y runtimes no están validados.
- Puede producir costuras entre tiles, cambios tonales e invención o alteración de detalle; no todos los detalles generados reflejan la fuente.
- El decoder con GroupNormalization no es bit a bit idéntico al baseline y no se validó en Snapdragon 8 Gen 2.
- No soporta vídeo general pese a que el modelo base sí lo contempla.
- Riesgo de sesgos y alucinación visual inherente al modelo de restauración subyacente; no se documentan evaluaciones de sesgo.
- La licencia Apache-2.0 cubre los grafos, pero cualquier runtime o SDK de Qualcomm usado para ejecutarlos tiene términos separados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XYETHER/SeedVR2-3B-Snapdragon-NPU
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Repositorio GitHub de SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Empaquetado Comfy-Org SeedVR2: https://huggingface.co/Comfy-Org/SeedVR2
