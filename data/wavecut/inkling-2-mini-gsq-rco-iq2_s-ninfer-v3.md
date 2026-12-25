# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, preparado por WaveCut para su motor de inferencia NInfer-all (un fork de NInfer). Se trata de una cuantizacion GSQ-RCO en tipo IQ2_S (2,75 bits por peso) del GGUF de ISTA-DASLab, que a su vez deriva de un modelo MoE con arquitectura de transformer en bucle ("looped transformer") de 26,4B parametros totales y 3,4B activos por token.

El modelo resuelve el problema de ejecutar un MoE multimodal (texto e imagen) de gran tamano en hardware con memoria limitada, manteniendo los pesos cuantizados sin recuantizar y ofreciendo decodificacion especulativa mediante los drafters DSpark y DFlash2. Es relevante ahora porque incluye soporte de razonamiento en bloques propios, tool calling en formato OpenAI, salida estructurada y atencion sobre imagenes, todo dentro de un artefacto optimizado para NInfer-all.

Segun la model card, la cuantizacion IQ2_S mide un 94,3% del rendimiento medio de la version original en AIME25, GPQA-Diamond y LiveCodeBench v6, lo que la convierte en la variante mas pequena de las cuatro builds GSQ-RCO disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer en bucle ("looped transformer"); 24 capas almacenadas ejecutadas como 48 visitas (prelude, core repetido 3 veces, coda) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | no disponible (atencion con tabla aprendida de 1.024 distancias; capas 5, 11, 17 y 23 sobre todas las posiciones, el resto sobre 1.024) |
| Tipos de cuantizacion | IQ2_S (2,75 bits por peso) en matrices GGUF; vision tower en Q8_0; drafter DFlash2 en Q8_G32 (grupos de 32); token table y proyecciones relativas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (motor NInfer-all; repo de 10,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 128 expertos enrutados, de los que se activan 8 por token, con puntuaciones sigmoidales mas un sesgo de seleccion y activacion SiTU sobre [gate; up] de anchura 1152, sin experto compartido. La arquitectura es un transformer en bucle: 24 capas almacenadas se ejecutan como 48 visitas, donde el prelude (capas 0-5), el core (6-17) se repite tres veces con los mismos pesos y la coda (18-23), cada visita con sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de 128 sin rotacion, con una tabla aprendida de 1.024 distancias y sinks.

La cuantizacion GSQ asigna a cada tensor rejillas y escalas aprendidas, y RCO elige el tipo ggml de cada tensor bajo un presupuesto de tamano. En este artefacto de NInfer-all todas las matrices conservan los bloques GGUF byte a byte y las proyecciones relativas y la tabla de tokens permanecen en BF16; solo el drafter DFlash2 se recuantiza a Q8_G32. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en bloques propios (etiquetas think).
- Capacidades multimodales de imagen a texto mediante la vision tower incluida en Q8_0.
- Tool calling: los bloques JSON de llamada a herramientas se devuelven como tool calls en formato OpenAI.
- Salida estructurada y argumentos de herramientas estrictos.
- Decisiones tipadas y reranking.
- Decodificacion especulativa con el drafter DSpark (por defecto con una sola peticion) o DFlash2 (`--spec dflash2`), asi como por busqueda en contexto.
- Atiende de una a 64 peticiones concurrentes con reutilizacion de prefijos de prompt.
- Enrutado de expertos configurable en GPU, en memoria host fijada o leido directamente del archivo.

## Casos de uso

- Razonamiento multimodal de bajo coste: el modelo acepta imagenes a traves de la vision tower y ejecuta razonamiento en bloques propios, adecuado para analisis de capturas o documentos en entornos con VRAM limitada gracias a sus 3,4B parametros activos.
- Asistentes con tool calling en produccion: los bloques JSON se devuelven como tool calls compatibles con OpenAI, lo que facilita la integracion en agentes y pipelines existentes sin adaptadores personalizados.
- Generacion de codigo asistida: soporta razonamiento y salida estructurada, y su cuantizacion retiene alrededor del 94,3% del rendimiento del modelo original en LiveCodeBench v6.
- Servicio de inferencia multiusuario: NInfer-all permite hasta 64 peticiones concurrentes con reutilizacion de prefijos de prompt, util para backends de chat compartidos.
- Reranking y clasificacion tipada: el modelo produce decisiones tipadas y puntuaciones de reranking, aplicable a ordenacion de resultados de busqueda o filtrado de candidatos.
- Despliegue en hardware modesto: con 2,75 bits por peso y expertos que pueden residir en memoria host fijada o leerse del archivo, es viable en GPUs de consumo que no soportarian el BF16 completo.
- Evaluacion comparativa de cuantizaciones: al conservar los bloques GGUF sin recuantizar, sirve como referencia para medir el efecto de GSQ-RCO IQ2_S frente a las variantes IQ3_S y UD de Unsloth.

## Benchmarks y rendimiento

| Benchmark | Resultado de IQ2_S |
|---|---|
| Media frente al modelo original (AIME25, GPQA-Diamond, LiveCodeBench v6) | 94,3% |
| MMLU, HumanEval, GSM8K | no disponible |

No se han publicado resultados individuales por benchmark en la informacion disponible; solo el dato agregado de ISTA-DASLab del 94,3% sobre AIME25, GPQA-Diamond y LiveCodeBench v6.

## Requisitos de hardware

- El repo ocupa 10,5 GB, excluyendo la vision tower y los drafters que se cargan aparte; la VRAM estimada para inferencia depende de cuantos expertos se ubiquen en GPU, memoria host fijada o lectura directa del archivo.
- Reduce la presion de VRAM al mantener pesos en IQ2_S (2,75 bits) y permitir expertos fuera de la GPU, pero los parametros activos (3,4B) y la vision tower en Q8_0 exigen GPUs con capacidad suficiente para el modelo completo o despliegues con offload a host.
- GPU recomendadas: no se especifican en la informacion disponible; NInfer-all ofrece imagenes Docker `cuda13.4` y `cuda12.9` (esta ultima para Pascal y Volta).
- No se indica si cabe en GPU de consumo concretas; la combinacion de cuantizacion IQ2_S y offload de expertos apunta a esa posibilidad, pero no hay datos confirmados.
- Motor de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all); el NInfer upstream no lo soporta.
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa con DSpark y DFlash2 como mecanismo de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Relacion | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini (base) | 26,4B / 3,4B activos | BF16 (original) | Referencia | Apache 2.0 |
| Inkling-2-Mini-GSQ-RCO-IQ3_S | 26,4B / 3,4B activos | IQ3_S | Variante mayor de la misma familia GSQ-RCO | Apache 2.0 |
| Inkling-2-Mini-UD-Q2_K_XL | 26,4B / 3,4B activos | UD-Q2_K_XL (Unsloth) | Cuantizacion alternativa | Apache 2.0 |
| Inkling-2-Mini-APEX-I-MiniPlus-V2.1 | 26,4B / 3,4B activos | APEX-I MiniPlus | Cuantizacion alternativa | Apache 2.0 |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Artefacto exclusivo de NInfer-all: el NInfer upstream no lo soporta; requiere instalacion desde los releases de iamwavecut/ninfer-all o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- La cuantizacion IQ2_S pierde aproximadamente un 5,7% de rendimiento medio frente al modelo original en los benchmarks medidos; para tareas sensibles al razonamiento puede ser preferible IQ3_S o las variantes UD.
- Solo el drafter DFlash2 se recuantiza; los demas componentes conservan el formato GGUF del repo de ISTA-DASLab, por lo que cambiar de motor implica reconstruir el artefacto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base (Inkling 2 Mini) antes de produccion.
- La model card incluye una solicitud de patrocinio y avisos de dependencia del fork; no son condiciones tecnicas del modelo, pero afectan a la sostenibilidad del proyecto.
- El contexto maximo no esta documentado; la atencion de la mayoria de capas se limita a 1.024 posiciones con una tabla de distancias aprendida, lo que puede restringir tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Variante IQ3_S: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all
- Variantes Unsloth: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- Variante APEX: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Contacto (patrocinio): https://selit.ski/#contact
- Paper referenciado en tags: arxiv:2604.18556
