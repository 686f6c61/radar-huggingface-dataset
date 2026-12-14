# th0rgal/leon-m-v5.20

## Resumen

LEON-M V5.20 es un transformer de 47,3 millones de parámetros desarrollado por th0rgal para estimar la pose 3D de un nadador y la activación muscular estimada a partir de una única cámara de piscina y los datos de un anillo Oura. El modelo combina dos ramas de entrada (visión y datos fisiológicos del anillo) más un módulo de acoplamiento físico temporal, y produce predicciones de pose y activación para 10 grupos musculares en cada lado del cuerpo.

El proyecto nace de una necesidad concreta: la cámara solo cubría unos 5,5 m de una piscina de 18 m, por lo que durante una sesión de 26 minutos solo se obtuvieron algo más de nueve minutos de vídeo, mientras que el anillo registró la sesión completa. LEON-M usa las señales de esfuerzo y temporización del anillo para estimar el movimiento cuando las articulaciones desaparecen del encuadre.

Es relevante como ejemplo de modelo biomecánico pequeño y especializado, entrenado con un único sujeto (el propio autor), lo que lo hace explícitamente sobreajustado a su cuerpo y su brazada. En el momento de la publicación, los pesos entrenados no estaban disponibles en la página de Hugging Face; solo se documenta el modelo y se ofrece una reproducción precalculada de una sesión concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con ramas de visión y datos Oura más módulo de acoplamiento físico temporal |
| Parámetros totales | 47.293.086 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (.pt) referenciado; pesos no publicados en Hugging Face |

Desglose de parámetros por componente:

| Componente | Parámetros | Función |
|---|---:|---|
| Visión | 22.813.855 | Seguimiento del cuerpo entre fotogramas con vista amplia y recortes menores |
| Oura | 24.309.704 | Uso de señales de esfuerzo y temporización para estimar movimiento cuando faltan articulaciones |
| Acoplamiento físico | 169.527 | Combina las predicciones a lo largo del tiempo |
| Total | 47.293.086 | Pose y activación estimada para 10 grupos musculares por lado |

## Arquitectura y entrenamiento

LEON-M V5.20 es un transformer multimodal de 47,3 M de parámetros con dos ramas principales: una rama de visión (22,8 M) que procesa fotogramas de vídeo con una vista amplia y recortes más pequeños para seguir el cuerpo, y una rama Oura (24,3 M) que incorpora señales de esfuerzo y temporización procedentes del anillo. Un módulo de acoplamiento físico de 169.527 parámetros fusiona ambas predicciones a lo largo del tiempo. La salida son estimaciones de pose y de activación muscular para 10 grupos musculares en cada lado del cuerpo.

El entrenamiento se realizó exclusivamente con datos del propio autor como único nadador. La model card indica explícitamente que el modelo está sobreajustado a su cuerpo y su brazada, y que incluso un clip nuevo de la misma sesión dice poco sobre su generalización a otros nadadores. No se detallan en la información disponible el número de tokens o fotogramas, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se describe ninguna innovación técnica de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Estimación de pose 3D de un nadador a partir de vídeo de una única cámara de piscina.
- Estimación de activación muscular para 10 grupos musculares en cada lado del cuerpo (valores estimados, no medidos).
- Fusión de señales fisiológicas y de temporización de un anillo Oura para inferir movimiento cuando las articulaciones quedan fuera del encuadre.
- Acoplamiento temporal de predicciones mediante un módulo físico.
- Integración con un paso de física separado para renderizado (replay híbrido), donde la física aporta la trayectoria y los giros del cuerpo y el renderizador mezcla las estimaciones musculares de física y de LEON-M.
- No es un modelo lingüístico: no tiene capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo.
- No dispone de modo de razonamiento ni de capacidades de visión general fuera del dominio de natación.

## Casos de uso

