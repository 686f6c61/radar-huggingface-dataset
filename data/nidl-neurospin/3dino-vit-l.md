# nidl-neurospin/3dino-vit-l

## Resumen

3DINO ViT-L es un modelo fundacional de visión por computador para imágenes médicas en 3D, desarrollado originalmente por el grupo AICONSlab (Xu et al., publicado en npj Digital Medicine en 2025). Se trata de una adaptación de DINOv2 al dominio volumétrico: un ViT-L/16 tridimensional de 24 capas y 307 millones de parámetros, preentrenado de forma auto-supervisada sobre aproximadamente 100.000 volúmenes médicos que cubren más de 10 órganos y varias modalidades (MRI y CT). El modelo no genera texto ni predicciones directas: produce representaciones (embeddings) de 1024 dimensiones por volumen, pensadas para alimentar clasificadores, regresores o segmentadores aguas abajo.

La relevancia de esta ficha concreta es que el repositorio `nidl-neurospin/3dino-vit-l` no contiene los pesos originales, sino una configuración del framework nidl (NeuroSpin/CEA) que los descarga, los renombra y los integra en su API de estimadores. Los pesos reales viven en `AICONSlab/3DINO-ViT`, con acceso restringido (gated) y licencia CC-BY-NC-ND 4.0, que prohíbe el uso comercial y la creación de derivados. Esta configuración, en cambio, se distribuye bajo CeCILL-B.

El modelo resuelve el problema de la escasez de datos etiquetados en imagen médica 3D: al ofrecer features genéricas de alta calidad, permite entrenar tareas nuevas (edad cerebral, clasificación de patología, segmentación) con muy pocas muestras y sin reentrenar el backbone. Su entrada es un volumen de 1 × 112 × 112 × 112 vóxeles, con preprocesado específico para resonancia cerebral (reorientación a RAS, normalización por percentiles, recorte y redimensionado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer 3D (ViT-L/16), 24 capas con LayerScale, adaptación de DINOv2 a volúmenes |
| Parametros totales | 307 M (encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje); entrada fija de 1 × 112 × 112 × 112 vóxeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | Pesos originales: CC-BY-NC-ND 4.0; esta configuración nidl: CeCILL-B |
| Formato de pesos | Checkpoint PyTorch del código oficial (ViT + cabezas DINO e iBOT); configuración YAML de nidl (`config.yaml`, `preprocessor_config.yaml`) |

## Arquitectura y entrenamiento

El encoder es un ViT-L/16 tridimensional de 24 capas con LayerScale, implementado como `VisionTransformer3D` dentro del estimador `nidl.estimators.ssl.DINOv2`. El preentrenamiento sigue el paradigma 3DINO, una adaptación de DINOv2 a volúmenes médicos que combina las pérdidas DINO (destilación auto-supervisada entre estudiante y profesor) e iBOT (enmascaramiento de tokens). El checkpoint distribuido es el del profesor e incluye las cabezas DINO e iBOT; nidl lo carga tanto en el profesor como en el estudiante.

El corpus de preentrenamiento son aproximadamente 100.000 imágenes médicas 3D que abarcan más de 10 órganos y varias modalidades. El preprocesado (`ThreeDINOPreprocessing`) reproduce el pipeline MONAI del código oficial: reorientación del volumen a RAS, mapeo de los percentiles 0,05 y 99,95 de intensidad a -1 y 1 con recorte, recorte alrededor del primer plano y redimensionado a 112 × 112 × 112. La fidelidad de la implementación nidl está verificada: las features coinciden con las del código oficial con diferencias inferiores a 1e-5 sobre 4 imágenes de OpenBHB.

## Capacidades

- Extracción de features de volúmenes médicos 3D de cualquier modalidad (MRI, CT), devolviendo un vector de 1024 dimensiones por volumen (class token).
- Aprendizaje auto-supervisado, lo que permite usarlo como backbone congelado para tareas aguas abajo con pocas etiquetas.
- Ajuste fino mediante el método `fit` del estimador nidl.
- Integración con PyTorch y DataLoader para procesamiento por lotes.
- Preprocesado reproducible y alineado con el pipeline oficial MONAI.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente visual y de representación.

## Casos de uso

- Regresión de edad cerebral: el caso documentado por los autores; una regresión ridge sobre features congeladas alcanza un MAE de 5,31 años (R² 0,65) en el test de OpenBHB (757 participantes). Sirve como biomarcador de envejecimiento y para detectar desviaciones patológicas.
- Clasificación de patología con pocas muestras: usar las features como entrada a un clasificador lineal o una cabeza ligera para tareas como detección de Alzheimer, esclerosis múltiple o tumores, sin reentrenar el backbone.
- Segmentación asistida: emplear los embeddings como contexto global en arquitecturas de segmentación 3D (por ejemplo, como encoder congelado en un U-Net) para localizar estructuras anatómicas.
- Recuperación de imágenes similares (image retrieval): indexar los vectores de 1024 dimensiones y buscar casos clínicos parecidos por similitud coseno en bases de datos de estudios.
- Control de calidad y armonización de datos: detectar volúmenes atípicos o mal preprocesados comparando su embedding con la distribución de referencia del corpus.
- Preentrenamiento de modelos downstream: inicializar un ViT 3D con estos pesos y hacer fine-tuning supervisado cuando se dispone de un conjunto etiquetado mayor.
- Investigación en representaciones auto-supervisadas: banco de pruebas para comparar DINOv2 3D frente a otros esquemas (MAE, SimCLR) en imagen médica.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la validación de fidelidad y a una tarea de regresión de edad:

| Tarea | Conjunto | Metrica | Resultado |
|---|---|---|---|
| Fidelidad de features vs. código oficial | OpenBHB (4 imágenes) | Diferencia máxima | < 1e-5 |
| Regresión de edad (ridge sobre features congeladas) | OpenBHB test (757 participantes) | MAE | 5,31 años |
| Regresión de edad (ridge sobre features congeladas) | OpenBHB test (757 participantes) | R² | 0,65 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, etc.), que además no aplican a un modelo de visión médica.

