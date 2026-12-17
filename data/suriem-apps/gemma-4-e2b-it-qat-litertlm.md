# suriem-apps/gemma-4-E2B-it-qat-litertlm

## Resumen

Gemma 4 E2B es un modelo de lenguaje de la familia Gemma 4 desarrollada por Google DeepMind, en su variante E2B (orientada a dispositivos "edge" o de baja capacidad) y ajustada con instrucciones (it). El modelo base empleado aquí es la versión entrenada con conciencia de cuantización (QAT) publicada por Google como `google/gemma-4-E2B-it-qat-q4_0-unquantized`, que fue entrenada pensando en una compresión posterior a 4 bits en bloques de 32.

Esta ficha corresponde a una conversión independiente realizada por Suriem Apps al formato `.litertlm` (LiteRT-LM), orientada a ejecución en dispositivo (on-device), especialmente en Android, tanto en GPU como en CPU. El archivo resultante pesa aproximadamente 3 GB y aplica la compresión `dynamic_wi4b32_afp32` sobre el modelo de texto, preservando mejor la calidad que una cuantización posterior al entrenamiento. Incluye además los módulos de visión y audio en int8, cargados solo cuando se usan, y no incluye el rascunhador MTP.

Es relevante porque permite desplegar un modelo de la familia Gemma 4 en hardware móvil o de borde con un formato optimizado para LiteRT-LM, con soporte de portugués e inglés, bajo licencia Apache 2.0, y sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de la familia Gemma 4; el formato de pesos es LiteRT-LM) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT int4 (bloques de 32, `dynamic_wi4b32_afp32`) para texto; int8 para visión y audio |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo `gemma-4-E2B-it-qat-int4.litertlm` (~3 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos específicos de Gemma 4 E2B en la información proporcionada (tipo de transformer, número de capas, dimensiones, etc.). Se sabe que el modelo base fue entrenado por Google DeepMind con conciencia de cuantización (QAT), es decir, el entrenamiento se realizó considerando la compresión posterior a 4 bits en bloques de 32, lo que reduce la pérdida de calidad frente a una cuantización aplicada después del entrenamiento.

La conversión a LiteRT-LM se realizó con el conversor `litert-torch export_hf` (versión nightly de diciembre de 2026) usando la opción `--externalize_embedder`. El modelo de texto se comprimió con el esquema `dynamic_wi4b32_afp32`. Los módulos de visión y audio se incluyen en int8 y se cargan de forma diferida solo cuando se utilizan. El archivo no incluye el rascunhador MTP (multi-token prediction) para decodificación especulativa. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en portugués e inglés.
- Ajuste con instrucciones (variante "it"), orientado a tareas de conversación y seguimiento de instrucciones.
- Capacidades multimodales: visión y audio incluidos (int8), cargados bajo demanda.
- Ejecución on-device en GPU o CPU mediante LiteRT-LM.
- Compatible con aplicaciones que usen LiteRT-LM, como Suriem AI.
- No incluye rascunhador MTP, por lo que no dispone de decodificación especulativa integrada en este archivo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales on-device en Android: el modelo puede integrarse en aplicaciones móviles mediante LiteRT-LM para gestionar conversaciones en portugués o inglés sin conexión a la nube, aprovechando su formato optimizado para GPU y CPU.
- Procesamiento de imágenes en el dispositivo: gracias a los módulos de visión incluidos (int8), puede describir o analizar imágenes localmente en aplicaciones de accesibilidad, clasificación de fotos o asistencia visual.
- Transcripción y comprensión de audio local: el módulo de audio permite integrar funciones de comprensión de voz en aplicaciones móviles sin enviar datos a servidores externos.
- Aplicaciones de privacidad y cumplimiento normativo: al ejecutarse completamente en dispositivo, resulta adecuado para escenarios donde los datos no pueden salir del terminal (salud, banca, entornos corporativos).
- Prototipado de aplicaciones de IA generativa en Android: sirve como modelo de referencia para desarrolladores que quieran validar pipelines LiteRT-LM antes de escalar a modelos mayores.
- Asistencia offline en entornos con conectividad limitada: útil en aplicaciones de campo, viajes o zonas sin cobertura, donde la inferencia local es el único modo viable.
- Evaluación comparativa de cuantización QAT: permite medir en producción la calidad de un modelo QAT int4 frente a variantes cuantizadas después del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `.litertlm` ocupa aproximadamente 3 GB; se recomienda disponer de al menos 3-4 GB de memoria disponible para cargar el modelo completo, con margen adicional para los módulos de visión y audio (int8) cuando se activen.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el modelo está orientado a GPU móviles y CPU en dispositivos Android mediante LiteRT-LM.
- Cabe en GPU de consumo: no disponible (el formato está pensado para dispositivos de borde, no para GPUs de escritorio).
- Opciones de despliegue: LiteRT-LM (formato nativo `.litertlm`), aplicaciones compatibles como Suriem AI. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada para establecer una tabla frente a alternativas concretas de la misma categoría (modelos on-device de tamaño similar). Los únicos datos objetivos disponibles son el tamaño del archivo (~3 GB), el formato (LiteRT-LM), la licencia (Apache 2.0) y los idiomas soportados (pt, en).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, existe riesgo de generar contenido incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto e idioma: solo se declaran portugués e inglés; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero esta conversión es independiente de Suriem Apps y no es un producto oficial de Google; conviene revisar los términos del modelo base `google/gemma-4-E2B-it-qat-q4_0-unquantized`.
- Ausencia de rascunhador MTP: este archivo no incluye decodificación especulativa, lo que puede afectar al throughput en comparación con variantes que sí lo incorporen.
- Módulos de visión y audio en int8: se cargan solo cuando se usan, pero su precisión puede ser inferior a la del modelo de texto en int4 con QAT.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de validación por la comunidad.
- No se han publicado benchmarks ni datos de entrenamiento, lo que dificulta evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/suriem-apps/gemma-4-E2B-it-qat-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
