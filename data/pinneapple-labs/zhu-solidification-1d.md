# PINNeAPPle-Labs/zhu-solidification-1d

## Resumen

`zhu-solidification-1d` es un modelo surrogate de física, no un modelo de lenguaje. Se trata de una red neuronal tipo PINN (physics-informed neural network) entrenada para resolver un problema de solidificación unidimensional con interfaz nítida (sharp-interface), en el régimen de similitud descrito por Zhu et al. en *Computational Mechanics* (2020), sección 4.1. Lo desarrolla PINNeAPPle-Labs como parte de su zoo de modelos físicos, y su función es sustituir una resolución numérica iterativa (búsqueda de raíces sobre la solución de similitud de Stefan) por una evaluación directa de red neuronal.

El modelo es extremadamente compacto: 10.593 parámetros totales en el checkpoint safetensors, de los cuales solo 3.533 son entrenables. La arquitectura son tres redes ModifiedMLP (ancho 18, tres capas, seis features de Fourier) con una construcción de extremo restringido que impone las dos temperaturas de baño y dos escalares que representan la temperatura de contacto y el frente móvil. Se distribuyen tres semillas (42, 43, 44) y la dispersión entre ellas se reporta como incertidumbre.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos surrogate de dominio científico empaquetados con verificación de física, rangos de validez declarados y validación reproducible. El entrenamiento declarado es de apenas 15,8 segundos, y el modelo se distribuye con checks de SHA-256, un informe de confianza y un demo en navegador. No es un modelo de propósito general ni compite con LLMs; su interés es metodológico y de ingeniería de manufactura aditiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModifiedMLP (3 miembros, endpoint-constrained, similarity construction); ancho 18, 3 capas, 6 Fourier features |
| Parametros totales | 10.593 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular/regresión, entrada escalar `eta`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y state_dict PyTorch) |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), PyTorch `state_dict` (`weights.pt`), ONNX (grafo con pre/post-procesado, sin checks) |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres redes ModifiedMLP de ancho 18 y tres capas, cada una con seis features de Fourier para representar la coordenada de similitud `eta = x/(0.01·sqrt(t))` (con x, t en unidades SI). La construcción impone restricciones de extremo: las dos temperaturas de baño entran como condiciones y dos escalares codifican la temperatura de contacto y el frente móvil. La física se integra por regiones con erf/erfc para d(theta)/d(eta) y se impone el balance de Stefan en la interfaz: rho·L·SCALE²/(2·DT)·front = salto de flujo.

El entrenamiento es data-free en el sentido de que no se usaron etiquetas de temperatura ni del frente: la red aprende la solución del problema de Stefan por construcción física y consistencia. El dataset asociado (`PINNeAPPle-Labs/zhu-solidification-1d-reference`) actúa como referencia de validación, no como corpus supervisado. Se entrenaron tres semillas independientes y la desviación entre sus predicciones se expone como `temperature_std_k`. El coste declarado es de 15,8 segundos de entrenamiento y 3.533 parámetros entrenables.

## Capacidades

- Regresión tabular de una entrada (`eta`, adimensional) a dos salidas (`temperature_k` en kelvin y `temperature_std_k` en kelvin).
- Predicción de la temperatura del campo de similitud para solidificación 1-D con interfaz nítida.
- Estimación de incertidumbre vía dispersión entre las tres semillas del ensemble.
- Verificación de rango de validez: `model.in_range(inputs)` avisa si `eta` cae fuera de [-8,0, 8,0].
- Checks de física integrados: el pipeline comprueba el balance de Stefan y las condiciones de contorno.
- Recuperación de los dos escalares de la construcción (temperatura de contacto y frente móvil), aunque no se exponen como salidas directas en la tabla de la model card.
- Validación reproducible: `pp.zoo.validate(model)` reproduce las métricas de la card y devuelve veredicto (APPROVED, score 1,00, cobertura 100%).
- No soporta tool calling, agentes, multilingüismo, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- **Surrogate rápido en simulación de manufactura aditiva:** sustituir la resolución iterativa del problema de Stefan 1-D por una evaluación de red en microsegundos dentro de un bucle de optimización de parámetros de proceso (temperaturas de baño, propiedades térmicas), donde la latencia de un solver numérico sería prohibitiva para barridos amplios.
- **Validación cruzada de solvers numéricos:** usar el modelo como referencia independiente (entrenado sin etiquetas) para detectar discrepancias en implementaciones propias del problema de solidificación de Zhu et al. §4.1, comparando contra la solución por búsqueda de raíces.
- **Docencia y prototipado de PINNs:** el modelo es un ejemplo mínimo (3.533 parámetros entrenables, 15,8 s de entrenamiento) para ilustrar construcciones endpoint-constrained, ensembles con incertidumbre y verificación física en un curso o tutorial.
- **Análisis de sensibilidad de la temperatura de contacto:** evaluar cómo varía `temperature_k` y su banda de incertidumbre al barrer `eta` en [-8, 8], útil para estudiar la sensibilidad del frente de solidificación a las condiciones de baño.
- **Integración en pipelines de control de proceso (offline):** como componente de un gemelo digital de solidificación que estime el perfil térmico en el régimen de similitud antes de lanzar una simulación 3-D completa, filtrando configuraciones inviables.
- **Generación de datasets sintéticos etiquetados:** usar el modelo, junto con su referencia, para poblar tablas de temperatura vs `eta` en estudios de incertidumbre o para preentrenar modelos surrogate más grandes.
- **Verificación de reproducibilidad en CI:** el paquete rechaza ficheros cuyo SHA-256 no coincide con el manifiesto y `pp.zoo.evaluate` recalcula todas las métricas; sirve como caso de prueba de pipelines de validación de modelos científicos.

