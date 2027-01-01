# Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-8.0bpw

## Resumen

Nanbeige4.3-3B-Uncensored-EXL3-8.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) de 8,0 bits por peso, publicada por Xylolabs, del modelo Nanbeige4.3-3B de Nanbeige. La cuantizacion se hasta en safetensors con codigo personalizado y se distribuye bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face. El resultado es un checkpoint orientado a generacion de texto y conversacion que reduce el peso en disco a 4,6 GB frente a los pesos completos del modelo original.

El objetivo de esta version es doble: por un lado, ofrecer una cuantizacion de alta precision (8,0 bpw) que preserva mejor el comportamiento del modelo original que cuantizaciones de 4 o 5 bits, manteniendo una huella de memoria manejable para GPUs de consumo; por el otro, se presenta como version "uncensored", es decir, alineada con menos restricciones de rechazo que el modelo base. Esta etiqueta procede del titulo del repositorio y no viene acompanada de una model card detallada en la informacion disponible.

La relevancia practica es la de un modelo pequeno (2.278.034.688 parametros en el checkpoint) ejecutable en local con ExLlamaV3, lo que permite desplegar conversacion y generacion de texto en una unica GPU de gama media o alta sin depender de servicios en la nube. La ausencia de datos de contexto, idiomas y entrenamiento en los metadatos obliga a consultar la ficha del modelo base para planificar su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el modelo base Nanbeige/Nanbeige4.3-3B) |
| Parametros totales | 2.278.034.688 (recuento del checkpoint cuantizado; el modelo base se denomina 3B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de 8,0 bits por peso (8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3, con codigo personalizado) |

Datos adicionales del repositorio: tamano del repo 4,6 GB; pipeline text-generation; acceso restringido (gated); creado y actualizado el 2027-01-01; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base ni el proceso de entrenamiento. Se sabe que el checkpoint deriva de Nanbeige/Nanbeige4.3-3B y que ha sido cuantizado por Xylolabs con ExLlamaV3 a 8,0 bits por peso. La cuantizacion es post-entrenamiento (el repo se declara como version cuantizada de un modelo base) y no implica un reentrenamiento del modelo.

La etiqueta "uncensored" del nombre sugiere que, o bien el modelo base ya tenia una alineacion laxa, o bien se ha aplicado un proceso de desalineacion adicional. No hay en la informacion proporcionada ninguna descripcion del dataset, del numero de tokens de entrenamiento, ni de si hubo RLHF, DPO u otra tecnica de ajuste por preferencias, por lo que estos datos deben considerarse no disponibles. Tampoco consta el uso de decodificacion especulativa, atencion lineal ni otras innovaciones tecnicas.

## Capacidades

- Generacion de texto en modo conversacional (la etiqueta del repo incluye "conversational").
- Razonamiento y codigo: no disponible de forma explicita; dependera de las capacidades del modelo base Nanbeige4.3-3B.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Modo "uncensored": el titulo del repositorio indica una alineacion reducida en cuanto a rechazos, sin documentacion adicional.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local: al ser un modelo de 2.278 M de parametros cuantizado a 8 bpw y con 4,6 GB de checkpoint, puede ejecutarse en una GPU de consumo para mantener conversaciones multi-turno sin salida a la nube. Es adecuado para prototipos y despliegues privados donde no se puede depender de APIs externas.
- Generacion de texto en produccion con ExLlamaV3: el formato EXL3 es nativo de exllamav3, por lo que la integracion directa en un servidor de inferencia permite servir texto con baja latencia en una unica GPU.
- Entornos con requisitos de privacidad: al ejecutarse completamente en local, es apto para procesar texto confidencial (documentacion interna, comunicaciones) sin enviar datos a terceros.
- Experimentacion con modelos desalineados: la variante "uncensored" permite estudiar el comportamiento de un modelo con menos rechazos en tareas de redaccion libre, siempre que el uso sea conforme a la legislacion y a la licencia.
- Educacion y evaluacion de tecnicas de cuantizacion: sirve como caso de estudio para comparar la calidad de EXL3 a 8,0 bpw frente a cuantizaciones de menor bits del mismo modelo base.
- Investigacion sobre modelos pequenos: con ~2.278 M de parametros y licencia Apache 2.0, es util para experimentos de ajuste fino ligero o para evaluar el impacto de la cuantizacion de alta precision en tareas de generacion.
- Generacion de borradores y texto creativo: para tareas de redaccion asistida con menos filtros automaticos, con la advertencia de que no existen datos de benchmarks que respalden su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de MMLU, HumanEval, GSM8K u otras metricas en los metadatos del repositorio, ni comparaciones oficiales con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 4,6 GB en disco a 8,0 bpw; en ejecucion hay que anadir el sobrecoste de la cache KV (funcion del contexto, que no esta documentado) y del runtime de ExLlamaV3. Como referencia, se necesita una GPU con al menos ~6-8 GB de VRAM para contexto corto.
- GPU recomendadas: cualquier GPU NVIDIA compatible con ExLlamaV3. Para mayor holgura de contexto, una RTX 4060 Ti 16 GB, RTX 4080 o RTX 4090; tambien tarjetas de datacenter como A100 o H100, aunque son sobredimensionadas para este tamano.
- Caben en GPU de consumo: si, en GPUs NVIDIA con 8 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070) para contexto moderado, siempre que el contexto y la cache KV lo permitan.
- Opciones de despliegue: ExLlamaV3 (libreria declarada), con el servidor de ExLlama compatible; llama.cpp, Ollama y TGI no estan confirmados para este formato EXL3 y no aparecen en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay informacion suficiente para establecer una comparativa con datos de rendimiento. La siguiente tabla recoge unicamente los datos conocidos del modelo base y de la cuantizacion.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-8.0bpw | 2.278.034.688 (checkpoint) | no disponible | Apache 2.0 | EXL3, safetensors | no disponible |
| Nanbeige/Nanbeige4.3-3B (base) | ~3B (por denominacion) | no disponible | no disponible | no disponible | no disponible |
| Otras cuantizaciones EXL3 de Nanbeige4.3-3B | no disponible | no disponible | no disponible | EXL3 | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo hereda los sesgos del modelo base, que no se describen en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni estudios de fiabilidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas no estan disponibles, por lo que no se puede garantizar su uso multilingue ni tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio tiene acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.
- La etiqueta "uncensored" implica una alineacion reducida: el modelo puede generar contenido que otros modelos rechazarian. El usuario es responsable del uso y de las implicaciones legales en su jurisdiccion.
- El repositorio declara "custom_code" y depende de ExLlamaV3; es necesario revisar el codigo personalizado al cargarlo en un entorno de confianza, ya que no ha sido auditado.
- No hay datos de entrenamiento, benchmarks ni evaluaciones de seguridad en la informacion disponible; no se recomienda su uso en produccion critica sin una evaluacion propia.
- La etiqueta "8-bit" del repositorio no detalla si hay calibracion especifica ni que metricas de degradacion se obtuvieron frente al modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Libreria ExLlamaV3 (formato EXL3): no se ha proporcionado enlace en la informacion disponible.
