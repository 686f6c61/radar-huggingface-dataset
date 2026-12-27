# scienceverse/bibr-sat-6l-sm-v31

## Resumen

bibr-sat-6l-sm-v31 es un segmentador de frases multilingüe ajustado al dominio cientifico, desarrollado por scienceverse para el proyecto bibr. Parte del modelo segment-any-text/sat-6l-sm (un transformer XLM-RoBERTa de 6 capas) y se ha especializado mediante LoRA en la deteccion de fronteras de frase dentro de articulos academicos en PDF y OCR. El modelo resuelve un problema concreto: la segmentacion de oraciones en texto cientifico ruidoso y en idiomas sin espacios (chino, japones), donde los segmentadores genericos introducen errores que degradan tareas posteriores de recuperacion, extraccion o analisis.

La relevancia practica reside en su empaquetado: se distribuye en ONNX Runtime en FP16 (449 MB) y se integra como backend de wtpsplit-lite dentro de bibr, lo que permite ejecutar inferencia ligera sin GPU dedicada. El repositorio no incluye tokenizador propio; debe usarse el de FacebookAI/xlm-roberta-base. Con licencia MIT y ajuste de umbral y ventana (0.85; block_size 256, stride 128), reduce los errores de frontera entre un 64% y un 68% frente al modelo base en varios conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa de 6 capas, base: segment-any-text/sat-6l-sm) |
| Parametros totales | no disponible (modelo de 6 capas; peso ONNX FP16 de 449 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de inferencia 256 con stride 128 (limite arquitectonico no disponible) |
| Tipos de cuantizacion | FP16 (modelo_optimized.onnx) |
| Idiomas soportados | Multilingue (datos de entrenamiento en ingles, lenguas europeas, cirilicas, indonesio y CJK sin espacios zh/ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_optimized.onnx) para ONNX Runtime / wtpsplit-lite |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa de 6 capas que hereda la arquitectura de segment-any-text/sat-6l-sm, especializada en prediccion de fronteras de frase. Sobre el modelo base se aplico un ajuste con LoRA y posteriormente se fusionaron los adaptadores en los pesos base, de modo que la inferencia funciona como un reemplazo directo en wtpsplit-lite y ONNX Runtime. No requiere tokenizador propio: se usa el de FacebookAI/xlm-roberta-base.

El entrenamiento empleo 50.685 frases extraidas de 9.603 parrafos dentro del conjunto bibr-scientific-multiling-v31: 38.685 frases de PDF/OCR cientificos con etiquetado por consenso en ingles, lenguas europeas, cirilicas, indonesio y CJK sin espacios (zh/ja); 6.000 frases biomedicas de CRAFT; y 6.000 frases cientificas de peS2o. Se aplico una cuarentena estricta por familias de articulos frente a todos los conjuntos de evaluacion (sin solapamiento). No se documentan datos sobre RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Segmentacion de frases en texto cientifico multilingue, incluido texto procedente de PDF y OCR.
- Manejo de idiomas sin espacios (chino y japones), preservando un rendimiento del 97,18% de F1 en el conjunto CJK evaluado.
- Prediccion de fronteras de frase mediante un umbral configurable (recomendado 0,85) y ventana deslizante (block_size 256, stride 128).
- Inferencia en ONNX Runtime y en wtpsplit-lite, con paridad verificada entre cinco backends (active_adapter, merged_pytorch, raw_onnx, optimized_onnx, wtpsplit_lite).
- Integracion directa en bibr mediante la variable de entorno WTPSPLIT_MODEL=scienceverse/bibr-sat-6l-sm-v31, con sobrescritura de umbral, block_size y stride.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo discriminativo de segmentacion.

## Casos de uso

- Procesamiento de corpus academicos: cortar articulos cientificos en frases para indexar en buscadores o bases de datos; el ajuste sobre CRAFT y peS2o reduce errores en parrafos con citas y notacion tecnica.
- Extraccion de informacion biomedica: segmentar resumenes y secciones de articulos PubMed/CRAFT antes de aplicar NER o relacion de entidades, con un F1 de frontera del 99,30% en el test externo de CRAFT.
- Pipeline de OCR de PDFs antiguos o escaneados: recuperar asuncion de frases en texto con ruido de reconocimiento gracias al entrenamiento sobre PDF/OCR cientificos.
- Procesado de literatura multilingue: segmentar articulos en ingles, lenguas europeas, cirilicas e indonesio con un F1 del 98,40% en el conjunto multilingue reservado (10 idiomas).
- Segmentacion de texto CJK sin espacios: dividir correctamente frases en articulos en chino y japones, donde los separadores por espacios no existen, con un 97,18% de F1 en el conjunto especifico.
- Despliegue en entornos con recursos limitados: al ser un ONNX FP16 de 449 MB ejecutable en CPU con ONNX Runtime, sirve para microservicios o tareas batch en servidores sin GPU.
- Alimentacion de modelos posteriores: proporcionar frases limpias a modelos de embedding o LLM para tareas de resumen y respuesta a preguntas en el dominio cientifico.

## Benchmarks y rendimiento

Resultados de F1 de frontera (y errores totales de frontera) frente al modelo base segment-any-text/sat-6l-sm:

| Benchmark | sat-6l-sm (0,25; 512/64) | bibr-sat-6l-sm-v31 (0,85; 256/128) | Reduccion de errores |
|---|---:|---:|---:|
| CRAFT external test (1.974 parrafos) | 98,03% (155 err) | 99,30% (55 err) | -64,5% |
| Held-out OA 60 families (713 parrafos) | 98,21% (123 err) | 99,43% (39 err) | -68,3% |
| Held-out Multilingual OA 45 families (714 parrafos, 10 idiomas) | 95,41% (217 err) | 98,40% (74 err) | -65,9% |
| Held-out Spaceless CJK (zh/ja, 109 parrafos) | 100,00% (0 err) | 97,18% (30 err) | Preservado (-88,8% de errores frente a v3) |

Verificacion de paridad entre backends: decisions_match=true y desviacion maxima de probabilidad en optimized_onnx de 1,01e-4 con umbral 0,85 y ventana 256/128.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso ONNX FP16 ocupa 449 MB, por lo que la memoria necesaria es inferior a 1 GB en la practica habitual.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; no requiere A100, H100 ni RTX 4090. El modelo esta orientado a ejecucion en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna; tambien en CPU.
- Opciones de despliegue: ONNX Runtime (model_optimized.onnx), wtpsplit-lite y el proyecto bibr (WTPSPLIT_MODEL=scienceverse/bibr-sat-6l-sm-v31). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento (F1 frontera) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bibr-sat-6l-sm-v31 | 6 capas (base sat-6l-sm) | 256/128 | 99,30% CRAFT; 99,43% OA; 98,40% multilingue; 97,18% CJK | MIT | Hugging Face, ONNX FP16 |
| segment-any-text/sat-6l-sm | 6 capas | 512/64 (config. prod) | 98,03% CRAFT; 98,21% OA; 95,41% multilingue; 100% CJK | no disponible en la informacion | Hugging Face |
| Segmentadores basados en reglas (p. ej. Punkt) | no aplica | no aplica | no disponible en la informacion | variable | multiples |

## Limitaciones y advertencias

- Es un modelo exclusivamente de segmentacion de frases; no genera texto ni resuelve otras tareas.
- No incluye tokenizador en el repositorio: es obligatorio cargar el de FacebookAI/xlm-roberta-base, lo que anade una dependencia externa.
- En texto CJK sin espacios el modelo baja del 100% al 97,18% de F1; en ese dominio concreto es peor que el modelo base, aunque mejora frente a la version v3.
- Los hiperparametros de inferencia (umbral 0,85; ventana 256/128) estan fijados para el rendimiento evaluado; cambiarlos sin reevaluar puede degradar la calidad.
- Los datos de entrenamiento se centran en literatura cientifica; el rendimiento en texto general, conversacional o de dominio no academico no esta documentado.
- Riesgo de sesgo hacia los idiomas y estilos presentes en el corpus (ingles, lenguas europeas, cirilicas, indonesio, zh/ja); idiomas no representados pueden funcionar peor.
- La licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base sat-6l-sm y del tokenizador de XLM-RoBERTa antes de distribuir en produccion.
- No se publican datos de latencia ni throughput, por lo que los requisitos de rendimiento en produccion deben medirse internamente.

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-sat-6l-sm-v31
- Modelo base: https://huggingface.co/segment-any-text/sat-6l-sm
- Tokenizador requerido: https://huggingface.co/FacebookAI/xlm-roberta-base
- Repositorio bibr: https://github.com/scienceverse/bibr
