# yangqwe1229/TiGeSR

## Resumen

TiGeSR (también referido como TIGER) es un sistema de superresolución de imágenes de texto en escena (scene text image super-resolution) presentado en CVPR 2026 bajo el título "Restore Text First, Enhance Image Later: Two-Stage Scene Text Image Super-Resolution with Glyph Structure Guidance". Lo desarrolla el equipo OpenVeraTeam y el repositorio de pesos lo publica el usuario yangqwe1229 en Hugging Face. El problema que aborda es la mejora de imágenes de baja resolución que contienen texto (por ejemplo, capturas de carteles, matrículas, documentos fotografiados), donde los métodos genéricos de superresolución degradan la legibilidad de los glifos.

A diferencia de un modelo de lenguaje, TiGeSR es un pipeline de visión por computador en dos etapas: una primera etapa de restauración de glifos y codificación de texto, y una segunda etapa de mejora de imagen basada en ControlNet. El repositorio ocupa 15,4 GB e incluye checkpoints para dos dominios de datos distintos (UZ-ST y "realce"). Se distribuye con licencia Apache-2.0 para el código, aunque el uso de los checkpoints queda sujeto además a las licencias de los modelos base empleados.

La relevancia actual reside en su enfoque de dos etapas con guiado por estructura de glifo, que separa la restauración del texto de la mejora fotográfica de la imagen, un planteamiento poco habitual en la literatura de superresolución y orientado específicamente a preservar la fidelidad tipográfica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: etapa 1 con modelo de restauración de glifos y encoder de texto; etapa 2 con ControlNet de mejora de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código); checkpoints sujetos a licencias de los modelos base |
| Formato de pesos | PyTorch: `.pth` (etapa 1, modelo y encoder) y `.pkl` (etapa 2, ControlNet) |

## Arquitectura y entrenamiento

TiGeSR sigue una arquitectura en dos etapas. La primera etapa ("restore text first") contiene un modelo de restauración de glifos junto con un encoder de texto, cuyos pesos se guardan como `model.pth` y `encoder.pth`. La segunda etapa ("enhance image later") es un checkpoint de ControlNet, guardado como `model.pkl`, que condiciona la mejora de la imagen completa sobre la representación restaurada en la primera fase. El guiado por estructura de glifo es la innovación central: la información tipográfica extraída en la etapa 1 se usa como señal de control para la etapa 2, de modo que la mejora fotográfica no destruya la forma de las letras.

El repositorio incluye dos conjuntos de checkpoints, uno entrenado sobre el dataset UZ-ST y otro bajo la carpeta "realce", y la model card indica explícitamente que deben usarse los dos checkpoints de la misma carpeta de dataset de forma conjunta. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que no es un modelo generativo de lenguaje. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de sistema.

## Capacidades

- Superresolución de imágenes que contienen texto en escena, con preservación de la estructura de los glifos.
- Restauración de texto como primera etapa, separada de la mejora fotográfica de la imagen.
- Mejora de imagen condicionada mediante ControlNet en la segunda etapa.
- Procesamiento de imágenes de baja resolución con texto degradado (capturas, fotos de carteles, documentos).
- Dos variantes de checkpoints para distintos dominios de datos (UZ-ST y realce).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de un LLM: es un modelo de visión especializado.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Digitalización de documentos fotografiados: el pipeline restaura primero los glifos y después mejora la imagen, lo que permite recuperar texto legible en escaneos de baja calidad antes de pasarlos a OCR.
- Lectura de matrículas y señalización: en imágenes de vigilancia o tráfico con texto pequeño y borroso, la etapa de restauración de glifos mejora la legibilidad de caracteres alfanuméricos antes del reconocimiento.
- Preprocesado para pipelines de OCR: al mejorar la estructura tipográfica, se puede insertar TiGeSR como paso previo a motores OCR en entornos donde la resolución de captura es limitada.
- Restauración de carteles y rótulos en fotografía urbana: la segunda etapa con ControlNet mejora la calidad fotográfica global sin deformar el texto restaurado.
- Mejora de capturas de pantalla y texto renderizado a baja resolución: útil para reescalar interfaces o documentos digitales manteniendo la forma de las letras.
- Investigación en superresolución de texto en escena: el repositorio y el dataset UZ-ST permiten reproducir y comparar el enfoque de dos etapas con guiado de glifos frente a métodos de una sola etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 15,4 GB, lo que da una orientación del orden de magnitud de los pesos, pero no se detalla el reparto entre etapas ni el consumo en inferencia.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio sugiere que puede requerir GPUs con memoria considerable, pero no hay datos oficiales.
- Opciones de despliegue: inferencia mediante el código del repositorio OpenVeraTeam/TiGeSR (PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Etapas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TiGeSR | Superresolución de texto en escena | Dos etapas (glifos + ControlNet) | no aplica | Apache-2.0 (código) | Hugging Face y GitHub |
| Métodos de superresolución de texto en escena de una etapa (p. ej. TSRN, TBSRN) | Superresolución de texto | Una etapa | no aplica | no disponible | no disponible |
| Superresolución de imagen genérica (p. ej. Real-ESRGAN) | Superresolución de imagen | Una etapa | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a planteamiento arquitectónico y licencia.

## Limitaciones y advertencias

- Es un modelo de visión especializado en texto en escena; no es un LLM y no debe evaluarse con métricas de lenguaje.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no se puede verificar su rendimiento frente a alternativas.
- Los checkpoints deben emparejarse por carpeta de dataset (UZ-ST o realce); mezclar checkpoints de carpetas distintas puede producir resultados incorrectos.
- La licencia Apache-2.0 cubre el código, pero la model card remite a las licencias de los modelos base para el uso de los checkpoints; es necesario revisarlas antes de un uso comercial.
- No se detallan sesgos, tasas de alucinación ni limitaciones idiomáticas, que en este contexto no aplican del mismo modo que en modelos generativos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yangqwe1229/TiGeSR
- Paper (CVPR Open Access): https://openaccess.thecvf.com/content/CVPR2026/html/Luo_Restore_Text_First_Enhance_Image_Later_Two-Stage_Scene_Text_Image_CVPR_2026_paper.html
- Código: https://github.com/OpenVeraTeam/TiGeSR
- Dataset UZ-ST: https://huggingface.co/datasets/mxluocv/UZ-ST
