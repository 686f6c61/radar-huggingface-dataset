# Sasaki2801/plantvlm-srp-multicrop-browser

## Resumen

PlantVLM four-crop es un modelo de visión-lenguaje (VLM) especializado en diagnóstico nutricional de cultivos, desarrollado por el usuario Sasaki2801 y publicado bajo licencia CC-BY-4.0. El modelo combina un codificador visual SigLIP-base-patch16-224 con un proyector MLP y un modelo de lenguaje Qwen2-0.5B-Instruct (con LoRA fusionado), y ha sido ajustado para identificar primero el cultivo (café, plátano, maíz o arroz) y después la deficiencia nutricional correspondiente entre 25 posibles respuestas. Está pensado para su uso en navegador y teléfono mediante ONNX Runtime Web.

La relevancia del modelo reside en su enfoque de despliegue: los pesos se exportan a ONNX y se comprimen a formato q4 para ejecución en el navegador, lo que permite llevar un sistema de diagnóstico agronómico a dispositivos sin GPU dedicada. El repositorio ocupa 0,3 GB y está etiquetado como vision-language-model, onnx y agriculture.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y con información pública limitada: no se detallan idiomas soportados, pipeline ni datos de entrenamiento más allá de lo indicado en la model card. Los resultados reportados por el autor sobre 303 hojas de test reservadas son de 74,9 % de precisión, macro-F1 de 0,651 y 99,7 % de precisión en la identificación del cultivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: SigLIP-base-patch16-224 (vision encoder) + MLP projector + Qwen2-0.5B-Instruct con LoRA fusionado |
| Parametros totales | no disponible (el componente de lenguaje es Qwen2-0.5B; el total del conjunto no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (formato comprimido para ONNX Runtime Web) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (exportado y comprimido a q4) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura típica de VLM con tres componentes: un codificador visual SigLIP-base-patch16-224 que procesa imágenes de 224x224 píxeles, un proyector MLP que transforma las representaciones visuales al espacio del modelo de lenguaje, y Qwen2-0.5B-Instruct como decodificador, con los adaptadores LoRA ya fusionados en los pesos. El ajuste fino se orienta a una tarea de clasificación en dos etapas: primero nombrar el cultivo (café, plátano, maíz o arroz) y después la deficiencia nutricional entre 25 respuestas posibles.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que el modelo fue exportado a ONNX y comprimido en formato q4 para su uso con ONNX Runtime Web, y que se emplea en el Space plantvlm-srp-app. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de cultivos: identifica café, plátano, maíz y arroz a partir de imágenes de hojas.
- Diagnóstico de deficiencias nutricionales: distingue entre 25 respuestas posibles de deficiencia una vez identificado el cultivo.
- Procesamiento de imágenes: codificador visual SigLIP-base-patch16-224 con entrada de 224x224.
- Generación de texto: el decodificador Qwen2-0.5B-Instruct produce la respuesta en lenguaje natural.
- Ejecución en navegador: pesos ONNX en q4 compatibles con ONNX Runtime Web.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): visión; no se documentan otras.

## Casos de uso

- Diagnóstico agronómico en campo desde el móvil: un agricultor fotografía una hoja y el modelo, ejecutado en el navegador mediante ONNX Runtime Web, identifica el cultivo y la posible deficiencia nutricional sin necesidad de conexión a un servidor.
- Aplicación web de asesoramiento agrícola: integración del modelo en una interfaz web ligera (como el Space plantvlm-srp-app) para que técnicos agrícolas consulten deficiencias en café, plátano, maíz y arroz.
- Triaje previo a la consulta con un especialista: el modelo sirve como primera criba para orientar al productor antes de un análisis de laboratorio, dado su 99,7 % de precisión en la identificación del cultivo.
- Monitorización de cultivos en programas de extensión agraria: uso en dispositivos de bajo coste para detectar patrones de deficiencia nutricional en parcelas de los cuatro cultivos soportados.
- Educación y formación agrícola: herramienta didáctica para que estudiantes aprendan a reconocer deficiencias nutricionales en cultivos tropicales y de cereales.
- Despliegue en entornos con recursos limitados: al estar cuantizado a q4 y en ONNX, puede ejecutarse en navegadores y teléfonos sin GPU dedicada, lo que facilita su uso en zonas rurales con infraestructura limitada.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 303 hojas de test reservadas:

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 74,9 % |
| Macro-F1 | 0,651 |
| Precision en identificacion de cultivo | 99,7 % |
| Coincidencia con el modelo PyTorch completo | 90 % de las hojas |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el componente de lenguaje es de 0,5B parámetros y los pesos se distribuyen en un repositorio de 0,3 GB en formato q4.
- GPU recomendadas: no disponibles; el modelo está orientado a ejecución en navegador mediante ONNX Runtime Web, sin requerir GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del repositorio y la cuantización q4.
- Opciones de despliegue: ONNX Runtime Web (navegador); el Space plantvlm-srp-app como referencia de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo solo cubre cuatro cultivos (café, plátano, maíz y arroz) y 25 respuestas de deficiencia nutricional; fuera de ese dominio no es fiable.
- La precisión global reportada es del 74,9 % y el macro-F1 de 0,651, lo que indica un rendimiento moderado en la clasificación de deficiencias, aunque la identificación de cultivo es muy alta (99,7 %).
- El 10 % de las hojas reciben una respuesta distinta a la del modelo PyTorch completo, lo que refleja cierta pérdida de fidelidad por la exportación a ONNX y la cuantización q4.
- No se documentan sesgos conocidos, pero el modelo puede fallar ante imágenes con condiciones de iluminación, fondo o ángulo distintas a las del conjunto de entrenamiento.
- Riesgo de alucinación: al emplear un modelo de lenguaje generativo, podría producir respuestas no contempladas en las 25 categorías si la imagen no se corresponde con los cultivos soportados.
- No se especifican los idiomas soportados, lo que limita su evaluación en contextos multilingües.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos antes de un despliegue en producción.
- No hay información sobre el dataset de entrenamiento ni sobre validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sasaki2801/plantvlm-srp-multicrop-browser
- Space de referencia: https://huggingface.co/spaces/Sasaki2801/plantvlm-srp-app
