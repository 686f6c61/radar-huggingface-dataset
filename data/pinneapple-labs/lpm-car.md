# PINNeAPPle-Labs/lpm-car

## Resumen

`lpm-car` es un modelo subrogado de física (surrogate model) desarrollado por PINNeAPPle-Labs dentro de su zoo de "Large Physics Models". No es un modelo de lenguaje: es una red neuronal que aproxima el campo de coeficiente de presión (Cp) sobre la superficie de un cuerpo de Ahmed, un benchmark clásico de aerodinámica automovilística. Dado un punto de diseño (ángulo de inclinación, altura libre al suelo y velocidad), el modelo predice el Cp en 1751 puntos de la superficie del cuerpo, sustituyendo una simulación CFD completa.

El modelo se entrena sobre una campaña RANS resuelta con OpenFOAM (simpleFoam con k-omega SST) y contiene únicamente 346.828 parámetros, lo que lo sitúa en la categoría de modelos ligeros desplegables en cualquier hardware. Su relevancia radica en el paradigma: sustituir simulaciones CFD costosas por inferencia neuronal para exploración de diseño en automoción, con un coste de entrenamiento de unos 15 minutos en un dispositivo MPS.

La versión publicada (v1.0.0) se marca explícitamente como experimental y con veredicto de confianza REVIEW (score 0,67, por debajo del umbral de 0,80). El autor la publica como base reproducible, no como modelo verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LargePhysicsModel (backbone de atención, 2 capas, 4 cabezas) |
| Parámetros totales | 346.828 (344.292 entrenables) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (regresión tabular / campo físico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parámetros de la arquitectura según la model card: `dim=3`, `n_fields=1`, `n_params=3`, `radii=[0.1, 0.4, 1.2]`, `n_freq=6`, `width=128`, `code=32`, `n_heads=4`, `backbone="attention"`, `attn_heads=4`, `attn_layers=2`.

## Arquitectura y entrenamiento

El modelo es un `LargePhysicsModel` con backbone basado en atención (2 capas de atención con 4 cabezas), anchura 128 y una representación latente de código de dimensión 32. Incorpora codificación de frecuencias (`n_freq=6`) y radios de vecindad multiescala (`[0.1, 0.4, 1.2]`) para capturar características locales y globales del campo sobre la superficie. La entrada combina parámetros de diseño, condiciones de operación, coordenadas de los puntos y normales, además de 21 características de vecindad por punto.

El entrenamiento se realizó sobre la campaña `ahmed_body_e2e` (54 ejecuciones RANS, malla L1 con cinco capas de prisma, 800 iteraciones, salidas promediadas entre 400 y 800). El conjunto de datos contiene 44 diseños (34 de entrenamiento, 10 de validación, con partición 75/25 y semilla 0). Cada diseño aporta 3 condiciones de operación, sumando 1751 puntos de superficie por diseño. El entrenamiento consumió 920,86 segundos en un dispositivo MPS. No se menciona RLHF, DPO ni técnicas de alineación, al no ser un modelo generativo de texto.

## Capacidades

- Predicción del campo de coeficiente de presión (Cp) sobre la superficie de un cuerpo de Ahmed a partir de parámetros de diseño y condiciones de operación.
- Regresión tabular/espacial: mapea entradas de 3 parámetros físicos a 1751 valores de Cp por diseño.
- Evaluación dentro de un rango de validez declarado: `slant_deg` en [0, 40], `clearance_mm` en [30, 80], `speed_ms` en [20, 60].
- Estimación de incertidumbre mediante dispersión entre cabezas de bootstrap (spread entre cabezas, no calibrado según el autor).
- Verificaciones físicas integradas (gates de conservación, contorno y residuo), aunque en esta versión no ejecutadas ("not run").
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Exploración de diseño aerodinámico en automoción: evaluar rápidamente el Cp superficial para combinaciones de inclinación, altura al suelo y velocidad dentro del rango válido, sustituyendo simulaciones RANS individuales en fases tempranas de diseño.
- Optimización de forma de carrocería: integrar el modelo como función objetivo en bucles de optimización (por ejemplo, descenso de gradiente sobre parámetros de diseño) gracias a su coste de inferencia mínimo.
- Generación de mapas de presión para visualización: producir distribuciones de Cp sobre la superficie para inspección cualitativa y comparación entre diseños candidatos.
- Detección de regímenes anómalos: usar la dispersión entre cabezas de bootstrap como indicador de baja confianza para señalar diseños que requieren validación CFD completa.
- Docencia y divulgación en aerodinámica computacional: demostrar el paradigma de modelos subrogados con un caso de referencia publicado (Ahmed body) y datos reproducibles.
- Prototipado de pipelines de surrogate modeling: servir como base reproducible (pesos, tarjeta, muestra held-out, hook de fine-tune) para experimentar con arquitecturas de física aumentada antes de escalar a campañas mayores.
- Precribado en campañas CFD: filtrar diseños prometedores antes de lanzar simulaciones RANS de alta fidelidad, reduciendo coste computacional del campaign completo.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto held-out (10 diseños):

| Métrica | Valor |
|---|---|
| heldout/relative_l2 | 0,1303 |
| heldout/relative_l2_p90 | 0,1540 |
| heldout/absolute_error_p90 | 0,1001 |
| heldout/constant_field_baseline_relative_l2 | 0,8815 |
| heldout/n_designs | 10 |
| campaign/held_out_relative_l2 | 0,1303 |
| campaign/held_out_relative_l2_p90 | 0,1532 |
| campaign/constant_field_baseline_relative_l2 | 0,8816 |
| campaign/n_designs | 10 |

El error relativo L2 de 0,1303 mejora sustancialmente la línea base de campo constante (0,8815), pero el peor de los 10 diseños held-out alcanza 0,1614 frente a la tolerancia de la familia de 0,14, lo que provoca el veredicto REVIEW. No se dispone de comparación con otros modelos subrogados en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (346.828 parámetros × 4 bytes ≈ 1,4 MB de pesos, más activaciones y buffers de puntos), despreciable para cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090), así como CPU y Apple Silicon (el entrenamiento se realizó en MPS). No requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU; el cuello de botella es el número de puntos de evaluación (1751 por diseño), no el modelo.
- Opciones de despliegue: PyTorch nativo (librería `pinneapple`), exportación a safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo). Existe una demo en Hugging Face Spaces para evaluación en navegador.
- Latencia y throughput: no disponibles de forma explícita; el coste de entrenamiento de 920 s en MPS sugiere inferencia en milisegundos por diseño, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos subrogados comparables de la misma familia o categoría con los que establecer una comparación cuantitativa (parámetros, contexto, rendimiento, licencia y disponibilidad). El propio zoo PINNeAPPle podría contener modelos análogos, pero no se detallan en la documentación facilitada.