## Requisitos de hardware

- VRAM estimada para inferencia: un volumen de 1 × 112 × 112 × 112 vóxeles en float32 ocupa aproximadamente 5,6 MB; el ViT-L de 307 M parámetros en float32 requiere unos 1,2 GB solo para pesos, y en float16 unos 0,6 GB. Con lotes pequeños (4-8 volúmenes) el consumo se mantiene por debajo de 8-12 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en lotes pequeños (RTX 3060/4060, RTX 4090); A100 o H100 para entrenamiento o fine-tuning con lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores para extracción de features; el fine-tuning completo requiere más memoria (16-24 GB recomendables).
- Opciones de despliegue: el paquete `nidl[hub]` con PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto/volumen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3DINO ViT-L (este) | 307 M | 1 × 112 × 112 × 112 | 1024-dim features | CC-BY-NC-ND 4.0 (pesos) | Gated en AICONSlab/3DINO-ViT |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre alternativas comparables (por ejemplo, otros ViT 3D auto-supervisados) para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos originales están bajo CC-BY-NC-ND 4.0, lo que prohíbe el uso comercial y la creación de obras derivadas. La licencia CeCILL-B de esta configuración solo cubre el código de integración, no los pesos.
- Acceso restringido: los pesos son gated y requieren solicitud en la página de AICONSlab y autenticación con `huggingface-cli login`; este repositorio no los contiene.
- Preprocesado específico para resonancia cerebral: aunque el modelo acepta cualquier modalidad, el pipeline está calibrado para MRI cerebral (reorientación RAS, percentiles, recorte); su uso en CT u otras regiones puede degradar el rendimiento sin ajustes.
- Resolución fija: la entrada se redimensiona a 112 × 112 × 112, lo que puede perder detalle en estructuras pequeñas.
- Riesgo de sesgo: el corpus de preentrenamiento no está descrito en detalle en la información disponible, por lo que no se puede evaluar su representatividad demográfica ni de equipos.
- Sin garantías clínicas: es un modelo de investigación; no debe usarse para diagnóstico sin validación regulatoria.
- No es un modelo generativo: no produce texto, informes ni predicciones directas; requiere cabezas o clasificadores aguas abajo.

## Enlaces

- Repositorio de esta configuración: https://huggingface.co/nidl-neurospin/3dino-vit-l
- Pesos originales (gated): https://huggingface.co/AICONSlab/3DINO-ViT
- Paper: https://doi.org/10.1038/s41746-025-02035-w
- Código original: https://github.com/AICONSlab/3DINO
- Documentación de nidl: https://neurospin-deepinsight.github.io/nidl
- Repositorio nidl: https://github.com/neurospin-deepinsight/nidl
