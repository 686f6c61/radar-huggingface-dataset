# Opthronic-ai/opthronic-own

## Resumen

Opthronic Own es un modelo de lenguaje de muy pequeno tamano desarrollado por Bilal Fallaha bajo el sello Opthronic-ai. Se trata de un modelo entrenado desde cero, sin partir de pesos de GPT, Llama ni de ninguna otra familia existente: dispone de su propio vocabulario de 8.192 tokens, su propia arquitectura de 8 capas y aproximadamente 17,5 millones de parametros. El modelo se distribuye en un formato propietario (cabecera OPTH con pesos de 8 bits) y ocupa unos 18 MB.

El modelo esta orientado a ejecucion en el navegador web mediante un motor JavaScript propio alojado en la web de Opthronic, que ademas incorpora una calculadora matematica exacta como complemento a las limitaciones del modelo en aritmetica. Su entrenamiento se completo en aproximadamente 2 horas sobre una GPU T4 gratuita de Google Colab para la fase de preentrenamiento, y unos 40 minutos adicionales en un portatil para la fase de ajuste a habilidades concretas.

Es relevante como ejemplo de modelo de lenguaje entrenado integramente desde cero con recursos minimos, y como caso de estudio de las capacidades y limitaciones reales de un modelo de 17,5 millones de parametros. No esta pensado para uso en produccion ni para tareas que requieran fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 8 capas (detalles internos no disponibles) |
| Parametros totales | 17,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de 8 bits en formato propietario OPTH |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Formato propietario OPTH (cabecera OPTH + pesos de 8 bits), dividido en dos ficheros .bin |
| Vocabulario | 8.192 tokens (propio, entrenado desde cero) |
| Tamano del repositorio | 0,0 GB (segun Hugging Face); fichero final de 18 MB |

## Arquitectura y entrenamiento

La informacion disponible indica que Opthronic Own es un transformer de 8 capas con 17,5 millones de parametros y un vocabulario propio de 8.192 tokens, entrenado desde cero sin inicializacion a partir de modelos preexistentes. No se detallan en la model card aspectos como el numero de cabezas de atencion, la dimension del embedding, la funcion de activacion ni la longitud de contexto soportada.

El entrenamiento combina varias fuentes: FineWeb-Edu (paginas web educativas, licencia ODC-By 1.0), OpenAssistant oasst1 (conversaciones voluntarias, Apache 2.0), Dolly 15k (preguntas y respuestas de Databricks, CC BY-SA 3.0), ejemplos de habilidades escritos por Claude para Opthronic (basados en repositorios como addyosmani/agent-skills, conceptual-model-design-skill, awesome-blender, Pixelle-Video y ai-website-cloner-template) y algunas respuestas sobre el propio producto Opthronic. El preentrenamiento duro aproximadamente 2 horas en una T4 de Google Colab; el ajuste a habilidades, unos 40 minutos en un portatil. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles sencillo.
- Identidad propia: el modelo conoce su nombre y responde preguntas basicas sobre Opthronic.
- Habilidades especificas inyectadas en el ajuste: Interview Me, Idea Refiner, Spec Writer, Task Breakdown, Speed Doctor, Conceptual Model, Blender Helper, Short Video Script y Layout Rebuilder.
- Calculo matematico exacto delegado en la calculadora JavaScript del motor de Opthronic (no en el modelo).
- Ejecucion en navegador mediante motor JavaScript propio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo es debil en razonamiento segun su propia model card.
- Capacidades multilingues: solo ingles.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: util para cursos y talleres que expliquen el ciclo completo de un modelo de lenguaje (tokenizador, arquitectura, preentrenamiento y ajuste) con un coste de computo minimo.
- Prototipado de asistentes conversacionales en navegador: su tamano de 18 MB permite cargarlo en el cliente sin infraestructura de servidor, adecuado para pruebas de concepto de interfaces conversacionales.
- Generacion de borradores de texto corto en ingles: puede producir parrafos simples para maquetas, textos de relleno o pruebas de UI donde no se requiera precision factual.
- Asistente de habilidades predefinidas: las tareas inyectadas en el ajuste (refinado de ideas, redaccion de especificaciones, desglose de tareas) pueden probarse como plantillas guiadas en entornos controlados.
- Calculo asistido en el navegador: combinado con la calculadora exacta del motor JavaScript, sirve para experimentos de interfaz donde el modelo interpreta la peticion y la calculadora resuelve la operacion.
- Investigacion sobre alucinacion en modelos pequenos: su tendencia documentada a inventar hechos y repetirse lo convierte en un sujeto util para estudios comparativos de fiabilidad frente a modelos mayores.
- Educacion sobre limitaciones de los LLM: sirve para mostrar a estudiantes por que un modelo de 17,5 millones de parametros no es apto para decisiones importantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el fichero de pesos es de 18 MB en 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; el modelo esta pensado para ejecutarse en CPU o en el navegador.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) y en CPU de gama baja.
- Opciones de despliegue: motor JavaScript propio de Opthronic en el navegador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato OPTH es propietario.
- Latencia y throughput: no disponibles; el preentrenamiento completo se realizo en 2 horas sobre una T4, lo que sugiere una inferencia muy rapida en hardware moderno.
- Almacenamiento: 18 MB para el fichero unico tras unir las dos partes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Opthronic Own | 17,5 M | No disponible | CC BY-SA 4.0 | OPTH propietario | Hugging Face (repo vacio, 0,0 GB) |
| TinyStories-1M (Microsoft) | 1 M | 512 tokens aprox. | MIT | Safetensors / GGUF | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Safetensors / GGUF | Hugging Face |
| SmolLM-135M (Hugging Face) | 135 M | 2.048 tokens | Apache 2.0 | Safetensors / GGUF | Hugging Face |

La comparativa es orientativa: Opthronic Own se situa en un orden de magnitud inferior a los modelos pequenos de referencia y emplea un formato propietario que limita la interoperabilidad con el ecosistema estandar (llama.cpp, transformers, vLLM).

## Limitaciones y advertencias

- Modelo muy pequeno: la propia model card advierte de que inventa hechos con frecuencia, se repite y es debil en matematicas, codigo y razonamiento.
- No debe usarse para decisiones importantes; los hechos deben verificarse de forma independiente.
- Solo soporta ingles; no hay capacidades multilingues.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Formato de pesos propietario OPTH: no hay soporte documentado en herramientas estandar, lo que complica la integracion en pipelines de produccion.
- El repositorio de Hugging Face figura con 0,0 GB y 0 descargas, por lo que la disponibilidad efectiva de los ficheros .bin no esta garantizada.
- Sesgos conocidos: no documentados, pero heredables de FineWeb-Edu, OpenAssistant y Dolly.
- Sin soporte de tool calling ni de razonamiento multi-paso, lo que descarta su uso en agentes.
- Fecha de creacion del repositorio (2026-12-04) posterior a la fecha actual de referencia, lo que conviene tener en cuenta al evaluar su vigencia.

## Enlaces

- Hugging Face: https://huggingface.co/Opthronic-ai/opthronic-own
- FineWeb-Edu (Hugging Face): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- addyosmani/agent-skills: https://github.com/addyosmani/agent-skills
- awesome-blender: https://github.com/agmmnn/awesome-blender
- Pixelle-Video: https://github.com/AIDC-AI/Pixelle-Video
- ai-website-cloner-template: https://github.com/JCodesMore/ai-website-cloner-template
