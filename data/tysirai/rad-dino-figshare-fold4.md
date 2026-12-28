# tysirai/RAD-DINO-Figshare-fold4

## Resumen

RAD-DINO-Figshare-fold4 es un modelo de clasificación multiclase de imágenes médicas publicado por TysirAI bajo su ecosistema `tysirai` (versión v1, tipo `rebuild`). Se trata de un cabezal lineal de regresión logística (scikit-learn) montado sobre el encoder RAD-DINO de Microsoft, congelado, para clasificar tumores cerebrales en tres clases: meningioma, glioma y tumor pituitario.

El modelo no entrena un encoder nuevo: reutiliza los pesos de `microsoft/rad-dino` (que se descargan aparte desde Hugging Face con verificación SHA-256) y añade un clasificador ajustado sobre 2.436 filas de la clase `tysirai/Figshare-Brain-Tumor-Cls`. Este artefacto concreto corresponde al fold 4 de una validación cruzada de cinco particiones, de modo que no debe evaluarse sobre los folds con los que se entrenó.

Su relevancia es acotada y metodológica: sirve como ejemplo reproducible de un flujo de *probing* lineal sobre un encoder médico preentrenado con datos de MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX, y reporta métricas de validación explícitas (balanced accuracy 0.890, accuracy 0.919, macro F1 0.899 en el fold 4). Está marcado explícitamente como uso de investigación y no para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RAD-DINO congelado (ViT de Microsoft) + cabezal lineal de regresión logística (scikit-learn) |
| Parametros totales | No disponible (los pesos del encoder no residen en el repositorio; el head es un modelo lineal sobre las features del encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de imagen; sin textos) |
| Licencia | Pesos: MIT; código: Apache-2.0; datos de entrenamiento: mixta, CC-BY-4.0 (Figshare) |
| Formato de pesos | `head.safetensors` en el repositorio; el encoder `model.safetensors` se descarga desde `microsoft/rad-dino` en un commit fijado con comprobación SHA-256 |
| Tarea | Clasificación médica multiclase (imagen a etiqueta) |
| Entrada | Imagen (`images`) |
| Salidas | `cls:logits` (Tensor B, C), `cls:probs` (opcional), `cls:label` (opcional, int64) |
| Clases | meningioma, glioma, tumor pituitario |
| Librería | `tysirai` (requiere v0.1.7 o superior) |
| Tamaño del repositorio | 0.0 GB (solo contiene el cabezal) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder visual preentrenado RAD-DINO de Microsoft, usado en modo congelado, con un cabezal de regresión logística de scikit-learn (`C = 0.001`) sobre features estandarizadas (la estandarización se pliega dentro del cabezal). El ajuste se realizó sobre 2.436 filas procedentes de los splits de entrenamiento fold1, fold2, fold3 y fold5 del conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1`, y el hiperparámetro `C` se seleccionó por balanced accuracy sobre 244 filas (10 % de los pacientes de esos mismos cuatro folds, semilla 0).

El protocolo es el de un *probe* lineal clásico dentro de una validación cruzada de cinco particiones: cada fold se entrena sin los datos del fold de test. Este repositorio corresponde al fold 4 y existe otro (`tysirai/RAD-DINO-Figshare`) para el fold 1. Los datos de preentrenamiento del encoder base provienen de MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX. No consta RLHF, DPO ni ajuste fino del encoder en este artefacto.

El modelo sigue la línea del paper de Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision" (Nature Machine Intelligence, 2025), que explora encoders médicos escalables entrenados sin supervisión textual.

## Capacidades

- Clasificación de imágenes médicas en tres clases: meningioma, glioma y tumor pituitario.
- Devuelve logits, probabilidades (opcional) y etiqueta predicha (opcional) por imagen.
- Inferencia por lotes (`images` con dimensión de batch B).
- Integración con la librería `tysirai` mediante `tysirai.load("hf://tysirai/RAD-DINO-Figshare-fold4@v1")`.
- Verificación de integridad de los pesos del encoder mediante SHA-256 en la carga.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Validación metodológica de *probing* lineal: sirve para reproducir el protocolo de la receta `rad-dino-figshare-v1.yaml` y comprobar que el cabezal alcanza las métricas declaradas en el fold 4.
- Estudio comparativo de encoders médicos: permite contrastar RAD-DINO con otros encoders (por ejemplo, variantes de ViT o modelos con supervisión textual) en la misma tarea de tumores cerebrales.
- Punto de partida para reentrenar el cabezal: el head es un modelo lineal entrenable en minutos con scikit-learn, útil como baseline antes de explorar ajustes más profundos.
- Docencia e investigación en clasificación de imágenes médicas: el artefacto es pequeño (0.0 GB en el repositorio) y reproducible con datos públicos CC-BY-4.0 de Figshare.
- Integración en pipelines de análisis retrospectivo: para clasificar cohortes de RM cerebrales de investigación, siempre con revisión humana y sin uso clínico.
- Verificación de despliegues `tysirai`: útil como caso de prueba end-to-end de la librería (carga remota del encoder, comprobación de hash, salidas logits/probs/label) antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Métricas declaradas por el autor en el fold 4 del protocolo `brain/figshare-fold4@v1`:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0.890 (IC 95 %: 0.860 a 0.918) |
| Accuracy | 0.919 |
| Macro F1 | 0.899 |

El intervalo de confianza se calcula remuestreando cortes (*slices*); el autor advierte que un intervalo que remuestree pacientes completos sería más ancho. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- No se especifican requisitos concretos en la información proporcionada.
- El repositorio solo contiene el cabezal (`head.safetensors`), de tamaño despreciable (0.0 GB); el coste real proviene del encoder RAD-DINO de Microsoft, que se descarga al primer uso.
- VRAM estimada: no disponible (depende del tamaño del encoder RAD-DINO y del tamaño de lote; no se proporciona).
- GPU recomendadas: no disponibles en la información; para un ViT de imagen médica, en la práctica requiere una GPU con suficiente memoria para el encoder congelado, pero no se indica un modelo concreto.
- Despliegue: vía la librería `tysirai` v0.1.7 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables o no documentados para este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO-Figshare-fold4 | no disponible (head lineal sobre encoder RAD-DINO) | no aplica (visión) | Balanced accuracy 0.890, accuracy 0.919, macro F1 0.899 (fold 4) | MIT (pesos), Apache-2.0 (código) | Hugging Face, requiere `tysirai` ≥0.1.7 y descargar `microsoft/rad-dino` |
| microsoft/rad-dino | no disponible en la información | no aplica (visión) | no disponible en la información | no disponible en la información | Hugging Face |
| tysirai/RAD-DINO-Figshare | no disponible (probe del fold 1) | no aplica (visión) | no disponible en la información | MIT (pesos) | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el autor indica explícitamente que no sirve para diagnóstico.
- El modelo está entrenado sobre los folds 1, 2, 3 y 5: no debe evaluarse sobre esos folds, solo sobre el fold 4.
- El intervalo de confianza reportado es optimista respecto a un remuestreo por paciente completo.
- El encoder no está en el repositorio: la primera carga depende de la disponibilidad de `microsoft/rad-dino` y de que los pesos coincidan con el hash SHA-256 esperado.
- Dependencia de la librería propietaria `tysirai` (v0.1.7+), lo que limita la portabilidad a otros frameworks.
- Riesgo de sesgo y alucinación en la población de imágenes: no se documentan sesgos ni composición demográfica de los datasets de entrenamiento (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest, BRAX, Figshare).
- Licencia mixta: MIT para pesos, Apache-2.0 para código y CC-BY-4.0 para los datos de Figshare; verificad las condiciones antes de uso comercial.
- No hay datos de calibración de probabilidades, robustez a cambios de dominio ni rendimiento fuera de radiografías de tórax y RM cerebrales.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare-fold4
- Encoder base: https://huggingface.co/microsoft/rad-dino
- Pesos originales del encoder: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper: Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Dataset de entrenamiento: tysirai/Figshare-Brain-Tumor-Cls (v1)
