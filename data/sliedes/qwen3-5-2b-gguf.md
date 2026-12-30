# sliedes/Qwen3.5-2B-GGUF

## Resumen

Qwen3.5-2B-GGUF es la publicacion en formato GGUF de una cuantizacion dinamica Q3 del modelo base Qwen/Qwen3.5-2B, realizada por el usuario sliedes. Se trata de un archivo de 1,205 GB con 4,72 bits por peso en las capas, pensado para ejecutarse en llama.cpp estandar conservando el comportamiento del modelo original. El autor lo presenta como una alternativa optimizada frente a las herramientas de cuantizacion propias de llama.cpp y frente a los archivos de Unsloth para el mismo modelo.

El problema que aborda es la perdida de fidelidad que introduce la cuantizacion agresiva a 3 bits: el archivo emplea tipos por tensor (dynamic) y calibracion con imatrix sobre una mezcla de texto web, codigo, matematicas y respuestas de chat del propio modelo. El resultado es una divergencia KL de 0,015 nats por token en texto web, un 30-41% inferior a la mejor alternativa generada con llama-quantize --target-size al mismo tamano y un 72-82% inferior a los archivos de Unsloth.

Es relevante ahora porque permite ejecutar un modelo conversacional de 2B con soporte de tool calling en equipos modestos: el archivo cabe en 1,2 GB y la cuantizacion mantiene las puntuaciones de tareas dentro de los 2 puntos del modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B; cuantizacion GGUF de un transformer conversacional) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplo de ejecucion con -c 16384 en llama-server) |
| Tipos de cuantizacion | Q3_K_XL dinamico (4,72 bits por peso en las capas, 1,205 GB) |
| Idiomas soportados | no disponible (el texto de calibracion cubre cinco idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base Qwen/Qwen3.5-2B ni sobre sus datos de entrenamiento. La model card se centra en el proceso de cuantizacion, no en el entrenamiento del modelo original.

El proceso de cuantizacion consiste en asignar a cada tensor su propio tipo de cuantizacion ("D" de dynamic) con el metodo imatrix, calibrando con una mezcla de texto web multilingue (cinco idiomas), codigo, matematicas y una parte de respuestas de chat del propio modelo (con etiquetas think activadas y desactivadas) y prompts de codigo con sus respuestas. El autor indica que la mezcla de calibracion mejora la fidelidad en chat frente a la calibracion solo con texto web, codigo y matematicas. Existe un documento METHOD.md que describe el procedimiento, y el autor anuncia un informe tecnico y una implementacion limpia en preparacion.

Los datos tecnicos de validacion reportados incluyen la divergencia KL frente al modelo original BF16 (0,015 nats por token en texto web, 0,024 para la herramienta de llama.cpp y 0,063 para el archivo de Unsloth de mayo), la coincidencia exacta de los primeros 32 tokens en prompts de codigo y documentos largos (11,0% con thinking off y 23,6% con thinking on, frente a 1,7% y 5,9% del archivo de Unsloth) y la tasa de turnos de agente truncados en sesiones de texto plano (4 de 480, el 0,8%, frente a 2 del original).

## Capacidades

- Generacion de texto conversacional multilingue (el modelo base se calibro con cinco idiomas; la lista oficial no esta disponible).
- Razonamiento y resolucion de problemas matematicos, con puntuaciones GSM8K de 69,1-70,5 en las variantes evaluadas.
- Generacion de codigo, con pruebas de coincidencia en prompts de codigo y agentes.
- Modo de razonamiento con etiquetas think, activable o desactivable.
- Soporte de tool calling / function calling, evaluado con BFCL (72,5 en este archivo).
- Seguimiento de instrucciones (IFEval 66,7 en este archivo).
- Uso como agente con transcripciones de otros modelos evaluadas en la prueba de divergencia.
- Despliegue en llama.cpp estandar, con endpoints compatibles con OpenAI segun los tags del repositorio.

## Casos de uso

- Atencion al cliente automatizada en entornos con recursos limitados: el archivo de 1,2 GB se ejecuta en un servidor con poca CPU o GPU integrada, y el modelo puede gestionar conversaciones multi-turno con soporte de tool calling para consultas a sistemas externos.
- Copiloto de codigo integrado en el IDE o en el flujo de desarrollo: el archivo mantiene el 11% de coincidencia exacta en los primeros 32 tokens con thinking off, lo que es suficiente para autocompletado y sugerencias de bajo riesgo en un portatil sin GPU dedicada.
- Agentes automatizados de flujo multi-paso: el modelo obtiene 72,5 en BFCL, lo que permite construir agentes que llaman a herramientas y encadenan pasos en entornos con presupuesto de memoria muy ajustado.
- Procesamiento local de documentos confidenciales: al ejecutarse integramente en local con llama.cpp, no requiere enviar datos a la nube, lo que es adecuado para textos bajo cumplimiento regulatorio.
- Asistente de razonamiento en tareas de matematicas basicas: el modo thinking permite resolver problemas de aritmetica y algebra con una puntuacion GSM8K cercana al original (69,1 frente a 69,4), adecuado para tutoria o validacion automatica.
- Prototipado rapido de pipelines de extraccion de informacion: la combinacion de instruct following y tool calling permite generar salidas estructuradas en laboratorios de investigacion o entornos de desarrollo sin acceso a clusters de GPU.
- Educacion y pruebas de concepto en huggingface: la licencia Apache 2.0 y el tamano reducido facilitan el uso en cursos de machine learning y pruebas de integracion con llama-server.

## Benchmarks y rendimiento

Datos reportados por el autor (thinking off, mismas configuraciones para todos los archivos, precision en %):

| Archivo | Tamano | MMLU-Pro | GSM8K | IFEval | Tool calls (BFCL) |
|---|---|---|---|---|---|
| Original (BF16) | 3,897 GB | 33,0 | 69,4 | 65,6 | 74,2 |
| Este archivo (Q3_K_XL) | 1,205 GB | 32,3 | 69,1 | 66,7 | 72,5 |
| llama.cpp --target-size, mezcla del autor | 1,205 GB | 32,4 | 68,8 | 65,1 | 70,6 |
| llama.cpp --target-size, web/codigo/mates | 1,205 GB | no ejecutado | no ejecutado | no ejecutado | 74,8 |
| Unsloth Q3, mayo 2026 | 1,205 GB | no ejecutado | no ejecutado | no ejecutado | 51,9 |
| Unsloth Q8_0 | 2,012 GB | 33,1 | 70,5 | 66,9 | 74,4 |

Divergencia KL frente al modelo original BF16 (ratio de este archivo dividido por el archivo comparado; por debajo de 1 indica mayor fidelidad del archivo de este repositorio):

| Texto de evaluacion | Frente a llama.cpp (web/codigo/mates) | Frente a llama.cpp (mezcla del autor) | Frente a Unsloth mayo | Frente a Unsloth marzo |
|---|---|---|---|---|
| Texto web en cinco idiomas, codigo y matematicas | 0,63 (0,59-0,66) | 0,56 (0,54-0,58) | 0,237 (0,226-0,249) | 0,244 (0,234-0,255) |
| Respuestas de chat del modelo, thinking on | 0,53 (0,51-0,55) | 0,59 (0,57-0,61) | 0,175 (0,170-0,181) | 0,198 (0,193-0,205) |
| Respuestas de chat, thinking off | 0,66 (0,64-0,68) | 0,70 (0,67-0,73) | 0,215 (0,209-0,221) | 0,224 (0,217-0,231) |
| Respuestas a prompts de codigo, thinking off | no disponible | no disponible | 0,213 (0,210-0,215) | no disponible |
| Transcripciones de agente de otros modelos | no disponible | no disponible | 0,279 (0,260-0,301) | 0,252 (0,233-0,273) |

## Requisitos de hardware

- Inferencia con el archivo Q3_K_XL de 1,205 GB: cabe integramente en memoria RAM o VRAM de un dispositivo modesto; con cuantizacion Q3 se puede ejecutar con aproximadamente 1,5-2 GB de memoria total considerando el contexto.
- GPU: no se especifican recomendaciones concretas en la informacion disponible. El modelo es compatible con inferencia en CPU mediante llama.cpp; con la ventana de 16384 tokens del ejemplo, la auto-atencion requerira varios GB adicionales de KV cache que conviene dimensionar segun la GPU disponible.
- Cabe en GPU de consumo: si, la baja huella del archivo Q3 permite ejecutarlo en GPUs de gama media y en sistemas con poca VRAM; el autor no publica curvas de latencia ni recomendaciones de modelos concretos.
- Opciones de despliegue: llama.cpp estandar (llama-server, llama-cli), con endpoints compatibles con OpenAI segun los tags del repositorio. No se mencionan soporte de vLLM, Ollama ni TGI en la model card; llama.cpp es la unica ruta documentada y comprobada, en versiones b9180 (16 de mayo de 2026) y 1.1.0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Tool calling (BFCL) | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sliedes/Qwen3.5-2B-GGUF (este archivo) | 1,94B | 1,205 GB | 72,5 | 32,3 | apache-2.0 | Hugging Face |
| llama.cpp --target-size (mismo modelo base) | 1,94B | 1,205 GB | 70,6 (mezcla) / 74,8 (web/codigo) | 32,4 | apache-2.0 | Generable con llama.cpp |
| unsloth/Qwen3.5-2B-GGUF Q3 (mayo 2026) | 1,94B | 1,205 GB | 51,9 | no disponible | apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-2B-GGUF Q8_0 | 1,94B | 2,012 GB | 74,4 | 33,1 | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (BF16 original) | 1,94B | 3,897 GB | 74,2 | 33,0 | apache-2.0 | Hugging Face |

Nota: el autor indica tambien que si se dispone de 2,5 GB, su cuantizacion Q3 de Qwen3.5-4B obtiene entre 13 y 21 puntos mas en las cuatro tareas evaluadas, por lo que la comparativa entre modelos de distinto tamano puede resultar relevante en funcion de las restricciones de hardware.

## Limitaciones y advertencias

- El proceso de cuantizacion a 3 bits introduce una divergencia medible: 0,015 nats por token en texto web y una perdida de 0,6 puntos en MMLU-Pro y 1,7 puntos en tool calls respecto al original.
- En tool calling, el archivo obtiene 72,5 frente a 74,8 del archivo generado por llama.cpp calibrado con texto web, codigo y matematicas, con un intervalo de confianza que indica una diferencia significativa (-4,2 a -0,6).
- La mayor fidelidad medida en KL no se traduce siempre en mejores puntuaciones de tareas; el propio autor lo senala y recomienda no asumir superioridad universal del archivo.
- En pruebas de sesiones de agente, el archivo trunca 4 turnos de 480 frente a 2 del original; la diferencia esta dentro del ruido pero indica un posible modo de fallo en el que el modelo describe el siguiente paso sin emitir el comando.
- Los archivos comparados de Unsloth corresponden a versiones anteriores de su metodo Dynamic (2.0), por lo que parte de la ventaja reportada se debe a la antiguedad del metodo comparado y no a una diferencia tecnica intrinseca del archivo.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma especificas del modelo base; estos datos no estan disponibles en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero no se ha verificado en la informacion disponible la compatibilidad de la cuantizacion con las condiciones del modelo base (la relacion base_model_relation: quantized sugiere que hereda la licencia Apache 2.0).
- Solo se ha comprobado la carga y el funcionamiento en llama.cpp b9180 y 1.1.0; versiones anteriores no han sido probadas por el autor.
- El repositorio tiene solo 111 descargas y 0 likes; no existe una comunidad amplia que haya validado el archivo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sliedes/Qwen3.5-2B-GGUF
- Modelo base: Qwen/Qwen3.5-2B (referenciado en el repositorio)
- Archivo comparado Unsloth mayo: https://huggingface.co/unsloth/Qwen3.5-2B-MTP-GGUF
- Archivo comparado Unsloth marzo: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Cuantizacion Q3 de Qwen3.5-4B del mismo autor: https://huggingface.co/sliedes/Qwen3.5-4B-GGUF
- Documento de metodo referenciado: METHOD.md dentro del repositorio
- Informe tecnico y implementacion limpia: anunciados como en preparacion, sin enlace disponible
