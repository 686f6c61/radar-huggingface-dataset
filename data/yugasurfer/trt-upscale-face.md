# yugasurfer/trt-upscale-face

## Resumen

`trt-upscale-face` es un paquete de grafos ONNX estáticos (opset 17) que reúne 11 upscalers de imagen procedentes de OpenModelDB y 4 restauradores de rostro (conversiones ONNX de FaceFusion), junto con el detector facial YuNet de OpenCV Zoo. Lo publica el usuario `yugasurfer` en Hugging Face y está diseñado para ejecutarse con el TensorRT Execution Provider de ONNX Runtime, con motores cacheados. El problema que resuelve es operativo: ahorrar a quien tenga un equipo similar el trabajo de conversión, validación de precisión y ajuste de tiles que normalmente exige llevar estos modelos a TensorRT.

No es un modelo fundacional ni un transformer de lenguaje: es una colección de redes de superresolución y restauración facial. Los grafos usan tiles de entrada fijos (512 o 256 px) precisamente para que el motor TensorRT se compile una sola vez y no tenga que recompilarse. El paquete se preparó y midió en una RTX 3060 de 12 GB (sm_86) con Linux, ONNX Runtime 1.32.0 y TensorRT 10.16.1.11.

Su relevancia es práctica en pipelines de imagen: consolida en un solo repositorio modelos dispares (SPAN, RealPLKSR, DAT2, RRDBNet, SwinIR, GPEN-BFR, RestoreFormer++, CodeFormer) con hashes SHA-256 verificables, y documenta cuáles son las precisiones obligatorias (bf16 en DAT2 y GPEN, fp16 en el resto) y las licencias upstream, varias de ellas no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: SPAN, RealPLKSR, DAT2, RRDBNet (RealESRGAN), SwinIR, GPEN-BFR, RestoreFormer++, CodeFormer, YuNet |
| Parametros totales | No disponible (no se publica el recuento por subgrafo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; tile fijo de 512 px o 256 px según el grafo |
| Tipos de cuantizacion | FP16, BF16; el autor advierte explícitamente de no usar INT8 para superresolución |
| Idiomas soportados | No disponible (modelos de imagen, sin componente de texto) |
| Licencia | Mixta de upstream (`mixed-upstream-licenses`); incluye CC-BY-4.0, CC-BY-SA-4.0, CC-BY-NC-SA-4.0, BSD-3 y S-Lab License 1.0 |
| Formato de pesos | ONNX (opset 17), almacenados en Git LFS; README en Markdown |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias de grafos. Por un lado, upscalers en `onnx/`: dos variantes SPAN de 2x con tile de 512, `2x-LiveActionV1-SPAN` (2x, 512), dos RealPLKSR (`2x-Text2HD-v.1` y `4x-PurePhoto-RealPLSKR`, 512), dos DAT2 en bf16 (`4x-UltraSharpV2` y `4x-Nomos2-hq-dat2`, tile 256), tres RRDBNet de la familia RealESRGAN (`x4plus`, `x2plus`, `anime_6B`, 512) y SwinIR x4 (256, fp16). Por otro, restauradores faciales y detector en `models/`: `gpen_bfr_1024.onnx` y `gpen_bfr_2048.onnx` (bf16), `restoreformer_plus_plus.onnx` (512x512, fp16, 15 salidas donde la 0 es la imagen), `codeformer.onnx` (512x512, fp16, con un escalar float64 `weight` de fidelidad) y `face_detection_yunet_2023mar.onnx` (detector de 5 puntos clave, redimensiona a máximo 2048).

No se documentan datos de entrenamiento ni procedimiento de ajuste: son modelos de terceros convertidos a ONNX con formas estáticas. La innovación está en el empaquetado y la validación numérica: los grafos DAT2 deben ejecutarse en bf16 bajo TensorRT porque en fp16 `UltraSharpV2` produce NaN y `dat2` deriva aproximadamente 0,07 de media; GPEN-BFR en fp16 con TensorRT devuelve un recorte en blanco, por lo que también exige bf16. En el resto, la diferencia media frente a PyTorch fp32 es menor o igual a 0,0025. El resto de la tubería (tiling, padding, blending y detección/borrado de rostro) vive en los scripts del repositorio companion.

## Capacidades

- Superresolución de imagen con factores 2x y 4x mediante once grafos ONNX distintos, seleccionables según el tipo de contenido (foto real, anime, texto, acción en vivo).
- Restauración de rostro con cuatro opciones: GPEN-BFR en resolución 1024 y 2048, RestoreFormer++ y CodeFormer.
- Control de fidelidad en CodeFormer mediante el parámetro `--weight` de 0 a 1, y de intensidad en todos los restauradores con `--strength` de 0 a 1.
- Detección facial de 5 puntos clave con YuNet para alinear, recortar y pegar de vuelta los rostros procesados.
- Salida escalada intermedia: un upscaler 4x puede servirse como 2x con `--out-factor 2` (4x nativo y después reducción Lanczos).
- Ejecución acelerada por TensorRT a través de ONNX Runtime, con compilación local de motores en el primer arranque.
- Verificación de integridad mediante `SHA256SUMS` y suministro de pesos por Git LFS.
- Capacidades de texto, visión por lenguaje, tool calling o agentes: no aplica ni está disponible; no es un modelo de lenguaje.

## Casos de uso

- Restauración de fotografías antiguas digitalizadas: aplicar un upscaler 4x (RealESRGAN `x4plus` o DAT2) y después GPEN-BFR 1024 sobre cada rostro detectado por YuNet, logrando mejoras de nitidez facial que un upscaler general no consigue.
- Reescalado de miniaturas y material de archivo en un servidor Linux con una sola GPU: los tiles fijos de 512 px permiten procesar lotes sin recompilar motores, con la guía de VRAM del autor (~12 GB) como referencia.
- Limpieza de fotogramas de vídeo de baja resolución: SPAN 2x a 14,5 ms por tile de 512 px sobre RTX 3060 lo hace viable para procesamiento casi en tiempo real de fotogramas individuales.
- Mejora de material de anime o ilustración: `realesrgan_anime6B` y `4x-UltraSharpV2` están orientados a contenido no fotográfico, con el caveat de licencia no comercial en UltraSharpV2.
- Recuperación de retratos en flujos de identidad digital: CodeFormer con `--weight` permite equilibrar fidelidad de identidad y calidad percibida, aunque su licencia S-Lab 1.0 restringe el uso comercial.
- Integración en pipelines de edición por lotes: los scripts del repositorio companion aceptan entrada/salida por fichero y parámetros de tile, escala y factor de salida, lo que facilita empaquetarlos en un job periódico o en un servicio CLI.
- Prototipado de modelos de upscaling en ONNX Runtime: sirve como banco de pruebas de precisión (fp16 vs bf16) y de rendimiento comparado entre arquitecturas SPAN, RealPLKSR, DAT2 y SwinIR sobre el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (PSNR/SSIM, MMLU u otros) en la información disponible. El README sí incluye mediciones de latencia en RTX 3060 12 GB con ONNX Runtime 1.32.0 y TensorRT 10.16.1.11, que se recogen a continuación por su valor operativo:

| Componente | Precisión | Latencia medida | Notas |
|---|---|---|---|
| SPAN 2x (tile 512) | FP16 | 14,5 ms/tile | Compilación en frío: 1–4 s |
| RealPLKSR (tile 512) | FP16 | 162 ms/tile | Compilación en frío: 11–69 s |
| DAT2 (tile 256) | BF16 | 490 ms/tile | Compilación en frío: 44–125 s |
| RealESRGAN x4plus (tile 512) | FP16 | 463 ms/tile | — |
| SwinIR x4 (tile 256) | FP16 | 271 ms/tile | — |
| CodeFormer (por recorte) | FP16 | 36 ms | CPU ONNX Runtime: 2,4–4,7 s |
| RestoreFormer++ (por recorte) | FP16 | 56 ms | — |
| GPEN-BFR 1024 (por recorte) | BF16 | 126 ms | Compilación en frío: ~10 s en caliente / ~14 min en frío fp16 |
| GPEN-BFR 2048 (por recorte) | BF16 | 305 ms | Requiere VRAM libre |

El autor indica que estas cifras son entre 2 y 20 veces más rápidas que PyTorch fp16, con un factor de 2–3x para la mayoría de modelos.

## Requisitos de hardware

- VRAM: el autor asume un mínimo seguro de 12 GB; todas las mediciones se tomaron en una RTX 3060 12 GB (sm_86) con Linux.
- GPU recomendadas: cualquier Ampere sm_80 o superior para los grafos en bf16 (DAT2 y GPEN-BFR); el resto funciona en fp16 y no está restringido a sm_80+, aunque no se han publicado pruebas en otras arquitecturas.
- GPU de consumo: sí, la RTX 3060 de 12 GB es el equipo de referencia declarado.
- Despliegue: ONNX Runtime con TensorRT Execution Provider, mediante los scripts `scripts/run_trt.sh` y `scripts/run_face.sh` del repositorio companion (Python 3.11 y `requirements.txt` provistos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Compilación de motores: se hace localmente en el primer arranque; los tiempos en frío van de 1–4 s (SPAN) a 14 minutos (GPEN-BFR 1024 en fp16 frío), lo que conviene tener en cuenta para despliegues efímeros.
- Latencia y throughput: recogidos en la tabla de benchmarks; no se publica throughput agregado para lotes.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros paquetes ONNX equivalentes ni cifras comparativas de terceros, más allá de la comparación del propio autor frente a PyTorch fp16 (2–20x de mejora).

## Limitaciones y advertencias

- Licencias mixtas con restricciones comerciales: `4x-UltraSharpV2` y `2x-LiveActionV1-SPAN` son CC-BY-NC-SA-4.0; `codeformer.onnx` es S-Lab License 1.0; GPEN-BFR es solo académico/no comercial y su repositorio upstream no tiene fichero de licencia; `4x-PurePhoto-RealPLSKR` y `2x-Text2HD` son CC-BY-SA-4.0; los modelos Nomos son CC-BY-4.0 y RealESRGAN BSD-3. La licencia del paquete es `other` con nombre `mixed-upstream-licenses`.
- Precisión obligatoria: DAT2 en fp16 produce NaN en UltraSharpV2 y deriva ~0,07 en dat2; GPEN-BFR en fp16 con TensorRT devuelve un recorte en blanco. Hay que forzar bf16 en esos casos.
- No usar INT8: el autor lo desaconseja explícitamente para superresolución.
- Tiles fijos: los grafos tienen forma estática; cualquier cambio de resolución o factor debe gestionarse con los scripts (tiling, padding, blending). El rendimiento depende del tamaño de tile elegido.
- Hardware validado limitado: solo se aportan mediciones en RTX 3060 12 GB (sm_86), ORT 1.32.0 y TensorRT 10.16.1.11; en otras configuraciones no hay garantía de cifras equivalentes.
- GPEN-BFR 2048 consume VRAM adicional y necesita memoria libre; puede fallar en el mismo proceso que otros grafos pesados.
- Modelos de imagen sin capacidades lingüísticas; no hay datos sobre sesgos demográficos en la restauración facial, que en otros modelos de este tipo tiende a alterar rasgos de identidad en rostros no representados en el entrenamiento.
- Riesgo de artefactos y alucinación visual: los upscalers pueden inventar detalle en texturas y los restauradores faciales modificar la identidad del sujeto; conviene validación manual en aplicaciones sensibles.
- El autor aclara que el objetivo es ahorrar trabajo de conversión a equipos similares, no garantizar portabilidad universal.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni retroalimentación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/yugasurfer/trt-upscale-face
- Repositorio companion: https://github.com/yugasurfer/trt-upscale-face
- Licencias de terceros: https://github.com/yugasurfer/trt-upscale-face/blob/main/THIRD_PARTY.md
- Modelos upstream citados en la documentación: OpenModelDB (11 upscalers), FaceFusion (conversiones ONNX), OpenCV Zoo YuNet, GPEN-BFR (yangxy / Alibaba DAMO), RestoreFormer++ (wzhouxiff), CodeFormer (sczhou), RealESRGAN (xinntao), SwinIR (jingyunliang), Nomos (helaman), UltraSharpV2 (Kim2091), Text2HD y PurePhoto (asterixcool), LiveActionV1 (jcj83429); no se incluyen URLs completas en la información proporcionada.
