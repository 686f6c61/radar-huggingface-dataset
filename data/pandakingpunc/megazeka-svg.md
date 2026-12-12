# pandakingpunc/megazeka-svg

## Resumen

Megazeka-SVG v1.2 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo multimodal `google/gemma-4-E4B-it`, desarrollado por el usuario pandakingpunc. Su objetivo es convertir imágenes (y, de forma experimental, texto) en código SVG simple compuesto únicamente por elementos `<path>`, con un lienzo de 128×128 píxeles. Está etiquetado como beta y el propio autor reconoce que no alcanzó el objetivo propuesto: el modelo localiza color y posición en la imagen, pero falla en la forma.

El adaptador se distribuye bajo licencia Apache 2.0, ocupa 0,2 GB en el repositorio y soporta turco e inglés. La relevancia práctica es limitada: se trata de un experimento abierto cuyo valor principal es la publicación del pipeline completo de entrenamiento (SFT + GRPO con recompensa CLIP-L), los datos y las herramientas de evaluación, más que el rendimiento del modelo en sí.

El autor declara explícitamente que no destinará más recursos al proyecto y libera el código, el pipeline de datos, las recompensas y un entrenamiento GRPO imagen→SVG (v1.3) preparado pero no ejecutado, para que otros puedan continuarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `google/gemma-4-E4B-it` |
| Parametros totales | no disponible (adaptador LoRA de 0,2 GB; el modelo base E4B no detalla recuento en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en entrenamiento; GGUF disponible en repositorio separado (`megazeka-svg-GGUF`) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF + mmproj en repo aparte |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base multimodal Gemma 4 E4B en precisión bf16. El entrenamiento se realizó en tres fases. La fase v1 consistió en un SFT con LoRA de rango 16 y alpha 16 sobre 16.000 ejemplos canonizados a partir de `starvector/text2svg-stack` (50 % imagen→SVG, 50 % texto→SVG), en una Colab Pro con GPU L4 de 24 GB. La fase v1.1 rehízo el SFT desde cero con descripciones cortas en turco e inglés reescritas por el propio E4B y un filtro de logotipos, sobre los mismos 16.000 SVG y 8.000 descripciones de texto.

La fase v1.2 aplicó GRPO durante 300 pasos sobre el adaptador v1.1, con recompensa basada en render + CLIP-L, usando TRL y Unsloth. Solo se entrenaron las capas de lenguaje; las capas visuales y de audio permanecieron congeladas. Los hiperparámetros fueron `G=4`, `lr=5e-6`, `beta=0,04`, con picos de 21,7 GB de VRAM en la L4. Los prompts de evaluación se limpiaron de fugas (50 % turco / 50 % inglés). La innovación técnica destacable es la inclusión de un "cortador de bucles" que trunca y repara secuencias con repetición numérica, recomendado en inferencia.

## Capacidades

- Conversión imagen→SVG: genera SVG de 128×128 con solo elementos `<path>`, funcional en iconos simples de color plano.
- Conversión texto→SVG (experimental): produce SVG simples a partir de descripciones cortas en turco o inglés, con rendimiento inferior al modelo base.
- Procesamiento multimodal de entrada: acepta imágenes RGB redimensionadas y prompts de texto combinados.
- Generación de código XML/SVG válido: alcanza el 100 % de XML válido y renderizado en las pruebas del autor.
- Soporte bilingüe turco-inglés en instrucciones y descripciones.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Prototipado de iconos vectoriales simples: para iconos planos de un solo color (flechas, formas básicas), el modelo puede generar un primer borrador de SVG que un diseñador refine manualmente, aprovechando el 100 % de XML válido.
- Investigación en RL para generación de código gráfico: el pipeline GRPO con recompensa CLIP-L publicado en GitHub sirve como base reproducible para experimentar con recompensas visuales en modelos multimodales.
- Generación de assets SVG en pipelines educativos: útil para demostrar conversión imagen→vector en cursos o talleres, dado que el código de entrenamiento y evaluación está abierto.
- Automatización de bocetos de logotipos monocromáticos: con el filtro de logotipos del dataset v1.1, puede producir aproximaciones vectoriales de marcas simples para revisión humana.
- Integración en aplicaciones de escritorio: existe una app Windows (`megazeka-svg-app`) que permite probar el modelo localmente con llama.cpp y los GGUF publicados.
- Base para fine-tuning posterior: al ser un adaptador LoRA Apache 2.0 con datos y pipeline abiertos, otros equipos pueden partir de él para entrenar versiones mejoradas (el autor deja preparado el entrenamiento v1.3).

## Benchmarks y rendimiento

Datos publicados por el autor sobre 100 ejemplos de test (50 imagen + 50 texto) más 12 prompts fijos en turco, con `temperature=0.7`, `top_p=0.95`, `top_k=64`, `repetition_penalty=1.05`, `max_new_tokens=2048`.

| Metrica | Base E4B | v1.1 + cortador | v1.2 + cortador |
|---|---:|---:|---:|
| XML valido | 86 % | 100 % | 100 % |
| Tasa de render | 85 % | 100 % | 100 % |
| Render vacio | 0 | 4 | 4 |
| Imagen→SVG SSIM (todos) | 0,363 | 0,509 | 0,541 |
| Texto→SVG CLIP (todos) | 0,288 | 0,262 | 0,267 |
| 12 prompts fijos CLIP | 0,261 | 0,255 | 0,253 |
| Longitud mediana texto→SVG | – | 432 tokens | 171 tokens |
| Longitud mediana imagen→SVG | – | 619 tokens | 377 tokens |
| Tiempo (100 + 12) | 1.017 s | 2.084 s | 1.334 s |

El autor advierte que las cifras SSIM están infladas por el fondo blanco y que la métrica relevante para calidad visual es el IoU de primer plano, que en 50 imágenes de test es de 0,30. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el entrenamiento GRPO alcanzó un pico de 21,7 GB en una GPU L4 de 24 GB; la inferencia en bf16 con el modelo base E4B requiere capacidad para el modelo completo más el adaptador.
- GPU recomendadas: L4 (24 GB), A100, H100 para inferencia en bf16; el adaptador en sí ocupa 0,2 GB.
- GPU de consumo: no se confirma que quepa en tarjetas de 8-12 GB en bf16; la vía práctica es usar los GGUF cuantizados del repositorio `megazeka-svg-GGUF` con llama.cpp.
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial en la model card), llama.cpp con GGUF + mmproj, y la app de escritorio para Windows.
- Latencia: 1.334 s para 112 generaciones en la configuración de evaluación del autor (aproximadamente 12 s por generación con 2048 tokens máximos).
- Entrada de imagen: 128 px en llama.cpp da resultados ligeramente mejores; en transformers, 384 px fue mejor en 20 imágenes según el informe del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Megazeka-SVG v1.2 | LoRA sobre E4B | no disponible | imagen/texto→SVG | Apache 2.0 | HF + GGUF + GitHub |
| google/gemma-4-E4B-it (base) | E4B | no disponible | multimodal general | según Gemma | HF |
| starvector/text2svg-stack | no disponible | no disponible | texto→SVG | no disponible | HF (dataset) |