- Análisis biomecánico de la brazada en piscina: el modelo estima pose y activación muscular a partir de vídeo de una sola cámara, lo que permite revisar qué hacen los brazos bajo el agua en tramos donde la cámara no llega.
- Reconstrucción de sesiones con cobertura parcial: al combinar las señales del anillo Oura con los fotogramas disponibles, el modelo puede estimar movimiento en los tramos en que el nadador sale del encuadre.
- Replay visual para entrenadores: el replay híbrido integra la trayectoria física con las estimaciones musculares de LEON-M, dando una representación 3D de la sesión para revisión técnica.
- Comparación de modelos en el mismo instante: el reproductor permite contrastar las predicciones de LEON-M con las del paso de física en un mismo momento de la sesión.
- Investigación sobre fusión de vídeo y señales fisiológicas: el diseño de dos ramas (visión y Oura) más acoplamiento físico sirve como referencia para experimentos de estimación de pose con sensores vestibles.
- Prototipado en dispositivos móviles: la variante LEON-NPU (22,1 M de parámetros) está pensada para experimentos en teléfonos, aunque no forma parte de este modelo.
- Validación de metodología biomecánica: la model card documenta cómo contrastar la temporización de la patada con el vídeo y qué no puede inferirse (por ejemplo, el ángulo del codo) cuando solo se dispone del anillo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas cuantitativas de error de pose ni de activación muscular. Solo menciona un scorecard enlazado en el repositorio de código y advierte de que la pose en bruto puede atravesar la pared de la piscina.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 47,3 M de parámetros, el checkpoint en precisión completa ocuparía del orden de 190 MB en pesos, pero no se confirma el formato ni la precisión de despliegue.
- GPU recomendadas: no disponible. El script de entrenamiento referenciado se llama `train_leon_m_gpu_v520.py`, lo que indica entrenamiento en GPU, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no confirmado explícitamente; por tamaño de parámetros sería viable en GPUs de consumo, pero no hay datos de requisitos publicados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El modelo se distribuye como checkpoint PyTorch (.pt) y se reproduce mediante un reproductor web con datos precalculados (formato SWM5).
- Latencia y throughput estimados: no disponible.
- Nota importante: los pesos entrenados no estaban disponibles en la página de Hugging Face en el momento de la publicación; el replay precalculado no permite ejecutar inferencia sobre otro vídeo.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables de estimación de pose biomecánica en natación. La única variante mencionada es LEON-NPU V5.21, del mismo autor, con 22,1 M de parámetros y orientada a experimentos en teléfonos; no se ofrecen métricas comparativas entre ambas.

## Limitaciones y advertencias

- Sobreajuste al sujeto: el autor fue el único nadador en los datos de entrenamiento; el modelo está sobreajustado a su cuerpo y su brazada y no se espera que generalice a otros nadadores.
- Datos de entrenamiento limitados: la cámara solo cubría unos 5,5 m de una piscina de 18 m, con algo más de nueve minutos de vídeo útil en una sesión de 26 minutos.
- Activación muscular estimada, no medida: el modelo no midió activación muscular ni composición de fibras; la vista de fibras asume una mezcla típica.
- Errores de pose: la pose en bruto puede atravesar la pared de la piscina, según advierte la model card.
- Ausencia de pesos publicados: en el momento de la publicación, los pesos entrenados no estaban disponibles en Hugging Face; el replay precalculado no puede ejecutar inferencia sobre otro vídeo.
- Licencia no disponible: no se indica licencia, por lo que no puede confirmarse el uso comercial.
- Dominio muy restringido: no es un modelo de propósito general; no tiene capacidades lingüísticas, de código ni de visión fuera de la estimación de pose en natación.
- Idiomas: no aplica ni está disponible; el modelo no procesa texto.
- Riesgo de interpretación errónea: las predicciones de activación muscular son estimaciones y no deben usarse como medidas clínicas o fisiológicas.

## Enlaces

- Página de Hugging Face: https://huggingface.co/th0rgal/leon-m-v5.20
- Variante LEON-NPU V5.21: https://huggingface.co/th0rgal/leon-npu-v5.21
- Vídeo de presentación (20 s): https://share.thomas.md/swimming/pitch/editorial/d.mp4?v=agi40
- Reproductor del modelo: https://share.thomas.md/swimming?model=v520
- Vídeo con desenfoque de fondo: https://kear9ofynjndqeod.public.blob.vercel-storage.com/swimming/2026-11-29/session_v5_43loops.mp4
- Código de entrenamiento: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/tools/biogpt/train_leon_m_gpu_v520.py
- Replay híbrido: https://share.thomas.md/swimming?model=hybrid
- Renderizador híbrido: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/hybrid.ts
- Primer giro (clip de referencia): https://kear9ofynjndqeod.public.blob.vercel-storage.com/swimming/2026-11-29/loop_01.mp4
- Documentación biomecánica: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/tools/biogpt/BIOMECHANICS.md
- Clips de referencia y temporización: https://github.com/Th0rgal/share.thomas.md/tree/main/app/swimming/references
- Serie de la sesión Oura: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/sessionData.ts
- Replay SWM5 precalculado: https://share.thomas.md/swimming/v5/session_v5_leon_m.bin
- Decodificador SWM5: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/sessionV5.ts
- Scorecard del modelo: https://github.com/Th0rgal/share.thomas.md/blob/main/public/swimming/v5/leon_m_v520_scorecard.json
- Checksum del checkpoint: https://github.com/Th0rgal/share.thomas.md/blob/main/app/swimming/tools/biogpt/artefacts/ckpt_best_leon_m_v520.pt.sha256
