# WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3

## Resumen

Inkling 2 Mini es un modelo de mezcla de expertos (MoE) con arquitectura de transformer con bucles, desarrollado por Thinking Machines. Cuenta con 26.400 millones de parametros totales y 3.400 millones activos por token, y su rasgo estructural mas distintivo es que sus 24 capas almacenadas se ejecutan como 48 visitas: un preludio de seis capas, un nucleo de doce capas que se repite tres veces con los mismos pesos y una coda de seis capas. Esta ficha describe un artefacto concreto de cuantizacion extrema (UD-IQ1_M) empaquetado por WaveCut para el motor de inferencia NInfer en su version v3.

El artefacto parte del GGUF UD-IQ1_M de Unsloth, la mas pequena de sus cuantizaciones considerada util, con una divergencia KL media de 0,0867 respecto a UD-Q8_K_XL y el mismo token de mayor probabilidad en el 90,2 % de las posiciones. La particularidad del empaquetado es que ninguna matriz se recuantiza: cada bloque ggml se conserva byte a byte y el motor multiplica los bloques in situ. Solo el drafter DFlash2 se cuantiza aqui, con proyecciones de 8 bits en grupos de 32.

El modelo cubre texto e imagen (pipeline image-text-to-text), razonamiento, llamada a herramientas y decodificacion especulativa con dos drafters distintos. Es relevante para quien necesite ejecutar un MoE multimodal de 26.400 millones de parametros en hardware modesto, a costa de una perdida de fidelidad medible y de una dependencia estricta de una linea de releases concreta del motor NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles y mezcla de expertos (24 capas almacenadas ejecutadas como 48 visitas: preludio 0-5, nucleo 6-17 tres veces, coda 18-23) |
| Parametros totales | 26.400 millones |
| Parametros activos | 3.400 millones por token |
| Longitud de contexto | No disponible como cifra unica; atencion con tabla aprendida de 1.024 distancias, capas 5, 11, 17 y 23 sobre todas las posiciones y el resto sobre 1.024; ventana del drafter DFlash2 de 2.048 posiciones |
| Tipos de cuantizacion | UD-IQ1_M (artefacto); componentes internos en Q8_0, Q6_K, Q5_K, Q4_K, IQ4_XS, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_S, Q2_0, NVFP4, Q8_G32, BF16 y FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado para el motor NInfer (libreria `ninfer`); vision tower en `mmproj-Inkling-2-Mini-Q8_0.gguf` |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles: 24 capas almacenadas se ejecutan como 48 visitas, con el nucleo (capas 6-17) recorrido tres veces con los mismos pesos y cada visita manteniendo sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y mecanismo de sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre 1.024. La capa MoE contiene 128 expertos enrutados con 8 activos por token, puntuaciones sigmoideas con sesgo de seleccion, activacion SiTU sobre la concatenacion [gate; up] de anchura 1.152 y sin experto compartido. La cabeza de salida esta desligada de la tabla de tokens, con 201.024 filas y 200.058 puntuadas, y un tope suave de 30.

El artefacto incorpora ademas una torre de vision (ViT con fila de clase, filas de posicion redimensionadas, cabezas con rotacion 2D, fusion 2x2, proyector de dos capas y hasta 4.096 posiciones por imagen), un drafter DSpark de tres bloques no causales sobre estados del modelo objetivo con cabeza de Markov recurrente de rango 256, y un drafter DFlash2 de cinco capas de ventana deslizante sobre el ancla y 7 mascaras, con ventana de 2.048 posiciones y un selector condicional sobre los 16 mejores tokens de cada fila. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento, con el razonamiento del modelo emitido en sus propios bloques.
- Llamada a herramientas: los bloques JSON de llamada a herramienta se devuelven como tool calls en formato OpenAI, con argumentos estrictos.
- Salida estructurada y decisiones tipadas.
- Reranking.
- Procesamiento de imagenes mediante la torre de vision del release (pipeline image-text-to-text).
- Decodificacion especulativa con el drafter DSpark (activo por defecto cuando hay una sola peticion), con el drafter DFlash2 (`--spec dflash2`) o por busqueda en contexto.
- Servicio concurrente de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Ejecucion de los expertos enrutados en GPU, en memoria de host fijada o leidos directamente desde el fichero.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con reutilizacion de prefijo de prompt y puede devolver tool calls en formato OpenAI para consultar sistemas de ticketing o CRM, lo que simplifica la integracion con orquestadores existentes.
- Agentes con razonamiento multi-paso: los bloques de razonamiento propios y la llamada a herramientas con argumentos estrictos permiten encadenar pasos de planificacion y ejecucion dentro de un mismo bucle de agente.
- Extraccion de datos estructurados: la salida estructurada y las decisiones tipadas lo hacen adecuado para convertir documentos o conversaciones en JSON validado contra un esquema.
- Reranking en pipelines de busqueda: la capacidad de reranking integrada permite reordenar candidatos recuperados por un motor de busqueda sin desplegar un segundo modelo.
- Analisis de documentos con imagen: la torre de vision acepta hasta 4.096 posiciones por imagen, util para transcribir o interpretar capturas, formularios escaneados y diagramas combinados con texto.
- Despliegue en hardware limitado: al ser un MoE de 3.400 millones de parametros activos cuantizado a UD-IQ1_M, permite servir un modelo de 26.400 millones totales con los expertos en memoria de host fijada o leidos desde disco, util para entornos con VRAM escasa.
- Generacion de codigo asistida: la llamada a herramientas y la salida estructurada permiten integrarlo en pipelines de CI/CD para tareas de revision, generacion de parches o consulta de APIs, aunque la cuantizacion de 1 bit introduce riesgo adicional de error en codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de calidad proporcionados son las metricas de cuantizacion de Unsloth para UD-IQ1_M frente a UD-Q8_K_XL:

