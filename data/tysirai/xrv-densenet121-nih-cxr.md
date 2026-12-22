# tysirai/XRV-DenseNet121-NIH-CXR

## Resumen

XRV-DenseNet121-NIH-CXR es un modelo de clasificación multietiqueta de radiografías de tórax publicado por TysirAI, derivado de los pesos DenseNet-121 de TorchXRayVision (Cohen et al.) entrenados sobre el conjunto NIH ChestX-ray14. Predice de forma simultánea 14 hallazgos clínicos (atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia) y devuelve tanto probabilidades como logits por clase.

El modelo se distribuye como artefacto alojado ("hosted") en el Hub, con interfaz declarativa de entrada `images` y salida `multilabel:probs` / `multilabel:logits`. Cuenta con 7.049.682 parámetros y pesos en formato safetensors, con licencia CC-BY-4.0 para los pesos y Apache-2.0 para el código. Es relevante como referencia reproducible para tareas de triaje radiológico y como punto de partida en pipelines de clasificación CXR, aunque su partición de entrenamiento no coincide con la oficial de NIH14.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas), clasificación multietiqueta de 14 clases |
| Parametros totales | 7.049.682 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de imagen; sin capacidades lingüísticas) |
| Licencia | Pesos: CC-BY-4.0; código: Apache-2.0; datos de entrenamiento: mixta |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red es una DenseNet-121 adaptada a clasificación multietiqueta (14 salidas independientes con función sigmoide), heredada de TorchXRayVision. El modelo original de TorchXRayVision se entrenó con aumentos de datos (rotación de 45 grados, traslación de 15, escalado de 15, semilla 0) y tasa de aprendizaje 0.001, según indica el nombre del checkpoint original (`nih-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt`).

TysirAI ha convertido los pesos originales a safetensors y los ha renombrado según el grafo de la red, sin modificar los valores (verificado con un conjunto de fidelidad: atol 1e-05 para probabilidades y 1e-04 para logits). El entrenamiento se realizó sobre `tysirai/NIH-ChestXray14-Cls` (split train) con una partición aleatoria paciente a paciente 80/20 (GroupShuffleSplit, semilla 0), no con la partición oficial de NIH14. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni el número exacto de tokens o imágenes vistas.

## Capacidades

- Clasificación multietiqueta de 14 hallazgos en radiografías de tórax: atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia.
- Salida en dos formatos: probabilidades (`multilabel:probs`, tensor B×K) y logits (`multilabel:logits`, tensor B×K).
- Procesamiento por lotes (dimensión B en la entrada y en las salidas).
- Interfaz declarativa vía `tysirai.load("hf://tysirai/XRV-DenseNet121-NIH-CXR@v3")` con entrada `images` de tipo imagen.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión general ni capacidades multilingües: es exclusivamente un clasificador de imagen.

## Casos de uso

- Triaje radiológico automatizado: el modelo asigna probabilidades a 14 hallazgos en una radiografía, lo que permite priorizar estudios con alta probabilidad de cardiomegalia (AUROC 80,78) o derrame (AUROC 74,66) para revisión humana temprana.
- Etiquetado asistido de conjuntos de datos: uso de las salidas `multilabel:probs` como preetiquetas para acelerar la anotación de estudios CXR en proyectos de investigación, con revisión posterior por radiólogos.
- Control de calidad de pipelines de imagen médica: detección de estudios con hallazgos de baja prevalencia (neumotórax, hernia) para enrutarlos a revisión experta.
- Investigación comparativa en clasificación CXR: el modelo sirve como línea base reproducible frente a otros clasificadores del mismo benchmark (NIH14) gracias a sus métricas AUROC por clase publicadas.
- Integración en sistemas de soporte a la decisión: como componente de un ensemble o como señal auxiliar cuantitativa (logits) que alimente modelos posteriores de riesgo.
- Validación de modelos y auditoría de sesgos: al estar entrenado con una partición no oficial, permite estudiar el impacto de la fuga de datos (leakage) en la evaluación de clasificadores de radiografías.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de NIH14 (`tysirai/NIH-ChestXray14-Cls`, revisión v1). Todos los valores son AUROC en porcentaje y no están verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| AUROC medio | 67,18 |
| Atelectasis | 66,20 |
| Cardiomegaly | 80,78 |
| Effusion | 74,66 |
| Infiltration | 63,10 |
| Mass | 70,86 |
| Nodule | 62,71 |
| Pneumonia | 62,12 |
| Pneumothorax | 59,98 |
| Consolidation | 66,35 |
| Edema | 73,50 |
| Emphysema | 51,59 |
| Fibrosis | 67,07 |
| Pleural thickening | 68,16 |
| Hernia | 73,39 |

La fuente de estos resultados es el leaderboard TysirAI cxr board 2026.2 (run f5ed1b4bb140519f), publicado en `tysirai/Chest-X-ray-Leaderboard-results` (revisión 2026.2). Los mismos valores aparecen como promedio en la entrada `cxr/nih14@v1 average` de ese dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 7,05 millones de parámetros y pesos safetensors, el modelo es muy ligero; una estimación razonable en FP32 ronda los 28 MB de pesos más activaciones, pero no se documenta oficialmente.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ejecutarlo con holgura; no hay datos oficiales de latencia ni throughput.
- Cabe en GPU consumer: sí, por el reducido número de parámetros, aunque no se especifica el requisito mínimo.
- Opciones de despliegue: la vía documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/XRV-DenseNet121-NIH-CXR@v3")`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos de clasificación CXR (por ejemplo, otros checkpoints de TorchXRayVision o clasificadores NIH14 de terceros). Se indica "no disponible".

| Modelo | Parametros | Contexto | AUROC medio NIH14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XRV-DenseNet121-NIH-CXR | 7.049.682 | No aplica | 67,18 | CC-BY-4.0 (pesos) / Apache-2.0 (codigo) | Hugging Face (hosted) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Fuga de datos potencial: el entrenamiento usó una partición aleatoria paciente a paciente 80/20 (GroupShuffleSplit, semilla 0) de TorchXRayVision, no la partición oficial de NIH14. Es probable que imágenes del split de test oficial estén en los datos de entrenamiento, por lo que las métricas pueden estar infladas respecto a una evaluación estricta.
- Métricas no verificadas: todos los AUROC declarados tienen `verified: false`; proceden del autor y no han sido auditados de forma independiente.
- Rendimiento desigual por clase: emphysema (51,59), pneumothorax (59,98), pneumonia (62,12) y nodule (62,71) presentan AUROC cercanos al azar, lo que limita su uso clínico para esos hallazgos.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse solo con NIH ChestX-ray14, la generalización a otras poblaciones, equipos o dominios hospitalarios no está garantizada (los papers citados abordan precisamente los límites de generalización cross-domain).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; no debe usarse como diagnóstico autónomo.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen sin capacidades lingüísticas).
- Restricciones de licencia: los pesos son CC-BY-4.0 (requiere atribución a Joseph Paul Cohen et al., TorchXRayVision); el código es Apache-2.0; los datos de entrenamiento tienen licencia mixta, lo que puede condicionar el uso comercial en función de la normativa aplicable a datos médicos.
- Caveat para producción: es un modelo de investigación; cualquier uso clínico requiere validación local, supervisión profesional y cumplimiento regulatorio (por ejemplo, MDR en la UE).

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/XRV-DenseNet121-NIH-CXR
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Paper TorchXRayVision (MIDL 2022): arXiv:2111.00595
- Paper límites de generalización cross-domain (MIDL 2020): arXiv:2002.02497
- Código original: https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/nih-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
