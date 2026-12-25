# WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3

## Resumen

Inkling 2 Mini UD-Q8_K_XL NInfer-v3 es un artefacto de inferencia publicado por WaveCut para el modelo Thinking Machines Inkling 2 Mini, un transformer "looped" con mezcla de expertos (MoE) de 26,4B parametros totales y 3,4B activos por token. El artefacto va dirigido al motor NInfer (concretamente a la rama `ninfer-all`, un fork mantenido por el autor), no a llama.cpp, Ollama ni vLLM, y permite ejecutar el modelo completo con vision, tool calling, razonamiento y decodificacion especulativa.

Su relevancia practica es doble. Por un lado, es la cuantizacion mas grande dentro de la familia de artefactos NInfer que WaveCut publica para Inkling 2 Mini (las variantes van desde 8,9 GiB en UD-IQ1_M hasta 20,5 GB de este repositorio), lo que lo convierte en la opcion de mayor fidelidad de esa serie. Por otro, la model card documenta detalladamente que no se recuantiza nada del GGUF de Unsloth: los expertos enrutados de las capas 20-23 se almacenan en MXFP8 (E4M3 con una escala E8M0 por cada 32 valores), representacion exacta de los valores BF16 originales, y solo el drafter DFlash2 de incoai se cuantiza a Q8_G32.

El artefacto incluye la torre de vision en Q8_0, el drafter DSpark de la release original y el drafter DFlash2, y soporta de una a 64 peticiones concurrentes con reutilizacion de prefijo. Fue creado el 21 de noviembre de 2026 y actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" con mezcla de expertos (MoE): 24 capas almacenadas ejecutadas como 48 visitas (prelude 0-5, core 6-17 repetido tres veces con los mismos pesos, coda 18-23) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible de forma explicita; la atencion usa una tabla aprendida de 1.024 distancias y alcance local de 1.024 posiciones en todas las capas salvo la 5, 11, 17 y 23, que atienden a todas las posiciones |
| Tipos de cuantizacion | Q8_K_XL de Unsloth (BF16 en todo salvo los expertos enrutados de las capas 0-19, que son NVFP4), MXFP8 exacto para los expertos enrutados de las capas 20-23, torre de vision en Q8_0, drafter DFlash2 en Q8_G32, drafter DSpark de la release |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con bloques ggml (formato de artefacto NInfer v3) |

Otros datos tecnicos del artefacto: atencion con 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotacion, con sinks; MoE con 128 expertos enrutados (el numero de expertos activos por token no consta de forma completa en la documentacion proporcionada). Tamano del repositorio: 20,5 GB.

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo de Thinking Machines con una arquitectura de transformer repetido: 24 capas almacenadas que se ejecutan como 48 visitas, donde el bloque central (capas 6-17) se recorre tres veces compartiendo los mismos pesos, y cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion tiene 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks de atencion. Cuatro capas (5, 11, 17 y 23) atienden a todas las posiciones y el resto a una ventana de 1.024 posiciones.

En cuanto a los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), la informacion disponible del artefacto no los detalla: son datos que corresponderian a la model card del modelo base `thinkingmachines/Inkling-2-Mini`, no incluida en esta ficha. Si se documenta la innovacion tecnica del artefacto: el motor NInfer multiplica en su sitio las filas MXFP8 de los expertos de las capas 20-23 sin recuantizar, de modo que el resultado coincide valor a valor con el BF16 original, y el motor soporta decodificacion especulativa con dos drafters distintos (DSpark, activo por defecto cuando hay una sola peticion, y DFlash2 mediante `--spec dflash2`) ademas de por busqueda en contexto.

## Capacidades

- Generacion de texto con modo de razonamiento: la model card indica que el razonamiento del modelo se devuelve en sus propios bloques (etiquetas think gestionadas por el motor).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): imagenes procesadas mediante la torre de vision de la release, cuantizada en Q8_0.
- Tool calling y function calling: los bloques JSON de llamadas a herramientas se devuelven como tool calls en formato OpenAI, con argumentos estrictos.
- Salida estructurada: generacion de JSON con esquema y "decisiones tipadas" (typed decisions).
- Reranking de documentos o candidatos.
- Razonamiento multi-paso y uso en agentes, con bloques de tool calls encadenables.
- Servicio concurrente: de una a 64 peticiones simultaneas con reutilizacion de prefijo del prompt.
- Decodificacion especulativa con drafter DSpark, drafter DFlash2 o busqueda en contexto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada con imagenes: un asistente que recibe capturas de pantalla o fotos de productos por chat y responde en multi-turno; el modelo cubre el texto y la vision en un solo artefacto, con hasta 64 peticiones concurrentes y reutilizacion de prefijo para que las instrucciones de sistema no se reprocesen en cada turno.
- Automatizacion de agentes con herramientas: dado que el motor devuelve los bloques JSON del modelo como tool calls de OpenAI y aplica argumentos estrictos, el modelo puede encadenar llamadas a APIs (busqueda, bases de datos, ticketing) dentro de un bucle de agente definido por el desarrollador.
- Extraccion de datos estructurados de documentos: sobre paginas escaneadas o formularios como imagen, el modelo combinado vision+texto genera JSON conforme a un esquema (salida estructurada), adecuado para pipelines de ingestion donde el postprocesado debe ser deterministico.
- Reranking en un pipeline de recuperacion: la capacidad de reranking tipado permite reordenar los resultados de un buscador antes de pasarlos a un modelo generador, con la ventaja de que todo el pipeline puede ejecutarse en el mismo servidor NInfer.
- Asistente de codigo en IDE o CI: el modelo soporta razonamiento visible en bloques propios y tool calling, lo que permite integrarlo en flujos donde el agente debe ejecutar comandos o consultar repositorios y mostrar su cadena de razonamiento al usuario.
- Clasificacion y toma de decisiones tipadas: para moderacion de contenido o triaje de tickets, el motor ofrece decisiones tipadas que evitan depender de parseo libre de texto generado.
- Prototipado en estaciones de trabajo con una sola GPU: con cuantizaciones de la misma familia de 8,9 a 20,5 GB, el modelo completo (incluida la vision) cabe en GPUs de consumo de 24-32 GB de VRAM, lo que baja la barrera para experimentar con un MoE de 26,4B en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card del artefacto menciona que UD-Q8_K_XL es la cuantizacion de referencia de las mediciones KL de Unsloth, pero no incluye cifras concretas de perplejidad, KL ni benchmarks de tareas en el material proporcionado.

