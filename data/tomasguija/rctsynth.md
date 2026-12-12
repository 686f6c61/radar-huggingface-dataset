# TomasGuija/RCTSynth

## Resumen

RCTSynth (SynthRCT) es un modelo de síntesis de imágenes médicas desarrollado por Tomás Guija-Valiente, Norberto Malpica y Blanca Rodríguez-González, presentado en el congreso MICCAI 2026 (workshops y challenges). Resuelve un problema concreto de radioterapia guiada por imagen: la escasez de tomografías computarizadas (CT) repetidas de un mismo paciente para evaluar el movimiento anatómico y respiratorio a lo largo del tratamiento. En lugar de generar imágenes de forma genérica, el modelo aprende el campo de deformación anatómica entre volúmenes CT y lo aplica para sintetizar una CT "repetida" realista a partir de una CT de referencia.

Técnicamente es una arquitectura de registro variacional condicional (variational registration) que predice un campo de velocidad estacionario (stationary velocity field), lo integra en un campo de desplazamiento denso y deforma (warps) el volumen de origen. Incorpora un prior de anatomía de volumen completo y un decodificador por slabs con gestión de memoria, lo que permite procesar volúmenes 3D completos sin colapsar la VRAM. Se distribuye en dos checkpoints: el modelo variacional original y una extensión determinista condicionada por fase respiratoria.

El modelo es relevante para investigadores en imagen médica porque separa explícitamente la deformación (interpretable, exportable como campo de velocidad y de desplazamiento) de la imagen sintetizada, y porque permite muestreo de deformaciones específicas por paciente y recorrido del espacio latente. Su licencia MIT facilita la reutilización, aunque los datos de entrenamiento (DIR-Lab 4DCT) no se redistribuyen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Registro variacional condicional (VAE condicional) con prior de anatomía de volumen completo y decodificador por slabs con gestión de memoria |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: volúmenes CT 3D; tamaño de ventana no especificado) |
| Tipos de cuantización | no disponible (pesos en checkpoint PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen médica, no lingüístico) |
| Licencia | MIT (los pesos; no cubre los datos DIR-Lab ni datasets de terceros) |
| Formato de pesos | checkpoint PyTorch (`.ckpt`): `rctsynth.ckpt` y `phase_conditioned.ckpt`; tamaño del repo 0,2 GB |
| Pipeline | image-to-image |
| Frameworks | PyTorch, MONAI |
| Datos de entrenamiento | DIR-Lab 4DCT (caso 0 como validación); checkpoint de fase: subconjunto del tutorial MONAI Physio TCIA-4DLung |

## Arquitectura y entrenamiento

El modelo sigue una formulación de registro deformable variacional: dado un volumen CT de origen, un encoder de prior condicionado por anatomía de volumen completo estima una distribución latente; el decodificador por slabs, diseñado para gestionar memoria, reconstruye el campo de velocidad estacionario. Ese campo se integra (integración de flujo) para obtener un campo de desplazamiento denso, que finalmente se usa para deformar la imagen de origen mediante warping. La separación entre campo de deformación e imagen final permite exportar ambos artefactos de forma independiente.

El checkpoint original se entrenó con imágenes 4DCT torácicas pareadas del dataset DIR-Lab 4DCT, reservando el caso 0 para validación. La extensión condicionada por fase respiratoria se entrenó con diez fases respiratorias por sujeto siguiendo la configuración de MONAI Physio, usando la fase aproximadamente al 70 % del ciclo respiratorio como estado de origen fijo y una fase escalar objetivo `s ∈ [0, 1)` que condiciona tanto el prior de volumen completo como el decodificador local por slabs. En esta variante de prueba de concepto no se usa la ruta posterior: se decodifica directamente la media del prior condicionado, por lo que la inferencia es determinista. No se documentan en la información disponible el número de tokens, la composición detallada del dataset ni si hubo RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Síntesis de CT torácicas repetidas a partir de una CT de origen, mediante aprendizaje de deformaciones anatómicas.
- Predicción y exportación de campos de velocidad estacionarios y campos de desplazamiento densos.
- Exportación de volúmenes CT deformados (warped) listos para análisis posterior.
- Muestreo de deformaciones específicas por paciente (muestreo en el espacio latente).
- Recorrido e interpolación del espacio latente para explorar variabilidad anatómica.
- Síntesis de movimiento respiratorio condicionada por fase escalar (checkpoint `phase_conditioned.ckpt`), con inferencia determinista.
- Procesamiento de volúmenes 3D completos gracias al decodificador por slabs con gestión de memoria.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: es un modelo de imagen médica, no un modelo de lenguaje.

