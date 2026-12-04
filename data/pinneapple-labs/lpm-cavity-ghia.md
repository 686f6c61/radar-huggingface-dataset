# PINNeAPPle-Labs/lpm-cavity-ghia

## Resumen

`lpm-cavity-ghia` es un modelo subrogado de física (surrogate model) desarrollado por PINNeAPPle-Labs, diseñado para predecir los campos de velocidad `u` y `v` en las líneas centrales de la cavidad de Ghia (Ghia, Ghia & Shin, 1982), un caso clásico de referencia en dinámica de fluidos computacional (CFD). El modelo recibe dos parámetros de diseño (`aspect`, `reynolds`) y devuelve los campos de velocidad sobre 128 puntos por diseño, sustituyendo la resolución numérica de las ecuaciones de Navier-Stokes incompresibles mediante un solver como OpenFOAM.

Se trata de un modelo de tipo `LargePhysicsModel` con backbone de atención, 358.122 parámetros totales (341.480 entrenables) y una arquitectura compacta de 2 capas de atención con 4 cabezas. Forma parte del zoo PINNeAPPle y se distribuye como modelo experimental en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que demuestra un flujo completo de entrenamiento y validación de modelos subrogados con verificación física, aunque su estado de confianza es "REVIEW" (score 0,67), por debajo del umbral de 0,80 exigido para considerarse verificado.

