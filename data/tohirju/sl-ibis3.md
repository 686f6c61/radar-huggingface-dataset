# Tohirju/sl-ibis3

## Resumen

sl-ibis3 es un modelo publicado en Hugging Face por el usuario Tohirju bajo acceso restringido (gated), lo que obliga a aceptar condiciones en la plataforma antes de poder descargar los pesos. El repositorio ocupa 0,3 GB y contiene únicamente pesos en formato safetensors, con licencia etiquetada como "other" y sin pipeline declarado en la model card. El tamaño del repo sugiere un modelo de pequeno tamano, compatible con cuantizaciones de 8 o 4 bits en hardware de consumo, aunque no se dispone de la ficha tecnica que lo confirme.

La informacion publica disponible es minima: no se declaran idiomas soportados, no hay resultados de benchmarks, no se especifica la arquitectura ni el numero de parametros, y no se enlaza ningun paper, blog o repositorio de codigo. La fecha de creacion (agosto de 2026) y la ultima actualizacion (octubre de 2026) indican un proyecto reciente, pero la ausencia de documentacion impide verificar sus capacidades reales.

Por tanto, esta ficha se limita a reflejar los metadatos verificables del repositorio. Cualquier dato sobre arquitectura, entrenamiento o rendimiento debe considerarse no disponible hasta que el autor publique una model card completa o documentacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (repo de 0,3 GB, consistente con un modelo pequeno) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos personalizados, acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. El repositorio no incluye model card con detalles de transformer, MoE, SSM o diseno hibrido, ni tampoco referencias a datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. El unico dato estructural verificable es el tamano del repositorio (0,3 GB), que acota el orden de magnitud de los pesos pero no permite inferir la familia arquitectonica.

Tampoco hay evidencia de innovaciones tecnicas destacables (atencion lineal, decodificacion especulativa, modos de razonamiento extendido) ni de procesos de destilacion o ajuste fino documentados. Cualquier afirmacion al respecto seria especulativa.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues ni idiomas cubiertos.
- No se indica si dispone de modo de razonamiento extendido, vision o audio.
- El unico dato funcional es que se distribuye como pesos safetensors, lo que permite cargarlo con librerias estandar de transformers, pero sin garantia sobre la tarea para la que fue entrenado.

## Casos de uso

Dado que no se documentan capacidades, los siguientes escenarios son hipoteticos y requieren validacion previa por parte del usuario:

- Evaluacion experimental en laboratorio: cargar los pesos en un entorno aislado para inspeccionar la arquitectura real (numero de capas, dimensiones ocultas, tipo de tokenizador) antes de considerarlo para cualquier tarea.
- Pruebas de integracion con pipelines de transformers: verificar que el modelo carga correctamente con `AutoModelForCausalLM` o la clase adecuada y medir tiempos de inferencia reales en el hardware objetivo.
- Prototipado interno de bajo coste: por el tamano del repo (0,3 GB), puede ejecutarse en GPU de consumo para experimentos exploratorios sin comprometer recursos de produccion.
- Comparacion de tokenizadores y preprocesado: util para validar flujos de limpieza y tokenizacion frente a otros modelos del mismo autor o familia, si se dispone de ellos.
- Analisis de seguridad y sesgos: al ser un modelo sin documentacion, sirve como caso de estudio para auditar comportamiento inesperado antes de un despliegue.
- Fine-tuning exploratorio: el formato safetensors facilita tecnicas como LoRA o QLoRA si el usuario dispone de datos propios y quiere adaptar el modelo a una tarea concreta, siempre que la licencia "other" lo permita tras revisar los terminos.

No se recomienda su uso en produccion sin antes completar la evaluacion anterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision, pero un repo de 0,3 GB sugiere que los pesos en fp16 ocupan aproximadamente esa cifra; en cuantizacion de 8 bits rondaria 0,15-0,2 GB y en 4 bits unos 0,1 GB, sin contar overhead de activaciones y cache KV.
- GPU recomendadas: no disponible; por el tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) deberia poder alojarlo.
- Compatibilidad con GPU de consumo: probable, aunque no confirmada por el autor.
- Opciones de despliegue: transformers con safetensors; llama.cpp, Ollama o vLLM solo si se generan conversiones GGUF o se confirma compatibilidad, algo no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia o tamano con documentacion publica que permita una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre arquitectura, entrenamiento, datos ni evaluacion, lo que impide validar su calidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a cualquier evaluacion.
- Licencia "other": los terminos no estan detallados en la informacion disponible; es imprescindible revisarlos antes de cualquier uso comercial.
- Riesgo elevado de alucinacion y comportamiento impredecible al no conocerse el proceso de entrenamiento ni la alineacion aplicada.
- Idiomas soportados desconocidos: no se puede garantizar un rendimiento aceptable en castellano ni en ningun otro idioma.
- Sin benchmarks ni evaluaciones de sesgo: no hay evidencia sobre sesgos conocidos, toxicidad o robustez.
- No apto para produccion sin una evaluacion exhaustiva previa por parte del equipo que lo adopte.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-ibis3
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
