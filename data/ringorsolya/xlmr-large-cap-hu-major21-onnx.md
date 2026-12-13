# ringorsolya/xlmr-large-cap-hu-major21-onnx

## Resumen

El modelo `ringorsolya/xlmr-large-cap-hu-major21-onnx` es una versión cuantizada a 8 bits y exportada a ONNX de un ajuste fino de XLM-RoBERTa large para clasificar textos políticos en húngaro dentro de las 21 categorías principales del Comparative Agendas Project (CAP). Está desarrollado por el usuario de Hugging Face `ringorsolya` y se distribuye específicamente para su uso en el navegador mediante transformers.js, lo que lo hace adecuado para aplicaciones web que necesiten clasificar contenido político sin depender de un servidor backend.

El modelo resuelve una tarea concreta de clasificación de temas de política pública: dado un fragmento de texto en húngaro (hasta los primeros 512 tokens), asigna una de las 21 etiquetas temáticas del CAP. Su relevancia radica en que empaqueta un modelo grande (XLM-RoBERTa large, ~560 millones de parámetros) en un formato ONNX de 8 bits de aproximadamente 0,6 GB, apto para inferencia en el navegador, y reporta un rendimiento validado manualmente con un F1 macro de 0,793 sobre una muestra de 420 textos.

La información disponible es limitada: la model card es muy escueta, no se detalla la licencia, no se especifican los datos exactos de entrenamiento (número de ejemplos, composición del corpus, hiperparámetros) y no se publican comparativas con otros modelos. Esta ficha se limita, por tanto, a lo que el autor declara explícitamente y marca como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificación de secuencias |
| Parametros totales | ~560 millones (heredados de FacebookAI/xlm-roberta-large; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (el benchmark se calcula sobre los primeros 512 tokens) |
| Tipos de cuantizacion | ONNX de 8 bits (int8); el modelo base en precisión completa también se referencia |
| Idiomas soportados | Húngaro (`hu`) |
| Licencia | No disponible |
| Formato de pesos | ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa large, un transformer encoder multilingüe preentrenado por Facebook AI. Sobre esa base, el autor ha realizado un ajuste fino supervisado para una tarea de clasificación de texto con 21 clases, correspondientes a los grandes temas de política del Comparative Agendas Project. La versión publicada es una conversión a ONNX con cuantización de 8 bits, pensada para ejecutarse en el navegador con transformers.js.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del corpus (más allá de que proviene del Hungarian Comparative Agendas Project), el uso de técnicas de regularización, búsqueda de hiperparámetros o si hubo etapas de ajuste adicionales. Tampoco se documenta ninguna innovación técnica más allá de la propia cuantización y exportación a ONNX. La model card únicamente declara el rendimiento del ajuste fino y la limitación de que no existe una clase "sin contenido político" (0).

## Capacidades

- Clasificación de texto en húngaro en 21 categorías temáticas de política pública (CAP major topics).
- Asignación de una única etiqueta por documento (clasificación multiclase, no multietiqueta).
- Procesamiento de hasta 512 tokens por texto; el benchmark se calcula sobre los primeros 512 tokens.
- Ejecución en navegador mediante transformers.js y pesos ONNX de 8 bits.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo "thinking", visión ni audio.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino y la evaluación se han realizado únicamente en húngaro.

## Casos de uso

- Clasificación de noticias políticas en húngaro: el modelo puede etiquetar automáticamente artículos o notas de prensa en una de las 21 categorías CAP, facilitando el análisis de agenda mediática sin infraestructura de servidor.
- Análisis de discursos parlamentarios: permite segmentar y clasificar intervenciones por tema de política pública, útil para estudios de ciencias políticas y seguimiento legislativo.
- Monitorización de redes sociales y foros: al ejecutarse en el navegador, puede integrarse en herramientas de análisis de opinión pública que procesen texto húngaro en el cliente.
- Etiquetado asistido para investigadores: sirve como primer paso de anotación automática en proyectos que construyan corpus etiquetados con el esquema CAP, reduciendo el esfuerzo manual.
- Aplicaciones web educativas o de divulgación: al no requerir backend, permite demos interactivas que clasifiquen textos políticos introducidos por el usuario en tiempo real.
- Filtrado temático en agregadores de contenido: puede clasificar flujos de noticias húngaras por área de política para personalizar boletines o paneles de seguimiento.

## Benchmarks y rendimiento

| Metrica | Valor (ONNX 8 bits) | Valor (precision completa) |
|---|---|---|
| F1 macro | 0,793 | 0,785 |
| Accuracy | 0,793 | No disponible |
| Tamano de la muestra | 420 textos validados manualmente | No disponible |
| Ventana evaluada | Primeros 512 tokens | No disponible |

Los datos proceden de la model card del autor. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,6 GB en ONNX de 8 bits; en GPU el consumo es bajo, del orden de 1-2 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3050 o superiores son suficientes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Despliegue: transformers.js (navegador), ONNX Runtime (CPU/GPU), y potencialmente servidores de inferencia compatibles con ONNX. No se documenta soporte para vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| ringorsolya/xlmr-large-cap-hu-major21-onnx | ~560 M | 512 | Clasificación CAP en húngaro | No disponible | ONNX int8 |
| FacebookAI/xlm-roberta-large | ~560 M | 512 | Modelo base multilingüe | MIT (según el modelo original) | Safetensors |
| Otros clasificadores CAP en húngaro | No disponible | No disponible | Clasificación temática | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables específicos para la misma tarea y idioma en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo asigna siempre una de las 21 categorías: no existe una clase "sin contenido político" (0), por lo que textos no políticos serán forzados a una etiqueta.
- El rendimiento declarado (F1 macro 0,793) procede de una muestra de 420 textos; puede no generalizar a dominios o estilos muy distintos.
- Solo se ha evaluado en húngaro; su uso en otros idiomas no está validado aunque el modelo base sea multilingüe.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial; es necesario contactar con el autor antes de utilizarlo en producción.
- Riesgo de sesgo: al entrenarse con datos del Hungarian Comparative Agendas Project, puede reflejar los sesgos temáticos y de cobertura de esa fuente.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos o con múltiples temas.
- La ventana de 512 tokens implica que textos más largos se truncan; el benchmark solo evalúa los primeros 512 tokens.
- No se documentan procesos de calibración de probabilidades ni umbrales de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ringorsolya/xlmr-large-cap-hu-major21-onnx
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Hungarian Comparative Agendas Project: https://cap.tk.elte.hu/en
- Comparative Agendas Project (proyecto internacional): no disponible en la información proporcionada
- Repositorio o paper del autor: no disponible en la información proporcionada
