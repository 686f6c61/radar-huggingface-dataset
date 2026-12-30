# peonist-ai/halogen-qwen3.8-flash-next

## Resumen

halogen-qwen3.8-flash-next es una cuantizacion a 4 bits del modelo Qwen/Qwen3.8-Flash-Next (arquitectura MoE de Qwen) publicada por peonist-ai en formato propietario `.hgn`, disenada exclusivamente para ejecutarse en GPUs integradas AMD Strix Halo (gfx1151) mediante el motor halogen-flash-server. El repositorio no contiene pesos compatibles con transformers, vLLM o llama.cpp: su unico proposito es servir de origen de pesos para el contenedor `ghcr.io/peonist-ai/halogen-flash-server`, con kernels escritos especificamente para el silicio Strix Halo y soporte ROCm.

El paquete incluye varios artefactos: el checkpoint principal `qwen38-flash-next-v2.hgn` (62,1 GiB), su tabla de busqueda ngram (47,7 GiB), cabezas de borrador para decodificacion especulativa (1,4 GiB), un checkpoint opcional mas pequeno (53,7 GiB), una torre de vision opcional (0,84 GiB) y una cabeza MTP para ejecutar GGUF de terceros. El modelo base es un MoE de Qwen orientado a contexto largo; los detalles de parametros y contexto del base no se exponen en la informacion disponible.

Su relevancia radica en permitir inferencia local de un modelo MoE grande en una APU AMD con hasta 128 GB de memoria unificada, compitiendo en nicho con soluciones consumer de NVIDIA, aunque con un ecosistema cerrado y altamente especifico de hardware y motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) del modelo base Qwen/Qwen3.8-Flash-Next; motor de inferencia halogen-flash-server |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta long-context en el repo, sin cifra) |
| Tipos de cuantizacion | 4 bits (w4b) en `.hgn`; checkpoint v2 y variante opcional ht43 con expertos en menos bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (propietario de halogen); soporta abrir GGUF de llama.cpp con expertos IQ4_NL/IQ4_XS/IQ3_S/Q4_0 y capas densas Q8_0 |

## Arquitectura y entrenamiento

Se trata de una cuantizacion, no de un entrenamiento nuevo: el checkpoint deriva de Qwen/Qwen3.8-Flash-Next y conserva su arquitectura MoE. La informacion disponible no detalla numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO; todos esos datos corresponden al autor original del modelo base y no se reproducen aqui.

La innovacion tecnica del paquete esta en el formato y el runtime. El formato `.hgn` almacena pesos cuantizados a 4 bits (variante w4b con sidecar de calidad y brazo de velocidad separados; a partir de 0.15 un checkpoint v2 unificado de 62,1 GiB). El motor halogen-flash-server incorpora decodificacion especulativa mediante una cabeza drafter (`drafter-r2-ht4.hgn`, 1,39 GiB) y una tabla ngram de 47,7 GiB; tambien puede repackear sin perdida un GGUF de terceros en RAM al arrancar, usando la cabeza MTP opcional (31 tensores, proyecciones densas a 8 bits) como drafter. La torre de vision es un fichero separado y opcional que no afecta al comportamiento de texto.

## Capacidades

- Generacion de texto en ingles y otros idiomas segun el modelo base (idiomas exactos no disponibles).
- Razonamiento y contexto largo (etiqueta long-context, sin ventana cuantificada).
- Lectura de imagenes opcional mediante `qwen38-flash-next-vision.hgn` y variable `HALOGEN_VISION_TOWER=1`; sin el fichero el servidor rechaza imagenes y es solo texto.
- Decodificacion especulativa con cabeza drafter propia o desde GGUF de terceros via cabeza MTP.
- Funciones de agente y tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues detalladas: no disponible.

## Casos de uso

