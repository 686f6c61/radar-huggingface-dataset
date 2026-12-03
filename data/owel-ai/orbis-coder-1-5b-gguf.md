# owel-ai/orbis-coder-1.5b-GGUF

## Resumen

Orbis Coder 1.5B es un modelo de generacion de codigo de 1.543.714.304 parametros (aproximadamente 1,54 mil millones), afinado a partir de Qwen2.5-Coder-1.5B-Instruct de Alibaba Cloud por el autor identificado como swayam.lab bajo el espacio owel-ai. Esta ficha corresponde concretamente a la distribucion en formato GGUF del modelo base owel-ai/orbis-coder-1.5b, empaquetada en un unico archivo cuantizado en 4 bits (Q4_K_M) de unos 986 MB, lista para su uso con Ollama.

El modelo resuelve el caso de uso de asistencia de codigo ligera en entornos con recursos limitados: al tratarse de una variante de 1,5B parametros, puede ejecutarse en CPU o en GPUs de consumo modestas, lo que lo hace adecuado para autocompletado, generacion de fragmentos y tareas de programacion en local. Su relevancia practica esta en el binomio tamano reducido y licencia Apache-2.0, que permite uso comercial sin restricciones adicionales.

La informacion publicada es escasa: la model card no detalla arquitectura interna, longitud de contexto, composicion del dataset de entrenamiento ni idiomas soportados mas alla de la indicacion de que es un modelo de codigo en ingles. Los datos de rendimiento (HumanEval y MBPP) que menciona el autor corresponden al modelo sin cuantizar y no han sido re-medidos sobre este archivo de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aprox. 1,54B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | ingles (modelo de codigo, segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card. Por la ascendencia declarada (Qwen2.5-Coder-1.5B-Instruct), se trata previsiblemente de un transformer decoder-only de aproximadamente 1,54 mil millones de parametros, pero el autor no documenta configuracion de capas, cabezas de atencion ni dimensiones ocultas en esta ficha.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si se emplearon tecnicas de RLHF o DPO. La model card remite al repositorio principal (owel-ai/orbis-coder-1.5b) para los creditos de los datos de entrenamiento. La unica innovacion tecnica documentada es la propia cuantizacion Q4_K_M, que reduce el modelo a unos 986 MB con la advertencia explicita de que puede introducir perdida de calidad respecto al modelo sin cuantizar.

## Capacidades

- Generacion de codigo: el modelo esta afinado especificamente para tareas de programacion, segun su denominacion y los benchmarks citados (HumanEval, MBPP).
- Generacion de texto conversacional: la model card lo etiqueta como conversacional y el pipeline es text-generation.
- Respuesta a prompts de codigo en ingles: el autor confirma que respondio a un prompt de programacion en Ollama 0.40.19 sobre CPU.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con infraestructura de inferencia estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Autocompletado de codigo en el editor: con 1,5B parametros y un archivo de 986 MB, el modelo puede ejecutarse en local junto al IDE para sugerir lineas y fragmentos en ingles, sin depender de servicios externos.
- Asistencia de programacion en portatiles sin GPU dedicada: la model card confirma que carga y responde en Ollama sobre CPU, lo que permite usarlo en maquinas de gama baja para generar funciones y explicar codigo.
- Generacion de tests unitarios y esqueletos de funciones: el modelo puede producir plantillas de pruebas y estructuras de codigo a partir de descripciones en lenguaje natural, adecuado para prototipado rapido.
- Entornos con requisitos de privacidad: al ejecutarse completamente en local con licencia Apache-2.0, permite procesar fragmentos de codigo propietario sin enviarlos a APIs de terceros.
- Educacion y aprendizaje de programacion: sirve como tutor basico que explica fragmentos de codigo y propone ejercicios, con la advertencia de que puede generar codigo incorrecto o inseguro.
- Prototipado de pipelines de CI/CD: puede integrarse via Ollama o llama.cpp en scripts que generen documentacion de funciones o resumenes de cambios en ingles, siempre con revision humana antes de fusionar.
- Experimentacion e investigacion: su tamano reducido y licencia permisiva lo hacen util como linea base para comparar tecnicas de cuantizacion o de afinado en tareas de codigo.

## Benchmarks y rendimiento

La model card indica que las cifras de HumanEval y MBPP del repositorio principal se midieron sobre el modelo sin cuantizar y no se han re-medido sobre el archivo Q4_K_M. No se proporcionan los valores numericos en la informacion disponible, por lo que no se presentan cifras concretas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 986 MB para el archivo Q4_K_M en disco; en memoria, entre 1 y 2 GB segun el contexto y el backend.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; el modelo es viable en GPUs integradas y en CPU pura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual (por ejemplo, series GTX 16xx, RTX 20xx/30xx/40xx) e incluso en CPU.
- Opciones de despliegue: Ollama (comando documentado `ollama run hf.co/owel-ai/orbis-coder-1.5b-GGUF:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI no estan confirmados para este archivo.
- Latencia y throughput: no disponibles; el autor solo confirma que el modelo cargo y respondio en Ollama 0.40.19 sobre CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Orbis Coder 1.5B (GGUF) | 1,54B | no disponible | Apache-2.0 | GGUF Q4_K_M | Afinado de Qwen2.5-Coder-1.5B-Instruct; solo ingles |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | no disponible en esta ficha | Apache-2.0 | safetensors, GGUF | Modelo base de Alibaba Cloud; multilingue |
| Modelos de codigo de 1-2B (familia generica) | 1-2B | variable | variable | variable | Alternativas de tamano similar; datos no disponibles |

La comparativa se limita al modelo base declarado, ya que no se dispone de datos de rendimiento ni de contexto del resto de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: el autor advierte que los benchmarks del repositorio principal se midieron sobre el modelo sin cuantizar y que el archivo Q4_K_M no ha sido re-evaluado.
- Codigo incorrecto o inseguro: la model card advierte explicitamente de que el modelo puede escribir codigo erroneo o inseguro y dar respuestas incorrectas sobre si mismo; se recomienda revision humana antes de usar su salida.
- Idioma: el modelo esta orientado al ingles; no se documenta soporte de castellano ni de otros idiomas.
- Sesgos: no se documentan sesgos conocidos, pero al ser un modelo de codigo afinado sobre datos no especificados, puede reproducir patrones y practicas presentes en su corpus de entrenamiento.
- Riesgo de alucinacion: presente, especialmente en explicaciones sobre APIs y en afirmaciones sobre sus propias capacidades.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar los creditos de los datos de entrenamiento en el repositorio principal antes de un despliegue en produccion.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide garantizar su comportamiento en tareas con ventanas largas.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/owel-ai/orbis-coder-1.5b-GGUF
- Modelo base: https://huggingface.co/owel-ai/orbis-coder-1.5b
- Sitio del autor: https://orbis-coder.pages.dev
- Modelo de origen (Qwen2.5-Coder-1.5B-Instruct): no se incluye enlace directo en la informacion proporcionada.
