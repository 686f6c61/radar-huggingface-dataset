# tysirai/UrFound-IDRiD-DME

## Resumen

UrFound-IDRiD-DME es un modelo de clasificación multimodal de imágenes retinográficas publicado por TysirAI (usuario `tysirai` en Hugging Face) el 23 de diciembre de 2026. Se trata de un modelo de tipo *hosted*, es decir, un grafo de inferencia gestionado por la librería propia de TysirAI, que reutiliza el codificador visual UrFound (Yu et al., MICCAI 2024) y le añade una cabeza lineal para clasificar el riesgo de edema macular diabético (DME) en tres grados (0 a 2) según la escala del dataset IDRiD.

El modelo no entrena el backbone: carga los pesos originales de `yyyyk/UrFound` en el commit `44c2700f` (verificados por SHA-256) y solo aloja la cabeza de clasificación, una regresión logística de scikit-learn ajustada sobre las 413 imágenes del split oficial de entrenamiento de IDRiD. La relevancia práctica es acotada pero clara: proporciona un punto de referencia reproducible y ligero (cabeza de pocos kilobytes) para clasificación de retinopatía con un codificador fundacional oftalmológico, con licencia MIT y métricas declaradas sobre el protocolo público de IDRiD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual UrFound (modelo fundacional de retina, knowledge-guided masked modeling) con cabeza lineal de regresión logística multiclase |
| Parametros totales | no disponible (solo se aloja la cabeza; el codificador externo no declara recuento verificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por clasificación, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (código y pesos); datos de entrenamiento: varios de FLAIR y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (cabeza alojada); el codificador se carga externamente desde `yyyyk/UrFound` en formato `.pth` |

## Arquitectura y entrenamiento

El modelo es una composición en dos etapas. La primera es el codificador `tysirai/UrFound@v1`, sin cambios, derivado del trabajo *UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling* (Yu et al., MICCAI 2024), preentrenado con modelado enmascarado guiado por conocimiento sobre los datasets de preentrenamiento del proyecto FLAIR y sobre `tysirai/RFMiD-Cls@v1`. La segunda etapa es una cabeza de regresión logística de scikit-learn (C = 0.01) con estandarización de características incorporada en la propia cabeza, ajustada sobre las 413 imágenes del split de entrenamiento oficial de IDRiD. El hiperparámetro C se seleccionó maximizando quadratic kappa sobre una submuestra de 41 imágenes (semilla 0), dado que el split oficial de IDRiD no incluye validación.

No se ha aplicado RLHF, fine-tuning completo del backbone ni ninguna innovación de inferencia (no hay decodificación especulativa ni atención lineal). La receta está documentada en `src/tysirai/packs/retina/recipes/urfound-idrid-dme-v1.yaml`. El grafo de TysirAI carga los pesos de `urfound_mm.pth` desde el repositorio de `yyyyk/UrFound` en el commit `44c2700f9225518259cc18d1e3246478f20af8d0` y verifica su SHA-256, por lo que la carpeta del modelo solo contiene la cabeza lineal.

## Capacidades

- Clasificación multiclase de imágenes retinográficas en tres grados de riesgo de edema macular diabético (0 a 2) según la escala de IDRiD.
- Devuelve logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, opcional) para lotes de imágenes (`Tensor(B, C)`).
- Interfaces expuestas mediante la librería `tysirai` con carga remota del modelo (`tysirai.load("hf://tysirai/UrFound-IDRiD-DME@v1")`).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües (no es un modelo de lenguaje).
- Uso declarado: solo investigación (research use only).

## Casos de uso