## Benchmarks y rendimiento

Datos de validación declarados en la model card (recalculados por el zoo sobre la referencia empaquetada):

| Metrica | Valor |
|---|---|
| heldout/rmse_k | 0,003234153461217846 |
| heldout/max_abs_error_k | 0,012211852897735298 |
| heldout/front_relative_error | 0,0 |
| heldout/n | 1501 |
| RMSE de temperatura del estudio original | 0,0063 K |
| Coeficiente de frente del estudio original | 0,007095375 m/sqrt(s) |

No se han publicado resultados comparativos frente a otros modelos surrogate en la informacion disponible. Las cifras anteriores son del propio autor y de la referencia numérica independiente del mismo problema de Stefan.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB (10.593 parámetros en float32 más buffers de normalización y features de Fourier); cabe en cualquier GPU, CPU o incluso en el navegador.
- GPU recomendadas: ninguna en particular; el modelo corre en CPU sin problema. Una RTX 4090 o A100 no aportan ventaja medible a esta escala.
- Cabe en cualquier GPU consumer (incluidas integradas) y en entornos sin GPU.
- Opciones de despliegue: librería `pinneapple` (`pp.zoo.load`), PyTorch nativo cargando `weights.pt` con `torch.load(weights_only=True)`, safetensors vía `pinneapple_hub.zoo.export.load_safetensors`, ONNX (grafo con pre/post-procesado, sin checks de física), y el Space de demo `PINNeAPPle-Labs/zoo-demo` para inferencia en navegador.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño, la latencia por consulta es del orden de microsegundos a milisegundos en CPU y el throughput es dominado por el overhead del framework, no por el cómputo.
- No compatible con Hugging Face Inference Providers (`inference: false`), ya que la predicción requiere codificación, normalización, desnormalización y checks de física que el widget no ejecuta.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos surrogate de solidificación 1-D comparables en la información proporcionada. Como referencia de categoría, se compara con el solver numérico original y con la alternativa genérica de PINN:

| Criterio | zhu-solidification-1d | Solver numérico (búsqueda de raíces) | PINN espacio-temporal genérica |
|---|---|---|---|
| Parametros | 10.593 | no aplica | típicamente 10^4–10^6 |
| Contexto / dominio | `eta` en [-8, 8] | cualquier dominio resoluble | depende del entrenamiento |
| Error reportado | RMSE 0,0032 K; max 0,0122 K | exactitud de máquina | no disponible |
| Incertidumbre | sí (3 semillas) | no | rara vez |
| Checks de física | sí (Stefan, rango) | implícitos | no estandarizados |
| Licencia | Apache 2.0 | variable | variable |
| Disponibilidad | Hugging Face + zoo | código propio | variable |

La comparación con PINNs espacio-temporales es cualitativa: la model card indica explícitamente que este modelo es el caso de similitud 1-D del paper, no su red espacio-temporal sin restricciones ni el benchmark 3-D AMB2018-02.

## Limitaciones y advertencias

- Solo cubre el caso de similitud 1-D de la sección 4.1 del paper de Zhu et al.; no es la red espacio-temporal sin restricciones ni el benchmark 3-D AM-Bench 2018-02.
- Rango de validez restringido a `eta` en [-8,0, 8,0]; fuera de él, `predict` emite aviso y las predicciones no son fiables.
- El régimen válido es el de similitud del paper (grafito / Al sólido / Al líquido), no el experimento 3-D AM-Bench 2018-02.
- La interfaz se reporta solo a través de los dos escalares de la construcción; no hay etiquetas de temperatura ni de frente usadas en entrenamiento, lo que limita la interpretabilidad directa.
- Posible sesgo de construcción: al imponer condiciones de extremo y física, el modelo puede ajustar bien dentro del régimen pero degradarse ante cambios de propiedades térmicas no contemplados.
- Riesgo de extrapolación silenciosa si se ignoran los avisos de rango; el paquete avisa, pero el ONNX no lleva los checks.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como experimental; no hay garantías de exactitud fuera de la validación reportada.
- No apto para producción como sustituto de simulación 3-D en decisiones críticas sin validación adicional contra el solver de referencia.
- Sin soporte de inferencia en el Hub; requiere la librería `pinneapple` o el Space de demo.
- Las métricas de la card son recalculadas por el zoo sobre la referencia empaquetada; los números del estudio original (RMSE 0,0063 K) difieren de los de validación del zoo (0,0032 K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/zhu-solidification-1d
- Dataset de referencia: https://huggingface.co/datasets/PINNeAPPle-Labs/zhu-solidification-1d-reference
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo (Space): https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- Paper de referencia: Zhu et al., Comput Mech (2020), doi:10.1007/s00466-020-01952-9, §4.1
- DOI software PINNeAPPle (Zenodo): 10.5281 (referencia truncada en la model card; no se dispone del identificador completo)
