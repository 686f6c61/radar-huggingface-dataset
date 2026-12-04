# PINNeAPPle-Labs/lpm-airfoil

## Resumen

`lpm-airfoil` es un modelo de regresión tabular publicado por PINNeAPPle-Labs dentro de su zoo de "Large Physics Models" (LPM). No es un modelo de lenguaje: es un surrogate model que aproxima el campo de presiones (coeficiente de presión, Cp) sobre la superficie de un perfil alar de la familia Joukowski con curvatura, a partir de tres parámetros de diseño: espesor, curvatura y ángulo de ataque. La salida es una distribución de Cp sobre 120 puntos de la superficie del cuerpo.

El modelo resuelve un problema clásico de aerodinámica computacional: en lugar de ejecutar una simulación numérica para cada diseño, predice el campo de superficie de forma casi instantánea dentro de los límites declarados de la familia geométrica. Está pensado para exploración de diseño en UAV, turbinas eólicas y secciones de compresor, donde se necesita evaluar muchos puntos del espacio de diseño rápidamente.

Técnicamente es un modelo pequeño (527.346 parámetros totales en safetensors, 340.964 entrenables) con backbone de atención y cuatro cabezas bootstrap. La model card declara explícitamente que la puerta de precisión (gate accuracy) ha fallado y que el modelo se publica en estado experimental con veredicto REVIEW, por lo que no debe tratarse como un modelo verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LargePhysicsModel (backbone de atención, 2 capas, 4 cabezas, dim 2, code 32, width 128, n_freq 6, radios [0.1, 0.4, 1.2]) |
| Parametros totales | 527.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se implementa con la clase `LargePhysicsModel` de la librería `pinneapple`. La configuración declarada incluye un backbone de atención con 2 capas y 4 cabezas, dimensión de entrada 2, código latente de 32, anchura 128, 6 frecuencias y tres radios de soporte ([0.1, 0.4, 1.2]). La salida es un campo escalar (Cp) sobre los puntos de la superficie del perfil. El modelo incorpora 15 características de vecindad por punto (`n_neighbourhood_features`) y utiliza 4 cabezas bootstrap cuyo reparto se interpreta como banda de incertidumbre.

El conjunto de entrenamiento es sintético y se genera analíticamente con la transformación conforme de Joukowski y la condición de Kutta (flujo potencial exacto, incompresible, no viscoso, irrotacional, 2D y estacionario). El dataset completo contiene 3.600 diseños sobre 900 geometrías con 4 condiciones por geometría; el split es aleatorio por geometría con semilla 0, fracción de holdout 0,25 (2.700 diseños de entrenamiento, 900 de validación). El entrenamiento se realizó en un dispositivo MPS durante 2.901,573 segundos. Las métricas publicadas se recalculan sobre una muestra de 150 diseños del conjunto de validación; el número completo de campaña (900 diseños) se reporta aparte.

## Capacidades

