# olaverse/YellowMIST-Mend-1.0

## Resumen

YellowMIST-Mend-1.0 es un modelo pequeno de autocorreccion multilingue desarrollado por olaverse (Olaverse Labs). Su tarea no es la generacion de texto, sino la correccion ortografica y la restauracion de diacriticos y marcas tonales en 307 idiomas, incluyendo errores tipicos de teclado y errores de palabra real (real-word errors). Se distribuye como un modelo de caracteres de 8,7 millones de parametros (6 capas, dimension 192) que se combina con una lista de palabras por idioma para decidir cuando corregir y cuando no tocar una palabra.

El modelo se enmarca en la familia YellowMIST y se usa preferentemente a traves de la libreria `yellowmist` (Python y npm), que descarga el modelo bajo demanda, selecciona la region linguistica adecuada y lo ejecuta con ONNX Runtime sobre CPU. La relevancia practica esta en su diseno conservador: cada idioma tiene umbrales de confianza calibrados sobre FLORES dev para romper como maximo unas 5 palabras correctas por cada 1.000, lo que lo hace apto para integrarse en teclados, correctores en linea y formularios sin generar ruido excesivo.

Con licencia Apache 2.0 y un tamano de repositorio de 0,3 GB, el modelo esta pensado para despliegues ligeros en cliente o servidor, no para razonamiento generativo. Su interes actual reside en la cobertura idiomatica (307 lenguas, incluidas muchas de bajos recursos) y en la separacion explicita entre modos de envio (auto, suggest, off) que permite a las aplicaciones decidir el grado de intervencion por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de caracteres tipo transformer, 6 capas, dimension 192 (modelo de correccion) |
| Parametros totales | 8.720.261 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se ejecuta via ONNX Runtime y PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | 307 idiomas (lista completa en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (`mend.pt`), ONNX |

## Arquitectura y entrenamiento

El modelo es un codificador de caracteres de 6 capas y dimension 192 con 8,7 millones de parametros, orientado a token classification sobre secuencias de caracteres. La correccion se completa con una lista de palabras por idioma (candidatas y de guarda) empaquetada como `wordlists/<label>.tsv.gz`. El sistema de inferencia (`MendSystem` en `code/ymkit/mend.py`) combina la salida del modelo con esas listas y con los parametros de calibracion por idioma (`tau`, `margin`, `guard`, `min_conf`, `mode`) definidos en `calibration.json`.

El entrenamiento se apoya en la premisa de no corregir palabras que ya son formas comunes en la lista de palabras. Los umbrales por idioma se ajustaron sobre FLORES dev con el objetivo de romper como maximo unas 5 palabras correctas por cada 1.000. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Restauracion de diacriticos y marcas tonales en 307 idiomas (por ejemplo, vietnamita, yoruba, checo, turco).
- Correccion de errores tipograficos y de errores de palabra real (real-word errors).
- Correccion de errores tipicos de teclado (pulsaciones erroneas, omision de marcas).
- Salida con modo de envio por idioma: `auto` (120 idiomas), `suggest` (185) y `off` (2).
- Parametro `eagerness` (0-1) para aumentar o reducir el numero de correcciones; por encima de 0,75 tambien restaura marcas tonales en palabras comunes sin marcar.
- Ejecucion en CPU via ONNX Runtime con la libreria `yellowmist` (Python y npm).
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Correctores integrados en teclados moviles: el modelo puede corregir mientras se escribe en modo `auto` para los 120 idiomas habilitados, restaurando diacriticos y marcas tonales con una tasa de falsos positivos calibrada (unas 5,7 palabras correctas rotas por 1.000 en la mediana de 141 idiomas).
- Formularios y campos de texto en aplicaciones web: en modo `suggest` (185 idiomas) se subraya la posible correccion sin aplicarla, lo que permite al usuario aceptar o rechazar la sugerencia.
- Normalizacion de texto de entrada en pipelines de NLP: el modelo puede limpiar y restaurar marcas antes de pasos posteriores (traduccion, busqueda, indexacion) en idiomas de bajos recursos donde no hay correctores comerciales.
- Procesamiento de mensajes de usuario en plataformas multilingues: con 307 idiomas cubiertos, se puede aplicar una correccion conservadora por idioma detectado y desactivar (`off`) donde el modelo no es fiable.
- Restauracion de diacriticos en corpus historicos o transcripciones: util para textos escritos sin marcas (por ejemplo, vietnamita sin tonos) antes de su publicacion o analisis.
- Aplicaciones de escritura asistida en movil o escritorio: el paquete npm permite ejecutar el modelo en el cliente con ONNX Runtime, sin enviar el texto a un servidor.
- Filtrado de erratas en busquedas y consultas: corregir la consulta del usuario antes de lanzarla contra un indice, con el modo `suggest` para no alterar busquedas intencionadas.

## Benchmarks y rendimiento

YellowMIST-Bench (fix track), medianas sobre 141 idiomas con diacriticos o marcas tonales:

| Sistema | Marcas corregidas | Errores mixtos corregidos | Cambios correctos | Palabras correctas rotas / 1k |
|---|---|---|---|---|
| Mend-1.0 | 77% | 54% | 85% | 5,7 |
| Lista de palabras | 67% | 46% | 60% | 45,8 |
| Hunspell (12 idiomas) | 45% | 42% | 41% | 47,2 |

Erratas en ingles: 41% corregidas, 94% de los cambios correctos, 1,0 palabras correctas rotas por 1.000. La model card indica que los 307 idiomas estan evaluados en una tabla por idioma (con columnas de modo, porcentaje corregido, cambios correctos y roturas por 1.000 en texto limpio).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,7 millones de parametros el modelo es muy ligero y cabe en CPU.
- GPU recomendadas: no se documentan; el uso previsto es CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna, aunque el diseno apunta a ejecucion en CPU.
- Opciones de despliegue: libreria `yellowmist` (Python y npm) con ONNX Runtime; inferencia directa en PyTorch con el codigo del repositorio (`ymkit.mend.MendSystem`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Mend-1.0 | 8,7 M | no disponible | Autocorreccion y diacriticos, 307 idiomas | Apache 2.0 | Hugging Face, libreria `yellowmist` |
| Hunspell | no aplica (diccionarios) | no aplica | Corrector basado en diccionarios y reglas | LGPL/GPL segun diccionario | Ampliamente distribuido |
| Lista de palabras (baseline) | no aplica | no aplica | Correccion por coincidencia en lista | variable | Generica |

La model card compara Mend-1.0 con Hunspell (12 idiomas) y con una linea base de lista de palabras en YellowMIST-Bench, con ventaja clara en marcas corregidas (77% frente a 45% y 67%) y en cambios correctos (85% frente a 41% y 60%). No se dispone de comparativas con otros modelos neuronales de autocorreccion en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto ni razona: es exclusivamente un corrector de tokens; no debe evaluarse como un LLM.
- La restauracion de yoruba esta practicamente desactivada; la model card recomienda enrutar las marcas tonales de yoruba a DiacNet.
- Dos idiomas estan en modo `off` y 185 en modo `suggest`, lo que limita la correccion automatica en muchos casos.
- Tasa de falsos positivos calibrada en torno a 5,7 palabras correctas rotas por 1.000 en la mediana de idiomas; en algunos idiomas la cobertura es muy baja (por ejemplo, `abk_Cyrl` con 0,0% corregido).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de correcciones erroneas en palabras validas poco frecuentes.
- No se documentan sesgos especificos, composicion del dataset ni evaluacion de sesgos por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de las listas de palabras por idioma incluidas.
- Para produccion, respetar el campo `mode` de `calibration.json`; aplicar `fix()` en modo `suggest` como si fuera `auto` puede degradar la experiencia de usuario.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Mend-1.0
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
