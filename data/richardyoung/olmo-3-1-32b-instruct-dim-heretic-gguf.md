# richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic-GGUF

## Resumen

Olmo-3.1-32B-Instruct-DiM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic, un derivado de la familia Olmo 3.1 de 32B parametros en su variante Instruct, sometido a un proceso de "abliteration" (eliminacion de rechazos) y etiquetado como heretic, orientado a investigacion sobre comportamiento de modelos sin censura. El autor del repositorio es richardyoung y el modelo esta pensado para su uso con llama.cpp y Ollama, con pesos cuantizados mediante imatrix.

El modelo cuenta con 32.233.522.176 parametros y esta distribuido bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face. La informacion publica disponible es muy limitada: no se documentan la longitud de contexto, la arquitectura interna, el dataset de entrenamiento ni resultados de benchmarks, por lo que esta ficha refleja unicamente los datos verificables de los metadatos del Hub y advierte explicitamente de los vacios.

Su relevancia actual es acotada y de caracter experimental: se trata de un artefacto de investigacion sobre tecnicas de abliteration y cuantizacion GGUF, no de un modelo listo para produccion. La ausencia de documentacion tecnica y de evaluaciones publicadas obliga a tratarlo con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 32.233.522.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en los metadatos disponibles. El identificador indica que deriva de Olmo-3.1-32B-Instruct, pero no se detalla si emplea un transformer denso, atencion lineal u otra variante, ni el numero de capas, cabezas de atencion o dimension del estado oculto.

Respecto al entrenamiento, el nombre del repositorio sugiere la aplicacion de una tecnica de abliteration (eliminacion de direcciones de rechazo en los pesos) sobre el modelo Instruct base, posiblemente mediante el metodo referenciado como DiM y con el calificativo heretic. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La cuantizacion GGUF se realizo con imatrix, una tecnica que calibra los errores de cuantizacion por capa usando un dataset de calibracion, pero no se especifica el dataset empleado ni los niveles de cuantizacion publicados.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Compatibilidad con endpoints de inferencia de Hugging Face (tag endpoints_compatible).
- Ejecucion local mediante llama.cpp y Ollama gracias al formato GGUF.
- Comportamiento "uncensored" o "abliterated": el proceso de abliteration busca reducir los rechazos del modelo base, lo que puede alterar su comportamiento en consultas sensibles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte de otros idiomas.

## Casos de uso

- Investigacion sobre abliteration: el modelo sirve para estudiar como la eliminacion de direcciones de rechazo afecta a la utilidad, la seguridad y la coherencia del modelo base, comparando respuestas frente a Olmo-3.1-32B-Instruct original.
- Evaluacion de cuantizacion GGUF con imatrix: permite medir la degradacion de calidad entre distintos niveles de cuantizacion sobre un modelo de 32B, usando llama.cpp como runtime de referencia.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con Ollama o llama.cpp en equipos con GPU consumer de gama alta o con CPU y RAM suficiente, sin depender de servicios en la nube.
- Pruebas de robustez y red teaming: el comportamiento reducido en rechazos lo hace util como sujeto de pruebas para evaluar filtros de seguridad y politicas de contenido en pipelines propios.
- Experimentos academicos reproducibles: el tag arxiv:2611.17846 sugiere un articulo asociado; el modelo puede emplearse para replicar resultados de dicho trabajo en entornos controlados.
- Generacion de texto en ingles para prototipos: conversaciones y generacion de texto general en ingles en entornos de desarrollo, siempre que se acepte la ausencia de garantias de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia orientativa para un modelo denso de 32B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-22 GB de VRAM o memoria unificada, y las de 8 bits en torno a 34-36 GB; estos valores son estimaciones generales, no datos del repositorio.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar ejecucion comoda en A100 40/80 GB, H100 y RTX 4090 (24 GB) con cuantizaciones de 4 bits o inferiores.
- GPU consumer: plausible en RTX 4090 o RTX 3090 con cuantizacion de 4 bits; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama (declarados en los tags); vLLM y TGI no se mencionan, aunque podrian soportar el modelo base en formato safetensors si estuviera disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Instruct-DiM-heretic-GGUF (este) | 32,2B | no disponible | Apache 2.0 | GGUF | Derivado abliterated, acceso gated, solo ingles |
| Olmo-3.1-32B-Instruct (base declarado) | 32,2B (por herencia) | no disponible | no disponible en esta ficha | no disponible | Modelo Instruct original; el repositorio base es richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic |
| richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic | 32,2B (por herencia) | no disponible | no disponible en esta ficha | no disponible | Version sin cuantizar del mismo derivado |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Documentacion tecnica ausente: no hay datos de contexto, arquitectura, dataset ni benchmarks, lo que impide evaluar su calidad de forma objetiva.
- Proceso de abliteration: la eliminacion de rechazos puede incrementar la probabilidad de respuestas daninas, sesgadas o inexactas en temas sensibles; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks publicados no puede acotarse.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte, y el caracter experimental del artefacto desaconseja su uso en produccion.
- Popularidad minima: 1 descarga y 1 like en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria.
- El identificador arxiv:2611.17846 aparece como tag; no se ha verificado el contenido del articulo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-DiM-heretic
- Articulo referenciado en tags: https://arxiv.org/abs/2611.17846 (no verificado)
