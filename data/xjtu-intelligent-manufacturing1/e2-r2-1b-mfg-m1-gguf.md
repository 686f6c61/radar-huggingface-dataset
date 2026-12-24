# XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-GGUF

## Resumen

E2-R2-1B-MFG-M1-GGUF es la version cuantizada en formato GGUF del modelo E2-R2-1B-MFG-M1-BF16, desarrollado por XJTU-Intelligent-Manufacturing1 (Universidad de Jiaotong de Xian) a partir de la arquitectura Qwen3.5. Se trata de un modelo de generacion de texto de aproximadamente 874 millones de parametros especializado en ingenieria mecanica y fabricacion: responde en chino a preguntas breves sobre mecanizado, sujecion, inspeccion y tratamientos termicos.

El modelo se ha obtenido mediante edicion de pesos sobre E2-R2-1B-Instruct-BF16, no mediante entrenamiento desde cero, lo que lo convierte en un ajuste de dominio de bajo coste. Su relevancia practica reside en el despliegue local: al publicarse en GGUF y con licencia Apache 2.0, puede ejecutarse en CPU con llama.cpp (incluso con `-ngl 0`, sin capa alguna en GPU) en entornos industriales o de laboratorio con hardware muy modesto.

La publicacion es reciente (diciembre de 2026) y sus cifras de adopcion son reducidas (601 descargas, 3 likes), por lo que debe considerarse un modelo de nicho orientado a aprendizaje y diagnostico preliminar, no a produccion sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (no se detalla variante concreta) |
| Parametros totales | 873.946.912 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 1024`) |
| Tipos de cuantizacion | Q8_0 (941,3 MB) y Q6_K (757,7 MB); el modelo base esta en BF16 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto puro), convertido desde BF16 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3.5, segun la etiqueta del modelo, con 873.946.912 parametros. No se publica informacion sobre numero de capas, dimension de atencion, tipo de atencion (completa o lineal) ni sobre el modo thinking de la familia, mas alla del flag `--reasoning off` que aparece en el comando de ejemplo de llama.cpp, lo que indica que la familia base contempla un modo de razonamiento desactivable.

El entrenamiento no parte de cero: los autores indican que **editaron los pesos** de E2-R2-1B-Instruct-BF16 para obtener la variante M1. No se detallan el corpus utilizado, el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se documenta ningun mecanismo de decodificacion especulativa o de atencion lineal. La validacion reportada es una comparacion interna con el modelo original sobre el mismo conjunto de preguntas: segun los autores, M1 sugiere con mas frecuencia que comprobar primero en problemas de mecanizado habituales.

## Capacidades

- Generacion de texto conversacional en chino sobre ingenieria mecanica y fabricacion.
- Respuestas breves de diagnostico preliminar en mecanizado (por ejemplo, vibracion en mandrinado profundo), sujecion de piezas, inspeccion y tratamientos termicos (templado y revenido).
- Modelo solo texto: los GGUF publicados son explicitamente text-only.
- Soporte de conversacion multi-turno segun la etiqueta `conversational` del Hub.
- Modo de razonamiento desactivable mediante el parametro `--reasoning off` de llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning.
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- **Formacion tecnica en taller**: consultas rapidas en chino sobre causas de defectos (marcas de vibracion, grietas tras templado) con respuestas concisas y ejecutables, util como primera linea de apoyo para operarios en formacion.
- **Diagnostico preliminar de mecanizado**: ante un sintoma concreto (chatter, desgaste prematuro de herramienta), el modelo propone una lista corta de comprobaciones iniciales, reduciendo el tiempo hasta la primera hipotesis en mantenimiento.
- **Despliegue en entorno local sin GPU**: con llama-cli y `-ngl 0` funciona integramente en CPU; el Q6_K (757,7 MB) cabe en portatiles y equipos industriales con pocos recursos, sin conexion a internet.
- **Base para ajuste fino adicional (LoRA/QLoRA)**: al ser un modelo de 874 millones de parametros con licencia Apache 2.0, sirve como punto de partida economico para especializar aun mas el dominio (por ejemplo, procedimientos internos de planta) con un entrenamiento de bajo coste.
- **Asistente de documentacion en planta**: integrado en un chat interno en chino, responde preguntas frecuentes sobre tratamientos termicos o utillajes sin necesidad de infraestructura de servidor.
- **Prototipado de aplicaciones RAG de dominio**: el modelo puede actuar como generador de respuestas en un pipeline de recuperacion sobre manuales de fabricacion, con la ventaja de que su baja huella de memoria permite co-ubicarlo con el indice vectorial en la misma maquina.
- **Generacion de preguntas y respuestas de entrenamiento**: su salida concisa en chino sobre temas de mecanizado puede usarse como fuente de borradores para crear datasets sinteticos de dominio, sujetos a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los autores solo reportan una comparacion interna cualitativa frente al modelo base, sin metricas numericas ni conjuntos estandar (MMLU, HumanEval, GSM8K, C-Eval u otros).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para Q8_0 (941,3 MB) y unos 760 MB para Q6_K, mas el estado de KV cache segun el contexto elegido (no documentado; el ejemplo usa `-c 1024`).
- Funciona en CPU: el comando recomendado por los autores emplea `-ngl 0 -t 5`, es decir, cero capas en GPU y cinco hilos de CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) con una fraccion minima de VRAM; tambien en Apple Silicon y en mini-PC sin acelerador.
- Opciones de despliegue: llama.cpp (requiere una compilacion con soporte de Qwen3.5, segun los autores); el Hub lo marca como `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI en la documentacion proporcionada.
- Latencia y throughput: no disponibles. La temperatura recomendada es 0 y el modo de razonamiento se desactiva (`--reasoning off`), lo que sugiere preferencia por salidas deterministas y breves como ajuste por defecto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de terceros para comparar. La unica referencia directa en la documentacion es el modelo base del que deriva:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E2-R2-1B-MFG-M1 (GGUF, Q8_0 / Q6_K) | 873.946.912 | No disponible | Mecanizado, sujecion, inspeccion, tratamientos termicos (chino) | Apache 2.0 | Hub de Hugging Face (GGUF) |
| E2-R2-1B-MFG-M1-BF16 | No disponible en la informacion | No disponible | Mismo dominio, pesos completos | Apache 2.0 | Hub de Hugging Face (BF16) |
| E2-R2-1B-Instruct-BF16 | No disponible en la informacion | No disponible | Instruccion general; origen de la edicion de pesos | No disponible en la informacion | Hub de Hugging Face |