## Requisitos de hardware

- El repositorio ocupa 20,5 GB, por lo que la VRAM necesaria para cargar los pesos completos en GPU ronda ese orden de magnitud, mas la cache KV (atencion con 8 cabezas KV por capa y 48 visitas con historiales propios) y el espacio del drafter. La cantidad exacta de VRAM no esta disponible en la informacion proporcionada.
- El motor permite mantener los expertos enrutados en la GPU, en memoria host fijada (pinned) o leerlos directamente del archivo, lo que permite ajustar la GPU en funcion del presupuesto de memoria a costa de velocidad.
- No se indican GPU recomendadas concretas en la documentacion disponible. Por el tamano, cabria esperar encaje comodo en GPU profesionales (A100 80 GB, H100 80 GB) y ejecucion con carga parcial de expertos en GPU de consumo; el autor no publica estimaciones de latencia ni de throughput.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `github.com/iamwavecut/ninfer-all`), desde release en GitHub o con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). El NInfer upstream no soporta este archivo, y los builds de NInfer anteriores al 25-11-2026.3 fallan con `unknown tensor format: mxfp8`. No hay soporte documentado en llama.cpp, Ollama, vLLM ni TGI.
- El motor soporta de 1 a 64 peticiones concurrentes con reutilizacion de prefijo del prompt.
- El autor menciona que paga alquileres de GPU de varios cientos de dolares al mes para probar NInfer-all, lo que sugiere que sus pruebas se hacen sobre GPU alquiladas de gama profesional, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad en este formato |
|---|---|---|---|---|---|
| Inkling 2 Mini (este artefacto, UD-Q8_K_XL NInfer-v3) | 26,4B totales / 3,4B activos | No disponible | No disponible | Apache 2.0 | Repo de 20,5 GB para NInfer-all |
| Inkling 2 Mini UD-IQ1_M NInfer-all | 26,4B / 3,4B | No disponible | No disponible | Apache 2.0 | 8,9 GiB |
| Inkling 2 Mini UD-Q2_K_XL NInfer-all | 26,4B / 3,4B | No disponible | No disponible | Apache 2.0 | 10,1 GiB |
| Inkling 2 Mini UD-Q3_K_XL NInfer-all | 26,4B / 3,4B | No disponible | No disponible | Apache 2.0 | 14,1 GiB |
| Inkling 2 Mini UD-IQ4_XS NInfer-all | 26,4B / 3,4B | No disponible | No disponible | Apache 2.0 | 16,0 GiB |
| Inkling 2 Mini (Thinking Machines, original) | 26,4B / 3,4B | No disponible | No disponible | Apache 2.0 | Checkpoint original en safetensors (formato no verificado en esta busqueda) |
| Inkling 2 Mini GGUF (Unsloth) | 26,4B / 3,4B | No disponible | No disponible | Apache 2.0 | GGUF UD-Q8_K_XL base, de 20,5 GB |

En la informacion disponible no se han encontrado comparativas frente a modelos de otra familia (por ejemplo, otros MoE de ~25-30B con vision y tool calling); por tanto, la comparativa se limita a la propia gama de cuantizaciones y distribuciones del mismo modelo. La diferencia clave entre artefactos de la gama es el tamano (de 8,9 GiB a 20,5 GB) y el compromiso fidelidad/VRAM, con este artefacto como el de mayor fidelidad de la serie NInfer.

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all (fork de WaveCut). El NInfer upstream, llama.cpp, Ollama, vLLM y TGI no cargan este archivo tal como esta documentado.
- Requiere un build de NInfer posterior al 25-11-2026.3 por las filas MXFP8 de los expertos enrutados de las capas 20-23; builds anteriores fallan con `unknown tensor format: mxfp8`.
- Las cuantizaciones de los expertos de las capas 0-19 son NVFP4 (heredadas del UD-Q8_K_XL de Unsloth), de modo que, aunque el autor indica que los expertos de 20-23 representan el BF16 exacto, el modelo completo no es una copia sin perdida del original.
- No se documentan sesgos del modelo, riesgo de alucinacion ni idiomas evaluados; al ser un modelo base de Thinking Machines, esos datos deben consultarse en la model card original.
- Licencia Apache 2.0, sin restricciones de uso comercial documentadas, pero el mantenimiento del motor depende de un fork con un unico autor que busca patrocinadores: existe riesgo de continuidad si cesa el financiamiento de las pruebas en GPU.
- La cuantizacion del drafter DFlash2 (Q8_G32) introduce una fuente adicional de aproximacion en la decodificacion especulativa con ese drafter; no asi con DSpark.
- La longitud total de contexto del modelo no se especifica en la informacion disponible; solo consta la ventana de atencion local de 1.024 posiciones y las cuatro capas de atencion global.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Fork NInfer-all de WaveCut: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Variantes separadas de la gama NInfer-all:
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all
  - https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `ghcr.io/iamwavecut/ninfer-all:cuda12.9`
- Contacto del autor (patrocinio): https://selit.ski/#contact
