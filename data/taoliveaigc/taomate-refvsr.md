# TaoLiveAIGC/TaoMate-RefVSR

## Resumen

TaoMate-RefVSR es un adaptador de superresolución de vídeo guiada por referencia, desarrollado por TaoLiveAIGC y publicado como un par de pesos acoplados sobre el modelo base MiniMaxAI/MiniMax-H3. No se trata de un modelo completo, sino de un LoRA generador (`adapter.safetensors`, rango/alpha 128, 416 tensores FP32) junto con un upsampler latente (`upsampler.safetensors`, 326 tensores FP32) que trabajan de forma conjunta para restaurar y ampliar vídeo en dos pasos. El repositorio ocupa 3,9 GB y contiene únicamente pesos de inferencia, sin estado de entrenamiento ni pesos del modelo base.

El modelo resuelve un problema concreto: la restauración de vídeo de baja calidad con guía visual externa (imágenes de referencia del mismo sujeto u objeto) y un prompt descriptivo detallado. A diferencia de un superresolutor clásico, permite indicar qué apariencias, texturas o detalles deben recuperarse mediante referencias etiquetadas como `<Picture 1>`, `<Picture 2>`, etc., y opcionalmente un fotograma de apertura en alta definición (`--hd-reference`). La escala espacial por defecto es 2×, con 24 fps y dos pasos Euler con fuerza de ruido 0,5.

Su relevancia actual radica en que se apoya en el modelo de vídeo MiniMax-H3 (revisión `12253298adb81e36757eabebb81d2ba1c0cc70cc`, directorio `Ref2VA/`) y demuestra un patrón de adaptación eficiente: un LoRA de rango 128 más un upsampler latente acoplado, sin necesidad de reentrenar el generador completo. La licencia es MiniMax H3 Community License, con restricciones territoriales y de uso, y el aviso de uso de esta release indica explícitamente que es para investigación académica y demostración, sin uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango/alpha 128) sobre generador de vídeo MiniMax-H3 (Ref2VA) + upsampler latente 3D acoplado |
| Parametros totales | No disponible (release de adaptadores: 416 tensores FP32 en el LoRA y 326 tensores FP32 en el upsampler) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa el clip completo; el consumo de memoria crece con longitud y resolución) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No disponible (modelo de vídeo; los prompts se redactan en lenguaje natural, el ejemplo de la model card está en inglés) |
| Licencia | MiniMax H3 Community License (`minimax-h3-community`), con restricciones territoriales y de uso; aviso de uso académico/demostración sin uso comercial |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

TaoMate-RefVSR es un adaptador de inferencia sobre MiniMax-H3, un modelo generador de vídeo. La arquitectura combina dos piezas: un LoRA generador de rango y alpha 128 (416 tensores FP32) que modifica el comportamiento del generador base, y un upsampler latente 3D (326 tensores FP32) basado en el upsampler de LBH-123-AI, adaptado para este release y publicado junto con su adaptador generador emparejado. El proceso es de dos pasos: primero se restaura y luego se amplía espacialmente a 2×, con dos pasos Euler y fuerza de ruido 0,5 a 24 fps.

No se han publicado datos sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO; la model card indica explícitamente que es una release solo de inferencia, sin variantes EMA, estado de entrenamiento, datasets ni pesos del modelo base. La innovación técnica destacable es el acoplamiento de un LoRA de rango relativamente alto con un upsampler latente entrenado en tándem, lo que permite restaurar detalle fino (hebras de pelo, textura de piel, grano de tejido, costuras) guiado por referencias visuales, manteniendo la coherencia temporal del vídeo de entrada. El código público denoisa el vídeo completo en cada paso, sin ventanas de generación de tres segundos ni retroalimentación de fotogramas generados.

## Capacidades

- Superresolución de vídeo guiada por referencia: restaura detalle fino a partir de imágenes de referencia de alta calidad del mismo sujeto u objeto.
- Restauración de detalle específico: pelo, textura de piel, grano de tejido, costuras, bordes de prendas, controlado mediante prompt descriptivo.
- Escalado espacial 2× configurable (`--scale`) con salida a 24 fps por defecto.
- Soporte de prompt detallado en lenguaje natural para describir contenido, iluminación, movimiento y texturas a recuperar.
- Soporte de múltiples referencias etiquetadas (`<Picture 1>`, `<Picture 2>`, etc.) con orden alineado al parámetro `--ref`.
- Soporte opcional de fotograma de apertura en alta definición (`--hd-reference`) para anclar la restauración.
- Preservación de expresiones faciales, movimiento de labios, pose corporal, encuadre y movimiento de cámara del vídeo de entrada.
- Coherencia temporal entre fotogramas y mantenimiento de iluminación, colores y fondo originales.
- No se documenta soporte de tool calling, agentes, visión general, audio ni modo de razonamiento; es un modelo específico de vídeo-a-vídeo.

