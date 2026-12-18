# pavan25417/fetal-brain-age

## Resumen

Fetal Brain Age es un modelo de regresión de imagen médica desarrollado por el usuario pavan25417 que estima la edad gestacional (entre 19 y 42 semanas) a partir de tres cortes de resonancia magnética fetal (axial, coronal y sagital). El modelo emplea un encoder compartido ConvNeXt V2 Tiny con entrada de 2 canales (imagen MRI más mapa de bordes de Sobel) y fusión por atención sobre los tres planos, seguida de un regresor MLP escalado al rango de 19 a 42 semanas.

El repositorio incluye los pesos en PyTorch (`state_dict`) y una versión exportada a ONNX que produce salidas equivalentes (diferencia inferior a 0,00001 semanas) y consume aproximadamente 270 MB de RAM en inferencia. Con un tamaño de repositorio de 0,2 GB, está pensado como demostración de investigación y no para uso clínico.

Su relevancia radica en que ejemplifica un pipeline completo de regresión médica multimodal con fusión de planos anatómicos, exportación a ONNX para despliegue ligero y métricas publicadas sobre 112 pacientes (MAE de 1,02 semanas y R² de 0,93).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 Tiny compartido con fusión por atención sobre tres planos y regresor MLP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 3 imágenes de 2×224×224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin salida de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`best_fetal_model.pth`) y ONNX (`fetal_age.onnx`) |

## Arquitectura y entrenamiento

El modelo utiliza un encoder ConvNeXt V2 Tiny compartido entre los tres planos de entrada. Cada plano se presenta como una imagen de 2 canales: la intensidad de la MRI y un mapa de bordes calculado con el operador de Sobel, lo que refuerza la información estructural de contornos anatómicos. Las representaciones de los tres planos se combinan mediante un mecanismo de fusión por atención que produce además pesos por plano (`plane_weights`), y la representación fusionada pasa por un regresor MLP cuya salida se escala al intervalo de 19 a 42 semanas gestacionales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste fino como RLHF o DPO, ya que se trata de un modelo de regresión supervisada sobre imágenes. La entrada ONNX esperada son tres tensores float32 de forma `[1, 2, 224, 224]` denominados `axial`, `coronal` y `sagittal`, con salidas `age_weeks` de forma `[1]` y `plane_weights` de forma `[1, 3]`.

## Capacidades

- Regresión de edad gestacional fetal en el rango de 19 a 42 semanas a partir de tres cortes de MRI.
- Fusión multimodal de planos axial, coronal y sagital mediante atención, con pesos interpretables por plano.
- Extracción de características de borde mediante mapa de Sobel integrado en la entrada.
- Exportación a ONNX con equivalencia numérica frente a PyTorch (diferencia inferior a 0,00001 semanas).
- Inferencia ligera: aproximadamente 270 MB de RAM en formato ONNX.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en neuroimagen fetal: estimar la edad gestacional a partir de estudios de MRI para validar cohortes o estudiar trayectorias de desarrollo cerebral en proyectos académicos.
- Análisis retrospectivo de datasets clínicos anonimizados: procesar volúmenes existentes y obtener una estimación automática de edad gestacional para segmentar cohortes por edad.
- Herramientas de anotación asistida: priorizar o preetiquetar estudios en pipelines de revisión manual, usando los pesos por plano para señalar qué corte aporta más información.
- Educación y demostración: el modelo ONNX y la demo web permiten ilustrar conceptos de fusión multimodal y regresión en imagen médica en cursos o talleres.
- Validación de pipelines de visión médica: servir como baseline reproducible (MAE 1,02 semanas, R² 0,93 en 112 pacientes) frente al que comparar nuevos modelos de estimación de edad gestacional.
- Despliegue en entornos con recursos limitados: la versión ONNX de 270 MB de RAM permite ejecutar inferencia en contenedores pequeños o servicios web de bajo coste con fines de investigación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| MAE | 1,02 semanas | 112 pacientes de test |
| R² | 0,93 | 112 pacientes de test |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo ONNX consume aproximadamente 270 MB de RAM en inferencia.
- GPU recomendadas: no disponible; al ser un ConvNeXt V2 Tiny con entradas de 2×224×224, es viable en GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del encoder y la entrada de 224×224, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (formato incluido), PyTorch con `state_dict`, y la demo web del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de estimación de edad gestacional fetal a partir de MRI con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación: la propia model card indica explícitamente que es una demostración de investigación y no debe usarse en contexto clínico.
- Sesgos conocidos: no disponibles; el dataset de entrenamiento no está descrito, por lo que se desconoce su representatividad demográfica o geográfica.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones erróneas fuera del rango de 19 a 42 semanas o ante entradas de mala calidad.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imágenes MRI de 2×224×224 en tres planos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el aviso de "no para uso clínico" debe respetarse.
- Caveats para producción: sin documentación sobre robustez ante variaciones de protocolo de adquisición, calidad de imagen o equipos; sin métricas de calibración ni intervalos de confianza; sin información sobre el número de parámetros ni sobre requisitos de preprocesado más allá de la forma de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/pavan25417/fetal-brain-age
- Repositorio de código: https://github.com/pavan25417/fetal-brain-age
- Demo en vivo: https://fetal-brain-age.onrender.com
