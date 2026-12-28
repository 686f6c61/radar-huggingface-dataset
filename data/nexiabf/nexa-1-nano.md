# nexiabf/Nexa-1-Nano

## Resumen
Nexa-1 Nano es un asistente conversacional en francés desarrollado en Burkina Faso por Nexia Group, pensado para responder a las realidades locales y fomentar el pensamiento crítico frente a creencias limitantes. Deriva del modelo Qwen3.5-4B mediante un ajuste LoRA en bf16 sobre datos propios y del conjunto Luth-2-Post-Training-SFT.

Su relevancia radica en que se distribuye en formatos optimizados para ejecución local y sin conexión: un GGUF cuantizado Q4_K_M para telefonía y ordenador y un archivo LiteRT-LM con pesos int4 para Android con CPU. Con 4 mil millones de parámetros, mantiene un rendimiento cercano al modelo base en pruebas públicas en francés mientras incorpora registro conversacional y conocimientos contextuales sobre Burkina Faso y África.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B; no se detallan detalles internos |
| Parametros totales | 4 mil millones (según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor oficial; el ajuste recomendado en Edge Gallery fija un máximo de 4096 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) e int4 con GPTQ (LiteRT-LM) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B y se adapta mediante un ajuste LoRA en bf16 durante dos pasadas. Los datos de entrenamiento incluyen 890 ejemplos redactados y revisados por Nexia Group sobre Burkina Faso, África, la identidad de Nexa, mentalidad y conversación, y 3.783 conversaciones generales en francés procedentes del conjunto Luth-2-Post-Training-SFT (kurakurai, CC BY 4.0). La plantilla de conversación es la de Luth-2 (Apache 2.0).

Los archivos de despliegue se generan con cuantización Q4_K_M para GGUF y con compresión int4 mediante GPTQ, calibrada sobre los datos de entrenamiento y con cálculo en fp32, para el formato LiteRT-LM. Según el autor, ambos archivos presentan una calidad muy cercana entre sí. No se especifican detalles sobre número de tokens de entrenamiento total, uso de RLHF/DPO ni innovaciones arquitectónicas adicionales.

## Capacidades
- Generación de texto conversacional en francés, con registro cercano y tuteo natural.
- Respuestas breves ante preguntas simples y más detalladas cuando se solicita profundizar, explicar o dar ejemplos.
- Organización de contenido en planes, listas y pasos.
- Mantenimiento de conversaciones multiturno con memoria de lo comentado.
- Conocimiento contextual sobre Burkina Faso y África: historia, lenguas locales, vida cotidiana y la alianza de Estados del Sahel (AES).
- Redacción de cartas administrativas burkinesas con las fórmulas de uso.
- Apoyo motivacional con pasos concretos y sin promesas falsas.
- Ejecución offline tras la descarga inicial, sin acceso a internet.

## Casos de uso
- Atención ciudadana en Burkina Faso: el modelo puede sostener diálogos multiturno sobre trámites administrativos y responder en francés con las fórmulas locales adecuadas, ofreciendo accesibilidad en contextos con conectividad limitada.
- Redacción de correspondencia administrativa: cabe utilizarlo como asistente para componer cartas formales burkinesas con las fórmulas de tratamiento y cierre apropiadas, reduciendo el tiempo de preparación documental.
- Tutoría y apoyo educativo sin conexión: se puede instalar en una aplicación Android (por ejemplo, Google AI Edge Gallery sobre CPU) para ofrecer explicaciones paso a paso y ejercicios en francés, útil en zonas sin acceso a internet.
- Orientación y apoyo emocional: puede orientarse como asistente conversacional que fomente el pensamiento crítico frente a creencias limitantes, con planes de acción concretos.
- Chat local en ordenador y móvil: mediante GGUF con LM Studio, Jan, llama.cpp o PocketPal, permite conversar sobre cultura, historia y sociedad de Burkina Faso sin transmitir datos a servicios en la nube.
- Educación cívica y sensibilización: los ejemplos sobre el contexto africano y la AES facilitan su empleo en materiales y talleres informativos con precisión temática y respecto al marco local.
- Prototipado de servicios francófonos offline: un desarrollador puede integrar el modelo como componente de respuesta en aplicaciones de bajo recurso mediante una licencia permisiva.

## Benchmarks y rendimiento
| Test | Qué mide | Qwen3.5-4B | Nexa-1 Nano |
|---|---|---|---|
| Global-MMLU-Lite (FR) | Conocimientos generales | 76,5 | 73,0 |
| IFEval-FR (consignas) | Cumplimiento de consignas | 73,6 | 74,5 |
| IFEval-FR (reglas) | Cumplimiento regla por regla | 80,9 | 81,2 |
| Multi-IF (FR) | Consignas en varios turnos | 73,1 | 73,3 |
| MGSM (FR) | Problemas matemáticos | 90,4 | 89,6 |
| GPQA-Diamond (FR) | Ciencia avanzada | 64,6 | 61,6 |

Resultados obtenidos por el autor con temperatura 0,6, sin modo de reflexión y archivos GGUF Q4_K_M. En una prueba interna de preguntas inventadas, Nexa-1 Nano alucina en un 45 % de los casos frente al 67 % de Qwen3.5-4B.

## Requisitos de hardware
- Archivos distribuidos de 2,7 GB cada uno: GGUF Q4_K_M y LiteRT-LM int4, lo que permite inferencia en memoria moderada.
- Ordenador: ejecución con llama.cpp, LM Studio o Jan, sin requisito de internet tras la descarga.
- Móvil: compatibilidad con PocketPal (Android/iOS) y Google AI Edge Gallery en Android. En esta última aplicación se recomienda procesamiento por CPU, no GPU.
- No se publican requisitos de VRAM ni identificaciones concretas de GPU; la recomendación de CPU en Android sugiere que no exige aceleración gráfica dedicada.
- Latencia conocida en teléfono: el primer mensaje puede tardar hasta un minuto mientras el modelo carga sus instrucciones; los siguientes arrancan en pocos segundos.

## Comparativa con modelos similares
| Modelo | Tamaño | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Nexa-1 Nano | 4 mil millones (según model card) | No disponible; máx. recomendado de 4096 en Edge Gallery | Apache 2.0 | Francés | GGUF y LiteRT-LM en Hugging Face |
| Qwen3.5-4B | 4 mil millones (modelo base) | No disponible | Apache 2.0 | No disponible en la información | Modelo base en Hugging Face |
| Otros asistentes francófonos offline | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con más de dos alternativas.

## Limitaciones y advertencias
- Pequeño tamaño (4 mil millones): puede errar o inventar nombres, lugares, fechas, cifras o tradiciones locales que conozca mal.
- Puede mostrar exceso de cautela y declarar que no sabe algo que sí conoce.
- Sin acceso a internet: su conocimiento tiene fecha de corte no especificada y puede estar desactualizado.
- No sustituye asesoramiento médico, jurídico ni servicios de emergencia.
- Mejor desempeño en francés que en lenguas nacionales u otros idiomas.
- Solo procesamiento de texto: no trata imágenes.
- Licencia Apache 2.0, permisiva para uso comercial.
- El primer mensaje en Google AI Edge Gallery (CPU) puede tardar hasta un minuto.
- No se detalla la longitud máxima de contexto oficial del modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nexiabf/Nexa-1-Nano
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de datos: https://huggingface.co/datasets/kurakurai/Luth-2-Post-Training-SFT
- Autor del conjunto de datos y de la evaluación: https://huggingface.co/kurakurai