El modelo está pensado para ingenieros e investigadores que necesiten evaluar rápidamente campos de flujo en una familia paramétrica de cavidades sin ejecutar un solver completo, con la advertencia explícita de que no debe usarse en producción sin una revisión independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LargePhysicsModel con backbone de atención (2 capas, 4 cabezas, dim 2, width 128, code 32) |
| Parámetros totales | 358.122 (341.480 entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura `LargePhysicsModel` con backbone de atención: dimensión de entrada 2 (los parámetros `aspect` y `reynolds`), 2 campos de salida (`u`, `v`), 1 parámetro de condicionamiento, radios multiescala `[0.1, 0.4, 1.2]`, 6 frecuencias, anchura 128, código latente de 32 dimensiones, 4 cabezas de atención y 2 capas de atención. El modelo incorpora 15 características de vecindad por punto y opera sobre 128 puntos por diseño.

El entrenamiento se realizó sobre un dataset de 320 diseños (160 geometrías, 2 condiciones por geometría), con una partición aleatoria por geometría fijada por semilla: 240 diseños de entrenamiento (120 geometrías) y 80 de validación (40 geometrías), con fracción de holdout de 0,25. El entrenamiento consumió 145,8 segundos en un dispositivo MPS. La validación se apoya en una referencia de Navier-Stokes 2D incompresible estacionario resuelta con OpenFOAM simpleFoam (malla uniforme de 64 células por altura, residuo 1e-6), verificada contra las tablas I y II de Ghia et al. (1982) para Re 100-10000. Las suposiciones del solver son: laminar, incompresible, 2D (una celda de grosor con parches empty) y estacionario.

## Capacidades

- Predicción de campos de velocidad `u` y `v` en las líneas centrales de la cavidad de Ghia sobre 128 puntos por diseño.
- Regresión tabular condicionada por dos parámetros de diseño: relación de aspecto (`aspect`, rango [0.7, 1.4]) y número de Reynolds (`reynolds`, rango [100, 1000]).
- Evaluación de la familia paramétrica de cavidades dentro de los límites geométricos y operativos declarados.
- Proporciona bandas de incertidumbre mediante el spread entre cabezas de bootstrap (calibración no verificada).
- Verificación física integrada: el modelo incluye comprobaciones de conservación, frontera y residuo (aunque las puertas de conservación, frontera y residuo no se ejecutaron en esta release).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico especializado, no un modelo de lenguaje.

## Casos de uso

- Exploración rápida de diseños en CFD: un ingeniero puede barrer el espacio de parámetros (`aspect` entre 0,7 y 1,4, `reynolds` entre 100 y 1000) y obtener campos de velocidad en milisegundos en lugar de lanzar un solver OpenFOAM por cada diseño, lo que acelera la fase de exploración preliminar.
- Generación de superficies de respuesta: el modelo permite construir mapas de `u` y `v` en función de Reynolds y relación de aspecto para identificar regímenes de interés antes de una simulación de alta fidelidad.
- Validación cruzada de solvers: al estar verificado contra las tablas de Ghia et al. (1982), puede usarse como referencia rápida para comprobar que un nuevo solver o malla reproduce los perfiles esperados en la cavidad clásica.
- Docencia y formación en CFD: sirve como ejemplo didáctico de modelo subrogado con verificación física, mostrando el flujo completo desde datos de solver hasta predicción con bandas de incertidumbre.
- Prototipado de pipelines de surrogate modeling: al ser reproducible (pesos, tarjeta, muestra de holdout y hook de fine-tune), puede usarse como base para entrenar modelos subrogados en otras familias de geometrías.
- Investigación en modelos físicos aumentados: el modelo incorpora comprobaciones de conservación y residuo, lo que permite estudiar cómo se comportan las puertas de validación física en modelos de este tipo.
- Evaluación de calibración de incertidumbre: el spread entre cabezas de bootstrap permite analizar la calibración de la incertidumbre en modelos subrogados, aunque el autor advierte que no está verificada.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| heldout/relative_l2 | 0,0873 |
| heldout/relative_l2_p90 | 0,1025 |
| heldout/absolute_error_p90 | 0,0351 |
| heldout/constant_field_baseline_relative_l2 | 0,9788 |
| heldout/n_designs | 80 |
| campaign/held_out_relative_l2 | 0,0873 |
| campaign/held_out_relative_l2_p90 | 0,1024 |
| campaign/constant_field_baseline_relative_l2 | 0,9789 |
| campaign/n_designs | 80 |

El error relativo L2 en holdout (0,0873) mejora notablemente la línea base de campo constante (0,9788), pero el peor de los 80 diseños almacenados alcanza 0,2333 frente a la tolerancia de la familia de 0,1, lo que supone un fallo en la puerta de precisión. El score de confianza es 0,67, por debajo del mínimo de 0,80.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 358.122 parámetros y se entrenó en un dispositivo MPS (Apple Silicon), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; se entrenó en MPS, por lo que funciona en Apple Silicon y en GPUs NVIDIA/AMD convencionales.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la librería `pinneapple` (no disponible en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje); el demo del zoo PINNeAPPle permite evaluar entradas en el navegador.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo requirió 145,8 segundos en MPS, lo que sugiere una inferencia del orden de milisegundos por diseño.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (surrogate models para la cavidad de Ghia) en la información proporcionada. El modelo se enmarca en el zoo PINNeAPPle junto con otras familias de modelos físicos, pero no se detallan alternativas concretas con parámetros, contexto o rendimiento comparable.

## Limitaciones y advertencias

- La puerta de precisión (gate accuracy) falló: el peor de los 80 diseños de holdout alcanza un error relativo L2 de 0,2333 frente a la tolerancia de 0,1 de la familia.
- El score de confianza es 0,67, por debajo del mínimo de 0,80, y la decisión es REVIEW: no es un modelo verificado y no debe usarse como tal sin revisión independiente.
- Las puertas de conservación, frontera y residuo no se ejecutaron en esta release.
- La calibración del spread entre cabezas de bootstrap no está verificada.
- El modelo solo es válido dentro de los límites declarados: `aspect` en [0,7, 1,4] y `reynolds` en [100, 1000]; fuera de ellos el comportamiento no está garantizado.
- La verificación contra Ghia et al. (1982) solo es válida para relación de aspecto 1; con otra relación de aspecto el campo es del solver y la tabla no se aplica.
- Por encima de Re 1000 el solver estacionario no tiene solución en estas mallas y el caso se rechaza.
- El solver de referencia asume flujo laminar, incompresible, 2D y estacionario; la cavidad real de Ghia es un tanque 3D.
- Las métricas se recalculan sobre una muestra de 80 diseños del conjunto de holdout, no sobre el conjunto completo.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y el fallo de la puerta de precisión desaconsejan su uso en producción sin validación adicional.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero el modelo puede producir campos que parecen convergidos fuera de su rango de validez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/lpm-cavity-ghia
- Dataset de entrenamiento: https://huggingface.co/datasets/PINNeAPPle-Labs/lpm-cavity-ghia-heldout
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo PINNeAPPle: https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- Referencia de validación: Ghia, Ghia & Shin (1982), J. Comput. Phys. 48(3) 387-411