## Casos de uso

- Restauración de metraje de archivo: se usaría para recuperar detalle en vídeos antiguos o comprimidos, aportando imágenes de referencia del mismo sujeto y un prompt que describa la escena, con escala 2× y 24 fps.
- Postproducción de retratos y entrevistas: restaurar piel, pelo y tejidos en primeros planos usando una referencia de alta resolución del mismo rostro y una descripción del vestuario, preservando expresiones y movimiento labial.
- Mejora de material rodado con móvil o cámaras de baja gama: aplicar el adaptador sobre clips de baja resolución con referencias del producto o la persona para recuperar grano de tela y costuras en vídeo comercial.
- Restauración de producto en e-commerce: usar imágenes de catálogo en alta resolución como referencias para recuperar texturas y bordes de prendas en vídeos de demostración, manteniendo colores e iluminación originales.
- Recuperación de detalle en vídeo de vigilancia o domótica: con referencias claras del sujeto u objeto, restaurar rasgos y texturas en clips de baja calidad, siempre dentro de los límites de la licencia y sin uso comercial.
- Investigación en restauración de vídeo: servir como base reproducible para comparar estrategias de guiado por referencia, ya que el par LoRA + upsampler está publicado con precisión FP32 preservada y configuración de inferencia por defecto.
- Demostraciones académicas de vídeo-a-vídeo: el aviso de uso permite explícitamente investigación y demostración, por lo que encaja en publicaciones y pruebas de concepto que requieran restauración guiada por referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de adaptadores ocupa 3,9 GB, pero requiere además el modelo base MiniMax-H3 y sus componentes del directorio `Ref2VA/`, cuyo peso no se detalla en la información proporcionada.
- El consumo de memoria crece con la longitud y la resolución del vídeo, ya que el código público denoisa el clip completo en cada paso.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende del tamaño del modelo base MiniMax-H3, no especificado.
- Opciones de despliegue: código de inferencia propio del repositorio (`infer.py`) sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vídeo de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TaoMate-RefVSR | Adaptador LoRA + upsampler sobre MiniMax-H3 | No disponible (416 + 326 tensores FP32) | No disponible | MiniMax H3 Community License (uso académico/demostración) | Hugging Face y GitHub |
| MiniMax-H3 (base) | Generador de vídeo | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| Upsampler latente 3D de LBH-123-AI | Componente de upsampling latente | No disponible | No disponible | MIT (según atribución de terceros) | GitHub |

No se dispone de datos de benchmarks ni de otros adaptadores de superresolución de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Release solo de inferencia: no incluye variantes EMA, estado de entrenamiento, datasets ni pesos del modelo base; requiere descargar MiniMax-H3 por separado en la revisión indicada.
- El aviso de uso de esta release restringe el uso a investigación académica y demostración, sin uso comercial; además aplica la MiniMax H3 Community License con restricciones territoriales y de uso.
- El consumo de memoria crece con la longitud y la resolución del vídeo, lo que puede limitar clips largos o de alta resolución.
- La calidad depende fuertemente de la calidad de las referencias: se desaconsejan imágenes borrosas, muy comprimidas o sobreexpuestas.
- El prompt debe describir el contenido real del vídeo y explicar el rol de cada referencia; descripciones inconsistentes pueden degradar el resultado.
- El fotograma HD de apertura (`--hd-reference`) solo debe usarse cuando coincida con el vídeo; en caso contrario debe usarse `--ref`.
- Los ejemplos de la galería incluyen variantes experimentales y no constituyen un conjunto de pruebas byte-exacto para esta release.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni cobertura de idiomas; al ser un modelo de vídeo, la evaluación de sesgos requiere pruebas propias.
- El código público no usa ventanas de generación de tres segundos ni retroalimentación de fotogramas generados, lo que puede afectar a la estabilidad temporal en clips muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TaoLiveAIGC/TaoMate-RefVSR
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Código de inferencia: https://github.com/TaoLiveAIGC/TaoMate-RefVSR
- Página del proyecto y demos: https://taoliveaigc.github.io/TaoMate-RefVSR/
- Avisos de terceros: https://github.com/TaoLiveAIGC/TaoMate-RefVSR/blob/main/THIRD_PARTY_NOTICES.md
- Upsampler latente 3D de LBH-123-AI: https://github.com/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler
- Documentación de estadísticas de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
