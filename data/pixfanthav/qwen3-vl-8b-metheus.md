# Pixfanthav/Qwen3-VL-8B-Metheus

## Resumen

Qwen3-VL-8B-Metheus es una conversión del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Cloud, realizada por el usuario Pixfanthav para la aplicación Metheus, un motor de inferencia que ejecuta modelos en la NPU de teléfonos con chip Snapdragon. No es un modelo nuevo ni un ajuste fino: los pesos originales se han reformateado a un formato numérico distinto (cuantización de 8 bits) y reorganizado según el layout propietario del motor Metheus.

El repositorio ocupa 9,4 GB e incluye dos carpetas: `text_encoder_q8`, con las capas de texto cuantizadas a 8 bits, y `vision_q8`, con el codificador visual también en 8 bits. Según la model card, los ficheros están pensados para usarse como codificador de texto de un modelo de imagen dentro de Metheus y no para cargarse en otros frameworks.

Su relevancia es acotada: solo interesa a quien quiera desplegar las capacidades de Qwen3-VL-8B-Instruct en dispositivos móviles con NPU Snapdragon mediante la app Metheus. Metheus es un proyecto independiente no afiliado a los creadores de Qwen. El modelo se publicó el 1 de enero de 2027 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: Qwen3-VL-8B-Instruct, multimodal texto-vision) |
| Parametros totales | 8B (segun la denominacion del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (carpetas `text_encoder_q8` y `vision_q8`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Metheus (layout del motor, no compatible con safetensors/GGUF estandar) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni de entrenamiento en la informacion proporcionada. El modelo deriva de Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal de 8.000 millones de parametros desarrollado por Alibaba Cloud, pero la model card de esta conversion no documenta la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo procesos de RLHF o DPO.

La unica transformacion documentada es la conversión realizada por Metheus: los pesos se almacenan en otro formato numerico (cuantizacion de 8 bits para las capas de texto y para el codificador visual) y se reorganizan en el layout del motor. La model card indica que todos los ficheros fueron modificados por Metheus y que no estan destinados a cargarse en otro software.

## Capacidades

- Codificador de texto en 8 bits para un modelo de imagen dentro de la aplicación Metheus.
- Codificador visual en 8 bits (`vision_q8`), heredado de la naturaleza multimodal del modelo base.
- Ejecucion en la NPU de teléfonos con Snapdragon mediante el motor Metheus.
- Capacidades derivadas del modelo base Qwen3-VL-8B-Instruct (generacion de texto, vision, tool calling, agentes): no documentadas en la informacion proporcionada para esta conversion.
- Soporte multilingue: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Generacion de imagenes en movil con Metheus: el modelo actua como codificador de texto del pipeline de imagen, procesando la instruccion del usuario en el dispositivo sin enviarla a la nube, gracias a la cuantizacion a 8 bits que reduce el peso del repositorio a 9,4 GB.
- Edicion o descripcion de imagenes en la app Metheus: la carpeta `vision_q8` permite procesar la imagen de entrada junto al prompt de texto dentro del mismo motor.
- Prototipado de pipelines locales en Snapdragon: desarrolladores que experimenten con la NPU de telefonos Android pueden usar estos pesos para validar el rendimiento del motor Metheus con un modelo de 8B en 8 bits.
- Investigacion sobre cuantizacion en NPU: util para analizar el impacto de la cuantizacion Q8 y del reordenado de pesos sobre la calidad de un modelo multimodal de 8B en hardware movil.
- Inferencia sin conexion: escenarios donde la privacidad o la falta de red exigen ejecutar el modelo completamente en el dispositivo, siempre que la app Metheus sea el entorno de ejecucion.
- Evaluacion comparativa del motor: este repositorio sirve como referencia para medir latencia y calidad de Metheus frente a otras soluciones de despliegue, aunque solo es cargable dentro de Metheus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en la NPU de teléfonos Snapdragon, segun la model card del proyecto Metheus.
- Tamaño del repositorio: 9,4 GB en disco, con pesos cuantizados a 8 bits.
- VRAM estimada: no disponible para GPU; el despliegue previsto es en NPU movil.
- GPUs recomendadas (A100, H100, RTX 4090, etc.): no disponible; los ficheros se describen como no aptos para otro software.
- Opciones de despliegue: exclusivamente la aplicación Metheus (https://github.com/Pixfanthav/Metheus). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Pixfanthav/Qwen3-VL-8B-Metheus | 8B | No disponible | Apache 2.0 | Propietario Metheus (Q8) | Solo Metheus |
| Qwen/Qwen3-VL-8B-Instruct | 8B | No disponible | Apache 2.0 | Estandar (Hugging Face) | Amplia, multiples frameworks |
| Otras conversiones cuantizadas de Qwen3-VL-8B | No disponible | No disponible | Apache 2.0 (segun original) | GGUF, AWQ, GPTQ, etc. | No disponible en esta busqueda |

El modelo original Qwen3-VL-8B-Instruct es la alternativa directa y la unica con formato estandar. Cualquier otra conversion no ha sido verificada en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros estan en el layout del motor Metheus y, segun la model card, no deben cargarse con otro software; perderian compatibilidad con vLLM, llama.cpp, Ollama u otras herramientas.
- No es un producto oficial de Qwen ni de Alibaba Cloud; Metheus es un proyecto independiente y sin respaldo de los creadores del modelo base.
- La cuantizacion a 8 bits puede degradar la calidad respecto al modelo original; no se documentan evaluaciones que lo cuantifiquen.
- No se publican dashboards de benchmarks, idiomas soportados, longitud de contexto ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-VL-8B-Instruct conviene revisar tambien los terminos y NOTICE del modelo base.
- El repositorio se ofrece sin garantia ("provided without warranty") y tenia cero descargas y cero likes en el momento de la consulta.
- La fecha de creacion (1 de enero de 2027) y la ausencia total de actividad hacen recomendable verificar la madurez del proyecto antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pixfanthav/Qwen3-VL-8B-Metheus
- Repositorio del motor Metheus: https://github.com/Pixfanthav/Metheus
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
