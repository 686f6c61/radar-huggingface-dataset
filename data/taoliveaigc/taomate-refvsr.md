# TaoLiveAIGC/TaoMate-RefVSR

## Resumen

TaoMate-RefVSR es un adaptador de superresolución de vídeo guiada por referencia, desarrollado por TaoLiveAIGC sobre el modelo base MiniMaxAI/MiniMax-H3 (concretamente sobre el componente H3-Ref2VA). No se trata de un modelo completo, sino de un par de pesos complementarios —un LoRA generador y un upsampler latente— que se cargan sobre el modelo base para realizar restauración de vídeo en dos pasos con escala espacial 2×. El repositorio ocupa 3,9 GB y contiene únicamente pesos de inferencia en formato safetensors.

El modelo resuelve el problema de restaurar y aumentar la resolución de vídeos de baja calidad preservando la identidad y las texturas de referencia. Para ello combina un adaptador generador LoRA (rango/alpha 128, 416 tensores en FP32) con un upsampler latente de 326 tensores FP32, inspirado en el upsampler 3D de LBH-123-AI bajo licencia MIT. La inferencia usa por defecto dos pasos Euler con fuerza de ruido 0,5 y 24 fps.

Es relevante ahora porque es una de las primeras adaptaciones públicas de H3-Ref2VA orientadas a restauración de vídeo con guiado por imagen de referencia, un caso de uso con demanda creciente en posproducción y archivo audiovisual. La licencia es la MiniMax H3 Community License, con restricciones territoriales y de uso, y el aviso del release indica que no se permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador sobre MiniMax-H3 (H3-Ref2VA); LoRA generador + upsampler latente 3D |
| Parámetros totales | no disponible (el adaptador tiene 416 tensores LoRA + 326 tensores de upsampler) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License (minimax-h3-community); uso no comercial según aviso del release |
| Formato de pesos | safetensors (`adapter.safetensors`, `upsampler.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador, no una red completa: se compone de un LoRA generador de rango/alpha 128 con 416 tensores en FP32 (`adapter.safetensors`) y un upsampler latente emparejado de 326 tensores FP32 (`upsampler.safetensors`). Ambos componentes provienen del mismo checkpoint 1550 y se liberan con valores y precisión preservados. La arquitectura hereda la del modelo base MiniMax-H3 en su variante Ref2VA (referencia a vídeo con audio), y el upsampler deriva del upsampler latente 3D de LBH-123-AI, adaptado para este release.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El release es solo de inferencia: no incluye variantes EMA, estado de entrenamiento, datasets ni pesos del modelo base. La inferencia funciona en dos pasos Euler con fuerza de ruido 0,5, escala espacial 2× y 24 fps, y el código público denoisa el vídeo completo en cada paso, sin ventanas de generación de tres segundos ni retroalimentación de fotogramas generados.

## Capacidades

- Superresolución de vídeo guiada por referencia: restaura y aumenta la resolución de vídeos usando imágenes de referencia de alta calidad.
- Restauración de detalle: recupera texturas finas (cabello, piel, tejidos, costuras) y bordes limpios de prendas.
- Preservación temporal: mantiene expresiones faciales, movimiento de labios, pose corporal, encuadre y movimiento de cámara del vídeo de entrada.
- Consistencia de color e iluminación: conserva la iluminación, los colores y el fondo originales a lo largo de los fotogramas.
- Soporte de múltiples referencias: permite pasar varias imágenes de referencia (`--ref`) referenciadas en el prompt como `<Picture 1>`, `<Picture 2>`, etc.
- Soporte de fotograma inicial HD: opción `--hd-reference` para usar el fotograma de apertura en alta resolución correspondiente.
- Control mediante prompt de texto: el prompt describe el contenido real del vídeo y el rol de cada referencia.
- Escala espacial configurable: 2× por defecto vía `--scale`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Restauración de archivo audiovisual: aplicar el adaptador sobre metraje antiguo o comprimido para recuperar detalle de piel, tejidos y cabello usando referencias del mismo sujeto, manteniendo la expresividad original.
- Posproducción de retratos y entrevistas: mejorar primeros planos con referencias de alta resolución del rostro y la ropa, preservando lip-sync y movimiento de cabeza.
- Up-scaling de material de rodaje a 2×: integrar el par LoRA + upsampler en un pipeline de vídeo-a-vídeo para duplicar la resolución espacial a 24 fps antes del etalonaje.
- Recuperación de texturas de producto: en vídeos de moda o e-commerce, usar referencias del tejido para restaurar grano, acolchado y cremalleras con fidelidad material.
- Restauración de vídeo con múltiples referencias: en escenas con varios sujetos u objetos, pasar varias imágenes (`--ref`) y describir en el prompt qué apariencia guía cada una.
- Investigación en superresolución guiada: servir como base reproducible para experimentos académicos sobre restauración con referencia, dado que el release es solo de inferencia y reproducible con el código público.
- Mejora de material para demostraciones: preparar clips de alta calidad para demos o portfolios a partir de fuentes de baja resolución, siempre dentro de los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el consumo de memoria crece con la longitud y la resolución del vídeo, ya que el código denoisa el clip completo en cada paso.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el requisito de memoria creciente con la longitud del clip sugiere que clips largos o resoluciones altas pueden exceder la VRAM de GPU de consumo.
- Opciones de despliegue: inferencia mediante el script `infer.py` del repositorio oficial (https://github.com/TaoLiveAIGC/TaoMate-RefVSR), cargando el modelo base MiniMax-H3 (revisión `12253298adb81e36757eabebb81d2ba1c0cc70cc`, directorio `Ref2VA/`) y los pesos del adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TaoMate-RefVSR | Adaptador LoRA + upsampler latente | MiniMax-H3 (H3-Ref2VA) | 2× espacial, 24 fps | MiniMax H3 Community (no comercial según aviso) | Hugging Face, 0 descargas |
| MiniMax-H3 (Ref2VA) | Modelo base referencia-a-vídeo | — | no disponible | MiniMax H3 Community | Hugging Face (MiniMaxAI) |
| Upsampler latente 3D de LBH-123-AI | Upsampler latente para ComfyUI | MiniMax-H3 | no disponible | MIT | GitHub |

No se dispone de datos de benchmarks ni de otros adaptadores comparables de superresolución guiada por referencia en la información proporcionada.

## Limitaciones y advertencias

- El aviso de uso del release indica que es para investigación académica y demostración, sin uso comercial; además, la MiniMax H3 Community License incluye restricciones territoriales y de uso que deben respetarse.
- Es un adaptador, no un modelo autónomo: requiere descargar el modelo base MiniMax-H3 desde su publicador original y cumplir sus términos.
- El consumo de memoria crece con la longitud y la resolución del vídeo; el código denoisa el clip completo en cada paso, sin ventanas de tres segundos.
- Los ejemplos de la galería incluyen variantes experimentales y no constituyen un conjunto de pruebas byte-exacto para este release.
- La calidad depende en gran medida de la calidad y relevancia de las imágenes de referencia: se desaconsejan referencias borrosas, muy comprimidas o sobreexpuestas.
- El prompt debe describir el contenido real del vídeo y el rol de cada referencia; un prompt inconsistente puede degradar la restauración.
- `--hd-reference` solo debe usarse con el fotograma de apertura HD correspondiente; para otras referencias debe usarse `--ref`.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni cobertura idiomática; no disponible.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia pública de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TaoLiveAIGC/TaoMate-RefVSR
- Código de inferencia: https://github.com/TaoLiveAIGC/TaoMate-RefVSR
- Página del proyecto y demos: https://taoliveaigc.github.io/TaoMate-RefVSR/
- Avisos de terceros: https://github.com/TaoLiveAIGC/TaoMate-RefVSR/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Upsampler latente 3D original (MIT): https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler
