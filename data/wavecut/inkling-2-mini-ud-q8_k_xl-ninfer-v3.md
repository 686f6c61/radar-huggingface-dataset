# WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3

## Resumen

Inkling 2 Mini es un modelo de mezcla de expertos (MoE) con arquitectura de transformer con bucles (looped transformer) desarrollado por Thinking Machines. Cuenta con 26.400 millones de parametros totales y 3.400 millones activos por token, y combina capacidades de vision, razonamiento, tool calling y decodificacion especulativa en un unico modelo multimodal de tipo image-text-to-text. Su rasgo arquitectonico mas distintivo es el reuso de pesos: 24 capas almacenadas se ejecutan como 48 visitas, con el nucleo (capas 6-17) recorrido tres veces con los mismos pesos.

El artefacto que nos ocupa no es el modelo original, sino una conversion de cuantizacion publicada por WaveCut para el motor de inferencia NInfer (version v3). Parte del GGUF UD-Q8_K_XL de Unsloth y preserva byte a byte los bloques ggml y las palabras BF16 del original, con una excepcion tecnica: los expertos enrutados de las capas 20-23 se almacenan como filas MXFP8 (codigos E4M3 con una escala E8M0 por cada 32 valores) porque cada valor BF16 de esas capas es representable de forma exacta en ese formato. No se recuantiza nada del modelo; el motor multiplica las filas almacenadas in situ.

Es relevante ahora por tres motivos: demuestra el estado del arte en tecnicas de cuantizacion sin perdida sobre formatos de bloque, integra dos drafters de decodificacion especulativa (DSpark del release original y DFlash2 de incoai) y expone una torre de vision cuantizada a Q8_0. El repositorio ocupa 92,4 GB y requiere builds de NInfer posteriores al 25 de noviembre de 2026 para interpretar el formato MXFP8 de los bancos de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | No disponible en la informacion proporcionada; la atencion opera sobre ventanas de 1.024 posiciones en la mayoria de capas y sobre todas las posiciones en las capas 5, 11, 17 y 23; la tabla de distancias aprendida cubre 1.024 distancias |
| Tipos de cuantizacion | UD-Q8_K_XL (BF16 general, NVFP4 en expertos enrutados de capas 0-19, MXFP8 en capas 20-23, Q8_0 en torre de vision y DSpark, Q8_G32 en DFlash2); otras variantes del autor: UD-IQ1_M, UD-Q2_K_XL, UD-Q3_K_XL, UD-IQ4_XS, APEX-I MiniPlus V2.1 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; requiere builds posteriores a 2026-11-25.3) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles y MoE. De las 24 capas almacenadas se derivan 48 visitas: un preludio (capas 0-5), un nucleo (capas 6-17) que se recorre tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y mecanismo de sinks; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre ventanas de 1.024.

La capa MoE contiene 128 expertos enrutados con 8 activos por token, puntuaciones sigmoidales mas un sesgo de seleccion, activacion SiTU sobre la concatenacion [gate; up] de anchura 1152 y sin experto compartido. La tabla de tokens y la cabeza de salida estan desacopladas (201.024 filas, 200.058 puntuadas, soft cap de 30). Los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Las innovaciones tecnicas destacables son el reuso de pesos por bucle, la decodificacion especulativa con dos drafters alternativos (DSpark del release original y DFlash2 de incoai) y la representacion exacta de expertos en MXFP8 sin recuantizacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con bloques de razonamiento propios del modelo (etiquetas think gestionadas por el motor).
- Comprension de imagenes a traves de una torre de vision ViT con fila de clase, filas de posicion redimensionadas, cabezas con rotacion 2D, fusion 2x2 y proyector de dos capas, hasta 4.096 posiciones por imagen.
- Tool calling nativo: los bloques JSON de llamada a herramientas se devuelven como tool calls en formato OpenAI, con argumentos estrictos y salida estructurada.
- Soporte de agentes y razonamiento multi-paso con decisiones tipadas y reranking.
- Decodificacion especulativa configurable: DSpark por defecto con una peticion en curso, DFlash2 mediante `--spec dflash2` o por busqueda en contexto.
- Servicio concurrente de una a ocho peticiones con reutilizacion de prefijos de prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto en conversaciones multi-turno, gracias a la torre de vision y a la reutilizacion de prefijos que acelera prompts repetidos.
- Automatizacion de agentes con herramientas: los bloques JSON de tool call se exponen como tool calls de OpenAI, lo que permite conectarlo a frameworks de agentes existentes sin capa de traduccion adicional.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos mediante la torre ViT (hasta 4.096 posiciones por imagen) combinada con razonamiento sobre el texto extraido.
- Generacion de codigo en pipelines: con 3,4B parametros activos por token, el coste por token es bajo comparado con modelos densos del mismo tamano total, lo que lo hace adecuado para completado de codigo y revision en CI/CD.
- Despliegue en produccion con latencia ajustada: la decodificacion especulativa con DSpark o DFlash2 reduce el numero de pasos de decodificacion, y el servicio concurrente de hasta ocho peticiones con prefijo reutilizado encaja en backends de API.
- Reranking y clasificacion tipada: el motor expone decisiones tipadas y reranking, utiles para ordenar resultados de busqueda o clasificar tickets con salida estructurada.
- Investigacion sobre cuantizacion: el artefacto sirve como referencia practica de representacion MXFP8 exacta de pesos BF16 y de integracion de drafters especulativos en un motor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 92,4 GB; la variante con bancos de expertos en BF16 ocupa 24.421.141.504 bytes (unos 24,4 GB) y la variante sin drafter DFlash2 ocupa 23.785.597.440 bytes (unos 23,8 GB). La inferencia completa en GPU requiere capacidad para el modelo mas estados de atencion y cache KV; no se dispone de cifras oficiales de VRAM pico.
- Los expertos enrutados pueden residir en GPU, en memoria de host fijada (pinned) o leerse directamente del archivo, lo que permite ajustar el uso de VRAM a la GPU disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo completo no cabe en GPU de consumo de 24 GB sin descargar expertos a host.
- Opciones de despliegue: exclusivamente NInfer (rama `master` de iamwavecut/ninfer-all), con builds posteriores a 2026-11-25.3. Las builds estandar de NInfer rechazan el archivo por el formato MXFP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini (este artefacto) | 26,4B / 3,4B | No disponible (ventanas de 1.024 en la mayoria de capas) | Apache 2.0 | GGUF para NInfer |
| Inkling 2 Mini (original, thinkingmachines) | 26,4B / 3,4B | No disponible | Apache 2.0 | Peso original en Hugging Face |
| Inkling 2 Mini UD-Q8_K_XL (unsloth) | 26,4B / 3,4B | No disponible | Apache 2.0 | GGUF para llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El archivo solo funciona con NInfer; las builds estandar rechazan el formato MXFP8 de los bancos de expertos con el error `unknown tensor format: mxfp8`. Se requiere una build posterior a 2026-11-25.3.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Thinking Machines y de la cuantizacion de Unsloth.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta variante.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas del entrenamiento original.
- La longitud de contexto efectiva no esta documentada; la atencion por ventanas de 1.024 posiciones en la mayoria de capas limita el alcance practico aunque las capas 5, 11, 17 y 23 atiendan globalmente.
- El artefacto incluye componentes con cuantizaciones distintas (NVFP4, MXFP8, Q8_0, Q8_G32); la calidad final depende de que el motor interprete correctamente cada formato.
- El repositorio incluye una seccion de patrocinio del autor que no afecta al uso tecnico pero conviene ignorar al evaluar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Variante UD-IQ1_M: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3
- Variante UD-Q2_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3
- Variante UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Variante APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
