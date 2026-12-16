# SaiSubodh/IonCast-Solid-State-Batteries

## Resumen

IonCast es un framework de aprendizaje automático informado por la física (PIML) para el cribado de electrolitos sólidos en baterías de estado sólido de litio y sodio. Lo desarrolla SaiSubodh y se distribuye a través de Hugging Face como un repositorio de 0,2 GB que agrupa una suite de cuatro modelos predictivos, no un modelo de lenguaje. Su objetivo es predecir la conductividad iónica y la barrera de migración de iones a partir de estructuras cristalinas (archivos `.cif`) o, en su variante más rápida, únicamente a partir de la fórmula química.

El problema que aborda es que la evaluación tradicional mediante DFT y NEB requiere de días a semanas por material, lo que hace inviable el cribado a gran escala. IonCast afirma reducir esa evaluación a menos de 1,5 segundos por estructura, con un modelo base de regresión sobre 343 descriptores y una corrección posterior que ajusta la predicción ideal al comportamiento experimental de pellets policristalinos reales. La relevancia actual reside en la demanda de electrolitos sólidos para vehículos eléctricos y almacenamiento estacionario, donde la conductividad iónica a temperatura ambiente es el cuello de botella del descubrimiento.

La información disponible no especifica arquitectura de red neuronal, número de parámetros ni longitud de contexto, ya que no se trata de un modelo generativo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (suite de 4 modelos de regresión PIML; no se detalla el tipo de red) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entrada basada en descriptores y grafos cristalinos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT (según badge de la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | No disponible (el repo ocupa 0,2 GB; no se detalla el formato de los artefactos) |

## Arquitectura y entrenamiento

La model card describe cuatro modelos complementarios orientados a distintas fases del descubrimiento de materiales. El Modelo 2 (V5, "Base Surrogate") toma un archivo `.cif` tridimensional junto con características elásticas de Materials Project y predice la energía de activación Ea y el prefactor log10(A) de una relación de Arrhenius, con R² = +0,8229 y MAE = 0,1872 eV en validación cruzada. El Modelo 3 (V6, "OBLiEx Corrector") recibe el `.cif` y la predicción base para estimar la brecha entre conductividad experimental y predicha (Δ = σ_exp − σ_pred), con R² = +0,9387 y MAE = 0,4843 en escala logarítmica.

El Modelo 1 (V4, "CIF-Free PIML") predice directamente log10 σ a 300 K a partir de la fórmula química, sin necesidad de estructura cristalina, con R² = +0,5382 y MAE = 0,9033 log; su ventaja es la velocidad, inferior a 0,05 segundos por fórmula. El Modelo 4 (V8, "Geometric ML") usa coordenadas atómicas 3D y una red de saltos de Voronoi para predecir la barrera mínima de migración DFT, con R² = +0,7902 y MAE = 0,1210 eV. La model card menciona 343 descriptores y una "calibración del reality gap", pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó algún esquema de ajuste fino o validación adicional.

## Capacidades

- Predicción de conductividad iónica y barrera de migración (Ea) a partir de estructuras cristalinas en formato `.cif`.
- Cribado ultrarrápido a partir de fórmula química, sin estructura 3D, en menos de 0,05 segundos por composición.
- Estimación de la brecha entre predicción ideal y comportamiento experimental en pellets policristalinos.
- Cálculo de una puntuación de cribado (HES, "Screening Score") como salida agregada.
- Análisis geométrico de redes de saltos de Voronoi para identificar cuellos de botella de percolación 3D y radios de anillo de migración.
- Integración con la API de Materials Project y con Pymatgen para el tratamiento de cristalografía.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Cribado masivo de composiciones hipotéticas: el Modelo 1 permite evaluar más de 100.000 fórmulas candidatas en minutos, filtrando antes de ejecutar cálculos DFT costosos.
- Priorización de estructuras cristalinas: el Modelo 2 evalúa archivos `.cif` con precisión de R² = +0,8229 para ordenar candidatos por conductividad esperada entre 200 K y 1000 K.
- Ajuste de predicciones a condiciones experimentales: el Modelo 3 corrige la brecha entre el cristal ideal y el pellet real, útil para decidir qué materiales merecen síntesis y caracterización.
- Identificación de limitaciones de percolación: el Modelo 4 señala cuellos de botella en la red de saltos iónicos, orientando el diseño de dopajes o sustituciones.
- Integración en pipelines de descubrimiento automatizado: combinado con Pymatgen y la API de Materials Project, permite construir flujos que descargan estructuras, predicen y filtran sin intervención manual.
- Exploración de electrolitos de sodio: la model card menciona baterías de litio y sodio, por lo que el framework puede aplicarse a cribar composiciones de sodio con la misma metodología.
- Documentación de trazabilidad para patentes: el proyecto incluye metadatos de solicitud de patente publicada (u/s 11A), lo que facilita el registro de resultados en contextos de I+D industrial.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las métricas de validación cruzada de los cuatro modelos, presentadas por el autor:

| Modelo | Tarea | R² | MAE |
|---|---|---|---|
| Modelo 2 (V5) Base Surrogate | Ea y log10(A) desde `.cif` | +0,8229 | 0,1872 eV |
| Modelo 3 (V6) OBLiEx Corrector | Δ conductividad (exp − pred) | +0,9387 | 0,4843 log |
| Modelo 1 (V4) CIF-Free PIML | log10 σ a 300 K desde fórmula | +0,5382 | 0,9033 log |
| Modelo 4 (V8) Geometric ML | Barrera mínima de migración DFT | +0,7902 | 0,1210 eV |

No se han publicado resultados de benchmarks comparativos frente a otros frameworks de cribado en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere que la inferencia puede ejecutarse en CPU y en GPU de gama baja, pero no se especifica.
- GPU recomendadas: no disponible. No se indica si el framework requiere GPU o si funciona íntegramente en CPU.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio es compatible con equipos de consumo, pero no se confirma.
- Opciones de despliegue: no se detalla soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. La model card menciona un repositorio de GitHub con instrucciones de instalación en Python 3.11 o 3.13.
- Latencia y throughput: la model card afirma menos de 1,5 segundos por estructura para el flujo completo y menos de 0,05 segundos por fórmula en el Modelo 1. No se reporta throughput agregado ni latencia en hardware concreto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas de cribado de electrolitos ni frameworks PIML equivalentes. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Los datos de rendimiento son autoinformados por el autor y no se ha verificado su reproducibilidad de forma independiente.
- El Modelo 1 (CIF-Free) presenta un R² de +0,5382, bajo para cribado de alta precisión; conviene usarlo solo como prefiltro.
- La licencia MIT aparece en el badge de la model card, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- No se detallan sesgos, cobertura del dataset de entrenamiento ni dominios químicos fuera de los electrolitos de litio y sodio.
- El estado de patente publicado (u/s 11A) puede implicar restricciones o reclamaciones sobre los modelos base y el corrector; es necesario revisar los términos antes de uso industrial.
- No se especifica el formato de los artefactos de pesos ni cómo cargarlos, lo que dificulta la integración directa en producción.
- La fecha de creación (2026-11-26) y el estado de publicación de la patente (10/07/2026) son recientes; el proyecto puede carecer de validación por la comunidad (0 descargas, 0 likes).
- Riesgo de extrapolación: los modelos se entrenaron sobre un conjunto limitado de estructuras y pueden fallar en familias cristalinas no representadas.

## Enlaces

- Hugging Face: https://huggingface.co/SaiSubodh/IonCast-Solid-State-Batteries
- Repositorio GitHub: https://github.com/SaiSubodh27/Surrogative-Model-1
- Materials Project: https://materialsproject.org/
- Pymatgen: https://pymatgen.org/