## Limitaciones y advertencias

- El modelo se publica con veredicto REVIEW (score 0,67, por debajo del mínimo de 0,80): no es un modelo verificado y no debe usarse como tal sin revisión independiente.
- El peor diseño held-out (0,1614) supera la tolerancia de la familia (0,14), lo que indica fallo en el criterio de aceptación.
- La referencia es una RANS estacionaria con cierre totalmente turbulento: la estela no estacionaria de un coche real queda promediada, no resuelta.
- Modelo de media carrocería con plano de simetría y suelo móvil fijados por la campaña; no generaliza a configuraciones fuera de esas suposiciones.
- Las verificaciones físicas (conservación, contorno, residuo) figuran como "not run" en esta versión, por lo que no hay garantía de consistencia física de las predicciones.
- La dispersión entre cabezas de bootstrap no está calibrada como intervalo de confianza.
- Las métricas se recalculan sobre una muestra de 10 diseños del conjunto held-out; el número de conjunto completo de la campaña se reporta también sobre 10 diseños.
- Comportamiento fuera de los rangos declarados (`slant_deg` [0,40], `clearance_mm` [30,80], `speed_ms` [20,60]) no está caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y el veredicto REVIEW desaconsejan su uso en producción sin validación adicional.
- No disponible información sobre sesgos (no aplica en el sentido habitual de modelos de lenguaje), pero sí sobre riesgo de extrapolación fuera de la familia de geometrías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/lpm-car
- Dataset de entrenamiento: https://huggingface.co/datasets/PINNeAPPle-Labs/lpm-car-heldout
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo (Space): https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- Referencia del cuerpo de Ahmed: Ahmed, Ramm & Faltin (1984), "Some salient features of the time-averaged ground vehicle wake", SAE 840300 (no se proporciona URL directa).
