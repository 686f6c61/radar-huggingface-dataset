# zenlm/zen7-35b-a3b-GGUF

## Resumen

Zen 7 Base 35B-A3B en formato GGUF es la distribucion cuantizada del modelo base `zenlm/zen7-35b-a3b`, desarrollado por Zen LM junto con Hanzo AI y Zoo Labs Foundation. Es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) basada en la configuracion Qwen4 MoE, con 40 capas, 8 expertos enrutados activos por token sobre un total de 256, y una ventana de contexto de 1.048.576 posiciones. Los metadatos del Hub registran 20.480.458.752 parametros en los pesos completos, lo que lo situa en la clase de modelos de aproximadamente 20-35B totales con activacion dispersa.

El paquete GGUF separa la tabla de embeddings del modelo de lenguaje: un archivo `PLE-Q8_0` independiente (21,76 GB) que contiene la tabla de embeddings y los seis tensores adaptadores PLE bajo `blk.1`, mas cinco cuantizaciones del modelo de lenguaje (Q2_K, Q3_K_M, Q4_K_M, Q6_K y Q8_0) y un archivo extra de pesos de recurrencia. Esta separacion es relevante para quien despliega el modelo en runtimes tipo llama.cpp, ya que exige verificar la numeracion de capas del runtime antes de usar la tabla PLE.

Es relevante ahora porque ofrece un MoE de contexto extremo (mas de un millon de posiciones) con licencia Apache-2.0 y pesos en formatos consumibles por herramientas locales, algo poco habitual en esa franja de tamano. La model card advierte explicitamente de que no acompaña informe de benchmarks ni de que el limite de posiciones no garantiza calidad de recuperacion sobre esa longitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer Mixture of Experts), 40 capas, 8 expertos enrutados de 256 por token, `ple_layer_ids = [2]` |
| Parametros totales | 20.480.458.752 (metadatos Hub); denominacion comercial 35B-A3B |
| Parametros activos | 8 expertos enrutados de 256 por token (sin cifra de parametros activos publicada) |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0; tabla PLE separada en Q8_0 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo de lenguaje y tabla PLE); safetensors para `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE estilo Qwen4 con 40 capas y enrutamiento disperso: 8 expertos activos de un total de 256 por token. Incorpora un mecanismo PLE (tabla de embeddings separada) con `ple_layer_ids = [2]` en la configuracion original; en los archivos GGUF, `ple.layers` contiene `[1]` y los seis tensores adaptadores PLE se ubican bajo `blk.1`, por lo que la numeracion difiere entre la configuracion y los pesos cuantizados. Acompaña un archivo de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.787 bytes), lo que indica algun componente de recurrencia o bucle iterativo en el grafo del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o attention lineal. La model card indica unicamente la configuracion de capas, expertos, PLE y posiciones.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no documentado de forma especifica en la informacion disponible.
- Capacidad multilingue con ingles y chino declarados explicitamente, mas etiqueta generica `multilingual`.
- Ventana de contexto de 1.048.576 posiciones como limite posicional.
- Compatibilidad con endpoints (`endpoints_compatible`) segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo pensamiento (etiquetas think): no documentado en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Analisis de documentos extensos: con un limite de 1.048.576 posiciones, permite cargar expedientes, informes o bases de codigo completas en una sola pasada, si bien la propia model card advierte de que el limite posicional no garantiza calidad de recuperacion a esa distancia.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q2_K (13,6 GB) y Q3_K_M (17,5 GB) permiten ejecutar el modelo en hardware de consumo con suficiente memoria unificada o VRAM, usando runtimes GGUF como llama.cpp u Ollama.
- Servicio de chat multilingue en ingles y chino: el modelo declara soporte para ambos idiomas, lo que lo hace adecuado para productos con audiencia en mercados anglofonos y sinofonos.
- Prototipado y evaluacion de arquitecturas MoE: al distribuir pesos GGUF y un archivo de pesos de recurrencia, es util para investigadores que quieran inspeccionar el comportamiento de enrutamiento y del componente PLE sin cargar el modelo completo en precision completa.
- Inferencia en entornos con restricciones de licencia: al estar bajo Apache-2.0, puede integrarse en productos comerciales sin las clausulas adicionales habituales en licencias de modelos abiertos con restricciones de uso.
- Pipelines de generacion de texto por lotes: el formato GGUF y la disponibilidad de cinco niveles de cuantizacion permiten ajustar el equilibrio entre calidad y consumo de memoria segun el presupuesto de la maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este paquete de pesos no acompaña informe de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia (solo modelo de lenguaje, sin contar la tabla PLE separada de 21,76 GB en Q8_0):
  - Q2_K: 13,64 GB de pesos.
  - Q3_K_M: 17,55 GB de pesos.
  - Q4_K_M: 22,11 GB de pesos.
  - Q6_K: 29,60 GB de pesos.
  - Q8_0: 38,22 GB de pesos.
- La suma de las cinco cuantizaciones y archivos auxiliares es de 142.904.800.475 bytes en 7 archivos; el tamano total del repositorio en el Hub es de 263,5 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por volumen de pesos, Q4_K_M y superiores encajan en GPUs de centro de datos tipo A100 40/80 GB o H100; las cuantizaciones Q2_K y Q3_K_M son las unicas plausibles en GPUs de consumo con 24 GB o mas de VRAM, siempre que se resuelva la ubicacion de la tabla PLE.
- Cabe en GPU de consumo: Q2_K y Q3_K_M en tarjetas de 24 GB (por ejemplo, RTX 4090 o 3090) son las opciones mas realistas segun el tamano de los archivos; el resto de cuantizaciones supera esa franja.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (el tag incluye `hanzo-engine`, motor propio del ecosistema Hanzo). La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zenlm/zen7-35b-a3b-GGUF | 20.480.458.752 (metadatos Hub) | 1.048.576 | apache-2.0 | GGUF | 8 expertos activos de 256, 40 capas, PLE separada |
| zenlm/zen7-mini-35b-a3b-GGUF | no disponible | no disponible | no disponible | GGUF | Variante de precision mixta con expertos ternarios, citada en la model card |
| zenlm/zen7-35b-a3b | no disponible | no disponible | no disponible | no disponible | Modelo base del que derivan estas cuantizaciones |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables de parametros, contexto y licencia.

## Limitaciones y advertencias

- No se han publicado benchmarks; cualquier afirmacion sobre calidad de razonamiento, codigo o matematicas carece de respaldo en la informacion disponible.
- La model card advierte de que el limite de 1.048.576 posiciones no establece por si mismo la calidad de recuperacion sobre esa longitud.
- La numeracion de capas difiere entre la configuracion (`ple_layer_ids = [2]`) y los archivos GGUF (`ple.layers = [1]`, tensores bajo `blk.1`); es necesario verificar la numeracion del runtime antes de usar la tabla PLE separada.
- La certificacion de formato emparejado (paired-format certification) figura como no verificada segun la model card.
- La tabla de embeddings PLE es un archivo independiente de 21,76 GB en Q8_0 que debe cargarse junto al modelo de lenguaje; ignorarlo compromete la inferencia.
- La suma de archivos declarada en la model card (142.904.800.475 bytes) no coincide con el tamano del repositorio en el Hub (263,5 GB), por lo que conviene verificar los archivos con `SHA256SUMS` tras la descarga.
- Idiomas documentados: ingles y chino; el soporte real en otros idiomas no esta verificado.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni restricciones de uso comercial adicionales mas alla de la licencia Apache-2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante mini con expertos ternarios: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Configuracion (config.json): https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/blob/main/config.json
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
