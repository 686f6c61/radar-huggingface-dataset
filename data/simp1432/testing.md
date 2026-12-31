# Simp1432/Testing

## Resumen

`Simp1432/Testing` es un paquete de pruebas publicado en Hugging Face que contiene un LoRA de personaje (Ana de Armas, con la palabra gatillo `Anarmas`) entrenado sobre **DreamLite2-base** y fusionado a escala 1.0 en **DreamLite2-mobile**, un modelo de generación de imágenes texto-a-imagen de tipo difusión orientado a despliegue en dispositivos Android. Lo publica el usuario Simp1432 como material de test personal, con fecha de creación y actualización del 31 de diciembre de 2026 y un tamaño de repositorio de 2,3 GB.

El interés técnico del repositorio no está en el modelo base, sino en el flujo completo que documenta: adaptación LoRA de rango 16 sobre 200 módulos objetivo (los 20 bloques del transformer, incluyendo atención completa y FFN), fusión del adaptador en los pesos móviles y cuantización posterior a 8 bits (`MatMulNBits`) dentro de un contenedor DLPK v1 para Android. El autor reporta que el transformer fusionado mantiene una similitud de identidad medida con InsightFace buffalo_l de 0,591–0,605 de coseno frente al centroide de entrenamiento, y que la versión ONNX cuantizada conserva una coincidencia de coseno de 0,9999 frente al modelo fusionado en PyTorch.

Es relevante ahora como ejemplo reproducible de cómo un LoRA de personaje sobrevive a la compresión a 8 bits en un pipeline móvil, y porque los pesos base de DreamLite2 están bajo CC BY-NC 4.0, lo que restringe el conjunto a uso personal y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (DreamLite2); transformer con 20 bloques, atencion completa y FFN |
| Parametros totales | No disponible para el modelo base; el adaptador LoRA tiene 8,48 M de parametros entrenables (2,14 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no maneja contexto de texto) |
| Tipos de cuantizacion | 8 bits (`MatMulNBits`) en el bundle Android; pesos fusionados en bf16; fp16 durante el entrenamiento |
| Idiomas soportados | No disponible (el prompt texto-a-imagen se documenta en estilo de prompt DreamLite2 T2I) |
| Licencia | No explicitada en los metadatos del repo; la model card indica que los pesos de DreamLite2 son CC BY-NC 4.0 y que el paquete es de prueba personal y no comercial |
| Formato de pesos | safetensors (adapter_model.safetensors, transformer fusionado en bf16), ONNX (`mid.onnx` / `mid.onnx.data`), bundle DLPK v1 `.bin` para Android |

## Arquitectura y entrenamiento

El componente entrenado es un adaptador LoRA de rango 16 y alpha 16 aplicado a 200 matrices objetivo, cubriendo los 20 bloques del transformer, tanto la atención completa como las capas feed-forward. El adaptador se entrenó durante 2000 pasos a 768 px con learning rate 5e-5, weight decay 1e-4, CFG dropout 0,1, batch 1 con acumulación de gradientes 4, en precisión fp16 sobre una NVIDIA T4, con un tiempo aproximado de 65 minutos. El adaptador resultante tiene 8,48 M de parámetros entrenables, el 2,14 % del total de la red.

El conjunto de datos es un dataset curado de 50 imágenes de entrenamiento y 8 de validación, con pies de foto de 12 a 19 palabras en el estilo de prompt T2I de DreamLite2. Tras el entrenamiento, el LoRA se fusionó en DreamLite2-mobile a escala 1.0 (bf16) y los pesos del transformer móvil se sustituyeron dentro del bundle Android `Tommyksjw82/DreamLite2-mobile-android-onnx` v1, reemplazando `mid.onnx` y `mid.onnx.data` por la variante cuantizada a 8 bits con el mismo layout, cabecera DLPK v1 y entradas/salidas. La inferencia móvil se documenta a 4 pasos, sin CFG.

## Capacidades

- Generación de imágenes texto-a-imagen a 768 px durante el entrenamiento, con inferencia móvil documentada a 4 pasos y sin CFG.
- Condicionamiento por palabra gatillo (`Anarmas`) para activar la identidad del personaje entrenado.
- Integración en aplicaciones Android mediante el bundle DLPK v1, byte a byte compatible con el layout original de 19 ficheros.
- Reemplazo del transformer fusionado sobre DreamLite2-mobile para ejecución en Python con `infer_mobile.py`.
- Reproducción del pipeline de fusión mediante `scripts/merge_lora.py` con argumentos de checkpoint, adaptador, salida, escala y dtype.
- Evaluación de identidad con InsightFace buffalo_l (distancia coseno al centroide de entrenamiento).
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal, audio ni texto generativo.

## Casos de uso

- Investigación sobre cuantización de LoRA en móvil: permite medir la deriva de identidad entre el adaptador PEFT en precisión completa, el modelo fusionado en bf16 y el ONNX de 8 bits, con las cifras de coseno que reporta el autor (0,9999 y 1,1–1,9 % de L2 relativa frente al 10–20 % del modelo móvil sin parchear).
- Pruebas de integración en aplicaciones Android: el bundle DLPK v1 mantiene exactamente 19 ficheros, mismo orden y cabecera, de modo que puede colocarse en la ruta que la app espera y renombrarse a `DreamLite2-android-model-v1.bin` sin cambios de código.
- Reproducción de pipelines de ajuste fino LoRA: los scripts `train_lora.py` y `merge_lora.py` junto con el README de entrenamiento permiten replicar el setting completo (rank 16, 200 objetivos, 2000 pasos, 768 px, T4 en ~65 minutos).
- Validación de identidad de personaje con métrica automatizada: el repositorio incluye rejillas de validación con semilla 42 (4 prompts × 6 modelos) y semillas adicionales 123 y 777, lo que sirve para comparar variantes de fusión con un criterio objetivo.
- Estudio de gestión de datasets de personaje: el ZIP incluye 50 imágenes de entrenamiento y 8 de validación con captions de 12–19 palabras, `sources.jsonl` y previsualizaciones, útil para evaluar el formato de caption estilo DreamLite2 T2I.
- Base para auditoría de riesgos en modelos generativos de personas reales: al documentar el trigger y las métricas de similitud facial, el paquete sirve como caso de estudio de detección y mitigación de contenido no consentido.
- Pruebas de cuantización 8-bit con MatMulNBits: el bundle permite verificar que el cambio de identidad inducido por el LoRA sobrevive a la cuantización, lo que interesa a quien despliegue modelos de difusión en hardware móvil con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de evaluación son métricas internas de identidad facial, no benchmarks estándar:

