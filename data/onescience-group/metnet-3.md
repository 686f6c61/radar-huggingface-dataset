# OneScience-Group/metnet-3

## Resumen

MetNet-3 Compact es una implementación compacta e independiente del modelo MetNet-3 descrito en el artículo "Deep Learning for Day Forecasts from Sparse Observations" (arXiv:2306.06079), publicado originalmente por Google Research. Lo desarrolla OneScience-Group dentro de su plataforma de ciencia de datos (OneScience) orientada a AI4S. El modelo aborda la predicción meteorológica regional de alta resolución a partir de observaciones dispersas, produciendo variables como precipitación, temperatura, punto de rocío y viento.

Es importante subrayar que este repositorio no contiene los pesos oficiales de Google ni reproduce la arquitectura completa del paper: se trata de una implementación "smoke" con fines de verificación funcional. Conserva las interfaces de entrada multi-fuente (MRMS, OMO, HRRR, GOES), el condicionamiento por lead-time, la máscara OMO dispersa, las salidas probabilísticas y la regresión auxiliar HRRR, pero simplifica la escala de entrada, la fusión temporal, el backbone MaxViT y la resolución de salida.

El resultado es un modelo de tamaño reducido, entrenable en CPU con datos sintéticos, útil para validar pipelines de entrenamiento e inferencia antes de conectar datos reales. No está pensado para producir pronósticos operativos ni para reproducir las métricas de habilidad del artículo. Su relevancia actual reside en servir como plantilla reproducible para investigadores que quieran adaptar MetNet-3 a sus propios flujos de datos meteorológicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de una sola capa (proxy del MaxViT de 12 bloques del paper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo meteorologico, no de lenguaje; entrada como tensor [T,C,H,W]) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`) |
| Idiomas soportados | en, zh (etiquetas de la model card; no aplica a la tarea) |
| Licencia | other |
| Formato de pesos | PyTorch (`.pth`); checkpoints en `weight/model.pth` y `weight/training/` |

## Arquitectura y entrenamiento

La implementación compacta sustituye el backbone MaxViT modificado de 12 bloques del paper por un Transformer de una sola capa como proxy, manteniendo la interfaz de entrada multi-fuente: MRMS alta y baja resolución, observaciones OMO/ASOS, HRRR como variable auxiliar y GOES como entrada satelital, junto con topografía, coordenadas, tiempo actual y lead-time. Las entradas se organizan como tensores `[T,C,H,W]` con tamaño espacial por defecto de 8×8, y el modelo incorpora una máscara OMO dispersa para gestionar observaciones incompletas.

El entrenamiento se realiza sobre un dataset sintético (`OneScience/MetNet3-Fake`) que genera datos proxy de MRMS, OMO, HRRR, GOES, topografía, coordenadas, tiempo y lead-time sin necesidad de descargas adicionales. La función de pérdida es multi-tarea: entropía cruzada para precipitación, entropía cruzada para variables de superficie y MSE para la regresión auxiliar HRRR. El script `train.py` implementa entrenamiento multi-época, validación independiente, scheduling de learning rate, early stopping y reanudación desde checkpoint (`--resume`).

Las diferencias respecto al paper son sustanciales en cuanto a escala: MRMS alta pasa de 2 canales × 11 frames a 4 canales × 3 frames; OMO de 14 canales × 9 frames a 2 canales × 3 frames; HRRR/GOES de 618/16 canales a 8/4 canales proxy; la salida de precipitación de dos clases de 512 bins a un único objetivo de 16 bins; y las variables de superficie de 256/180 bins a 8 bins uniformes. No se documenta el volumen de tokens ni la composición del dataset de entrenamiento original, ni si hubo RLHF/DPO (no aplica en este dominio).

## Capacidades

- Predicción probabilística de precipitación en forma de distribución sobre bins (16 bins en la configuración compacta).
- Predicción de seis variables de superficie (temperatura, punto de rocío, viento, entre otras) con salidas en 8 bins uniformes.
- Regresión auxiliar HRRR para aprovechar la señal de un modelo numérico de mesoescala.
- Condicionamiento por lead-time, permitiendo generar pronósticos a distintos horizontes temporales.
- Fusión multi-fuente de observaciones: radar (MRMS), estaciones (OMO/ASOS), modelo numérico (HRRR) y satélite (GOES).
- Manejo de observaciones dispersas mediante máscara OMO.
- Entrenamiento e inferencia ejecutables en CPU con la configuración compacta; GPU recomendada para datos reales y configuraciones mayores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM; no es un modelo de lenguaje.

## Casos de uso

- Verificación de interfaces de entrada multi-fuente: el modelo permite comprobar que los esquemas de MRMS, OMO, HRRR y GOES se cargan y se combinan correctamente antes de invertir en la integración con datos reales.
- Validación rápida de pipelines de entrenamiento: con el dataset sintético se puede ejecutar `train.py`, comprobar checkpointing, early stopping y reanudación sin necesidad de descargar datos ni disponer de GPU.
- Pruebas de integración en CI/CD: al ejecutarse en CPU y con datos falsos, encaja en tests automatizados que verifican que el flujo `train.py -> inference.py -> result.py` no se rompe tras cambios de código.
- Prototipado de investigación en nowcasting regional: sirve como base para experimentar con variantes de fusión temporal y condicionamiento por lead-time antes de escalar al modelo completo.
- Docencia y formación en AI4S: permite mostrar de forma reproducible cómo se estructura un modelo meteorológico multi-tarea con salidas probabilísticas y regresión auxiliar.
- Desarrollo de adaptadores para datos reales: el equipo puede sustituir `fake_data.py` por cargadores de MRMS/OMO/HRRR/GOES reales manteniendo la interfaz y el esquema de pérdidas.
- Evaluación de métricas internas: `result.py` genera `metrics.json` y `comparison.png` con MAE de precipitación y superficie en espacio de bins normalizado y RMSE del proxy HRRR, útil para comparar configuraciones entre sí (no contra el paper).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas generadas por `result.py` (MAE en espacio de bins normalizado, RMSE del proxy HRRR y error de normalización de probabilidad) no corresponden a las métricas del paper (CRPS, CSI o MAE en unidades físicas) y no representan la habilidad de pronóstico del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con la configuración compacta (entrada 8×8, Transformer de una capa) el modelo cabe holgadamente en CPU.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que se recomienda GPU para datos reales y configuraciones mayores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con la configuración compacta, aunque no se documentan requisitos mínimos.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Entornos soportados: GPU (`onescience[earth-gpu]`) y DCU (`onescience[earth-dcu]`), con Python 3.11.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetNet-3 Compact (este) | no disponible | Tensores [T,C,H,W], 8×8 por defecto | Solo verificación funcional; sin métricas del paper | other | Hugging Face (OneScience-Group) |
| MetNet-3 original (Google Research) | no disponible | Entradas multi-fuente a escala completa (MRMS 11 frames, OMO 9 frames, HRRR 618 canales, GOES 16 canales) | Métricas CRPS/CSI reportadas en el paper | no disponible | Pesos no publicados en este repositorio |
| Otros modelos de nowcasting por deep learning (p. ej. GraphCast, Pangu-Weather) | no disponible | Reanálisis globales y mallas regulares | Métricas globales publicadas | varía | Pesos disponibles públicamente en algunos casos |

La comparación directa con GraphCast o Pangu-Weather no es estrictamente equivalente: MetNet-3 está diseñado para pronóstico regional de alta resolución a partir de observaciones dispersas, mientras que los modelos globales operan sobre rejillas de reanálisis. No se dispone de datos comparativos de rendimiento para esta implementación compacta.

## Limitaciones y advertencias

- No es la implementación oficial de Google ni incluye los pesos preentrenados oficiales; los resultados no son comparables con los del paper.
- El modelo está entrenado con datos sintéticos (`MetNet3-Fake`); las predicciones generadas no tienen valor físico ni meteorológico.
- La arquitectura está simplificada: Transformer de una capa en lugar de MaxViT de 12 bloques, resolución 8×8, menos canales y bins que el original.
- El paquete se distribuye sin pesos de entrenamiento locales ni artefactos de `result/`; es necesario entrenar desde cero con el dataset falso.
- Para datos reales se requiere integrar MRMS instantáneo/acumulado, OMO/ASOS, HRRR de 617 canales con stale-age, GOES de 16 canales, elevación, proyección común, control de calidad, tratamiento de valores faltantes y estadísticas de normalización.
- Licencia "other": no se especifican términos de uso comercial; es necesario consultar al autor antes de cualquier despliegue productivo.
- Riesgo de alucinación no aplica en el sentido de los LLM, pero sí existe riesgo de generar salidas plausibles sin base física si se usa con datos reales sin reentrenamiento adecuado.
- Idiomas declarados (en, zh) son irrelevantes para la tarea; la documentación está mayoritariamente en inglés.
- No se documentan sesgos, límites de contexto en el sentido de LLM ni restricciones de idioma para la predicción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/metnet-3
- Paper de referencia: https://arxiv.org/abs/2306.06079
- Dataset sintético: https://huggingface.co/datasets/OneScience/MetNet3-Fake
- Repositorio principal OneScience (Gitee): https://gitee.com/onescience-ai/onescience
- Repositorio de skills OneScience (Gitee): https://gitee.com/onescience-ai
- Entorno OneCode (experiencia interactiva): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Índice PyPI de OneScience: http://mirrors.onescience.ai:3141/pypi/simple/
