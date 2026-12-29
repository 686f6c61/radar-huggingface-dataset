# saddam213/Krea-2-Turbo-NPU2

## Resumen

Krea-2-Turbo-NPU2 es una conversion del modelo de generacion de imagen a texto de krea/Krea-2-Turbo para ejecutarse sobre las NPU AMD XDNA2 (serie Ryzen AI 300 y posteriores) mediante el paquete .NET TensorStack.FastFlowLM. Lo publica el usuario saddam213 en Hugging Face el 19 de diciembre de 2026, con un repositorio de 19,9 GB que contiene 9 archivos (18,5 GB de pesos en total) repartidos entre `model.config`, los archivos de pesos y el tokenizador.

No es un modelo nuevo ni reentrenado: se trata de un empaquetado de pesos en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que se ejecutan al lado. Por tanto, no funciona en otros runtimes distintos de FastFlowLM y todos los derechos pertenecen a los autores originales.

Su relevancia radica en que permite ejecutar localmente un modelo de difusion de alta calidad sobre el hardware de IA integrado en los portatiles y mini-PC con Ryzen AI 300, sin depender de una GPU dedicada. La distribucion queda sujeta a la licencia original Krea 2 Community License y a una restriccion geografica explicita que prohibe su descarga o uso desde California (EE. UU.) y el Reino Unido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (base krea/Krea-2-Turbo) convertido a formatos de bloque para kernels NPU AMD XDNA2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Repack en formatos de bloque propietarios para NPU (tipos concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (propiedad de los autores originales) |
| Formato de pesos | Archivos empaquetados para TensorStack.FastFlowLM (.NET) mas `model.config` y tokenizador |

## Arquitectura y entrenamiento

El modelo base es krea/Krea-2-Turbo, un modelo de difusion para generacion de imagen a partir de texto. Esta version no incluye entrenamiento nuevo: es una conversion que reempaqueta los pesos del modelo original en los formatos de bloque que leen los kernels de la NPU AMD XDNA2, e incluye junto a ellos los pesos del codificador de texto y del decodificador necesarios para la inferencia.

El autor no detalla en la informacion disponible el numero de bloques de la U-Net/diT, la composicion del dataset de entrenamiento, si hubo tecnicas como RLHF o DPO, ni innovaciones especificas como destilacion por pasos reducidos (aunque el nombre "Turbo" sugiere una variante acelerada del modelo base, dato no confirmado en la documentacion proporcionada). El unico requisito tecnico de despliegue documentado es el uso del paquete TensorStack.FastFlowLM y la asignacion de la carpeta del repositorio al parametro `FastFlowLMOptions.ModelPath`.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) como tarea principal.
- Ejecucion sobre NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 y posteriores.
- Inferencia completamente local, sin dependencia de GPU dedicada.
- Paquete autocontenido: incluye tokenizador, configuracion, codificador de texto y decodificador en el mismo repositorio.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento (es un modelo de difusion de imagen).
- Capacidades multilingues no disponibles (el propio campo de idiomas de la model card figura como no disponible).

## Casos de uso

- Generacion de ilustraciones en portatiles con Ryzen AI 300: el modelo se ejecuta sobre la NPU XDNA2 mediante FastFlowLM, permitiendo crear imagenes sin GPU dedicada y con consumo energetico bajo.
- Prototipado de assets graficos en equipos ofimaticos: un desarrollador puede integrar la generacion de imagen directamente en una aplicacion .NET usando el paquete FastFlowLM, sin infraestructura de servidor.
- Herramientas de accesibilidad local: generacion de imagenes descriptivas o material visual en aplicaciones que requieren privacidad por no salir del dispositivo.
- Flujos de creacion de contenido en riesgo bajo regulatorio: al ejecutarse en local, el contenido generado nunca abandona el portatil, lo que interesa a equipos con politicas estrictas de datos.
- Experimentacion en investigacion de IA en el borde: estudio del rendimiento de modelos de difusion sobre aceleradores NPU frente a GPU, midiendo latencia y consumo por imagen.
- Demostraciones offline: presentaciones y talleres sin conexion a internet donde se genera imagen a demanda desde un equipo con NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de imagen (FID, CLIP score, etc.), ni tiempos de inferencia ni throughput por imagen sobre la NPU XDNA2.

## Requisitos de hardware

- NPU AMD XDNA2 obligatoria: procesadores Ryzen AI 300 o posteriores (la conversion esta ligada a los kernels de la NPU; no es ejecutable en CUDA ni en CPU estandar segun la documentacion).
- Tamano de pesos: 18,5 GB en 9 archivos, por lo que se necesita espacio en disco y memoria del sistema suficiente para cargar el modelo completo (el autor no detalla el requisito minimo de RAM).
- No cabe en GPUs consumer (RTX 4090, etc.) porque los formatos de bloque son especificos de los kernels NPU.
- Opcion de despliegue unica documentada: paquete .NET TensorStack.FastFlowLM, cargando la carpeta del repositorio en `FastFlowLMOptions.ModelPath`.
- Latencia y throughput: no disponibles.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No hay datos de rendimiento ni de parametros de este modelo que permitan una comparacion numerica fiable con alternativas. La comparativa se limita a disponibilidad y formato:

| Modelo | Tipo | Hardware objetivo | Licencia | Observaciones |
|---|---|---|---|---|
| Krea-2-Turbo-NPU2 (este) | Text-to-image, conversion | NPU AMD XDNA2 (Ryzen AI 300+) | krea-2-community-license | Restringido en California y Reino Unido; solo runtime FastFlowLM |
| krea/Krea-2-Turbo (original) | Text-to-image | GPU (runtime original) | krea-2-community-license | Modelo base no cuantizado |
| Alternativas de difusion locales | Text-to-image | GPU/CPU | Variadas | No disponibles en la informacion proporcionada para comparar |

## Limitaciones y advertencias

- Restriccion geografica explicita: el modelo no puede ser descargado, accedido ni usado por personas ubicadas o residentes en el estado de California (EE. UU.) ni en el Reino Unido, segun la model card, por normativa de gobernanza de IA (California Assembly Bill 853 y Senate Bill 1000).
- Licencia Krea 2 Community License: el uso comercial esta limitado; debe leerse el texto completo antes de usar. El archivo `LICENSE.pdf` esta enlazado desde el repositorio y dentro de `model.config`.
- Dependencia de un unico runtime: no funciona en otros entornos distintos de TensorStack.FastFlowLM; invalida para despliegues en la nube o GPU estandar.
- Es una conversion, no un modelo reentrenado; la calidad es la del modelo original y no hay mejoras propias.
- Riesgo de alucinacion visual y sesgos propios del modelo base: no documentados en esta ficha (no disponibles en la informacion proporcionada).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria publica del funcionamiento de la conversion.
- No se especifica el requisito de memoria RAM ni el rendimiento esperado; verificar antes de integrar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/Krea-2-Turbo-NPU2
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia Krea 2 Community License: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
