# PxALabs/irg-planted-grammar

## Resumen

irg-planted-grammar es un repositorio de artefactos de investigación del proyecto *Interpretable Regulatory Genomics* (cuaderno 22, experimento W2.3), publicado por PxALabs. No es un modelo predictivo de genómica regulatoria, sino el conjunto de pesos entrenados para un benchmark sintético que pregunta qué familias de modelos pueden aprender una regla de gramática (dos motivos sintéticos de 8 pb con un espaciado, orden u orientación fijos) plantada en ventanas de fondo reales de GM12878 con contenido GC emparejado.

El repositorio contiene 264 ficheros de modelo (132 `state_dict` de PyTorch y 132 modelos XGBoost en formato UBJ) correspondientes a las celdas con 3.000 pares de entrenamiento, junto con tablas de resultados, el protocolo fijado y un manifiesto SHA-256. Las familias evaluadas son ShallowCNN, AttnCNN, DilatedCNN (7 bloques residuales con dilataciones 1-64 y campo receptivo de unos 260 pb) y tres variantes de XGBoost sobre composición de 1-3-meros, frecuencias de 6-meros y k-meros espaciados.

Su relevancia es metodológica: el resultado precomprometido H1 (la CNN supera a XGBoost en espaciados superiores a 6 pb) se cumple en 7 de 7 celdas, pero el propio autor advierte que se cumple por construcción, ya que las características k-meras no pueden representar distancias mayores que su propio span. El valor está en la auditoría de baselines y en el material didáctico, no en aplicaciones biológicas reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (ShallowCNN, AttnCNN, DilatedCNN con 7 bloques residuales, dilataciones 1-64) y XGBoost (composición 1-3-meros, 6-meros, k-meros espaciados) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 500 pb (recorte central); campo receptivo del DilatedCNN de unos 260 pb |
| Tipos de cuantización | no disponible (pesos en `state_dict` de PyTorch y UBJ de XGBoost) |
| Idiomas soportados | no disponible (modelo genómico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch `state_dict`) y `.ubj` (XGBoost universal binary JSON) |

## Arquitectura y entrenamiento

El benchmark planta dos 8-meros sintéticos fijos (`ACTAGTCA` y `GGTATCCT`) en ventanas de fondo de GM12878 emparejadas por contenido GC, con recorte central de 500 pb y eliminación de ventanas que contengan los motivos o su reverso complementario. Los positivos colocan el motivo A seguido del B en la misma hebra con un hueco `g` en posición aleatoria. Los negativos se construyen sobre el mismo fondo y se dividen en cuatro brazos: `spacing` (mismos motivos y hebra, hueco muestreado en 0-120 con |gap - g| >= 2), `order` (B antes que A en el mismo hueco), `orientation` (B sustituido por su reverso complementario) y `presence` (control sin motivos).

Se entrenaron tres familias CNN con hiperparámetros fijos y sin búsqueda: ShallowCNN y AttnCNN (arquitecturas del cuaderno 07) y DilatedCNN, nueva, con 7 bloques residuales y dilataciones de 1 a 64 que cubren un campo receptivo de aproximadamente 260 pb. Como baselines se usaron tres XGBoost con 800 árboles sobre composición de 1-3-meros, frecuencias de 6-meros y tres máscaras de k-meros espaciados. El protocolo fija 2 semillas, 1.000 pares de validación y 2.000 de test por celda, 40 épocas máximas (duplicadas para celdas de 500 pares) y bootstrap de 300 réplicas. La selección de modelo usa solo AUROC de validación y la AUROC de test se calcula sobre el ensemble de semillas, sin promediado de reverso complementario.

## Capacidades

- Clasificación binaria de secuencias de ADN sintéticas de 500 pb según la presencia o violación de una regla de gramática de motivos.
- Representación de reglas de espaciado, orden y orientación entre dos motivos de 8 pb, con campo receptivo suficiente en el caso del DilatedCNN (unos 260 pb).
- Detección de señal de presencia de motivos sin regla de distancia (brazo `presence`, AUROC 1.000 en CNN y XGBoost).
- Baseline interpretable mediante XGBoost sobre características k-meras, útil para comparar contra modelos neuronales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Reproducción del experimento W2.3: cargar los `state_dict` y los `.ubj` con el protocolo de `results/protocol.json` para replicar las AUROC de `results/grammar_map.csv` y verificar el manifiesto SHA-256.
- Auditoría de baselines en genómica computacional: usar la tabla `grammar_map.csv` para ilustrar cuándo un modelo k-mero queda en azar por limitación de span y cómo un campo receptivo mayor lo resuelve.
- Material docente sobre resultados por construcción: el caso `spacing` con g > 6 sirve para explicar por qué una comparación favorable a la CNN no constituye evidencia contra modelos k-meros en general.
- Diseño de benchmarks sintéticos controlados: el esquema de brazos (spacing, order, orientation, presence) con fondos emparejados por GC y negativos de composición igualada es reutilizable como plantilla metodológica.
- Estudio de arquitecturas con atención frente a convolución pura en secuencias cortas: comparar AttnCNN y DilatedCNN en las celdas guardadas para analizar diferencias de AUROC y tiempos de ejecución (`cell_times.csv`).
- Verificación de reglas de decisión precomprometidas: `decision.json` documenta las puertas de validez (a) y (b), útil como ejemplo de práctica de pre-registro en experimentos de machine learning.

