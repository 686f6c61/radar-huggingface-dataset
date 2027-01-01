# Pixfanthav/Wan2.2-I2V-A14B-Metheus

## Resumen
Wan2.2-I2V-A14B-Metheus es una conversión del modelo de generación de vídeo a partir de imagen Wan2.2 I2V A14B (versión destilada a 4 pasos de lightx2v) empaquetada específicamente para la aplicación Metheus, que ejecuta modelos en la NPU de teléfonos con Snapdragon. El modelo original pertenece al Wan Team (Alibaba) y se publica bajo licencia Apache 2.0; la conversión la han realizado el autor Pixfanthav y los pesos se han reorganizado y reexpresado en otro formato numérico (int8) para adaptarse al motor de Metheus.

Con 31,8 GB de repositorio, el paquete contiene dos carpetas: `transformer_i8` (los dos expertos, de ruido alto y ruido bajo, en 8 bits) y `vae` (un codificador/decodificador ligero basado en lighttaew2_1 de lightx2v, con diseño TAEHV). No incluye el codificador de texto umT5-XXL.

Su relevancia es limitada y específica: no es un modelo para usar con bibliotecas estándar de difusión, sino un artefacto de despliegue para una app de terceros. Es útil para desarrolladores interesados en llevar generación image-to-video a hardware móvil con NPU, pero no es apto como reemplazo directo de los pesos oficiales de Wan2.2.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Difusión image-to-video con dos expertos (alto y bajo ruido) y VAE ligero |
| Parametros totales | 14B (A14B en la nomenclatura del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusión) |
| Tipos de cuantizacion | Pesos en 8 bits (int8) en el transformer; VAE ligero |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout específico del motor Metheus) |

## Arquitectura y entrenamiento
El modelo base Wan2.2-I2V-A14B es un modelo de difusión para imagen-a-vídeo que emplea dos expertos separados, uno para ruido alto y otro para ruido bajo, distribuidos a lo largo del proceso de denoising. La variante aquí publicada es la destilada a 4 pasos de lightx2v, que reduce el número de pasos necesarios para generar vídeo. La conversión a Metheus reordena los pesos y los almacena en formato numérico int8, además de sustituir el VAE por un codificador/decodificador ligero (lighttaew2_1) para aligerar la carga en NPU.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o horas de vídeo utilizadas, ni sobre si se aplicaron etapas de refuerzo o preferencias (RLHF/DPO). Tampoco se detalla la innovación técnica concreta más allá de la destilación a 4 pasos, el esquema de dos expertos y la recompresión int8 para el motor de Metheus.

## Capacidades
- Generación de vídeo a partir de una imagen de entrada (image-to-video) en 4 pasos de denoising.
- Inferencia pensada para ejecutarse en la NPU de teléfonos Snapdragon a través de Metheus.
- Empaquetado en ONNX con layout propio del motor Metheus, no compatible con pipelines estándar de difusión.
- No incluye codificador de texto: no hay soporte de prompting textual completo en este repositorio.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan modos de pensamiento, visión generalista ni audio.

## Casos de uso
- Despliegue de vídeo generativo en móvil: integración en la app Metheus para que un Snapdragon ejecute image-to-video en NPU con pesos int8, aprovechando la conversión específica al motor.
- Prototipado de efectos de animación de fotos en dispositivo: el modelo toma una imagen fija y produce un clip; el tamaño de 14B y el esquema de dos expertos permiten 4 pasos, lo que reduce latencia frente a variantes no destiladas.
- Pruebas de integración de pipelines ONNX en entornos móviles: útil para validar el motor Metheus o comparar la calidad frente a los pesos oficiales.
- Investigación sobre cuantización int8 en modelos de difusión de vídeo: el repositorio sirve para estudiar la pérdida de calidad al reducir los dos expertos a 8 bits.
- Desarrollo de aplicaciones de creación de contenido UGC en dispositivos sin GPU dedicada, donde el NPU es el único acelerador viable.
- Evaluación de VAE ligeros (TAEHV / lighttaew2_1) en producción móvil, midiendo consumo de memoria y velocidad de decodificación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: no disponible explícitamente. Con pesos int8 de 14B y dos expertos, la huella aproximada de pesos ronda el rango de decenas de GB a nivel de repositorio (31,8 GB en disco); la memoria de trabajo en NPU dependerá del motor Metheus y no se especifica.
- GPU recomendadas: no disponibles; el destino declarado es la NPU de Snapdragon, no GPUs de escritorio.
- Cabe en GPU consumer: no se especifica; el tamaño de 14B en int8 y el VAE ligero sugieren que no es un modelo pensado para GPUs consumer de gama media.
- Opciones de despliegue: exclusivamente la app Metheus (https://github.com/Pixfanthav/Metheus). Los archivos están en el layout del motor Metheus y "no están pensados para cargarse en otro software", según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pixfanthav/Wan2.2-I2V-A14B-Metheus | 14B (int8 ONNX) | no aplica | Apache 2.0 | Solo motor Metheus |
| lightx2v/Wan2.2-Distill-Models | ~14B (destilado 4 pasos) | no aplica | Apache 2.0 | Pesos estándar del modelo base |
| Wan2.2-I2V-A14B oficial (Wan Team, Alibaba) | 14B | no aplica | Apache 2.0 | Repositorio oficial de Wan |
| lightx2v/Autoencoders (lighttaew2_1) | VAE ligero | no aplica | Apache 2.0 | Repositorio oficial |

La diferencia clave del modelo Metheus respecto a los pesos oficiales no está en parámetros ni licencia (idénticos en la base), sino en el formato: ONNX int8 con layout propietario y VAE ligero, orientado a NPU móvil y no a pipelines de difusión convencionales.

## Limitaciones y advertencias
- Arena de uso muy restringida: la propia model card indica que los archivos están en el layout del motor Metheus y no deben cargarse con otro software; no es un artefacto estándar para pipelines de difusión.
- Ausencia de codificador de texto: no se puede hacer prompting textual completo con este repositorio, ya que umT5-XXL no está incluido.
- Conversión no oficial: no es un producto de Wan; los pesos han sido modificados y reordenados por Metheus, con el riesgo de pérdida de calidad asociado a la cuantización int8.
- Alucinación y sesgos: no documentados en la información disponible, pero aplican los sesgos propios de modelos de vídeo entrenados con datos masivos no auditados.
- Riesgo de incompatibilidad futura: al depender del motor Metheus, cualquier cambio en la app o en el layout romperá la carga de este repositorio.
- Sin benchmark ni métricas de calidad: no hay evidencia cuantitativa publicada que permita comparar frente a los pesos oficiales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso y el NOTICE; el componente TAEHV tiene licencia MIT y requiere atribución.
- Hardware objetivo limitado: la ejecución está pensada para NPU Snapdragon, con una disponibilidad y soporte reducidos fuera de ese ecosistema.

## Enlaces
- Hugging Face: https://huggingface.co/Pixfanthav/Wan2.2-I2V-A14B-Metheus
- Repositorio Metheus: https://github.com/Pixfanthav/Metheus
- Modelo base (destilado 4 pasos): https://huggingface.co/lightx2v/Wan2.2-Distill-Models
- Autoencoders lightx2v: https://huggingface.co/lightx2v/Autoencoders
- Modelo original Wan2.2-I2V-A14B (Wan Team, Alibaba): no disponible como enlace directo en la información proporcionada.