No se han encontrado en la informacion proporcionada comparaciones con otros modelos de dominio de fabricacion; por tanto, la comparativa con alternativas externas se considera no disponible.

## Limitaciones y advertencias

- **Fiabilidad limitada fuera de casos comunes**: los propios autores advierten que las respuestas son menos fiables ante condiciones poco familiares, calculos dimensionales y decisiones con multiples restricciones simultaneas.
- **Riesgo de alucinacion en datos tecnicos**: en un modelo de 874 millones de parametros especializado por edicion de pesos, los valores numericos, tolerancias y parametros de proceso deben verificarse siempre; no habia benchmarks publicados que permitan acotar el error.
- **Idioma**: solo chino (zh). No se garantiza comportamiento bilingue ni calidad en castellano u otros idiomas.
- **Ambito de uso restringido**: la model card limita el uso a aprendizaje y diagnostico preliminar. Antes de operar equipos o liberar piezas, un ingeniero cualificado debe revisar los calculos y decisiones de proceso contra los planos y especificaciones vigentes.
- **Contexto no especificado**: la longitud de contexto real no se documenta; el ejemplo de llama.cpp emplea 1024 tokens, por lo que conviene no asumir ventanas mayores sin pruebas.
- **Cuantizacion Q6_K**: los autores indican que, aunque ahorra memoria, la consistencia de las respuestas puede empeorar frente a Q8_0.
- **Dependencia de version de llama.cpp**: requiere una compilacion que soporte Qwen3.5; los binarios antiguos pueden no cargar el modelo.
- **Licencia Apache 2.0**: permite uso comercial y modificacion sin restricciones de redistribucion reseñables, pero no exime de la responsabilidad sobre el contenido generado.
- **Madurez del proyecto**: 601 descargas y 3 likes en el Hub, publicacion de diciembre de 2026; no existe evidencia de una comunidad amplia de validacion independiente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-GGUF
- Modelo base BF16: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-BF16
- Modelo original E2-R2-1B-Instruct-BF16: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16
- Notas de version: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-GGUF/blob/main/MODIFICATIONS.md
- Sumas de verificacion SHA256: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-GGUF/blob/main/SHA256SUMS.txt
- Licencia Apache 2.0: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-GGUF/blob/main/LICENSE
- Descarga directa Q8_0: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-GGUF/resolve/main/E2-R2-1B-MFG-M1-Q8_0.gguf
- Descarga directa Q6_K: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-MFG-M1-GGUF/resolve/main/E2-R2-1B-MFG-M1-Q6_K.gguf
