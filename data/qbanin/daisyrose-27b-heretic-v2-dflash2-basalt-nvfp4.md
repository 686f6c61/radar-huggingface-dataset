# QBANIN/DaisyRose-27B-Heretic-v2-DFlash2-Basalt-NVFP4

## Resumen

DaisyRose-27B-Heretic-v2-DFlash2-Basalt-NVFP4 es un paquete de inferencia en formato `.basalt` (Basalt v2) que combina el modelo base RadixArk/DaisyRose-27B-Heretic-v2-MTP con un drafter de bloques DFlash2 (procedente de z-lab/Qwen3.8-27B-DFlash2) en lugar del drafter MTP original. El paquete lo publica el usuario QBANIN en Hugging Face y esta cuantizado en NVFP4 para las capas MLP y Q8_0 para atencion y proyecciones, con un tamano de repositorio de 24,2 GB y un archivo `.basalt` de aproximadamente 22,5 GiB dividido en 9 secciones.

El modelo resuelve el problema de acelerar la decodificacion autoregresiva mediante decodificacion especulativa con un drafter no causal de ventana deslizante por bloques, aplicado sobre las capas objetivo [5, 19, 33, 47, 61] con una ventana de 2048. Es relevante ahora porque empaqueta en un unico archivo un modelo de 27B cuantizado en FP4 junto con su drafter y el proyector de vision (mmproj), lo que simplifica el despliegue en motores que soportan el formato Basalt.

La informacion publicada es muy escasa: no se detallan parametros activos, longitud de contexto, idiomas soportados ni resultados de benchmarks, por lo que varias especificaciones de esta ficha figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base DaisyRose-27B) con drafter DFlash2 de bloques no causal y ventana deslizante; capas objetivo [5, 19, 33, 47, 61], ventana 2048 |
| Parametros totales | 27B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la ventana 2048 corresponde al drafter DFlash2, no al contexto del modelo) |
| Tipos de cuantizacion | NVFP4 (MLP), Q8_0 (atencion y proyecciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .basalt (Basalt model file, v2); archivo unico de ~22,5 GiB con 9 secciones |

## Arquitectura y entrenamiento

El modelo base es RadixArk/DaisyRose-27B-Heretic-v2-MTP, un transformer de 27B de parametros del que no se publican en esta ficha detalles de dataset, numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Sobre ese base se sustituye el drafter MTP (multi-token prediction) por un drafter DFlash2 procedente de z-lab/Qwen3.8-27B-DFlash2, que opera como un drafter de bloques no causal con ventana deslizante de 2048 tokens y atiende a las capas [5, 19, 33, 47, 61] del modelo objetivo.

La innovacion tecnica destacable es la decodificacion especulativa por bloques: el drafter propone bloques de tokens que el modelo objetivo verifica, reduciendo el numero de pasos de decodificacion. El motor Basalt usa DFlash2 como drafter por defecto cuando ambos (DFlash2 y MTP) estan presentes. La cuantizacion es mixta: NVFP4 en las capas MLP y Q8_0 en atencion y proyecciones, lo que reduce el peso del archivo a unos 22,5 GiB. El paquete incluye ademas el proyector de vision (mmproj), lo que indica soporte multimodal en el modelo base.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa acelerada mediante el drafter DFlash2.
- Capacidades de vision: el paquete incluye el proyector mmproj, por lo que el modelo base es multimodal (imagen + texto).
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Despliegue de inferencia acelerada en motores Basalt: el archivo `.basalt` empaqueta modelo, drafter DFlash2 y mmproj, de modo que un unico fichero de 22,5 GiB permite arrancar inferencia especulativa sin configurar por separado el drafter.
- Asistentes multimodales con vision: al incluir el proyector mmproj, el modelo puede procesar imagenes junto con texto, por ejemplo para descripcion de capturas o extraccion de informacion de documentos escaneados.
- Generacion de texto a gran escala con requisitos de latencia: la decodificacion especulativa por bloques reduce el coste por token generado, adecuada para servicios de chat o resumen donde el throughput importa.
- Evaluacion de tecnicas de cuantizacion FP4: el paquete sirve como referencia practica para medir el impacto de NVFP4 en MLP y Q8_0 en atencion sobre un modelo de 27B.
- Prototipado de pipelines de decodificacion especulativa: util para comparar el drafter DFlash2 frente al MTP original en el mismo modelo base.
- Uso en entornos con licencia permisiva: la licencia MIT permite integracion en productos comerciales y modificaciones sin restricciones de copyleft, siempre que se respeten las condiciones de los componentes base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa ~22,5 GiB en cuantizacion NVFP4/Q8_0; se necesita al menos esa cantidad de VRAM mas overhead de contexto y del drafter, por lo que se recomienda un entorno con 24 GB o mas.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encajan GPUs de datacenter (A100 40/80 GB, H100) y, en el limite, GPUs consumer de 24 GB como la RTX 4090.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) con margen ajustado; no se confirma en la documentacion.
- Opciones de despliegue: motor Basalt (formato `.basalt` v2, libreria `basalt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el drafter DFlash2 esta disenado para reducir la latencia de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| DaisyRose-27B-Heretic-v2-DFlash2-Basalt-NVFP4 | 27B | no disponible | NVFP4 / Q8_0 | MIT | .basalt |
| RadixArk/DaisyRose-27B-Heretic-v2-MTP (base) | 27B | no disponible | no disponible | no disponible | no disponible |
| z-lab/Qwen3.8-27B-DFlash2 (origen del drafter) | 27B (drafter) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Informacion muy escasa: no se publican idiomas, contexto, parametros activos ni benchmarks, lo que impide evaluar el rendimiento real antes de desplegar.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento del modelo base, no se pueden evaluar sesgos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier modelo generativo, requiere validacion en produccion.
- Limitaciones de contexto o idioma: no disponibles; la ventana de 2048 del drafter DFlash2 no debe confundirse con la longitud de contexto del modelo.
- Restricciones de licencia: la licencia del paquete es MIT, pero los componentes base (DaisyRose-27B-Heretic-v2-MTP y Qwen3.8-27B-DFlash2) tienen condiciones propias no detalladas aqui; conviene verificarlas antes de uso comercial.
- Dependencia del motor Basalt: el formato `.basalt` v2 solo es utilizable en motores compatibles, lo que limita la portabilidad frente a GGUF o safetensors.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-DFlash2-Basalt-NVFP4
- Modelo base: RadixArk/DaisyRose-27B-Heretic-v2-MTP (referenciado en la model card; no se proporciona URL)
- Drafter DFlash2: z-lab/Qwen3.8-27B-DFlash2 (referenciado en la model card; no se proporciona URL)
