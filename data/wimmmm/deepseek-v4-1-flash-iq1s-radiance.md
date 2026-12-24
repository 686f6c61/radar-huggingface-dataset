# wimmmm/deepseek-v4.1-flash-iq1s-radiance

## Resumen

DeepSeek-V4.1-Flash-1017 en cuantizacion UD-IQ1_S para el runtime Radiance es una conversion de solo texto del checkpoint oficial de mezcla de expertos de DeepSeek, orientada a GPUs AMD RDNA4 (gfx1201). El trabajo lo publica el usuario wimmmm y no aplica abliteration ni otras modificaciones de comportamiento: se limita a recomprimir el tronco FP8 y los expertos MXFP4 originales con una matriz de importancia especifica de la version. El resultado es un unico archivo `deepseek41-vanilla-baked.rad` de 243,21 GiB con 1.048.576 tokens de contexto configurados.

La relevancia practica del artefacto es que permite ejecutar un modelo MoE de clase frontier en hardware de consumo profesional AMD mediante un runtime distinto de llama.cpp (Radiance), con reparto de expertos por niveles entre VRAM, memoria del host y disco. La cuantizacion afecta solo a los expertos enrutados; atencion, expertos compartidos, embeddings y cabeza de salida se mantienen en precisiones mixtas mas altas (Q6_K, Q5_K, Q8_0), lo que reduce el dano tipico de las cuantizaciones agresivas a 1 bit.