| Metrica | Valor |
|---|---|
| Divergencia KL media respecto a UD-Q8_K_XL | 0,0867 |
| Coincidencia del token de mayor probabilidad | 90,2 % de las posiciones |
| Divergencia KL de UD-IQ1_S (referencia comparativa) | 0,0911 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. El repositorio ocupa 27,2 GB, pero el artefacto admite colocar los expertos enrutados en memoria de host fijada o leerlos desde el fichero, por lo que la VRAM necesaria depende de cuantos expertos se mantengan en GPU.
- GPU recomendadas: no disponible. El autor menciona que financia alquileres de GPU para el desarrollo del motor, sin especificar modelos.
- Cabe en GPU de consumo: no disponible; depende del reparto entre VRAM y memoria de host que permita la configuracion.
- Opciones de despliegue: exclusivamente el motor NInfer, en la linea `master` de `iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan este fichero. El drafter DSpark requiere el release `2026-11-24.1` o posterior; el drafter DFlash2 (`--spec dflash2`) requiere el release `2026-11-24.7` o posterior. El release `2026-11-24.6` ejecuto el fichero UD-IQ4_XS convertido del mismo modo con DSpark y con `--spec none`, con el mismo texto que `2026-11-24.7`; los releases anteriores no se probaron. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El motor soporta de una a ocho peticiones concurrentes con reutilizacion de prefijo de prompt y decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini UD-IQ1_M NInfer v3 (este artefacto) | 26,4 B / 3,4 B | No disponible (atencion con ventana de 1.024 en la mayoria de capas) | Apache 2.0 | GGUF para NInfer; 2.086 descargas |
| Inkling 2 Mini UD-Q2_K_XL NInfer v3 | 26,4 B / 3,4 B | No disponible | Apache 2.0 | GGUF para NInfer; mayor fidelidad, mayor tamano |
| Inkling 2 Mini UD-Q3_K_XL NInfer v3 | 26,4 B / 3,4 B | No disponible | Apache 2.0 | GGUF para NInfer; mayor fidelidad, mayor tamano |
| Inkling 2 Mini UD-IQ4_XS NInfer v3 | 26,4 B / 3,4 B | No disponible | Apache 2.0 | GGUF para NInfer; probado con DSpark y `--spec none` en el release `2026-11-24.6` |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otros autores, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion UD-IQ1_M es extrema: divergencia KL media de 0,0867 y solo un 90,2 % de coincidencia en el token de mayor probabilidad respecto a UD-Q8_K_XL, lo que implica degradacion medible en tareas sensibles a la precision.
- Dependencia estricta del motor NInfer: las builds estandar rechazan el fichero y se exigen releases concretos (`2026-11-24.1` o posterior para DSpark, `2026-11-24.7` o posterior para DFlash2). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- El autor advierte de que no puede mantener indefinidamente el coste de alquiler de GPU del proyecto, lo que introduce riesgo de continuidad en el mantenimiento del motor.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero previsiblemente agravado por la cuantizacion de 1 bit en los bancos de expertos.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base es de Thinking Machines y el artefacto es una conversion de terceros; conviene verificar las condiciones del modelo base y de los GGUF de Unsloth antes de un despliegue en produccion.
- La torre de vision y los drafters proceden de ficheros separados (`mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org y `dspark-Inkling-2-Mini-Q8_0.gguf` de Unsloth), por lo que la trazabilidad de componentes es multiple.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama de desarrollo del motor: https://github.com/iamwavecut/ninfer-all
- Variante UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3
- Variante UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Variante APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
- Contacto del autor para patrocinio: https://selit.ski/#contact
