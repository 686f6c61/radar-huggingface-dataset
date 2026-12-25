# WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3 es un artefacto de cuantizacion en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, distribuido por el usuario WaveCut y empaquetado especificamente para NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio WaveCut. El modelo original es un transformer con bucle (looped transformer) de tipo mezcla de expertos (MoE) con 26.400 millones de parametros totales y 3.400 millones activos por token, que procesa texto e imagenes y esta orientado a razonamiento, llamada a herramientas y decodificacion especulativa.

El artefacto parte de la cuantizacion GSQ-RCO IQ3_S de ISTA-DASLab (3,50 bits por peso), a la que anade la torre de vision del lanzamiento en Q8_0 y los drafters DSpark y DFlash2 para decodificacion especulativa. Todas las matrices conservan los bloques ggml del GGUF original byte a byte y las proyecciones relativas y la tabla de tokens permanecen en BF16, de modo que el motor multiplica los bloques en el lugar sin recuantizar el modelo. Solo el drafter DFlash2 se cuantiza a 8 bits por filas en grupos de 32 (Q8_G32).

Es relevante porque demuestra una via de despliegue de un MoE de 26,4B con vision y razonamiento en un fichero de 12,9 GB, con decodificacion especulativa integrada, hasta 64 peticiones concurrentes con reutilizacion de prefijos y enrutado de expertos configurable entre GPU, memoria de host fijada y lectura directa desde disco. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) de tipo mezcla de expertos (MoE) con torre de vision |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (se mencionan tablas de 1.024 distancias y atencion a 1.024 posiciones en determinadas capas) |
| Tipos de cuantizacion | IQ3_S (3,50 bits por peso) en las matrices principales; Q8_0 en la torre de vision; Q4_K, Q5_K, Q6_K, Q8_0 e IQ4_XS segun tensor en las proyecciones de atencion; BF16 en proyecciones relativas y tabla de tokens; Q8_G32 (8 bits por filas en grupos de 32) en el drafter DFlash2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria ninfer, artefacto NInfer v3); tamano del repositorio: 12,9 GB |
| Motor compatible | NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`); NInfer upstream no lo soporta |
| Modalidades | Texto e imagen (pipeline image-text-to-text) |
| Drafters incluidos | DSpark (del lanzamiento) y DFlash2 (de incoai) |

## Arquitectura y entrenamiento

El modelo mantiene 24 capas almacenadas que se ejecutan como 48 visitas: un preludio (capas 0-5), un nucleo (capas 6-17) recorrido tres veces con los mismos pesos y una coda (capas 18-23). Cada visita dispone de sus propias claves, valores e historiales de convolucion. La atencion emplea 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y mecanismo de sinks; las capas 5, 11, 17 y 23 atienden a todas las posiciones y el resto a 1.024. Las proyecciones de consulta, puerta, clave, valor y salida se cuantizan en Q4_K, Q5_K, Q6_K, Q8_0 e IQ4_XS segun el tensor, mientras que las proyecciones relativas se mantienen en BF16.

La capa MoE consta de 128 expertos enrutados, 8 por token, con puntuaciones sigmoideas mas un sesgo de seleccion y activacion SiTU sobre la concatenacion [gate; up] de anchura 1152, sin experto compartido. La cuantizacion GSQ asigna a cada tensor rejillas y escalas aprendidas y RCO elige el tipo ggml de cada tensor bajo un presupuesto de tamano. Segun ISTA-DASLab, la variante IQ3_S mide el 99,2 % del promedio del lanzamiento original en AIME25, GPQA-Diamond y LiveCodeBench v6. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo incorpora modos de razonamiento propios, con las etiquetas think soportadas por el motor y expuestas en bloques separados.
- Codigo: evaluado por ISTA-DASLab en LiveCodeBench v6 como parte de la medicion del 99,2 % de retencion.
- Matematicas y conocimiento cientifico: evaluado en AIME25 y GPQA-Diamond.
- Vision: procesa imagenes mediante la torre de vision del lanzamiento, cuantizada en Q8_0.
- Llamada a herramientas: los bloques JSON de llamada a herramientas se devuelven como tool calls con formato OpenAI, con argumentos estrictos y salida estructurada.
- Agentes y razonamiento multiturno: admite decisiones tipadas y reranking dentro del motor.
- Decodificacion especulativa: con el drafter DSpark (por defecto cuando hay una unica peticion en curso), con DFlash2 (`--spec dflash2`) o por busqueda en contexto.
- Concurrencia: de una a 64 peticiones concurrentes con reutilizacion de prefijos de prompt.
- Gestion de expertos: los expertos enrutados pueden residir en GPU, en memoria de host fijada o leerse directamente desde el fichero del artefacto.

## Casos de uso

- Atencion al cliente automatizada: el motor soporta de una a 64 peticiones concurrentes con reutilizacion de prefijos, lo que permite compartir el prompt de sistema entre conversaciones y mantener varios hilos multiturno en una sola instancia.
- Agentes con llamada a herramientas: los bloques JSON del modelo se convierten a tool calls con formato OpenAI con argumentos estrictos, de modo que puede integrarse en orquestadores existentes que consuman esa interfaz sin adaptar el parseo.
- Analisis de documentos con imagenes: la torre de vision en Q8_0 permite alimentar capturas, graficos o escaneos junto a texto y obtener respuestas conjuntas dentro del flujo image-text-to-text.
- Generacion de codigo y revision en pipelines de CI/CD: el rendimiento en LiveCodeBench v6 cercano al lanzamiento original (99,2 % de retencion en la medicion de ISTA-DASLab) lo hace adecuado para tareas de escritura y revision de codigo, siempre que el hardware permita el despliegue.
- Razonamiento matemático y cientifico asistido: su evaluacion en AIME25 y GPQA-Diamond permite usarlo como modelo de apoyo para problemas de competicion y preguntas de dominio cientifico en modo razonamiento.
- Clasificacion y reranking en busqueda: el motor expone decisiones tipadas y reranking, por lo que el modelo puede puntuar candidatos dentro de una tuberia de recuperacion de informacion.
- Despliegue en entornos con VRAM limitada: el enrutado de expertos en memoria de host fijada o la lectura del fichero bajo demanda permite ejecutar el MoE completo en GPUs de consumo asumiendo una penalizacion de velocidad.
- Inferencia por lotes con baja latencia: la decodificacion especulativa con DSpark o DFlash2 acelera la generacion en peticiones individuales, util para asistentes interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la medicion de ISTA-DASLab para la cuantizacion GSQ-RCO IQ3_S: el 99,2 % del promedio del lanzamiento original en AIME25, GPQA-Diamond y LiveCodeBench v6. No se proporcionan valores absolutos por benchmark ni comparativas con otros modelos.

## Requisitos de hardware

- Artefacto de 12,9 GB en disco; con cuantizacion de tipo IQ3_S (3,50 bits por peso) mas torre de vision en Q8_0, la huella de pesos es aproximadamente la del repositorio.
- Al ser un MoE con 3,4B parametros activos y 26,4B totales, hay dos estrategias: residente en GPU (requiere memristivo considerable) o expertos enrutados en memoria de host fijada o leidos del fichero, lo que reduce la VRAM a cambio de latencia.
- GPU recomendadas: no se especifican en la informacion disponible. El autor publica imagenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` para Pascal y Volta, lo que indica soporte de CUDA 12.9 y 13.4.
- Uso potencial en GPU de consumo: condicionado al reparto de expertos fuera de VRAM; no hay cifras de VRAM minima publicadas.
- Opciones de despliegue: unicamente NInfer-all (binarios de GitHub Releases o imagen Docker citada). No se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia: hasta 64 peticiones simultaneas con reutilizacion de prefijos de prompt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de modelos comparables de la misma categoria con parametros, contexto y rendimiento verificables. El propio autor enlaza otras cuantizaciones del mismo modelo base (IQ2_S de GSQ-RCO, variantes UD de Unsloth, APEX-I MiniPlus V2.1), pero no se dispone de sus cifras de rendimiento ni de specs de terceros.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto esta hecho y probado para NInfer-all; NInfer upstream no lo soporta. Esto limita la portabilidad frente a GGUF convencionales.
- Dependencia de un fork mantenido por un unico desarrollador, que el propio autor indica que afronta costes de alquiler de GPU y busca patrocinio; existe riesgo de continuidad del proyecto.
- La cuantizacion IQ3_S implica un 0,8 % de perdida media en los tres benchmarks medidos; el efecto en tareas fuera de esa medicion no se documenta.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado tasas de alucinacion especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede verificar cobertura multilingue ni de castellano.
- Longitud de contexto: no disponible de forma explicita; el documento se refiere a ventanas de atencion de 1.024 posiciones en algunas capas y tablas de 1.024 distancias, lo que sugiere un soporte de posiciones acotado, aunque no se confirma el maximo.
- Licencia Apache 2.0: permisiva para uso comercial con las obligaciones habituales de atribucion y conservacion de avisos; no se indican restricciones adicionales.
- Requisitos de VRAM minima no documentados: el despliegue completo con expertos en GPU puede requerir hardware de datacenter.
- No se documentan valores de benchmarking absolutos ni resultados reproducibles por el autor del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (frog): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Artefacto IQ2_S de GSQ-RCO: https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all
- Cuantizaciones Unsloth: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all y https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
- APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
- Contacto del autor: https://selit.ski/#contact
- Articulo citado en tags: arXiv:2604.18556 (no verificado en la informacion proporcionada)