- **Investigación comparativa en retinopatía diabética:** el modelo sirve como línea base reproducible (protocolo `retina/idrid-dme@v1`, semilla 0) para comparar codificadores fundacionales de retina en la clasificación de DME con métricas como quadratic kappa o balanced accuracy.
- **Validación rápida de pipelines propios:** al ejecutarse sobre la librería `tysirai` con carga remota verificada por SHA-256, permite comprobar que un entorno de inferencia funciona (dependencias, manejo de imágenes, formato de salida) antes de escalar a modelos más pesados.
- **Etiquetado preliminar de conjuntos privados (solo investigación):** en un estudio piloto, clasificar un lote de retinografías de grado 0-2 para construir un conjunto semilla anotado que luego revise un oftalmólogo.
- **Análisis de sensibilidad por cuantización/entrada:** al separar codificador y cabeza lineal, facilita experimentos sobre qué ocurre con las métricas si se sustituye el codificador congelado o las características estandarizadas del head.
- **Prototipado de informes de cribado en investigación clínica:** integrar las probabilidades `cls:probs` en un cuaderno de experimentos para estimar la distribución de severidad en una cohorte, siempre en contexto de investigación y no de diagnóstico.
- **Reproducción de resultados publicados:** permite replicar el resultado declarado (quadratic kappa 0.751, accuracy 0.825) sobre IDRiD usando el conjunto de datos `tysirai/Retina-IDRiD-DME-Leaderboard-results`.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados exteriormente; `verified: false`). Se corresponden con el split de test de IDRiD (`tysirai/IDRiD-Cls`, revisión `v1`), ejecución `2cb911577a9ef802` del tablero `TysirAI retina-idrid-dme board 2026.1`.

| Metrica | Valor (IDRiD test) |
|---|---|
| Quadratic kappa | 0.751 (intervalo de confianza al 95%: 0.615 a 0.868) |
| Accuracy | 0.825 |
| Balanced accuracy | 0.689 |
| Macro F1 | 0.712 |

## Requisitos de hardware

- VRAM: no disponible (la ficha no publica el tamaño del codificador; el recuento de parámetros está sin verificar y no debe inferirse).
- GPU recomendadas: no disponible. La inferencia del codificador UrFound se delega al paquete `tysirai` y a los pesos externos de `yyyyk/UrFound`.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: librería `tysirai` (`tysirai.load("hf://tysirai/UrFound-IDRiD-DME@v1")`). No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Restricción de red: la primera ejecución requiere descargar `urfound_mm.pth` desde `yyyyk/UrFound` en el commit fijado y verificar su SHA-256.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada.

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/UrFound-IDRiD-DME | Clasificación DME IDRiD (3 clases) | no disponible | no disponible | kappa 0.751 / acc 0.825 | MIT | Hugging Face |
| yyyk/UrFound | Codificador fundacional de retina | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **No apto para diagnóstico clínico:** la propia tarjeta indica "research use only; not for diagnosis". No debe usarse en decisiones médicas reales sin validación regulatoria y clínica.
- **Métricas declaradas por el autor y no verificadas:** los cuatro valores de benchmark figuran como `verified: false` y además se publican como duplicados en el `model-index` (mismo run, dos conjuntos de datos reflejados), lo que refuerza la necesidad de reproducirlos antes de citarlos.
- **Desbalance de clases:** el balanced accuracy (0.689) es sensiblemente inferior al accuracy (0.825), lo que indica peor rendimiento en las clases minoritarias.
- **Selección de hiperparámetros frágil:** C se eligió over una submuestra de 41 imágenes (semilla 0) y no hay split de validación oficial, por lo que la cifra puede variar con una re-ejecución o una partición distinta.
- **Dependencia externa:** el codificador no está alojado en este repositorio; si `yyyyk/UrFound` en el commit fijado no estuviera disponible, el modelo no cargaría.
- **Cobertura acotada:** modelo de clasificación de imágenes, sin capacidades de texto, código ni multilingües. No es un MoE ni tiene longitud de contexto textual.
- **Licencia de datos:** el código y los pesos son MIT, pero los datos de entrenamiento incluyen varios de FLAIR y IDRiD (CC-BY-4.0), cuyas condiciones pueden aplicar a redistribuciones o derivados.
- **Sin cuantizaciones ni formatos alternativos** documentados, lo que limita opciones de optimización de inferencia.
- **Recuento de parámetros sin verificar:** no debe derivarse el tamaño del modelo ni la VRAM necesaria a partir del tamaño del repositorio (0.0 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-IDRiD-DME
- Repositorio del codificador original: https://huggingface.co/yyyyk/UrFound
- Pesos del codificador (commit fijado): https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Tablero de resultados del autor: https://huggingface.co/datasets/tysirai/Retina-IDRiD-DME-Leaderboard-results/tree/2026.1
- Conjunto de datos de clasificación IDRiD de TysirAI: https://huggingface.co/datasets/tysirai/IDRiD-Cls
- Código original de UrFound: https://github.com/yukkai/UrFound
- Paper: Yu et al., "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling", MICCAI 2024.
