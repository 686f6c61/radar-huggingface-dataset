# Nurova/Kova-Saluki-1

## Resumen

Kova-Saluki-1 es un modelo de generacion de texto desarrollado por Nurova, publicado en Hugging Face bajo el identificador `Nurova/Kova-Saluki-1`. Se trata de un modelo entrenado desde cero (etiqueta `from-scratch`), no derivado de otro modelo base, con aproximadamente 1.040 millones de parametros (1,04 B) segun los pesos en formato safetensors. El repositorio ocupa 1,1 GB y distribuye pesos en formato GGUF, lo que sugiere que esta pensado para inferencia eficiente en CPU o GPU de gama media.

El modelo se presenta como un generador de texto en ingles (`en`) con pipeline `text-generation` y compatibilidad con endpoints. La licencia declarada es `testing-only`, un termino no estandar que indica que el modelo esta pensado para pruebas y no para uso en produccion ni comercial. Ademas, el acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.

La relevancia de este modelo es limitada dentro del ecosistema: no tiene descargas ni likes, no se han publicado resultados de benchmarks en la informacion disponible y su licencia restringe el uso. Resulta interesante como ejemplo de modelo pequeno entrenado desde cero y empaquetado en GGUF, pero no como candidato para despliegues reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (entrenado desde cero, sin detalle publicado) |
| Parametros totales | 1.040.263.200 (~1,04 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en GGUF, niveles concretos no especificados) |
| Idiomas soportados | ingles (en) |
| Licencia | testing-only (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | GGUF (repo de 1,1 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La etiqueta `from-scratch` indica que fue entrenado desde cero y no es un fine-tuning de un modelo existente, pero no se especifica si se trata de un transformer decoder-only clasico, una variante con atencion lineal u otra familia. Tampoco se publican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

El unico dato tecnico contrastable es el tamano: 1.040.263.200 parametros segun los pesos en safetensors, empaquetados finalmente en GGUF. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa y no se incluye.

## Capacidades

- Generacion de texto en ingles, segun la etiqueta de idioma del repositorio.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo mediante infraestructura compatible con la API de Hugging Face.
- Inferencia en formato GGUF, adecuada para motores como llama.cpp u Ollama.
- No se documentan capacidades de codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento ni etiquetas think.
- Capacidad multilingue: solo ingles declarado; no hay evidencia de otros idiomas.

## Casos de uso

- Pruebas de integracion de pipelines de generacion de texto: al ser un modelo pequeno (1,04 B) y en GGUF, sirve para validar extremo a extremo un flujo de inferencia con llama.cpp o un endpoint compatible antes de pasar a un modelo mayor.
- Experimentacion educativa con modelos entrenados desde cero: util para estudiar el comportamiento de un modelo de ~1 B de parametros en tareas de generacion libre en ingles.
- Prototipado de interfaces conversacionales simples: con contexto no documentado, solo es adecuado para respuestas cortas y no para dialogos largos.
- Evaluacion comparativa de tecnicas de cuantizacion: al distribuirse en GGUF, permite medir degradacion de calidad entre niveles de cuantizacion en un modelo pequeno.
- Generacion de texto auxiliar en ingles para tareas de relleno o borradores, siempre en entornos de prueba y no en produccion.
- Docencia y demostraciones sobre licencias restrictivas: el termino `testing-only` y el acceso gated lo convierten en un caso practico para explicar condiciones de uso en Hugging Face.

En ningun caso estos usos deben trasladarse a produccion: la licencia `testing-only` lo impide.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~1,04 B de parametros, una cuantizacion de 4 bits requeriria del orden de 0,6-0,8 GB de memoria para los pesos, mas overhead de contexto; en FP16 serian aproximadamente 2,1 GB. Son estimaciones basadas en el tamano, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar el modelo en cuantizaciones bajas; para FP16 se recomienda 6 GB o mas. No hay datos oficiales de compatibilidad.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no esta verificado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; tambien endpoints compatibles con la API de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kova-Saluki-1 | ~1,04 B | no disponible | testing-only | GGUF | gated |
| SmolLM2-1.7B (Hugging Face) | 1,7 B | 8.192 tokens (segun model card publica) | Apache 2.0 | safetensors, GGUF | abierta |
| Qwen2.5-1.5B (Alibaba) | 1,5 B | 32.768 tokens (segun model card publica) | Apache 2.0 | safetensors, GGUF | abierta |
| Llama 3.2 1B (Meta) | 1,2 B | 128.000 tokens (segun model card publica) | Llama 3.2 Community License | safetensors, GGUF | abierta con condiciones |

La comparativa se limita a parametros, contexto, licencia y disponibilidad, porque no hay benchmarks publicados de Kova-Saluki-1. Los datos de los modelos alternativos provienen de sus model cards publicas y no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Licencia `testing-only`: no permite uso comercial ni de produccion; es un termino no estandar y debe interpretarse de forma restrictiva.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones o documentos largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, razonamiento o codigo.
- Riesgo de alucinacion: previsible en un modelo de ~1 B sin datos de evaluacion; no debe usarse para informacion factica sin verificacion.
- Sesgos: no documentados; al no conocerse el dataset de entrenamiento, no se puede evaluar su sesgo.
- Sin datos de entrenamiento ni de alineacion (RLHF/DPO): comportamiento en instrucciones y seguridad no verificado.
- Cero descargas y cero likes en el momento de la consulta: senal de falta de validacion por parte de la comunidad.
- No apto para produccion en ningun caso dado el termino de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Nurova/Kova-Saluki-1
