# tahadhiab/shelf-pulse-ai

## Resumen

ShelfPulse AI es un detector de objetos de tipo YOLO11 Nano especializado en auditoría de estanterías de retail, desarrollado por Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab`). El modelo se distribuye en formato NCNN FP16 y está diseñado para ejecutarse de forma totalmente offline en dispositivos Android `arm64-v8a`, combinando CPU ARM NEON y GPU Vulkan.

Se trata de un detector class-agnostic: no clasifica SKU individuales, sino que detecta y cuenta todos los productos empaquetados visibles en un lineal de tienda. Esta decisión permite contar con un modelo extremadamente ligero (YOLO11 Nano) y compensar la precisión mediante técnicas de tiling (SAHI 2×2 y 3×3 Ultra) y tracking en tiempo real con ByteTrack.

Su relevancia práctica radica en que ofrece un pipeline completo de conteo de inventario en el borde: inferencia a 30,2 FPS sostenidos en un Samsung Note 10, latencias de 15,9 ms en Vulkan a 320×320 y exportación de resultados a PDF bilingüe (árabe/inglés con RTL), JPEG anotado, CSV y JSON, además de integración con ERP mediante webhooks y APIs de InvenTree y ERPNext.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11 Nano (CSPDarknet + C3k2 + SPPF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entradas 320×320 y 640×640) |
| Tipos de cuantizacion | FP16 (NCNN FP16); no disponible si existen otras variantes |
| Idiomas soportados | en, ar (interfaz y exportaciones bilingües) |
| Licencia | Apache-2.0 |
| Formato de pesos | NCNN FP16 exportado mediante PNNX dynamic export |

## Arquitectura y entrenamiento

El modelo base es Ultralytics YOLO11 Nano, con backbone CSPDarknet, bloques C3k2 y SPPF. Se trata de un detector denso class-agnostic entrenado sobre el dataset SKU-110K, pensado para escenas con alta densidad de productos empaquetados en estanterías. La salida es un tensor `[1, 5, N]` con `cx, cy, w, h, conf`, sin dimensiones de clase.

La exportación se realizó mediante PNNX dynamic export a NCNN FP16 (ncnn v20241226), orientada a inferencia nativa en Android con JNI en C++17 y conmutación dinámica entre CPU ARM NEON y GPU Vulkan. El pipeline se complementa con técnicas de inferencia por parches: SAHI 2×2 HD (5 pasadas) y SAHI 3×3 Ultra (10 pasadas), además de ByteTrack-cpp (Kalman 8D y asignación LAPJV) para tracking multiobjeto a 30 FPS. El umbral de confianza por defecto es 0.25f (0.32f en la interfaz) y el NMS usa IoU 0.45f. No se han publicado datos sobre el número de tokens, composición detallada del dataset ni uso de RLHF/DPO (no aplica al tratarse de un modelo de visión).

## Capacidades

- Detección densa de objetos en estanterías de retail, class-agnostic (cuenta productos empaquetados sin clasificar SKU).
- Inferencia nativa en Android mediante NCNN FP16 y JNI en C++17.
- Conmutación dinámica entre CPU ARM NEON y GPU Vulkan (Adreno/Mali).
- Tiling SAHI 2×2 HD y 3×3 Ultra para mejorar el recall en escenas muy densas.
- Tracking multiobjeto en tiempo real con ByteTrack-cpp (Kalman 8D + LAPJV).
- Escaneo de códigos de barras offline integrado (zxing-cpp) con enriquecimiento mediante Open Food Facts para asociar SKU.
- Multiplicador de profundidad de estantería (1×–20×) para estimación de producto en filas traseras.
- Exportación en múltiples formatos: PDF bilingüe AR/EN con RTL, JPEG anotado, CSV BOM y JSON 2.2.
- Integración con ERP vía WorkManager: webhooks genéricos, REST de InvenTree y reconciliación de stock en ERPNext.
- Interfaz con conmutador de idioma árabe/inglés y soporte completo de disposición RTL.

## Casos de uso

- Auditoría de inventario en tienda: un dependiente recorre la estantería con el móvil y el modelo cuenta las facings en tiempo real a 30 FPS, generando un CSV/JSON y un PDF bilingüe al terminar el pasillo.
- Control de reposición en retail: comparando el conteo detectado con el stock teórico del ERP, se generan alertas de huecos o sobrestock; la integración con InvenTree y ERPNext permite lanzar reconciliaciones de stock automáticas.
- Verificación de planogramas: el JPEG anotado con cajas delimitadoras puede revisarse posteriormente para comprobar cumplimiento de la disposición acordada con el fabricante.
- Operación en entornos sin conectividad: el pipeline 100 % offline (modelo NCNN, barcode con zxing-cpp, base de Open Food Facts local) permite usarlo en almacenes o tiendas con red inestable.
- Digitalización de almacenes mayoristas: SAHI 3×3 Ultra está pensada para panorámicas 1920×1080 con alta densidad, útil para inventariar palés o lineales completos con una sola captura.
- Seguimiento de stock en streaming de vídeo: ByteTrack-cpp mantiene identidades entre frames, lo que permite contar productos mientras se desplaza la cámara y evitar dobles conteos.
- Aplicaciones Android embebidas en dispositivos de mano (PDA, TPV móvil): al ser un modelo NCNN FP16 de YOLO11 Nano, cabe en hardware ARM de gama media sin acelerador especializado.

## Benchmarks y rendimiento

Datos declarados por el autor (marcados como no verificados en el model-index).

| Metrica | Valor | Configuracion |
|---|---|---|
| SKU-110K Recall (single-pass 640px) | 0,57 | single-pass-640 |
| SKU-110K Recall (SAHI 2×2 HD) | 0,75 | sahi-2x2 |
| SKU-110K Recall (SAHI 3×3 Ultra, normalizado) | 1,01 | sahi-3x3-ultra |
| Latencia Vulkan GPU @ 320×320 | 15,9 ms | live-scan-vulkan |
| FPS sostenidos (Live Scan, Samsung Note 10) | 30,2 | live-scan-cpu |

Notas del autor en la model card: en una panorámica 1920×1080 de estantería densa (Samsung Galaxy Note 10), el modo single-pass 640px obtuvo 57 candidatos en 1 inferencia (~149 ms totales), mientras que SAHI 2×2 HD generó 1.184 candidatos brutos en 5 inferencias. El propio autor indica que SAHI 3×3 Ultra reporta 1,01 como recall normalizado.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser NCNN FP16 y de arquitectura YOLO11 Nano, el peso en memoria es bajo, pero no se han publicado cifras concretas.
- GPU recomendadas: Adreno y Mali con soporte Vulkan (el autor cita Samsung Galaxy Note 10 como referencia).
- Cabe en GPU de consumo: sí, en GPU móviles integradas con Vulkan; también se ejecuta solo en CPU ARM NEON con latencias de ~21 ms @ 320×320 según el diagrama de la model card.
- Opciones de despliegue: NCNN (v20241226) sobre Android `arm64-v8a` con JNI C++17; no se documentan despliegues en vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión NCNN).
- Latencia y throughput: 15,9 ms en Vulkan @ 320×320; 30,2 FPS sostenidos en Live Scan sobre Samsung Note 10; single-pass 640px ~149 ms totales en la misma escena.
- Plataforma mínima: Android 8.0+ (API 26), NDK r27, C++17.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la información disponible. Como referencia de categoría, el propio modelo usa YOLO11 Nano como base y el dataset SKU-110K para el entrenamiento, pero no se aportan resultados frente a otros detectores (por ejemplo, variantes YOLOv8/YOLO11 de mayor tamaño o detectores específicos de SKU) en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShelfPulse AI (YOLO11n-SKU110K NCNN FP16) | no disponible | no aplica (visión) | Recall 0,57 single-pass 640 / 0,75 SAHI 2×2 / 1,01 SAHI 3×3 (datos del autor) | Apache-2.0 | Hugging Face + GitHub + APK Android v2.4.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es class-agnostic: no identifica SKU concretos. Para asociar detecciones a productos reales hay que apoyarse en el escáner de códigos de barras y en Open Food Facts.
- Los resultados de benchmarks están marcados como `verified: false` en el model-index; el recall de 1,01 en SAHI 3×3 Ultra aparece descrito como «normalizado», lo cual conviene tratar con cautela.
- El despliegue está orientado exclusivamente a Android arm64-v8a con NCNN; no se documentan binarios para Linux, Windows, servidor x86 ni formatos GGUF/ONNX en la información disponible.
- Riesgo de alucinación no aplica en sentido estricto (no es un LLM), pero sí existen riesgos de falsos positivos y falsos negativos en escenas muy densas u ocluidas; el autor recomienda SAHI para mejorar el recall a costa de más inferencias y latencia.
- Dependencia de dependencias externas: barcode (zxing-cpp), base Open Food Facts y APIs de ERP (InvenTree, ERPNext) para el flujo completo; el modelo por sí solo solo cuenta cajas.
- Sesgos de dominio: entrenado sobre SKU-110K (estanterías de retail genéricas). No se han publicado evaluaciones en otras categorías (por ejemplo, logística de palés, farmacia o productos sin empaque).
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; verificar aviso de licencia en el repo GitHub antes de integrarlo en productos propietarios.
- La ventana de inferencia es fija por diseño (320×320 o 640×640); las imágenes de mayor resolución requieren tiling SAHI y planificación de recursos de cómputo.
- El repo ocupa 0,0 GB y el modelo tiene 0 descargas en el momento de la ficha, lo que sugiere un proyecto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/shelf-pulse-ai
- GitHub: https://github.com/tahadeab-ai/shelf-pulse-ai
- Releases (APK Android v2.4.0): https://github.com/tahadeab-ai/shelf-pulse-ai/releases/latest
- Licencia: https://github.com/tahadeab-ai/shelf-pulse-ai/blob/main/LICENSE
- Logo/asset del proyecto: https://raw.githubusercontent.com/tahadeab-ai/shelf-pulse-ai/main/docs/assets/logo.svg
- Perfil del autor: https://github.com/tahadeab-ai
- LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Contacto: tahadeab60@gmail.com
