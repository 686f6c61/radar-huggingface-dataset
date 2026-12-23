# tysirai/UrFound-IDRiD-DME

## Resumen

UrFound-IDRiD-DME es un modelo de clasificación multiclase de imágenes de fondo de ojo para la evaluación del riesgo de edema macular diabético (DME) en tres grados (0 a 2). Lo publica TysirAI como paquete alojado (`tysirai/UrFound-IDRiD-DME`, versión v1) sobre el encoder de retina UrFound, presentado por Yu et al. en MICCAI 2024 (UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling).

El modelo no entrena un backbone nuevo: reutiliza el encoder `urfound_mm.pth` congelado del repositorio original `yyyyk/UrFound` y le añade una cabeza lineal (regresión logística de scikit-learn con estandarización plegada, C = 0,01) ajustada sobre las 413 imágenes del split oficial de entrenamiento de IDRiD. La inferencia se realiza a través de la librería `tysirai`, que devuelve logits, probabilidades y etiqueta.

Su relevancia es práctica: ofrece un pipeline reproducible y verificable (comprobación SHA-256 de los pesos externos, receta de ajuste documentada, métricas sobre el split de test oficial de IDRiD) para tareas de cribado retiniano en investigación, con licencia MIT tanto en código como en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de fundación retiniano UrFound (congelado) + cabeza lineal de regresión logística multiclase (3 clases, grados 0-2 de DME) |
| Parametros totales | No disponible (el repo solo aloja la cabeza lineal; los pesos del encoder se cargan externamente desde `yyyyk/UrFound`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de visión, sin componente textual) |
| Licencia | MIT (código y pesos); datos de entrenamiento con licencias varias (datasets públicos del paper FLAIR) y CC-BY-4.0 para IDRiD |
| Formato de pesos | safetensors (cabeza lineal); el encoder se carga desde `urfound_mm.pth` en el commit `44c2700f9225518259cc18d1e3246478f20af8d0` de `yyyyk/UrFound` con verificación SHA-256 |

## Arquitectura y entrenamiento

El modelo es una composición en dos etapas. La primera es el encoder UrFound (`urfound_mm.pth`), un modelo de fundación retiniano entrenado con modelado enmascarado guiado por conocimiento (knowledge-guided masked modeling), según el paper de Yu et al. (MICCAI 2024). Este encoder se mantiene congelado durante el ajuste. La segunda etapa es una cabeza de clasificación lineal: una regresión logística de scikit-learn sobre características estandarizadas (la estandarización queda plegada dentro de la cabeza), con hiperparámetro C = 0,01.

El ajuste se realizó sobre las 413 imágenes del split oficial de entrenamiento de IDRiD. Como el split oficial no incluye partición de validación, el valor de C se seleccionó mediante kappa cuadrática sobre 41 de esas imágenes (semilla 0). Los datos de preentrenamiento provienen de los datasets públicos del paper FLAIR y de los conjuntos `tysirai/RFMiD-Cls@v1` y `tysirai/IDRiD-Cls@v1`. La receta completa está documentada en `src/tysirai/packs/retina/recipes/urfound-idrid-dme-v1.yaml`.

## Capacidades

- Clasificación multiclase de imágenes de fondo de ojo en tres grados de riesgo de edema macular diabético (0, 1 y 2).
- Salida de logits (`cls:logits`, tensor B×C), probabilidades opcionales (`cls:probs`) y etiqueta predicha (`cls:label`, int64).
- Entrada exclusivamente de imagen (`images`), sin soporte de texto.
- Inferencia por lotes (dimensión B en las salidas).
- Verificación de integridad de los pesos externos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Cribado retiniano en investigación: el modelo clasifica imágenes de fondo de ojo en tres grados de DME, lo que permite priorizar casos en estudios poblacionales o conjuntos de datos de retinopatía diabética.
- Evaluación comparativa de encoders de fundación: al estar construido sobre UrFound congelado y una cabeza lineal, sirve como línea base reproducible para comparar otros encoders retinianos bajo la misma receta.
- Validación de pipelines de datos médicos: la interfaz tipada (`images` → logits/probs/label) y la verificación SHA-256 facilitan integrar el modelo en tests de regresión de un pipeline de imagen médica.
- Docencia y prototipado en visión médica: el ajuste con una regresión logística sobre características congeladas es un ejemplo claro de transferencia de aprendizaje con pocos datos (413 imágenes).
- Auditoría de métricas en conjuntos públicos: las métricas publicadas sobre el split de test de IDRiD (kappa cuadrática 0,751) permiten reproducir y verificar resultados en entornos de investigación.
- Análisis de sensibilidad a umbrales: al exponer logits y probabilidades, se pueden recalibrar umbrales de decisión según el coste relativo de falsos positivos y negativos en un estudio concreto.

## Benchmarks y rendimiento

Resultados sobre el split de test oficial de IDRiD (protocolo `retina/idrid-dme@v1`):

| Metrica | Valor |
|---|---|
| Kappa cuadratica | 0,751 (intervalo del 95 %: 0,615 a 0,868) |
| Accuracy | 0,825 |
| Balanced accuracy | 0,689 |
| Macro F1 | 0,712 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del encoder no se especifica en la información proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería `tysirai` (`tysirai.load("hf://tysirai/UrFound-IDRiD-DME@v1")`) con salidas `cls:logits`, `cls:probs` y `cls:label`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de clasificación de DME sobre IDRiD con métricas publicadas.

## Limitaciones y advertencias

- Uso exclusivo en investigación; el propio autor indica que no es apto para diagnóstico clínico.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un clasificador de imagen médica, los sesgos de los datos de entrenamiento (población de IDRiD y datasets de FLAIR) pueden afectar la generalización.
- El ajuste se hizo con solo 413 imágenes y sin split de validación oficial; la selección de C se realizó sobre 41 imágenes, lo que introduce incertidumbre en la calibración.
- El intervalo de confianza del 95 % para la kappa cuadrática es amplio (0,615 a 0,868), lo que refleja la variabilidad esperable con un conjunto de test pequeño.
- Los pesos del encoder no se alojan en el repositorio del modelo: se cargan desde `yyyyk/UrFound` en un commit concreto. Si ese repositorio cambia o desaparece, la carga puede fallar.
- Restricciones de licencia: código y pesos MIT, pero los datos de entrenamiento tienen licencias varias (datasets públicos del paper FLAIR y CC-BY-4.0 para IDRiD), lo que puede condicionar usos derivados.
- No hay información sobre cuantización, latencia ni requisitos de hardware, por lo que la planificación de despliegue en producción requiere medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-IDRiD-DME
- Encoder original (pesos externos): https://huggingface.co/yyyyk/UrFound
- Commit de los pesos del encoder: https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Código original de UrFound: https://github.com/yukkai/UrFound
- Paper: Yu et al., UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling, MICCAI 2024