- Inferencia local soberana en APUs AMD Strix Halo: desplegar un MoE cuantizado a 4 bits en una maquina de 128 GB de memoria unificada sin GPU dedicada, usando el contenedor halogen-flash-server frente a alternativas NVIDIA.
- Asistente de codigo en estacion de trabajo: el modelo base Qwen es de proposito general y el servidor expone una API en el puerto 8731; util para autocompletado y generacion en IDE siempre que se acepte el ecosistema halogen.
- Analisis de capturas y documentos escaneados: activando la torre de vision opcional, el servidor acepta imagenes para descripcion, extraccion de texto o QA sobre pantallazos.
- Laboratorio de investigacion en cuantizacion y formatos: el paquete documenta variantes (v2, w4b, ht43, sidecars de calidad y velocidad) que permiten estudiar el impacto de la cuantizacion 4-bit y de los drafter en latencia y calidad.
- Evaluacion de motores alternativos sobre GGUF: el servidor puede abrir un GGUF UD-IQ4_XS de unsloth u otra salida de llama-quantize con expertos IQ4_XS/IQ4_NL y capas densas Q8_0, repackeado sin perdida en RAM, usando la cabeza MTP opcional.
- Servicio de texto en contenedor aislado: despliegue con Podman/Docker pasando dispositivos `/dev/kfd` y `/dev/dri`, con IPC host y memlock ilimitado, adecuado para entornos donde priman la contencion y la reproducibilidad de dependencias.
- Prototipos de contexto largo: para tareas como resumen de repositorios o analisis documental extenso, aunque la cifra exacta de contexto no esta publicada y debe medirse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (gfx1151), APU con memoria unificada; requiere `/dev/kfd` y `/dev/dri`, grupo `keep-groups` en Podman o `video` y `render` en Docker.
- VRAM/memoria: el checkpoint v2 necesita unos 62 GiB residentes mas la tabla ngram mapeada en memoria (47,7 GiB); la descarga recomendada de v2 + tabla es de unos 110 GiB. El paquete completo del repo ocupa 317,9 GB.
- Host recomendado: maquinas de 128 GB de memoria unificada; el README advierte que por defecto el servidor ocupa la mayor parte y puede competir con otros contenedores, provocando pausas largas sin salida.
- No cabe en GPU consumer NVIDIA ni en GPUs discretas convencionales por el formato `.hgn` y el motor especifico.
- Opciones de despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.27.0` sobre Podman o Docker; no hay soporte para vLLM, llama.cpp nativo ni transformers.
- Versiones de peso segun motor: `drafter-r2-ht4.hgn` para 0.20.7+, `drafter-r2.hgn` para 0.20.6; `ht43.hgn` opcional desde 0.16 (aprox. 8 GiB menos en memoria, algo mas lento en prompt y unos pocos por ciento mas lento en decodificacion con drafter); `w4b` sigue cargando desde 0.14.
- Latencia y throughput: no disponible (el README indica que el repo del servidor contiene mediciones, pero no cifras en esta ficha).

## Comparativa con modelos similares

No se dispone de datos comparativos de parametros, contexto ni rendimiento de alternativas en la informacion proporcionada.

| Modelo | Formato | Hardware objetivo | Licencia | Motor | Datos comparativos |
|---|---|---|---|---|---|
| halogen-qwen3.8-flash-next | `.hgn` 4-bit | AMD Strix Halo (gfx1151) | Apache-2.0 | halogen-flash-server | - |
| Qwen/Qwen3.8-Flash-Next (base) | safetensors (presumible) | multiplataforma | no disponible | transformers/vLLM/llama.cpp | no disponible |
| GGUF UD-IQ4_XS de unsloth | GGUF 4-bit | CPU/GPU generica | no disponible | llama.cpp; abrible por halogen | no disponible |
| Checkpoint ht43 opcional | `.hgn` menos bits | AMD Strix Halo | Apache-2.0 | halogen-flash-server | aprox. 8 GiB menos RAM, algo mas lento |

## Limitaciones y advertencias

- Restriccion de formato: los pesos `.hgn` solo cargan en halogen-flash-server; no hay soporte en transformers, vLLM ni llama.cpp, lo que limita la portabilidad y obliga a un runtime de un solo autor.
- Restriccion de hardware: gfx1151 exclusivamente; no se puede desplegar en NVIDIA, Apple Silicon ni GPUs AMD discretas.
- Requisitos de memoria: cerca de 62 GiB residentes mas tabla ngram de 47,7 GiB; el repositorio completo pesa 317,9 GB, y el README advierte de conflictos de memoria con otros procesos que pueden causar pausas largas (hasta minutos) sin salida, sin ser fallos.
- Widget y despliegue gestionado desactivados deliberadamente (`inference: false`): no hay inferencia directa en el Hub.
- Vision desactivada por defecto; requiere fichero adicional y variable de entorno, y sin el la imagen se rechaza.
- Cuantizacion 4 bits: riesgo previsible de perdida de calidad frente al modelo base; no se publican benchmarks que cuantifiquen la degradacion.
- Riesgo de alucinacion propio de modelos de lenguaje grandes; no se documentan mitigaciones.
- Idiomas, contexto exacto, sesgos y licencia efectiva del modelo base no verificados en la fuente.
- Ecosistema joven (repo actualizado el 2026-12-29, creado el 2026-09-01, 0 descargas, 236 likes): compatibilidad entre versiones de servidor y ficheros debe respetarse segun la tabla de versiones del README.

## Enlaces

- Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Motor de inferencia: https://github.com/peonist-ai/halogen-flash-server
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.27.0
- Discord del proyecto: https://discord.gg/bcm6QknaV6
- Modelo base: Qwen/Qwen3.8-Flash-Next (repositorio de Qwen en Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
