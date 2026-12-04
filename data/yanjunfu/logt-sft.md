# yanjunfu/LogT-SFT

## Resumen

LogT-SFT es un checkpoint de ajuste supervisado (SFT) del modelo Qwen2.5-VL-7B-Instruct, desarrollado por el usuario yanjunfu en el contexto del proyecto "LogT: Logically Think with Images". Se trata de un modelo vision-lenguaje (image-text-to-text) construido sobre la arquitectura Qwen2.5-VL, orientado a tareas de razonamiento que combinan imagenes y texto. El modelo parte del checkpoint instructivo de Qwen y se ha afinado sobre un conjunto de 7.1k ejemplos durante tres epocas, con una tasa de aprendizaje de 1e-5 y un tamano de lote efectivo de 128.

La relevancia de este checkpoint reside en su caracter especializado: no es un modelo generalista, sino un ajuste fino pensado para el pipeline LogT (Logically Think with Images), que busca reforzar el razonamiento estructurado sobre contenido visual. Al estar construido sobre Qwen2.5-VL-7B-Instruct, hereda las capacidades multimodales del modelo base, incluyendo comprension de imagenes, documentos, graficos y texto incrustado en imagenes.

El modelo se distribuye en formato safetensors con la libreria transformers y cuenta con un repositorio de 16.6 GB, coherente con un modelo de aproximadamente 8.000 millones de parametros en precision alta. La licencia es "other", lo que requiere revisar los terminos especificos del modelo base Qwen para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen2.5-VL |
| Parametros totales | aproximadamente 8.000 millones (heredados del base Qwen2.5-VL-7B-Instruct; el dato safetensors de 848.896 corresponde a un recuento parcial no representativo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LogT-SFT es un ajuste supervisado del checkpoint Qwen2.5-VL-7B-Instruct, un modelo vision-lenguaje de arquitectura transformer que combina un codificador visual con un decodificador de lenguaje. El entrenamiento se realizo sobre 7.1k ejemplos durante tres epocas, con una tasa de aprendizaje de 1e-5 y un tamano de lote efectivo de 128. No se especifica en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La innovacion principal del proyecto LogT es el enfoque "Logically Think with Images", que busca dotar al modelo de un razonamiento estructurado y explicito sobre el contenido visual. Al ser un checkpoint SFT sobre un modelo instructivo ya afinado, hereda las capacidades multimodales del base, incluyendo procesamiento de imagenes de alta resolucion y comprension de texto en imagenes. No se detallan en la informacion proporcionada innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y texto.
- Comprension de imagenes, documentos, graficos y texto incrustado en imagenes (heredado de Qwen2.5-VL).
- Razonamiento estructurado orientado a tareas del pipeline LogT.
- Conversacion multi-turno (pipeline conversational).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Razonamiento sobre documentos visuales: el modelo puede analizar capturas de documentos, formularios o facturas y razonar sobre su contenido, aprovechando la herencia de Qwen2.5-VL para texto en imagenes.
- Analisis de graficos y tablas: util para extraer conclusiones de representaciones visuales de datos en informes o articulos cientificos.
- Asistencia educativa multimodal: explicar diagramas, figuras cientificas o mapas conceptuales con razonamiento paso a paso.
- Verificacion de contenido visual: comprobar coherencia entre una imagen y un texto descriptivo, adecuado para tareas de moderacion o control de calidad.
- Investigacion en razonamiento multimodal: servir como checkpoint de referencia para experimentos sobre "thinking with images" dentro del proyecto LogT.
- Prototipado de asistentes visuales: integrar en demos de chat que combinen imagen y texto gracias a su compatibilidad con TGI y endpoints.
- Evaluacion comparativa de SFT: usar como baseline para medir el efecto del ajuste fino sobre el modelo base en tareas de razonamiento visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de aproximadamente 8.000 millones de parametros se requiere tipicamente entre 16 y 24 GB en precision reducida (fp16/bf16) y mas en precision completa.
- GPU recomendadas: no especificadas en la informacion; por tamano del base, cabria esperar A100, H100 o RTX 4090 para inferencia en fp16.
- Cabida en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LogT-SFT | aprox. 8.000 M | no disponible | other | Hugging Face (yanjunfu/LogT-SFT) |
| Qwen2.5-VL-7B-Instruct | aprox. 7.000 M | no disponible en esta ficha | Qwen (revisar terminos) | Hugging Face (Qwen) |
| Alternativas vision-lenguaje de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar de Qwen2.5-VL, puede arrastrar sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el ajuste sobre solo 7.1k ejemplos puede no mitigarlo.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no se especifican.
- Restricciones de licencia: la licencia es "other", por lo que es imprescindible revisar los terminos del modelo base Qwen2.5-VL-7B-Instruct antes de uso comercial.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de validacion externa ni benchmarks publicados.
- El recuento de parametros reportado en safetensors (848.896) no es representativo del tamano real del modelo; conviene verificar los pesos antes de desplegar.
- No se confirma soporte de tool calling ni capacidades de agente, por lo que no deberia asumirse en entornos de produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanjunfu/LogT-SFT
- Espacio del proyecto LogT (modelos y datos): https://huggingface.co/spaces/yanjunfu/LogT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