## Casos de uso

- Generación de CT repetidas sintéticas para aumento de datos: a partir de una única CT de un paciente se pueden muestrear múltiples deformaciones realistas y ampliar el conjunto de entrenamiento de modelos de segmentación o detección de lesiones torácicas.
- Evaluación de algoritmos de registro deformable: el modelo exporta campos de desplazamiento y de velocidad conocidos, lo que permite usarlos como verdad de referencia sintética para validar pipelines de registro.
- Estudio del movimiento respiratorio en radioterapia: con el checkpoint condicionado por fase se puede sintetizar el estado respiratorio en cualquier fase `s ∈ [0, 1)` a partir de una CT de referencia, útil para planificación y análisis de márgenes.
- Simulación de variabilidad anatómica entre fracciones de tratamiento: el muestreo de deformaciones específicas por paciente permite modelar cambios anatómicos inter-fracción sin adquirir nuevas CT.
- Validación de sistemas de seguimiento tumoral: las CT sintéticas con desplazamientos conocidos permiten medir la precisión de algoritmos de localización de tumores en escenarios controlados.
- Investigación en modelos generativos médicos: el espacio latente interpretable y la separación entre deformación e imagen facilitan experimentos de interpolación y análisis de factores de variación anatómica.
- Docencia y prototipado en imagen médica: el tamaño reducido del repo (0,2 GB) y la licencia MIT permiten desplegar el modelo en entornos académicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,2 GB, pero el procesamiento de volúmenes CT 3D completos con decodificador por slabs requiere memoria adicional no documentada.
- GPU recomendadas: no disponible. Por el tipo de carga (volúmenes 3D y MONAI) se espera que requiera GPU con memoria dedicada suficiente para el volumen completo; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. El diseño por slabs con gestión de memoria sugiere que se concibió para reducir el pico de VRAM, pero no se confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: PyTorch y MONAI (frameworks declarados). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de síntesis de CT o de registro deformable.

## Limitaciones y advertencias

- Dominio restringido: entrenado con CT torácicas 4DCT (DIR-Lab) y un subconjunto de TCIA-4DLung; no se garantiza su generalización a otras regiones anatómicas, modalidades o poblaciones.
- El checkpoint condicionado por fase es una prueba de concepto: no usa la ruta posterior y decodifica la media del prior, por lo que la inferencia es determinista y no modela incertidumbre.
- Riesgo de artefactos de deformación: al ser un modelo de warping, errores en el campo de velocidad pueden producir deformaciones anatómicamente no plausibles; no se documentan métricas de validación en la información disponible.
- Los datos de entrenamiento no se redistribuyen y quedan sujetos a los términos del proveedor (DIR-Lab, TCIA); la licencia MIT solo cubre los pesos.
- No se documentan sesgos demográficos ni de adquisición, pero la procedencia limitada de los datos hace probable un sesgo hacia las características de las cohortes de DIR-Lab y TCIA.
- Uso clínico: no hay evidencia en la información disponible de validación regulatoria ni clínica; no debe usarse para decisiones de tratamiento sin validación adicional.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier ficha orientada a esos usos no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TomasGuija/RCTSynth
- Paper (Hugging Face Papers): https://huggingface.co/papers/2609.08627
- Repositorio GitHub: https://github.com/TomasGuija/RCTSynth
- Dataset DIR-Lab 4DCT: https://med.emory.edu/departments/radiation-oncology/research-laboratories/deformable-image-registration/index.html
- MONAI Physio: https://github.com/Project-MONAI/monai-physio
- Licencia MIT: https://opensource.org/license/mit
- Referencia Castillo et al. (2010): https://doi.org/10.1088/0031-9155/55/1/018
- Referencia Castillo et al. (2009): https://doi.org/10.1088/0031-9155/54/7/001
- Referencia Hugo et al. (2017): https://doi.org/10.1002/mp.12059
- Dataset 4D-Lung (TCIA): https://doi.org/10.7937/K9/TCIA.2016.ELN8YGLE