- Predicción del campo de Cp en la superficie de perfiles Joukowski con curvatura, dado espesor, curvatura y ángulo de ataque.
- Regresión tabular con salida de campo sobre 120 puntos de superficie por diseño.
- Estimación de incertidumbre mediante reparto entre cabezas bootstrap (banda, no calibrada según la model card).
- Evaluación de múltiples diseños en lote dentro del rango de validez declarado.
- Integración con el zoo de PINNeAPPle y la demo web del proyecto para probar entradas propias en el navegador.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Exploración de diseño de perfiles en UAV: barrer combinaciones de espesor, curvatura y ángulo de ataque dentro de los límites declarados para identificar configuraciones con distribuciones de Cp favorables antes de validar con un solver.
- Precribado en turbinas eólicas y secciones de compresor: usar el surrogate como filtro rápido de candidatos y reservar la simulación CFD de alta fidelidad para los diseños que pasen el cribado.
- Docencia de aerodinámica: comparar la predicción del modelo con la solución analítica de Joukowski para ilustrar el efecto de la curvatura y el ángulo de ataque en la distribución de presiones.
- Generación de datasets sintéticos aumentados: producir campos de Cp aproximados para preentrenar o aumentar otros modelos, siempre que se acepte el error medido del surrogate.
- Prototipado de pipelines de surrogate modeling: servir como base reproducible (pesos, card, muestra de validación y hook de fine-tune) para equipos que quieran construir su propio LPM sobre la misma infraestructura.
- Integración en herramientas de diseño paramétrico: llamar al modelo desde scripts de optimización para evaluar muchos puntos del espacio de diseño con latencia baja, teniendo en cuenta que la puerta de precisión ha fallado y que el uso en producción requiere revisión independiente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| heldout/relative_l2 (150 diseños) | 0,1029 |
| heldout/relative_l2_p90 | 0,5404 |
| heldout/absolute_error_p90 | 0,3981 |
| heldout/constant_field_baseline_relative_l2 | 0,9759 |
| campaign/held_out_relative_l2 (900 diseños) | 0,1076 |
| campaign/held_out_relative_l2_p90 | 0,5990 |
| campaign/constant_field_baseline_relative_l2 | 0,9770 |

El error relativo L2 medio ronda el 10 % frente a la referencia analítica, pero el percentil 90 supera el 50 %, lo que indica una cola de diseños con error alto. El peor de los 150 diseños almacenados alcanza 1,3175 frente a la tolerancia declarada de 0,13, motivo por el que la puerta de precisión falla. El veredicto de confianza es REVIEW con puntuación 0,67 (por debajo del mínimo de 0,80) y cobertura del 100 %. Las puertas de conservación, contorno y residuo no se ejecutaron.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB; el modelo tiene 527.346 parámetros y los pesos caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizó en MPS (Apple Silicon), lo que sugiere que también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 1 GB de memoria.
- Opciones de despliegue: la librería `pinneapple` (instalable desde el repositorio de GitHub del proyecto); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lpm-airfoil | 527.346 | no aplica | Surrogate de Cp sobre perfiles Joukowski | Apache 2.0 | Hugging Face |
| Surrogates CFD tradicionales (p. ej. redes fully-connected sobre mallas) | no disponible | no aplica | Regresión campo a campo | variable | variable |
| Solver analítico de Joukowski | no aplica | no aplica | Solución exacta de flujo potencial | no aplica | implementación propia |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- La puerta de precisión ha fallado: el error relativo L2 en el peor diseño de validación (1,3175) supera ampliamente la tolerancia declarada (0,13).
- El veredicto de confianza es REVIEW con puntuación 0,67, por debajo del mínimo de 0,80; el modelo se publica como base experimental reproducible, no como modelo verificado.
- Las puertas de conservación, contorno y residuo no se ejecutaron, por lo que no hay garantías físicas más allá del error medido.
- La referencia es analítica (flujo potencial incompresible, no viscoso, irrotacional, 2D y estacionario): no captura capa límite, separación ni resistencia por presión, y la concordancia con solvers o datos medidos para geometrías de esta familia no está verificada.
- El reparto entre cabezas bootstrap no está calibrado como banda de incertidumbre.
- El comportamiento fuera de los límites declarados (espesor en [-0,09, -0,01], curvatura en [0,0, 0,06], ángulo de ataque en [-4,0, 14,0]) no está caracterizado.
- El conjunto de validación completo se usa también en la ronda de refinamiento, sin split bloqueado, lo que puede inflar ligeramente las métricas.
- Uso comercial permitido por la licencia Apache 2.0, pero el estado experimental y el veredicto REVIEW desaconsejan su uso en producción sin revisión independiente.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/lpm-airfoil
- Dataset de validación: https://huggingface.co/datasets/PINNeAPPle-Labs/lpm-airfoil-heldout
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo: https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
