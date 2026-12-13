# zhouxzh/Ascend310B-Models

## Resumen

Ascend310B-Models es un repositorio agregador publicado por el usuario zhouxzh que reúne modelos de terceros empaquetados para su uso con el acelerador Ascend 310B de Huawei, dentro de un curso o material didáctico en línea (310b.cn). No se trata de un modelo único con pesos propios, sino de una colección de más de 130 ficheros organizados en nueve casos prácticos (reconocimiento de asistencia, seguimiento de objetos, teclado electrónico, reconocimiento de palma, analizador de espectro, coche inteligente, álbum inteligente, reconocimiento de gestos y chatbot), cada uno con artefactos ONNX, modelos compilados OM para perfiles 8T y 20T, y en el caso 9 ficheros safetensors.

El repositorio está pensado para ejecutarse directamente en el hardware Ascend 310B, usando los ficheros OM precompilados, o para practicar la conversión ATC partiendo de los ONNX. La librería declarada es MindSpore y los tags incluyen mindspore, onnx, safetensors y ascend310b. El tamaño total del repositorio es de 30,7 GB, concentrado mayoritariamente en el caso 9 (chatbot, 24,2 GB con 8 ficheros safetensors).

La relevancia de esta ficha es limitada como «modelo» en sentido estricto: se trata de un catálogo de material docente con licencias heterogéneas (el autor advierte que cada modelo conserva la licencia de su autor original y que algunos se restringen a investigación no comercial). No hay información sobre arquitectura, parámetros o contexto de un modelo base concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto heterogéneo de modelos de terceros; incluye modelos de visión, audio y un chatbot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen ONNX, OM 8T/20T y safetensors; no se detallan esquemas de cuantización) |
| Idiomas soportados | zh |
| Licencia | other (cada modelo conserva la licencia de su autor original; algunos limitados a investigación no comercial) |
| Formato de pesos | ONNX, OM (8T y 20T), safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de un modelo base concreto, ya que el repositorio agrupa modelos de distintos orígenes y tareas. Los artefactos incluidos cubren modelos de visión por computador (detección y seguimiento, reconocimiento de palma, reconocimiento de gestos), modelos de audio o espectro (caso 5, con un modelo de Hantek y la mención de un YOLO11s de TorchSig pendiente), y un conjunto de modelos de lenguaje para el chatbot (caso 9, con ficheros safetensors). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO.

La innovación técnica del repositorio no está en el entrenamiento, sino en el despliegue: ofrece versiones compiladas OM para dos perfiles de memoria del Ascend 310B (8T y 20T), de modo que el usuario puede ejecutar directamente en placa o practicar la conversión ATC desde ONNX. El autor advierte explícitamente que el recuento de ficheros de la tabla no permite inferir si un modelo está validado en placa.

## Capacidades

- Ejecución de inferencia en el acelerador Ascend 310B mediante ficheros OM precompilados para perfiles 8T y 20T.
- Conversión de modelos ONNX a OM mediante la herramienta ATC, como ejercicio didáctico.
- Caso 1: reconocimiento facial o de asistencia (2 ficheros ONNX, 2 OM 8T, 2 OM 20T).
- Caso 2: detección y seguimiento de objetivos (15 ONNX, 16 OM 8T, 1 OM 20T).
- Caso 3: teclado electrónico, con modelos de audio (54 ONNX, 40 OM 8T, 24 OM 20T).
- Caso 4: reconocimiento de palma (55 ONNX, 50 OM 8T, 55 OM 20T; incluye candidatos de investigación).
- Caso 5: analizador de espectro (1 ONNX, 1 OM 8T, 1 OM 20T; incluye modelo de Hantek).
- Caso 6: coche inteligente (1 ONNX, 1 OM 8T, 1 OM 20T).
- Caso 7: álbum inteligente (5 ONNX, 5 OM 8T, 5 OM 20T).
- Caso 8: reconocimiento de gestos en tiempo real (4 ONNX, 4 OM 8T, 4 OM 20T).
- Caso 9: chatbot, con 8 ficheros safetensors y modelos ONNX/OM (1 ONNX, 2 OM 8T, 1 OM 20T).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Docencia y prácticas con Ascend 310B: el repositorio sirve como banco de modelos listos para ejecutar en placa, permitiendo a estudiantes centrarse en la integración y no en la conversión.
- Práctica de conversión ATC: partiendo de los ONNX de cada caso, el alumno puede generar sus propios OM y comparar con los precompilados para perfiles 8T y 20T.
- Prototipado de sistemas de control de acceso: el caso 1 (asistencia) y el caso 4 (palma) ofrecen modelos de reconocimiento biométrico para construir demos de identificación.
- Vigilancia y seguimiento de objetos: el caso 2 permite montar un pipeline de detección y tracking sobre vídeo para aplicaciones de conteo o monitorización.
- Interfaces de gestos en tiempo real: el caso 8 proporciona modelos para reconocimiento de gestos orientados a control sin contacto en dispositivos embebidos.
- Gestión de imágenes en el borde: el caso 7 (álbum inteligente) permite clasificar y organizar fotografías localmente en el dispositivo.
- Asistente conversacional en chino: el caso 9 agrupa modelos de lenguaje con safetensors y tokenizadores para desplegar un chatbot básico en el acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador Ascend 310B de Huawei, con dos perfiles de memoria documentados (8T y 20T).
- Los ficheros OM están compilados específicamente para esos perfiles; no son portables a otras GPUs o NPUs sin reconversión.
- El tamaño del repositorio es de 30,7 GB; conviene descargar por caso usando `--include 'caseN/*'` para no arrastrar el total.
- El caso 9 (chatbot) es el más pesado (24,2 GB) y requiere verificar espacio y memoria del perfil 20T.
- No se documentan requisitos de VRAM para GPU convencionales ni opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo único, sino una colección de artefactos de terceros para un acelerador concreto, por lo que no existe una comparación directa con modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo con pesos propios ni una model card técnica: es un catálogo de material docente.
- Licencias heterogéneas: el campo `license: other` remite a las licencias originales de cada modelo; algunos se limitan a investigación no comercial, lo que impide asumir uso comercial.
- El autor advierte que el recuento de ficheros de la tabla no indica validación en placa; no debe interpretarse como garantía de funcionamiento.
- Idioma declarado: únicamente chino (zh); no se documenta soporte multilingüe.
- El caso 5 está incompleto (falta el YOLO11s de TorchSig para RTL-SDR) y el caso 4 incluye candidatos de investigación no necesariamente validados.
- Los OM están atados al Ascend 310B (perfiles 8T/20T); no son reutilizables en otros aceleradores sin conversión.
- No hay información sobre sesgos, alucinación ni comportamiento en producción de los modelos subyacentes.
- Fechas de creación y actualización del repositorio (diciembre de 2026) posteriores a la fecha habitual de consulta; conviene verificar el estado real del repositorio antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhouxzh/Ascend310B-Models
- Material didáctico en línea: https://310b.cn/
- Programas de ejemplo (GitHub): https://github.com/zhouxzh/Ascend310B
- Manifiesto de modelos: manifest.json (referenciado en la model card, dentro del repositorio)
