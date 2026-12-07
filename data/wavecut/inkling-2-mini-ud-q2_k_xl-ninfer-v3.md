# WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3

## Resumen

Inkling 2 Mini es un modelo de lenguaje y vision desarrollado por Thinking Machines, publicado originalmente en BF16 y del que aqui se presenta un artefacto cuantizado para el motor de inferencia NInfer. Se trata de un transformer con arquitectura "looped" (las mismas capas se reutilizan en varias pasadas) y mezcla de expertos (MoE) de 26,4 mil millones de parametros totales con 3,4 mil millones activos por token. El modelo combina razonamiento, tool calling, vision y decodificacion especulativa en un unico paquete.

Este repositorio concreto, mantenido por WaveCut, no es un modelo nuevo sino un empaquetado optimizado: toma el GGUF UD-Q2_K_XL de Unsloth (cuantizacion de 2 bits de la familia Unsloth Dynamic) y lo convierte al formato del motor NInfer v3, anadiendo el tower de vision en Q8_0 y dos drafters de decodificacion especulativa (DSpark del release original y DFlash2 de incoai). La peculiaridad tecnica es que las matrices conservan los bloques ggml del GGUF byte a byte, sin recuantizar, y el motor los multiplica in situ.

Es relevante porque permite ejecutar un MoE de 26,4B con vision y tool calling en hardware modesto gracias a la cuantizacion agresiva (Q2_K_XL), manteniendo una divergencia KL media de 0,0595 respecto al Q8_K_XL y el mismo token top en el 91,6% de las posiciones segun las mediciones de Unsloth. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE), vision tower ViT |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones por token |
| Longitud de contexto | 1.024 posiciones en la mayoria de capas; capas 5, 11, 17 y 23 sobre todas las posiciones; ventana de atencion de 1.024 distancias aprendidas; vision hasta 4.096 posiciones por imagen |
| Tipos de cuantizacion | UD-Q2_K_XL (2 bits, familia Unsloth Dynamic); vision en Q8_0; drafters en Q8_0 y Q8_G32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF adaptado al formato NInfer v3 (bloques ggml preservados) |

## Arquitectura y entrenamiento

El modelo base es un transformer con reutilizacion de capas ("looped"): 24 capas almacenadas se ejecutan como 48 visitas, con un preludio (capas 0-5), un nucleo (capas 6-17) repetido tres veces con los mismos pesos y una coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks de atencion.

