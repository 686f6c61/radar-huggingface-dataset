# rwx9032/Genshin-Yap-48-step

## Resumen

Genshin-Yap-48-step es un modelo de reconocimiento óptico de caracteres (OCR) especializado en los avisos de recogida e interacción de Genshin Impact, desarrollado por el usuario rwx9032 como micro-ajuste del reconocedor Yap de 2.201 clases que utiliza BetterGI 0.68.0. Resuelve la lectura de textos cortos en chino simplificado (entre 1 y 8 caracteres) que aparecen en pantalla con efectos de aparición gradual, caracteres poco frecuentes y repeticiones consecutivas, casos en los que el modelo base presenta errores.

El modelo se distribuye en dos formatos: un state dict nativo de PyTorch (`model.pt`) acompañado del grafo de entrenamiento (`training_graph.onnx`) para continuar el ajuste, y un ONNX de despliegue (`model_training.onnx`) con salida CTC de 48 pasos temporales que BetterGI puede cargar directamente. La arquitectura es una red convolucional-recurrente de reconocimiento de texto con decodificación CTC, que procesa recortes en escala de grises de 221×32 píxeles rellenados a 384×32 y produce una distribución sobre 2.201 clases (índice 0 reservado para el blanco CTC).

La relevancia actual es acotada pero clara: es una pieza de infraestructura para automatización de un juego concreto, con métricas de exactitud muy altas sobre datos sintéticos (99,08 % de coincidencia exacta en el conjunto de prueba nuevo) y un coste de inferencia en CPU de unos 3,11 ms por imagen, lo que lo hace viable en tiempo real sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto (CNN + recurrente) con decodificacion CTC; 48 pasos temporales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 32×384 en escala de grises |
| Tipos de cuantizacion | no disponible (pesos en FP32 en ONNX y PyTorch) |
| Idiomas soportados | chino simplificado (zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch state dict (`model.pt`), ONNX (`training_graph.onnx`, `model_training.onnx`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de tipo secuencia-a-secuencia con CTC, heredado del proyecto Yap (Alex-Beng/Yap). La entrada es un recorte en escala de grises de 32 píxeles de alto y 384 de ancho (221×32 rellenado con negro a la derecha), con valores normalizados en [0, 1] y forma `[N, 1, 32, 384]`. La salida tiene forma `[48, N, 2201]`: 48 pasos temporales (frente a los 24 del modelo base de BetterGI 0.68.0) y 2.201 clases, donde el índice 0 corresponde al token blanco de CTC. La decodificación es greedy, siguiendo las reglas del decodificador de BetterGI. El vocabulario está en `index_2_word.json`.

El ajuste se realizó durante 16 épocas sobre una GPU RTX 3060, con un manifiesto final de 158.882 imágenes sintéticas generadas a partir del TextMap en chino simplificado de AnimeGameData. Los textos de entrenamiento, validación y prueba se normalizaron con plantillas aisladas entre sí para evitar fuga de información. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo discriminativo de OCR. La innovación principal es el aumento de pasos temporales de 24 a 48, que mejora la separación de caracteres consecutivos y la lectura de textos con aparición gradual.

## Capacidades

- Reconocimiento de texto en chino simplificado en recortes de 1 a 8 caracteres, orientado a avisos de recogida e interacción de Genshin Impact.
- Manejo de texto con efecto de aparición gradual (fade-in), con 99,50 % de coincidencia exacta en el subconjunto de prueba correspondiente.
- Reconocimiento de caracteres poco frecuentes (definidos como aquellos presentes en 5 o menos etiquetas distintas del corpus inicial), con 99,50 % de coincidencia exacta.
- Reconocimiento de caracteres repetidos consecutivos, con 83/88 (94,32 %) de acierto en el conjunto de prueba nuevo.
- Robustez ante bajo contraste: 98,96 % de coincidencia exacta cuando el contraste local se reduce al 65 %.
- Salida de probabilidades CTC en 48 pasos temporales, compatible con decodificación greedy y con cálculo de pérdida CTC para ajuste posterior.
- Soporte de lotes dinámicos en ONNX; se validaron lotes de 1, 4 y 5 en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de imagen a texto.

## Casos de uso

- Automatización de recogida en Genshin Impact con BetterGI: el modelo se coloca en `Assets/Model/Yap/` junto con `index_2_word.json` y BetterGI lo usa como motor Yap para leer los avisos de interacción en pantalla; su latencia de 3,11 ms en CPU permite procesar fotogramas en tiempo real sin penalizar el rendimiento del juego.
- Lectura fiable de avisos con aparición gradual: los textos que se desvanecen o aparecen progresivamente en la interfaz se reconocen con un 99,50 % de coincidencia exacta en el subconjunto específico, lo que reduce las pérdidas de detección en automatizaciones de farmeo.
- Detección de objetos con nombres poco frecuentes: al cubrir caracteres raros con un 99,50 % de acierto, el modelo sirve para inventarios o menús que incluyen nombres de objetos atípicos que el modelo base confundía.
- Reconocimiento de etiquetas con caracteres repetidos: útil en avisos como confirmaciones o nombres con dígitos y letras duplicadas, donde el modelo alcanza un 94,32 % en el subconjunto de repeticiones.
- Procesamiento por lotes de capturas para análisis offline: la salida ONNX admite lotes dinámicos (validados con tamaños 1, 4 y 5), de modo que se pueden clasificar grandes volúmenes de recortes de pantalla en CPU para construir estadísticas de sesión o depurar automatizaciones.
- Reentrenamiento y ajuste fino: el state dict de PyTorch junto con `training_graph.onnx` y `load_native.py` permiten cargar el modelo con onnx2torch, obtener log-probabilidades y continuar el entrenamiento con pérdida CTC sobre nuevos datos o dominios.
- Filtrado de baja calidad en pipelines de OCR de juego: la evaluación bajo contraste reducido (98,96 %) permite usar el modelo como etapa de verificación en capturas con iluminación o transparencias adversas.

## Benchmarks y rendimiento

| Test | Correctos / muestras | Exactitud de linea completa | CER |
|---|---:|---:|---:|
| Conjunto de validacion | 1.233 / 1.234 | 99,92 % | 0,014 % |
| Conjunto de prueba reservado original | 1.359 / 1.362 | 99,78 % | 0,037 % |
| Nuevo conjunto de prueba independiente | 2.378 / 2.400 | 99,08 % | 0,190 % |
| Nuevo test, texto con aparicion gradual | 1.194 / 1.200 | 99,50 % | 0,106 % |
| Nuevo test, caracteres poco frecuentes | 995 / 1.000 | 99,50 % | 0,085 % |
| Nuevo test, estres de bajo contraste (65 %) | 2.375 / 2.400 | 98,96 % | 0,205 % |

Datos adicionales del conjunto de prueba nuevo: 257/258 muestras de cuatro caracteres solo en chino fueron correctas, con 0 casos de cuatro caracteres leídos como tres; las muestras con caracteres repetidos consecutivos alcanzaron 83/88 (94,32 %). La coincidencia exacta exige que todos los caracteres y signos de puntuación coincidan; el CER se calcula como distancia de edición total dividida entre el número de caracteres de referencia. La inferencia en CPU con ONNX Runtime (4 hilos, 100 mediciones) tiene una mediana de 3,11 ms por imagen, sin incluir el preprocesado de captura ni el resto del flujo de la aplicación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU y el tamaño del repositorio es de 0,0 GB, lo que indica pesos muy pequeños.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una RTX 3060 durante 16 épocas.
- Cabe en cualquier GPU consumer e incluso en CPU: la inferencia de referencia se midió en CPU con ONNX Runtime y 4 hilos (3,11 ms de mediana por imagen).
- Opciones de despliegue: ONNX Runtime (formato de despliegue para BetterGI), PyTorch con onnx2torch para ajuste fino. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de OCR.
- Latencia y throughput estimados: 3,11 ms por imagen en CPU (mediana, 4 hilos, sin preprocesado); el throughput exacto no está publicado, pero a esa latencia equivale a más de 300 imágenes por segundo en un solo hilo de ejecución efectivo.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Pasos temporales | Exactitud reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Genshin-Yap-48-step | OCR CTC (Yap) | 2.201 | 48 | 99,08 % en test nuevo sintetico | GPL-3.0 | Hugging Face (rwx9032) |
| Yap base (BetterGI 0.68.0) | OCR CTC (Yap) | 2.201 | 24 | no disponible en esta ficha | GPL-3.0 | Repositorio de BetterGI |
| Yap (Alex-Beng) | OCR CTC | no disponible | no disponible | no disponible | GPL-3.0 | GitHub Alex-Beng/Yap |

No se dispone de datos comparativos de rendimiento del modelo base ni de otras alternativas de OCR para Genshin Impact en la información proporcionada. La única diferencia cuantificada es el número de pasos temporales (48 frente a 24) y las métricas del micro-ajuste sobre datos sintéticos.

## Limitaciones y advertencias

- La exactitud se ha medido únicamente sobre imágenes sintéticas; la precisión en el juego real no se ha establecido, por lo que las cifras de la tabla no deben extrapolarse sin validación en capturas reales.
- La exactitud global en el nuevo conjunto de prueba (99,08 %) sigue por debajo del 99,5 %, y el subconjunto de caracteres repetidos consecutivos es el más débil (94,32 %).
- El modelo solo cubre chino simplificado y textos de 1 a 8 caracteres; no es un OCR general y fallará con otros idiomas, longitudes mayores o tipografías distintas a las del juego.
- El vocabulario está fijado a 2.201 clases del diccionario de BetterGI 0.68.0; cualquier texto fuera de ese conjunto no puede reconocerse.
- Licencia GPL-3.0: cualquier uso o distribución derivada debe cumplir las obligaciones de copyleft de la GPL, lo que puede ser restrictivo en productos propietarios.
- Es un micro-ajuste de la comunidad, independiente de los proyectos oficiales de Genshin Impact, Yap y BetterGI; no hay garantía de soporte ni de compatibilidad con versiones futuras de BetterGI.
- El repositorio no incluye fuentes, texturas ni el conjunto de datos de entrenamiento, lo que dificulta reproducir exactamente el ajuste.
- Riesgo de alucinación en el sentido de lecturas erróneas: con entradas de bajo contraste o degradadas, el decodificador CTC puede producir cadenas plausibles pero incorrectas sin señal de confianza explícita en la interfaz de BetterGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rwx9032/Genshin-Yap-48-step
- Implementación upstream Yap: https://github.com/Alex-Beng/Yap
- BetterGI 0.68.0 (modelo y diccionario base): https://github.com/babalae/better-genshin-impact/tree/0.68.0
- Código de micro-ajuste: https://github.com/rwx9032/genshin-ocr-finetune/tree/Yap
- Fuente de textos (AnimeGameData): https://gitlab.com/Dimbreath/AnimeGameData
