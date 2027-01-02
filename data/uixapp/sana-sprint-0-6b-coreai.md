# uixapp/sana-sprint-0.6b-coreai

## Resumen
SANA-Sprint 0.6B Core AI es una conversion al formato Core AI de Apple del modelo de generacion de imagenes SANA-Sprint 0.6B (1024 x 1024), desarrollado originalmente por NVIDIA y el MIT Han Lab. El paquete publica los componentes necesarios para inferencia en dispositivo: un codificador de texto Gemma 2 de 2B parametros, el transformer de difusion SANA-Sprint de 0.6B, el decodificador VAE y el tokenizador de Gemma 2.

El modelo resuelve la generacion de imagenes en local en dispositivos Apple, sin depender de servicios en la nube: segun la model card, funciona en el dispositivo en iOS 27 o posterior. Su relevancia actual reside en que traslada un modelo de difusion eficiente (0.6B, 1024 px) a un formato ejecutable en el hardware de Apple, lo que permite integrar generacion de imagenes en aplicaciones nativas con requisitos de privacidad y latencia estrictos.

El repositorio (3.2 GB) es una replica del paquete publicado por hiroyam/sana-sprint-0.6b-coreai-ios, con el tokenizador copiado de 33cloud33/Sana-Sprint-CoreML. No incluye pesos en safetensors ni GGUF, sino ficheros `.aimodel` especificos de Core AI.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (SANA-Sprint) para text-to-image, empaquetado en formato Core AI |
| Parametros totales | 0.6B en el transformer de difusion; el codificador de texto Gemma 2 anade 2B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0-and-gemma-terms-of-use (Apache 2.0 para SANA-Sprint; Gemma Terms of Use para codificador de texto y tokenizador) |
| Formato de pesos | `.aimodel` (Core AI), `tokenizer.bin`, `metadata.json` |

## Arquitectura y entrenamiento
El componente generativo es el transformer de difusion SANA-Sprint 0.6B en resolucion 1024 x 1024, originalmente publicado en formato diffusers por Efficient-Large-Model. La pipeline se compone de cuatro artefactos: `TextEncoder.aimodel` (Gemma 2 de 2B como codificador de texto), `Transformer.aimodel` (SANA-Sprint 0.6B), `VAEDecoder.aimodel` (decodificador de imagenes) y `tokenizer.bin` (tokenizador de Gemma 2 en formato compacto).

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF, DPO u otra tecnica de alineacion. Tampoco se detalla si la conversion a Core AI introduce cambios de precision o cuantizacion respecto al modelo original; la model card solo indica que los ficheros son versiones modificadas del modelo original convertidas a otro formato.

## Capacidades
- Generacion de imagenes a partir de texto (text-to-image) en resolucion 1024 x 1024.
- Ejecucion en dispositivo en hardware Apple mediante el formato Core AI (segun la model card, iOS 27 o posterior).
- Codificacion de prompts mediante Gemma 2 de 2B parametros.
- Generacion de imagenes sin conexion a red, al ejecutarse localmente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Soporte multilingue: no disponible (no se listan idiomas; el codificador Gemma 2 dispone de soporte multilingue propio, pero la model card no lo especifica para esta conversion).

## Casos de uso
- Generacion de imagenes en aplicaciones iOS: integrar el paquete en una app nativa para crear ilustraciones o avatares a partir de un prompt sin salir del dispositivo, aprovechando la ejecucion local en Core AI.
- Edicion creativa sin conexion: usar el modelo en modo avion para generar imagenes en apps de diseno, manteniendo los datos del usuario en el dispositivo.
- Prototipado de funciones de IA generativa: evaluar rapidamente la calidad de SANA-Sprint 0.6B en hardware Apple antes de comprometerse con un despliegue en servidor.
- Generacion de miniaturas y fondos para contenidos: producir imagenes de 1024 x 1024 en lote para apps de notas, presentaciones o redes sociales en local.
- Privacidad en aplicaciones medicas o personales: generar imagenes a partir de descripciones sensibles sin enviar prompts a terceros, gracias a la inferencia en dispositivo.
- Pruebas de conversion y portabilidad: servir como referencia para desarrolladores que quieran convertir otros modelos de difusion a Core AI, dado que el repositorio documenta el origen de cada fichero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: no disponible. El paquete esta orientado a memoria unificada de dispositivos Apple, no a GPU con VRAM dedicada.
- GPU recomendadas: hardware Apple compatible con Core AI (la model card indica iOS 27 o posterior). No se especifican modelos concretos de iPhone, iPad o Mac.
- Cabe en consumer GPU: no aplica; el formato `.aimodel` esta pensado para el ecosistema Apple (Neural Engine/GPU de Apple).
- Opciones de despliegue: Core AI de Apple. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 3.2 GB, lo que da una cota superior del espacio necesario para almacenar los artefactos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uixapp/sana-sprint-0.6b-coreai | 0.6B (difusion) + 2B (codificador de texto) | No aplica | Core AI (`.aimodel`) | Apache 2.0 + Gemma Terms | Hugging Face |
| Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers | 0.6B (difusion) + 2B (codificador de texto) | No aplica | diffusers | Apache 2.0 + Gemma Terms | Hugging Face |
| hiroyam/sana-sprint-0.6b-coreai-ios | 0.6B (difusion) + 2B (codificador de texto) | No aplica | Core AI (`.aimodel`) | Apache 2.0 + Gemma Terms | Hugging Face |
| 33cloud33/Sana-Sprint-CoreML | No disponible | No aplica | Core ML | No disponible | Hugging Face |

## Limitaciones y advertencias
- La licencia es compuesta: SANA-Sprint se distribuye bajo Apache 2.0, pero el codificador de texto y el tokenizador derivan de Gemma 2 y quedan sujetos a los Gemma Terms of Use; el uso esta restringido por la seccion 3.2 de dichos terminos y por la Gemma Prohibited Use Policy.
- Si se redistribuyen los ficheros, deben acompanarse de las mismas condiciones y restricciones.
- La model card no detalla sesgos del modelo ni riesgos de generacion de contenido no deseado; al ser un modelo text-to-image, existe riesgo de sesgos en las imagenes generadas y de reproduccion de estereotipos.
- La compatibilidad esta limitada a iOS 27 o posterior segun la model card; no se garantiza funcionamiento en versiones anteriores ni en plataformas no Apple.
- No se documentan precisiones, cuantizaciones ni posibles perdidas de calidad derivadas de la conversion a Core AI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo dia de la consulta, por lo que no hay evidencia publica de validacion comunitaria.
- No se especifican idiomas soportados para los prompts; el rendimiento multilingue del codificador Gemma 2 no esta verificado en esta conversion.
- No se dispone de benchmarks que permitan comparar la calidad de las imagenes generadas con el modelo original en diffusers.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/uixapp/sana-sprint-0.6b-coreai
- Modelo base en diffusers: https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers
- Conversion previa para iOS: https://huggingface.co/hiroyam/sana-sprint-0.6b-coreai-ios
- Conversion Core ML: https://huggingface.co/33cloud33/Sana-Sprint-CoreML
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
- Politica de uso prohibido de Gemma: https://gemma.ai/resources/prohibited_use_policy
- Licencia del repositorio: https://huggingface.co/uixapp/sana-sprint-0.6b-coreai/blob/main/LICENSE.txt