La capa MoE dispone de 128 expertos enrutados, de los que se activan 8 por token, con puntuaciones sigmoidales mas un sesgo de seleccion y activacion SiTU sobre [gate; up] de anchura 1152, sin experto compartido. El modelo incluye un tower de vision ViT con fila de clase, filas de posicion redimensionadas, cabezas con rotacion 2D, fusion 2x2 y proyector de dos capas. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. La innovacion destacable en este artefacto es la integracion de dos drafters de decodificacion especulativa: DSpark (tres bloques no causales sobre estados del modelo objetivo, con cabeza de Markov recurrente de rango 256) y DFlash2 (cinco capas de ventana deslizante, ventana de 2.048 posiciones, selector condicional sobre los 16 mejores tokens de cada fila).

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento en bloques propios del modelo (etiquetas think).
- Tool calling y function calling: los bloques JSON de llamada a herramientas se devuelven como tool calls en formato OpenAI.
- Salida estructurada y argumentos de herramientas estrictos.
- Decisiones tipadas y reranking.
- Procesamiento de imagenes mediante el tower de vision (pipeline image-text-to-text).
- Decodificacion especulativa con DSpark (por defecto con una peticion en curso), con DFlash2 (opcion `--spec dflash2`) o por busqueda en contexto.
- Soporte de hasta ocho peticiones concurrentes con reutilizacion de prefijo de prompt.
- Ejecucion de expertos enrutados en GPU, en memoria host fijada o leidos desde el propio archivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con reutilizacion de prefijo de prompt y hasta ocho peticiones concurrentes, lo que reduce el coste de contexto repetido en dialogos largos.
- Generacion de codigo en produccion: el soporte de tool calling con argumentos estrictos permite integrarlo en pipelines de CI/CD para invocar herramientas de build, test o despliegue con salidas validadas.
- Agentes multi-paso: el modo de razonamiento propio y las decisiones tipadas facilitan cadenas de razonamiento con acciones intermedias verificables.
- Analisis de documentos con imagenes: el tower de vision, con hasta 4.096 posiciones por imagen, permite extraer informacion de capturas, formularios o diagramas combinados con texto.
- Despliegue en hardware de gama consumer: la cuantizacion UD-Q2_K_XL (31,1 GB de repositorio, con divergencia KL de 0,0595 frente a Q8) permite ejecutar un MoE de 26,4B en equipos con VRAM limitada frente a los pesos BF16 originales.
- Reranking y clasificacion: las capacidades de decisiones tipadas y reranking permiten usarlo como componente de ordenacion en pipelines de recuperacion (RAG).
- Prototipado de asistentes con vision y herramientas en local: el motor NInfer y los drafters incluidos ofrecen decodificacion especulativa sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada es la divergencia KL media de Unsloth entre UD-Q2_K_XL y UD-Q8_K_XL (0,0595), con el mismo token top en el 91,6% de las posiciones.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 31,1 GB; con los expertos enrutados en memoria host fijada o leidos desde disco, la VRAM necesaria puede reducirse por debajo del tamano total del archivo.
- GPU recomendadas: no disponible de forma explicita; por tamano del artefacto, una GPU de 24 GB (RTX 4090, A10G) o superior es un punto de partida razonable si se descargan expertos a host; A100 o H100 para mantener todo en VRAM con concurrencia alta.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas, dependiendo de la estrategia de colocacion de expertos.
- Opciones de despliegue: motor NInfer (rama `master` de iamwavecut/ninfer-all); requiere release `2026-11-24.1` o posterior para el drafter DSpark y `2026-11-24.7` o posterior para DFlash2. Las builds estandar de NInfer rechazan este archivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini (este artefacto, Q2_K_XL) | 26,4B | 3,4B | 1.024 (capas selectas completas) | Apache 2.0 | Vision, tool calling, drafters DSpark y DFlash2 |
| Inkling 2 Mini UD-IQ1_M (mismo autor) | 26,4B | 3,4B | igual | Apache 2.0 | Cuantizacion de 1 bit, 1,1 GB menor |
| Inkling 2 Mini UD-Q3_K_XL (mismo autor) | 26,4B | 3,4B | igual | Apache 2.0 | Mayor calidad, mayor tamano |
| Inkling 2 Mini UD-IQ4_XS (mismo autor) | 26,4B | 3,4B | igual | Apache 2.0 | Probado con release 2026-11-24.6 |

No se dispone de datos de modelos de otros desarrolladores para una comparativa cruzada en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits introduce degradacion: divergencia KL media de 0,0595 y coincidencia del token top del 91,6% frente a Q8, lo que implica errores en aproximadamente una de cada doce posiciones.
- Las builds estandar de NInfer rechazan este archivo; es necesario usar la linea `master` de iamwavecut/ninfer-all y versiones concretas del motor, lo que limita la portabilidad.
- La ventana de contexto efectiva es de 1.024 posiciones en la mayoria de capas, mas corta que la de muchos modelos actuales; solo cuatro capas atienden todas las posiciones.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue sin evaluacion previa.
- Riesgo de alucinacion inherente a los modelos generativos; el modo de razonamiento no lo elimina.
- Sesgos conocidos: no disponible.
- El autor del artefacto solicita patrocinio para costear las GPU de desarrollo, lo que puede afectar al mantenimiento a largo plazo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Thinking Machines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- NInfer-all (rama master): https://github.com/iamwavecut/ninfer-all
- Artefacto UD-IQ1_M: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-v3
- Artefacto UD-Q3_K_XL: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-v3
- Artefacto UD-IQ4_XS: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Artefacto APEX-I MiniPlus V2.1: https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
