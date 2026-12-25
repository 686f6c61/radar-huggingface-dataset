# sohaibsulman/cuanet-grading

## Resumen

`sohaibsulman/cuanet-grading` es un conjunto de pesos entrenados para la clasificación automática de retinopatía diabética (DR grading) a partir de una única fotografía de fondo de ojo en color. Lo desarrolla el autor de GitHub Sohaibsul y acompaña al repositorio de código `cuanet-grading`, que incluye scripts de entrenamiento, evaluación y el código fuente del artículo asociado. No es un modelo de lenguaje, sino un sistema multimodal de visión por computador compuesto por varias ramas especializadas: una rama de imagen basada en ConvNeXt-S, un módulo de lesiones con seis redes congeladas (microaneurismas y otras lesiones vasculares), una red de vasos y una etapa de fusión que combina evidencia de imagen, lesiones y características derivadas de OCT.

El interés del modelo radica en su enfoque de "fusión de evidencia": en lugar de una única red de clasificación, agrega predicciones de múltiples módulos especializados para emitir el grado de retinopatía. El repositorio ocupa 1,4 GB e incluye checkpoints separados por semilla y por tipo de lesión, lo que permite reproducir los resultados del artículo. Es un modelo de investigación, con licencia "other" y todos los derechos reservados, sin pipeline declarado en Hugging Face y sin descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: ConvNeXt-S (rama de imagen) + módulo de lesiones (6 redes congeladas) + red de vasos + fusión M2+OCT |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (todos los derechos reservados) |
| Formato de pesos | PyTorch `.pt` y `.pkl` (cargables con `torch.load`) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro bloques. La rama de imagen emplea ConvNeXt-S, con dos checkpoints (`cnnv9_ddronly768.pt` y `cnnv10_ddronly768_s1.pt`) que representan promedios de dos semillas entrenadas sobre el conjunto DDR a resolución 768. El módulo de lesiones contiene seis redes congeladas por semilla (tres semillas para `ma_pbr` y tres para `ma_vapbr`), orientadas a microaneurismas y lesiones vasculares. La red de vasos (`vessel.pt`) genera características vasculares para el módulo de microaneurismas. Finalmente, `fusion_p3final.pkl` implementa una fusión M2+OCT ajustada sobre la validación de DDR.

El entrenamiento se realizó sobre el dataset DDR (Diabetic Retinopathy Dataset) según se desprende de los nombres de los checkpoints y de la descripción de la fusión. No se proporcionan en la información disponible el número de tokens, la composición detallada del dataset, ni si hubo etapas de ajuste fino con refuerzo o preferencias, algo esperable en un modelo de clasificación de imágenes. Los pesos publicados son solo de inferencia: se eliminaron los estados de optimizador y scheduler, manteniendo las claves de nivel superior para que los scripts del repositorio carguen los ficheros sin cambios. El archivo `MANIFEST.tsv` lista cada fichero con su tamaño y SHA-256.

## Capacidades

- Clasificación de retinopatía diabética en grados a partir de una fotografía de fondo de ojo en color.
- Detección y localización implícita de microaneurismas y lesiones vasculares mediante el módulo de lesiones.
- Segmentación o caracterización vascular mediante la red de vasos.
- Fusión de evidencia multimodal (imagen, lesiones y características derivadas de OCT) para la decisión final de grado.
- Inferencia con PyTorch mediante `torch.load` y los scripts del repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Cribado de retinopatía diabética en entornos clínicos: el sistema clasifica el grado de DR a partir de una única fotografía de fondo de ojo, lo que permite integrarlo en flujos de triaje donde el volumen de imágenes es alto y se requiere priorizar casos sospechosos.
- Sistemas de apoyo a la decisión en oftalmología: la fusión de evidencia de imagen, lesiones y OCT aporta una salida más interpretable que una red única, útil para que el especialista revise la contribución de cada módulo.
- Investigación en imagen médica: los checkpoints por semilla y por tipo de lesión permiten reproducir experimentos del artículo y estudiar la contribución de cada rama mediante ablaciones.
- Evaluación comparativa de modelos de grading: al separar rama de imagen, módulo de lesiones y fusión, el modelo sirve como línea base para comparar arquitecturas en el dataset DDR.
- Docencia y formación: el repositorio incluye scripts de entrenamiento y evaluación que permiten ilustrar un pipeline completo de clasificación médica con fusión de evidencia.
- Auditoría de sesgos en modelos médicos: la disponibilidad de múltiples semillas facilita analizar la variabilidad entre entrenamientos y su impacto en la decisión final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 1,4 GB, lo que sugiere que el conjunto completo de checkpoints puede cargarse en GPU de consumo, pero no se detalla el consumo por rama.
- GPU recomendadas: no disponible. Por el tamaño de los checkpoints (ConvNeXt-S y redes de lesiones), es razonable esperar que quepa en GPUs de consumo como RTX 3090 o RTX 4090, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: no confirmado; el tamaño del repo (1,4 GB) es compatible con GPUs de 8-12 GB o superiores, pero no hay datos oficiales.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(path, map_location="cpu", weights_only=False)`) y los scripts del repositorio `cuanet-grading`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, los sistemas de grading de retinopatía diabética suelen basarse en CNN (ResNet, EfficientNet) o transformers de visión entrenados sobre datasets como DDR, EyePACS o Messidor, pero no se aportan datos concretos de comparación para este modelo.

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente "Research weights accompanying the papers; all rights reserved", por lo que no se autoriza el uso comercial sin permiso del autor.
- Licencia "other": no se detallan los términos exactos, lo que impide asumir permisos de redistribución o uso clínico.
- Sin pipeline declarado en Hugging Face: no hay una interfaz estandarizada de inferencia; es necesario usar los scripts del repositorio.
- Sesgos conocidos: no se documentan sesgos demográficos, étnicos ni de equipamiento de captura, algo crítico en imagen médica.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos o negativos en el grading, sin métricas publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Caveat para producción: al tratarse de pesos de investigación sin validación clínica externa documentada, no debe emplearse como dispositivo médico sin las certificaciones correspondientes.
- Dependencia de DDR: el entrenamiento y la fusión se ajustaron sobre el dataset DDR, lo que puede limitar la generalización a otras poblaciones o dispositivos de captura.

## Enlaces

- Hugging Face: https://huggingface.co/sohaibsulman/cuanet-grading
- Repositorio de código: https://github.com/Sohaibsul/cuanet-grading