No se dispone de datos de benchmarks comparativos con otros modelos de conversión a SVG en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que no se alcanzó el objetivo: IoU de primer plano de 0,30 en 50 imágenes de test; las formas se deforman (corazón→óvalo, flecha→triángulo, estrella fragmentada).
- Texto→SVG es inferior al modelo base (CLIP 0,267 frente a 0,288), por lo que esta función es experimental y beta.
- Solo genera SVG con elementos `<path>`, lienzo de 128×128, máximo 16 paths y 2.000 caracteres; no admite gradientes, texto, filtros ni detalle fotográfico.
- Puede entrar en bucles de repetición numérica; se recomienda usar el cortador de bucles del repositorio en producción.
- Las métricas SSIM publicadas sobreestiman la calidad por el fondo blanco; no deben usarse como indicador de calidad visual.
- Idiomas limitados a turco e inglés; no hay evaluación en castellano.
- Riesgo de alucinación en la interpretación de formas complejas ("casa", "taza de café", "paraguas" pueden no reconocerse).
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Gemma tiene sus propias condiciones que deben verificarse por separado.
- Proyecto abandonado por el autor: no habrá mantenimiento ni nuevas versiones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-svg
- GGUF + mmproj: https://huggingface.co/pandakingpunc/megazeka-svg-GGUF
- Repositorio GitHub (código, datos, evaluación): https://github.com/pandakingpunc/megazeka-svg
- App de escritorio Windows: https://github.com/pandakingpunc/megazeka-svg-app
- Informe de tamaño de entrada: https://github.com/pandakingpunc/megazeka-svg/blob/main/reports/v1.2/girdi_boyutu.md
- Cortador de bucles: https://github.com/pandakingpunc/megazeka-svg/blob/main/colab/dongu_kesici.py
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de referencia: https://huggingface.co/datasets/starvector/text2svg-stack