| Metrica | Escala 1.0 (fusionado en móvil) | Referencia |
|---|---|---|
| InsightFace buffalo_l coseno al centroide de entrenamiento (semilla 42, 4 imágenes) | 0,591 | 0,472 validación |
| InsightFace buffalo_l coseno al centroide de entrenamiento (2 semillas extra, 8 imágenes) | 0,605 | 0,470 validación |
| Baselines | aproximado 0 | No disponible |
| Coseno ONNX 8-bit frente a transformer móvil fusionado en PyTorch | 0,9999 | Diferencia L2 relativa 1,1–1,9 % (frente a 10–20 % del móvil sin parchear) |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni equivalentes de generación de imagen (FID, CLIP score, etc.).

## Requisitos de hardware

- Entrenamiento: una NVIDIA T4 fue suficiente para 2000 pasos a 768 px en aproximadamente 65 minutos (batch 1 con grad_accum 4, fp16).
- Inferencia móvil: el bundle está pensado para ejecutarse en Android con el runtime ONNX y pesos cuantizados a 8 bits (`MatMulNBits`); no se especifica VRAM ni RAM necesaria.
- Inferencia en servidor: los pesos fusionados se publican en bf16 y el repo completo ocupa 2,3 GB; el tamaño concreto de los tensores del transformer no está desglosado en la información disponible.
- GPU recomendadas: no disponibles; el único hardware documentado es la T4 usada en entrenamiento.
- Opciones de despliegue: runtime ONNX con el bundle DLPK v1 en Android, y PyTorch mediante `infer_mobile.py` o `merge_lora.py` para reproducir la fusión. No se citan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles; solo se indica que la inferencia móvil documentada usa 4 pasos sin CFG.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación más cercana mencionada en la model card es el propio modelo móvil sin parchear (diferencia L2 relativa de 10–20 % frente al 1,1–1,9 % de la versión parcheada), y el modelo base del que derivan los pesos es `Tommyksjw82/DreamLite2-mobile-android-onnx` v1.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simp1432/Testing (DreamLite2-mobile + LoRA `Anarmas`) | 8,48 M entrenables en el LoRA (2,14 %) | No aplica | Coseno de identidad 0,591–0,605 | CC BY-NC 4.0 en los pesos base; prueba personal | Hugging Face, repo de 2,3 GB |
| DreamLite2-mobile-android-onnx v1 | No disponible | No aplica | Base sin parchear; coseno de identidad aproximado 0 | CC BY-NC 4.0 | Hugging Face |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: los pesos de DreamLite2 son CC BY-NC 4.0, por lo que el paquete no sa admite uso comercial; la propia model card lo etiqueta como prueba personal y no comercial.
- Derechos de imagen: el dataset procede de fuentes web y está protegido por derechos de autor; el autor pide no redistribuirlo fuera de pruebas personales.
- Uso indebido: la model card desaconseja explícitamente el uso para suplantación de identidad o contenido engañoso, algo especialmente sensible al tratarse de una persona real.
- Calidad de la identidad: los valores de coseno reportados (0,591 y 0,605) son moderados y provienen de una evaluación con 4 y 8 imágenes y semillas concretas, no de un benchmark público reproducido por terceros.
- Volumen y trazabilidad: se trata de un repositorio de pruebas con 0 descargas, 0 likes, pipeline no definido y creado y actualizado el mismo día, sin versión estable ni mantenimiento conocido.
- Metadatos incompletos: no consta licencia en los metadatos de Hugging Face, ni idiomas, ni pipeline; la información sobre calidad y despliegue depende íntegramente de la model card del autor.
- El autor menciona que la subida se hizo con una clave de Hugging Face desechable que debe rotarse o revocarse tras las pruebas; no hay garantía de que el repositorio permanezca disponible.
- No se documentan tasas de alucinación, sesgos ni evaluaciones de calidad perceptual (FID, CLIP), por lo que no se puede valorar la fidelidad a los prompts más allá de las rejillas de validación incluidas.
- La fusión documentada aplica escala 1.0; escalas distintas no han sido evaluadas en la información disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/Simp1432/Testing
- Bundle Android de origen: https://huggingface.co/Tommyksjw82/DreamLite2-mobile-android-onnx
- Ruta del adaptador PEFT: `lora/anarmas-step-2000/` dentro del repositorio
- Ruta del transformer fusionado: `merged/DreamLite2-mobile-lora-1.0/transformer/`
- Informe de entrenamiento: `reports/anarmas-training.html`
- Rejillas de validación: `validation/anarmas-validation.zip` y `validation/anarmas-validation-extra.zip`
- Dataset: `dataset/dataset-ana-de-armas.zip`
- Scripts de reproducción: `scripts/train_lora.py`, `scripts/merge_lora.py`