Es un artefacto muy especializado y experimental: el propio autor documenta pruebas de humo irregulares a 1M de contexto y una prueba de aguja de 100k tokens superada, pero no establece recuperacion fiable a 1M. Se ha medido en 4 x Radeon AI PRO R9700 de 32 GiB con 251 GiB de RAM y 96 nucleos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) derivada de DeepSeek-V4.1-Flash-1017; decodificacion especulativa deshabilitada en esta conversion |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | 1.048.576 tokens (configurados) |
| Tipos de cuantizacion | Expertos enrutados IQ1_S (34 capas gate/up y 20 down) e IQ2_XXS (6 gate/up y 20 down); atencion y expertos compartidos en Q6_K, Q5_K y Q8_0; embeddings y cabeza Q6_K; Engram IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (runtime Radiance 2.4.1, archivo `deepseek41-vanilla-baked.rad`, 243,21 GiB; repo de 261,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de DeepSeek publicado como `deepseek-ai/DeepSeek-V4.1-Flash-1017`, con tronco en FP8 y expertos enrutados en MXFP4. Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: `rad-convert` (Radiance 2.4.1) convierte esos pesos usando la matriz de importancia del release de Unsloth para DeepSeek-V4.1-Flash-1017-GGUF, fusionando estadisticas de gate y up y difundiendo las entradas de capa a nombres por experto. El nombre IQ1_S describe solo los expertos enrutados, no el archivo completo.

La asignacion de precisiones es mixta por diseno: los expertos enrutados se degradan a IQ1_S o IQ2_XXS, mientras que atencion y expertos compartidos retienen Q6_K, Q5_K y Q8_0, con algunos tensores pequenos en punto flotante. El modulo Engram se cuantiza a IQ4_NL con tablas hash derivadas del tokenizador y la configuracion correspondientes. Se omiten las componentes de vision y DSpark, y la decodificacion especulativa queda desactivada. La plantilla de chat minima se ha recocinado dentro del propio archivo, sin Jinja externa; esa plantilla no implementa conmutador de modo de razonamiento ni llamadas a herramientas, y el ejemplo delega el razonamiento en la plantilla y el runtime. No se dispone de datos de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO de la model card proporcionada.

## Capacidades

- Generacion de texto en ingles en las pruebas documentadas (conversacional y pregunta-respuesta directa).
- Razonamiento integrado en la plantilla de chat embebida, mediante etiquetas think gestionadas por la plantilla y el runtime; no hay conmutador de modo de razonamiento.
- Contexto nominal de hasta 1.048.576 tokens, con pruebas separadas de recuperacion tipo aguja a 100k tokens.
- Soporte de conversaciones multi-turno a traves de la API compatible con `/v1/chat/completions` del servidor Radiance.
- Capacidades de codigo y matematicas: no documentadas en la informacion proporcionada (la prueba de humo del autor es una suma aritmetica simple).
- Tool calling y function calling: no soportados por la plantilla de chat de esta conversion.
- Comportamiento de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible.
- Vision y audio: no disponibles; las componentes de vision se omitieron deliberadamente.
- Carga con reparto por niveles: colocacion `expert_tiered` con pool de host y nivel de disco para los pesos.

## Casos de uso

- Inferencia local de un MoE de gran escala en hardware AMD: el artefacto esta pensado para ejecutarse en GPUs RDNA4 (gfx1201) con Radiance y colocacion `expert_tiered`, de modo que los expertos enrutados se reparten entre VRAM, memoria del host y disco. Es el escenario para el que se construyo.
- Procesamiento de documentos largos con contexto de hasta 1M de tokens: el modelo esta configurado con 1.048.576 tokens y KV cache en FP8, adecuado para resumen o extraccion sobre contratos, informes o registros extensos siempre que se valide la recuperacion efectiva con pruebas propias, dado que el autor solo acredita 100k tokens en aguja.
- Servidor de chat compatible con OpenAI en red local: el runtime expone `/v1/chat/completions` y `/health`, lo que permite conectarlo a clientes y frameworks existentes sin adaptadores; en el ejemplo publicado se limita a `max-num-seqs: 4` y 4.096 tokens por lote.
- Evaluacion de cuantizaciones de 1 bit en expertos: util para investigadores que quieran medir la degradacion de IQ1_S e IQ2_XXS frente al checkpoint FP8/MXFP4 original, con la advertencia de que la cuantizacion cambia las salidas.
- Banco de pruebas de runtimes alternativos a llama.cpp: el modelo sirve para comparar Radiance con otras rutas de inferencia en el mismo hardware AMD, incluyendo el efecto de `prefix-cache-mib: 4096` y de la cola de peticiones.
- Experimentos academicos de contexto ultralargo: con la limitacion explicita de que el autor no ha demostrado recuperacion fiable a 1M tokens y que la ejecucion de 1M fallo al menos la sonda de velocidad de decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta datos operativos: pruebas de humo irregulares (6 de 8 respuestas limpias y dos ruidosas en contexto corto; fallo de la sonda de velocidad de decodificacion en la ejecucion a 1M), una prueba de aguja de 100k tokens superada en el fork y mediciones de throughput de decodificacion greedy agregado con hasta 128 tokens de salida por peticion en 4 x Radeon AI PRO R9700 (gfx1201, 32 GiB cada una), 251 GiB de RAM y 96 nucleos, con TP4 y KV cache FP8. Los valores concretos de throughput no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- 244 GiB minimos para el archivo del modelo, mas espacio de cache y runtime segun las instrucciones de descarga del autor; el repo ocupa 261,1 GB.
- Configuracion medida: 4 x Radeon AI PRO R9700 (gfx1201, 32 GiB cada una), 251 GiB de RAM de sistema, 96 nucleos de CPU.
- Pool de memoria del host de 200.000 MiB (`host-pool-mib: 200000`) y nivel de disco para pesos (`weights-disk-tier: true`); se recomienda reserva de disco para el nivel de expertos.
- Acceso a GPU AMD mediante `/dev/kfd` y `/dev/dri`, con `memlock` ilimitado en el servicio de contenedores.
- No cabe en GPU de consumo convencionales: requiere reparto entre varias GPU profesionales de 32 GiB y RAM masiva, o disco como ultimo nivel.
- Runtime: Radiance 2.4.1 con imagen `quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d`; no compatible con llama.cpp segun el autor.
- Configuracion de referencia: `tp: 4`, `tp-wire: exact`, `max-model-len: 1048576`, `max-num-seqs: 4`, `max-num-batched-tokens: 4096`, `kv-cache-dtype: fp8`, `prefix-cache-mib: 4096`, `num-speculative-tokens: 0`.
- Latencia y throughput: no disponibles como cifras; el autor indica que con 8 peticiones concurrentes y limite de 4 secuencias hay encolado.
- El modelo tarda en cargarse: `load-timeout: 3600s` en la configuracion de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| wimmmm/deepseek-v4.1-flash-iq1s-radiance | No disponible | 1.048.576 | IQ1_S/IQ2_XXS en expertos, Q6_K/Q5_K/Q8_0 en atencion; `.rad` | MIT | AMD RDNA4 (gfx1201), Radiance |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | No disponible | No disponible | GGUF (matriz de importancia de referencia usada aqui) | No disponible en la informacion proporcionada | llama.cpp y derivados |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | No disponible | No disponible; el contexto configurado de la conversion es 1.048.576 | FP8 en tronco, MXFP4 en expertos | No disponible en la informacion proporcionada | GPU de datacenter |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas variantes; la comparacion anterior se limita a formato, precision y destino de ejecucion.

## Limitaciones y advertencias

- La cuantizacion a IQ1_S e IQ2_XXS en los expertos enrutados altera las salidas; el autor lo advierte explicitamente. No debe asumirse equivalencia con el checkpoint FP8/MXFP4.
- Los resultados de pruebas de humo publicados son irregulares: 6 de 8 respuestas limpias y 2 ruidosas en contexto corto, y fallo de la sonda de velocidad de decodificacion en la ejecucion a 1M de contexto.
- La prueba de aguja superada es de 100k tokens; no hay evidencia de recuperacion fiable a 1M de tokens pese al contexto configurado.
- La plantilla de chat embebida no implementa conmutador de modo de razonamiento ni tool calling; los flujos de agentes y function calling no funcionan sin modificar la plantilla.
- Las capacidades de vision se omitieron en la conversion, por lo que el modelo es estrictamente de texto.
- La decodificacion especulativa esta desactivada (`num-speculative-tokens: 0`, `spec-ngram: 0`), lo que limita el throughput en generacion larga.
- Requiere hardware AMD RDNA4 y el runtime Radiance; no es desplegable en llama.cpp, vLLM, TGI ni Ollama segun la documentacion disponible.
- El ejemplo de despliegue usa `--privileged`, `--network host` y un servidor en `127.0.0.1` sin autenticacion; el autor recomienda usarlo solo con imagenes de confianza.
- El fork local de Radiance que desactiva la correccion del router de vision (`rc.vl = 0`) no tiene URL publica verificada, lo que dificulta reproducir la imagen de forma independiente.
- Tamano del repo y de la descarga (261,1 GB el repo, 244 GiB minimos libres) lo hacen inviable en estaciones de trabajo con almacenamiento reducido.
- No hay informacion disponible sobre sesgos, idiomas soportados ni calidad multilingue.
- La licencia MIT del repositorio de cuantizacion no aclara por si sola los terminos de redistribucion del modelo base; conviene revisar la licencia del checkpoint original `deepseek-ai/DeepSeek-V4.1-Flash-1017` antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-iq1s-radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- GGUF de referencia y matriz de importancia: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Rama de trabajo de baKon para DeepSeek 4.1: https://codeberg.org/bakon/radiance/src/branch/deepseek41-wip
- Imagen de contenedor: https://quay.io/repository/wvdschel/radiance?tab=tags
- Digest de la imagen: `quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d` (sha256:cbc7b0ba3d2043c303b46d8f665197067f7f8fe94fea96ae4dbaec45b3667aea)
- SHA256 del archivo de pesos: `04cefd18ffd66f5d21174e3dec5bf225db788901bb43584ad9279dd4f9f0a7a3`