## Benchmarks y rendimiento

AUROC de test, brazo `spacing`, 3.000 pares de entrenamiento (redondeado a 3 decimales, según `results/grammar_map.csv`):

| g | ShallowCNN | AttnCNN | DilatedCNN | XGB 6-mer | XGB spaced | XGB composición |
|--:|--:|--:|--:|--:|--:|--:|
| 0 | 1.000 | 1.000 | 1.000 | 0.998 | 1.000 | 0.581 (puerta falla) |
| 4 | 1.000 | 1.000 | 1.000 | 0.519 | 0.997 | 0.498 |
| 6 | 1.000 | 1.000 | 1.000 | 0.497 | 0.707 | 0.499 |
| 8 | 0.999 | 1.000 | 1.000 | 0.509 | 0.497 | no disponible |

Resultado de la regla precomprometida: 7 de 7 celdas cumplen el criterio (gap >= 0.05 con cota inferior del IC > 0), veredicto "H1 (CNN wins)". La puerta (b) del brazo `presence` pasa (mejor CNN y mejor XGBoost ambos 1.000). La puerta (a) falla en g = 0 (XGBoost de composición 0.581), por lo que ese hueco no se interpreta; todas las celdas primarias (g > 6) pasan. El autor subraya que H1 se cumple por construcción, dado que las características de 6-meros y k-meros espaciados no pueden representar distancias superiores a su span.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,1 GB y los modelos son CNN pequeñas y ensembles de XGBoost, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superior) es suficiente para cargar los `state_dict`.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del repositorio.
- Opciones de despliegue: PyTorch para los `.pt`; la librería XGBoost para los `.ubj`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; `results/cell_times.csv` recoge el tiempo de pared por celda de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Familia | Parámetros | Contexto | AUROC en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| irg-planted-grammar (DilatedCNN) | CNN con dilataciones | no disponible | 500 pb | 1.000 en g = 0-8 | MIT | Hugging Face |
| irg-planted-grammar (ShallowCNN) | CNN superficial | no disponible | 500 pb | 0.999-1.000 en g = 0-8 | MIT | Hugging Face |
| irg-planted-grammar (XGB spaced) | XGBoost k-meros espaciados | no disponible | limitado al span de las máscaras | 0.497-1.000 según g | MIT | Hugging Face |
| irg-planted-grammar (XGB composición) | XGBoost 1-3-meros | no disponible | sin información de distancia | 0.498-0.581 | MIT | Hugging Face |

No se dispone de comparación con modelos externos de genómica regulatoria en la información proporcionada.

## Limitaciones y advertencias

- Los modelos son artefactos de un benchmark sintético y no predicen actividad regulatoria real; los motivos no son factores de transcripción reales y nunca se entrenaron ni evaluaron con etiquetas regulatorias reales.
- Uso no previsto explícito: puntuar ADN real, predecir actividad regulatoria, inferir gramática real de factores de transcripción o cualquier uso clínico o diagnóstico.
- El resultado favorable a la CNN se cumple por construcción: las características k-meras no pueden representar distancias mayores que su span, lo que limita la generalización del hallazgo.
- La puerta de validez (a) falla en g = 0 (XGBoost de composición 0.581), por lo que ese hueco no debe interpretarse.
- Solo se guardaron como modelos las celdas con 3.000 pares; las celdas de 500 pares aparecen únicamente en las tablas de resultados.
- Riesgo de alucinación y sesgos: no aplica en el sentido lingüístico, pero existe riesgo de sobreinterpretación de las AUROC perfectas como evidencia de capacidad biológica.
- Licencia MIT, que permite uso comercial del código y los pesos, aunque el uso previsto sigue siendo la reproducción y auditoría del experimento.
- El emparejamiento por contenido GC y la eliminación de ventanas con los motivos o su reverso complementario condicionan la distribución de los fondos; los resultados no son extrapolables a otras composiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PxALabs/irg-planted-grammar
- Dataset asociado: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
